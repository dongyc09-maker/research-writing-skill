"""Read-only manuscript checks. No external dependencies. Python 3.9+."""
import argparse
from collections import Counter
from pathlib import Path
import json
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
CITE = re.compile(r'[\[［]([0-9][0-9 \t,，、\-–—－~～]*)[\]］](?!\()')
REF = re.compile(r'^\s*(?:\[(\d+)\]|［(\d+)］|(\d+)[.、])\s*(.+)$')
HEADING = re.compile(r'^\s*#*\s*(?:\d+[.、 ]*\s*)?(?:参考文献|References|Bibliography)\s*[:：]?\s*$', re.I)
PLACEHOLDER = re.compile(r'\[(?:[A-Z]+-\d+|REF\d+)\]|\b(?:TODO|TBD)\b|待(?:真实实验替换|实验回填|回填)|(?:公式|算法)占位', re.I)
MOCK = re.compile(r'\b(?:mock_|synthetic_)|PLANNING DATA|待真实实验替换', re.I)
PROCESS = re.compile(r'请用户|用户替换|回填模板|讨论提示|写作要求|修改要求|this section is a template|fill later', re.I)
RESULTS = re.compile(r'实验结果|试验结果|结果与分析|(?:^|[\W_])results?(?:$|[\W_])', re.I)
REF_NAME = re.compile(r'(?:\d+[\s._-]*)?(?:参考文献|references|bibliography)', re.I)
ARTIFACTS = ('plan/experiment-protocol.md', 'plan/review/method-experiment-traceability.md',
             'tables/table-schema.md', 'figures/data-manifest.md')


def numbers(group):
    """Expand one numeric citation without accepting reversed or huge ranges."""
    for token in re.split('[,，、]', group):
        pair = re.split('[-–—－~～]', token)
        if len(pair) > 2 or any(not n.strip().isdigit() for n in pair):
            raise ValueError('malformed citation')
        first, last = int(pair[0]), int(pair[-1])
        if not 1 <= first <= last or last - first > 1000:
            raise ValueError('invalid citation range')
        yield from range(first, last + 1)


def read_body(path):
    if path.suffix.lower() == '.md':
        return path.read_text(encoding='utf-8-sig').splitlines(), []
    if path.suffix.lower() != '.docx':
        raise ValueError('supported input: .docx or .md')
    issues = []
    with ZipFile(path) as doc:
        root = ET.fromstring(doc.read('word/document.xml'))
        if root.tag != W+'document':
            raise ValueError('unsupported OOXML namespace')
        if any(root.find('.//'+W+tag) is not None for tag in
               ('fldChar', 'fldSimple', 'instrText', 'del', 'ins', 'txbxContent', 'numPr', 'altChunk')):
            issues.append('Word fields, numbering, text boxes or tracked changes require review')
        if {'word/footnotes.xml', 'word/endnotes.xml'} & set(doc.namelist()):
            issues.append('footnotes/endnotes excluded')
        lines = [''.join(t.text or '' for t in p.iter(W+'t')) for p in root.iter(W+'p')]
        return lines, issues


def chapters(root):
    folder = root/'chapters'
    files = sorted(folder.glob('*.md'))
    specs = {}
    architecture = root/'plan/chapter-architecture.md'
    if architecture.exists():
        for line in architecture.read_text(encoding='utf-8-sig').splitlines():
            match = re.match(r'\s*-\s*(chapters/[^|]+?\.md)\s*(?:\|(.*))?$', line)
            if not match:
                continue
            path = root/match[1]
            if path.parent != folder or path in specs:
                raise ValueError('invalid/duplicate chapter path: '+match[1])
            specs[path] = dict(re.findall(r'(\w+)=([\w-]+)', match[2] or ''))
        if not specs:
            raise ValueError('chapter architecture contains no valid entries')
        if set(specs) != set(files):
            raise ValueError('chapter inventory mismatch: '+str(sorted(str(f) for f in set(specs)^set(files))))
        files = list(specs)
    return [(p, specs.get(p, {})) for p in files]


def audit(target, submission=False):
    errors, warnings, uncovered = [], [], []
    cited, refs, body = [], {}, []
    project = target.is_dir()
    files = chapters(target) if project else [(target, {})]
    results = False
    locations = {}
    for path, spec in files:
        lines, gaps = read_body(path)
        uncovered.extend(f'{path.name}: {x}' for x in gaps)
        text = '\n'.join(lines)
        role = spec.get('role', '').lower()
        if role and role not in {'intro','methods','results','review','discussion','abstract','conclusion','references','body'}:
            raise ValueError('unknown chapter role: '+role)
        in_refs = role == 'references' if role else bool(project and REF_NAME.fullmatch(path.stem))
        results |= role == 'results' if role else bool(RESULTS.search(path.stem))
        if not text.strip():
            errors.append(f'{path.name}: empty')
        if len(re.sub(r'\s', '', text)) < int(spec.get('min_chars', 0)):
            warnings.append(f'{path.name}: below requested length')
        if spec.get('agent') == 'required':
            proof = target/'plan/chapter-agent-provenance.md'
            if not proof.exists() or not any('chapters/'+path.name in row and 'status=ACCEPTED' in row
                                            for row in proof.read_text(encoding='utf-8').splitlines()):
                errors.append(f'{path.name}: explicit acceptance record missing')
        fenced = False
        for i, line in enumerate(lines, 1):
            where = f'{path.name}:{i}'
            if path.suffix.lower() == '.md':
                if line.strip().startswith(('```', '~~~')):
                    fenced = not fenced
                    continue
                if fenced:
                    continue
                line = re.sub(r'`[^`]*`', '', line)
            if not line.strip():
                continue
            if PLACEHOLDER.search(line):
                (errors if submission or spec.get('placeholders') == 'no' else warnings).append(where+': placeholder')
            if MOCK.search(line):
                real_claim = re.search(r'实验结果表明|试验结果表明|results show|verified', line, re.I)
                (errors if submission or real_claim else warnings).append(where+': planning data')
            if PROCESS.search(line):
                errors.append(where+': process instructions in manuscript')
            if HEADING.fullmatch(line):
                in_refs = True
                continue
            if in_refs:
                m = REF.fullmatch(line)
                if m:
                    n = int(m[1] or m[2] or m[3])
                    if n in refs or n == 0:
                        errors.append(f'{where}: invalid/duplicate reference {n}')
                    refs[n] = where
                elif not refs:
                    uncovered.append(where+': unparsed bibliography')
                continue
            if path.suffix.lower() == '.md' and line.lstrip().startswith('#'):
                if not role and RESULTS.search(line):
                    results = True
            else:
                body.append(line)
            for m in CITE.finditer(line):
                try:
                    expanded = list(numbers(m[1]))
                    cited.extend(expanded)
                    for number in expanded:
                        locations.setdefault(number, []).append(where)
                except ValueError as exc:
                    errors.append(f'{where}: {exc} {m[0]}')
        if fenced:
            uncovered.append(f'{path.name}: unclosed code block')
    if not any(re.search(r'[\u4e00-\u9fffA-Za-z]', line) for line in body):
        uncovered.append('no readable body')
    counts = Counter(cited)
    order = list(counts)
    missing = sorted(set(order)-set(refs))
    if missing:
        errors.append(f'citations without reference entries: {missing}')
    unused = sorted(set(refs)-set(order))
    if unused:
        warnings.append(f'uncited entries: {unused}')
    if re.search(r'\\(?:[a-z]*cite[a-z]*)\*?(?:\[.*?\])*\{', '\n'.join(body)):
        uncovered.append('LaTeX citations require a separate key check')
    if not order:
        uncovered.append('no numeric citations detected; inspect citation style or document scope')
    if order != list(range(1, len(order)+1)) or list(refs) != list(range(1, len(refs)+1)):
        (errors if submission else warnings).append('non-sequential first use or bibliography order')
    if project:
        maps = [target/folder/'evidence-map.md' for folder in ('refs','plan')]
        if not any(p.is_file() and p.read_text(encoding='utf-8').strip() for p in maps):
            errors.append('missing or empty evidence map')
        for folder in ('figures', 'tables'):
            for item_path in (target/folder).rglob('*'):
                if not item_path.is_file() or item_path.suffix.lower() not in {'.csv', '.json', '.md', '.tsv'}:
                    continue
                if item_path.name.startswith(('mock_', 'synthetic_')):
                    if 'PLANNING DATA - replace before submission' not in item_path.read_text(encoding='utf-8'):
                        errors.append(f'{item_path.name}: missing planning-data marker')
        if results:
            for item in ARTIFACTS:
                p = target/item
                data = p.read_text(encoding='utf-8').strip() if p.is_file() else ''
                if not data:
                    errors.append('missing or empty: '+item)
                elif item in ('figures/data-manifest.md', 'tables/table-schema.md'):
                    if MOCK.search(data):
                        (errors if submission else warnings).append(f'{item}: check planning data before using results')
                    if submission and PLACEHOLDER.search(data):
                        errors.append(f'{item}: unresolved result placeholder')
    if submission and uncovered:
        errors.append('submission checks incomplete')
    return dict(files=len(files), occurrences=len(cited), unique=len(order),
                counts=dict(counts), first_use=order, bibliography=list(refs),
                citation_locations=locations, entry_locations=refs,
                errors=errors, warnings=warnings, uncovered=uncovered)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path, help='project with chapters/, or a single .docx/.md')
    parser.add_argument('--submission', action='store_true')
    args = parser.parse_args()
    try:
        report = audit(args.target, args.submission)
    except (ValueError, OSError, KeyError, BadZipFile, ET.ParseError, RuntimeError) as exc:
        print(f'NOT CHECKED: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report['errors']:
        return 1
    return 2 if report['uncovered'] else 0


if __name__ == '__main__':
    sys.exit(main())
