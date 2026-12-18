"""Apply CJK and Latin fonts to ordinary Word text in a new DOCX copy."""
import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile
import os
from xml.dom.minidom import parseString
from zipfile import ZipFile

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def children(node, name):
    return [child for child in node.childNodes
            if child.namespaceURI == W and child.localName == name]


def property_node(parent, name):
    existing = children(parent, name)
    if existing:
        return existing[0]
    new = parent.ownerDocument.createElementNS(W, 'w:'+name)
    # rStyle, if present, must precede rFonts.
    style = children(parent, 'rStyle')
    parent.insertBefore(new, style[0].nextSibling if style else parent.firstChild)
    return new


def apply_fonts(xml, cjk, latin):
    doc = parseString(xml)
    if doc.documentElement.getAttribute('xmlns:w') != W:
        raise ValueError('Unsupported Word namespace')
    skipped, edited, depth = 0, 0, 0
    for run in doc.getElementsByTagNameNS(W, 'r'):
        marks = children(run, 'fldChar')
        for mark in marks:
            kind = mark.getAttributeNS(W, 'fldCharType')
            depth += (kind == 'begin') - (kind == 'end')
            if depth < 0:
                raise ValueError('Unbalanced field')
        if not children(run, 't'):
            continue
        node = run
        protected = bool(depth or marks or children(run, 'instrText'))
        while node is not None:
            if node.namespaceURI == W and node.localName in {
                'fldSimple', 'sdt', 'del', 'ins', 'moveFrom', 'moveTo', 'txbxContent'
            }:
                protected = True
            node = node.parentNode
        if protected:
            skipped += 1
            continue
        fonts = property_node(property_node(run, 'rPr'), 'rFonts')
        for key, value in [('eastAsia', cjk), ('ascii', latin), ('hAnsi', latin)]:
            if fonts.hasAttributeNS(W, key+'Theme'):
                fonts.removeAttributeNS(W, key+'Theme')
            fonts.setAttributeNS(W, 'w:'+key, value)
        edited += 1
    if depth:
        raise ValueError('Unbalanced field')
    if not edited:
        raise ValueError('No ordinary text to format')
    return doc.toxml(encoding='utf-8'), edited, skipped


def format_copy(source, output, cjk='宋体', latin='Times New Roman'):
    source, output = Path(source), Path(output)
    if source.suffix.lower() != '.docx' or output.suffix.lower() != '.docx':
        raise ValueError('Expected .docx source and output')
    if os.path.lexists(output):
        raise FileExistsError(output)
    with NamedTemporaryFile(dir=output.parent, delete=False) as temp:
        path = Path(temp.name)
    try:
        with ZipFile(source) as src:
            names = src.namelist()
            if any(n.startswith('_xmlsignatures/') for n in names) or len(names) != len(set(names)):
                raise ValueError('Signed or ambiguous Word package')
            main = 'word/document.xml'
            changed, count, skipped = apply_fonts(src.read(main), cjk, latin)
            with ZipFile(path, 'w') as dst:
                for item in src.infolist():
                    dst.writestr(item, changed if item.filename == main else src.read(item.filename))
            with ZipFile(path) as check:
                if check.testzip() or names != check.namelist():
                    raise ValueError('Package verification failed')
                parseString(check.read(main))
        os.link(path, output)
        return count, skipped
    finally:
        path.unlink(missing_ok=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source')
    parser.add_argument('output')
    parser.add_argument('--cjk', default='宋体')
    parser.add_argument('--latin', default='Times New Roman')
    args = parser.parse_args()
    changed, skipped = format_copy(args.source, args.output, args.cjk, args.latin)
    print(f'Main document runs formatted: {changed}, protected runs skipped: {skipped}. Inspect layout separately.')
