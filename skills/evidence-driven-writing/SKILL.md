---
name: evidence-driven-writing
description: Use when writing or revising Introduction, Related Work, background, literature synthesis, or any section where references must drive claims
---

> Codex 路径约定：先解析当前 SKILL.md 的真实路径，其上两级为技能仓库根目录。本文 `skills/`、`scripts/`、`modules/`、`templates/`、`plan-template/`、`.codex/` 为仓库根相对路径；`references/` 及同目录资源相对本技能目录。`plan/`、`chapters/`、`refs/`、`figures/`、`tables/` 为用户论文项目路径。调用脚本请使用解析后的绝对路径，输出明确指向论文项目，不依赖当前工作目录或仓库文件夹名称。


# Evidence-Driven Writing

Use for new, moved or strengthened claims. Copyediting with unchanged meaning only requires a comparison with the source wording.

## Scope

For one claim, record its source and limits in the response. For multi-stage work, reuse
refs/evidence-map.md or plan/evidence-map.md in the private paper directory.
Track source identity independently of the current reference number. Locate the relevant
page, table or clause and record conditions, units, comparison group and evidence strength.
A title or DOI alone establishes no experimental result. Mark unverified support explicitly.

## Evidence Map

Use one row per claim and supporting passage:

| Source ID | Citation | Source type | Abstract-level finding | Usable fact | Supported claim | Citation slot | Risk |
|---|---|---|---|---|---|---|---|

Rules:

- Use the user's literature pool first.
- Use only information present in title, abstract, DOI metadata, or user-provided notes unless full text is available.
- One citation must support one concrete claim, not a vague field statement.
- Mark weak or indirect support as `Risk: indirect`.

## Paragraph Blueprint

For complex drafts, the following outline is optional:

```markdown
### Paragraph N
- Role: context / method landscape / limitation / gap / contribution
- Main claim:
- Evidence IDs:
- Contrast or transition:
- Forbidden content:
```

Revise claims whose evidence does not support the intended wording.

## Introduction Pattern

A publishable technical Introduction usually follows this chain:

1. Application context and why the problem matters, supported by foundational or survey citations.
2. Existing technical routes, grouped by method family rather than by paper list.
3. Bottleneck cascade: what each route solves and what remains unsolved.
4. Specific research gap that the proposed method can realistically address.
5. Contributions written as prose or a short list only if the target style allows it.

For computer science / engineering SCI drafts, integrate the most relevant related-work synthesis into the Introduction unless the locked outline explicitly requires a standalone Related Work chapter. The section must read as an argument: field pressure, existing routes, unresolved bottleneck, proposed position, and contribution boundary.

Do not end the Introduction with a long mechanical chapter map. One concise manuscript-organization paragraph is enough.

## Related Work Pattern

Organize by theme, not by chronological paper dump:

- Theme opening: define the method family or research stream.
- Evidence synthesis: compare relevant sources under comparable conditions.
- Critical boundary: state what the theme does not solve.
- Bridge: explain why the next theme or the proposed method is needed.

## Body Contamination Firewall

User requirements and process notes must not enter manuscript text. Phrases such as "write naturally", "avoid generic wording", "discussion prompt", "fill later", "user should replace", and "this section is a template" belong in plan files, never in chapters.

Compression is not deletion. When shortening, preserve the claim, evidence, method condition, and limitation.

## Anti-Enumeration Gate

Literature-driven sections fail review if they read like a sequence of source notes. Each paragraph must synthesize at least two of the following:

- a problem condition;
- a method family;
- a limitation shared by multiple studies;
- a direct bridge to the proposed method;
- a citation-backed boundary.

If a paragraph can be converted into a table row without losing meaning, it is not yet manuscript prose.

## GPR Sample

For a reusable example of literature-driven argument structure extracted from the user's GPR passage, read `references/gpr-introduction-example.md`. Use it as a pattern, not as content for unrelated papers.
