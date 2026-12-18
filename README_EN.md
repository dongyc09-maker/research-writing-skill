# Research Writing Assistant

Upgrade "paper writing" from one-off chat sessions into a trackable, recoverable, and reusable engineering-style collaboration workflow.  
This Skill is designed for undergraduates, graduate students, and early-stage researchers with a clear goal: fewer detours, less rework, and more time spent on research that truly matters.

## What This Is

Use existing material first. Choose local editing, specialist checks or multi-stage coordination according to the requested outcome. The Codex registry has 19 local skills, nine Nature workflows, a shared dependency and find-skills. See the [routing table](skills/using-research-writing/SKILL.md).

## Core Capabilities

- **Research planning** helps resolve open research questions when needed.
- **End-to-end collaboration**: From topic development, body writing, and figure generation to pre-submission self-review, executed with stage gates
- **De-AI writing**: Does not treat polishing as compression; it preserves research objects, data scope, method conditions, metric meanings, and conclusion boundaries
- **Figure support**: Python handles reproducible data figures, while Gemini and similar image tools handle prompts for flowcharts, architecture diagrams, and conceptual figures
- **Discipline-specific writing support**: Routed modules for engineering, social sciences, medicine, and law
- **Literature review support**: Integration of English-language search and Chinese literature organization
- **LaTeX template support**: Provide your institution/journal template, auto-generate compilable LaTeX project
- **Environment automation**: Miniconda installation, virtual environment creation, plotting dependency setup

## Supported Platforms

This Skill uses a directory-based design, adapted for the following platforms:

| Platform | Configuration |
|----------|---------------|
| Claude Code | `.claude-plugin/plugin.json` |
| Cursor | `.cursor-plugin/plugin.json` |
| Codex | `.codex/INSTALL.md` |
| OpenCode | `.opencode/INSTALL.md` |
| Gemini CLI | `GEMINI.md` |
| Others | `AGENTS.md` |

## What You Get

By default, Skill outputs are project files — not finished Word documents.

| Output Type | Default Format | Notes |
|---|---|---|
| Written body | `.md` / plain text / `.tex` | Suitable for version control and further processing |
| Chapter files | `chapters/*.md` | One file per chapter |
| LaTeX project | `chapters/*.tex` + `main.tex` | Directly compilable |
| Figure scripts | `.py` | Reproducible figure generation logic |
| Prompt assets | `.md` | Reusable templates for translation, polishing, and de-AI-ification |

## De-AI Writing Boundaries

De-AI writing here does not mean shortening the text. Unless the user explicitly asks for a shorter version, the Skill should not remove facts, data, limiting conditions, or explanatory sentences. Research objects, data ranges, sample definitions, method conditions, metric meanings, experiment boundaries, conclusion limits, and domain-specific terms should remain intact. Language edits serve natural expression, clear logic, and stable wording.

Paper prose should stay in continuous paragraphs instead of becoming a stack of bullet points, and it should not rely on bold or italic styling to create emphasis. The writing avoids mechanical transitions such as "first", "second", "finally", "in addition", and "in conclusion", and it also avoids empty framing phrases such as "it is worth noting that" or "it should be pointed out that". If the original text is complete and naturally ordered but slightly wordy, the safer edit is a light cleanup rather than cutting useful information for the sake of looking concise.

## Existing manuscripts

For Word, edit a separate copy. Numeric citation checks and ordinary text font changes are available with Python. Fields, tracked changes, source verification and layout need separate review. See [workflow and limits](docs/WORKFLOW.md).

## Installation

### Option 1: Direct Download

Download the repository, extract it, and copy `research-writing-skill/` into your paper writing directory.

### Option 2: Git Clone

```bash
git clone https://github.com/dongyc09-maker/research-writing-skill.git
cd research-writing-skill
```

### Platform-specific Installation

- **Codex**: See `.codex/INSTALL.md`
- **OpenCode**: See `.opencode/INSTALL.md`
- **Others**: Place the entire directory in your paper project root

## Figure Examples

For data-driven result figures, the Skill can generate Python scripts first, then the figures are rendered locally. The two examples below show paper figures produced in that workflow, suitable for training curves, metric comparison, and experiment result checks.

<p align="center">
  <img src="img/python-miou-comparison.png" alt="Local Python figure example: validation mIoU comparison" width="48%">
  <img src="img/python-training-loss-comparison.png" alt="Local Python figure example: training loss comparison" width="48%">
</p>

For flowcharts, model architecture diagrams, and mechanism figures, `figures-diagram` can first generate the prompt, and then the prompt can be used with Gemini or another image-generation tool. The two examples below were drawn by Gemini from generated prompts.

<p align="center">
  <img src="img/gemini-federated-calibration-diagram.png" alt="Gemini-generated diagram example: federated calibration workflow" width="48%">
  <img src="img/gemini-mask2former-decoder-diagram.png" alt="Gemini-generated diagram example: Mask2Former decoding mechanism" width="48%">
</p>

## Workflow

1. Edit a supplied passage with its context. Preserve facts and qualifications.
2. Use specialist checks for new claims, citation order or formatting.
3. For interdependent work, use paper-orchestration and keep one draft and one progress record in the private manuscript project. Pause at requested checkpoints.

See [workflow examples and test commands](docs/WORKFLOW.md).

## Skill Map

| Scenario | Skill |
|---|---|
| Entry and routing | `skills/using-research-writing/` |
| Multi-stage coordination | `skills/paper-orchestration/` |
| Brainstorming | `skills/brainstorming-research/` |
| Evidence-driven Introduction/Related Work | `skills/evidence-driven-writing/` |
| Chapter writing | `skills/writing-chapters/` |
| Experiment and results planning | `skills/experiment-results-planning/` |
| LaTeX output | `skills/latex-output/` |
| General writing standards | `skills/writing-core/` |
| Humanities / social science writing | `skills/writing-humanities/` |
| Medical / biology writing | `skills/writing-medical/` |
| Law writing | `skills/writing-law/` |
| Literature review | `skills/literature-review/` |
| Translation / polishing / de-AI | `skills/prompts-collection/` |
| Pre-submission self-review | `skills/peer-review/` |
| Statistical analysis | `skills/statistical-analysis/` |
| Python figures | `skills/figures-python/` |
| Flowcharts / architecture diagrams | `skills/figures-diagram/` |
| Environment setup and troubleshooting | `skills/environment-setup/` |

## Discussion Group

If you want to discuss paper structure, literature organization, figure prompts, de-AI writing, or template adaptation while using this Skill, you are welcome to join the research writing discussion QQ group.

QQ group: 649198361

<p align="center">
  <img src="img/qq-research-writing-group.jpg" alt="Research writing discussion QQ group" width="260">
</p>

## LaTeX Template Usage

If you have a LaTeX template from your institution or journal:

1. Place template files (`.cls`, `.sty`, `.tex`, etc.) in `latex-templates/` directory
2. Tell the AI "use my LaTeX template"
3. The AI will parse template structure and generate corresponding `.tex` chapter files

See `latex-templates/README.md` for details.

## Delivering Markdown to Word

### Option A: Manual Copy

1. Ask the Skill to output a "plain-text paragraph version" (avoiding Markdown markers)
2. Copy the body in your editor and paste it into Word
3. Apply your institution's template styles in Word (headings, body text, captions)
4. Manually check equations, references, figure/table numbers, and cross-references

### Option B: Pandoc Conversion (Optional)

If Pandoc is installed locally, first confirm that the command is available:

```bash
pandoc --version
```

The simplest conversion is:

```bash
pandoc draft.md -o draft.docx
```

If you already have a Word style template from your institution or journal, use it as a reference document:

```bash
pandoc draft.md --reference-doc=template.docx -o draft.docx
```

Pandoc handles format conversion and style inheritance, but it does not replace final manual checking. After conversion, check heading levels, figure and table numbers, equations, references, headers, footers, and table-of-contents fields.

## FAQ

### Why are the default outputs not Word files?

Research collaboration needs text assets that are trackable, reusable, and version-controlled. Markdown is better suited for iterative work. Word is appropriate for final delivery, so it is handled as the last step.

### Can it generate the final submittable version for me?

It can produce content close to a final draft, but your institution's template, table of contents fields, page numbers, reference fields, and formatting details should still be finalized in Word.

### Will this Skill fabricate references?

No. The rules explicitly prohibit fabricating references or data. All citations must be traceable.

## Repository Structure

```text
research-writing-skill/
├── SKILL.md                    # Main entry (legacy platform compatible)
├── AGENTS.md                   # General agent configuration
├── GEMINI.md                   # Gemini CLI configuration
├── CHANGELOG.md                # Version history
├── .claude-plugin/             # Claude Code configuration
├── .cursor-plugin/             # Cursor configuration
├── .codex/                     # Codex configuration
├── .opencode/                  # OpenCode configuration
├── hooks/                      # Session start scripts
│   ├── session-start
│   ├── hooks.json
│   └── hooks-cursor.json
├── img/                        # README example images
├── skills/                     # Skill modules directory
│   ├── using-research-writing/
│   ├── paper-orchestration/
│   ├── brainstorming-research/
│   ├── evidence-driven-writing/
│   ├── writing-chapters/
│   ├── experiment-results-planning/
│   ├── latex-output/
│   ├── literature-review/
│   ├── figures-python/
│   ├── figures-diagram/
│   ├── peer-review/
│   ├── statistical-analysis/
│   ├── verification/
│   ├── environment-setup/
│   ├── prompts-collection/
│   ├── writing-core/
│   ├── writing-humanities/
│   ├── writing-medical/
│   └── writing-law/
├── latex-templates/            # User LaTeX templates directory
├── modules/                    # Legacy modules (kept for compatibility)
├── templates/                  # Code templates
├── plan-template/              # Plan templates
└── scripts/                    # Utility scripts
```

## Version

- Version: 3.1.0
- Updated: 2026-05-10
- Maintenance goal: Stable workflow, traceable content, deliverable outputs, multi-platform support
