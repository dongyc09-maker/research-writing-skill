---
name: verification
description: Verify deliverables, audit numeric citations, check evidence coverage, or format protected copies of Word manuscripts. Report actual coverage and unresolved issues.
---

# 按交付物验证

先确定检查对象与版本。仅报告已实际覆盖的范围。发现问题后修正并复查，不把文件存在当成内容正确。

- 局部编辑核对原句的对象、限定条件、数据、引用和结论强度。无需创建项目目录。
- 论断核验依次记录题录、原文位置、支撑范围和外推限制。查询失败、原文未报告和证据相反分列。
- 数字引文按正文、图注、表注首次出现顺序建立旧号、来源 ID、新号的映射。按来源确认重复项，
  展开区间、同步修改副本并重新合并连续号。重排后逐处比较来源 ID，避免连环替换和错引。
- Word 中遇到文献管理器域、交叉引用和自动编号时保留原域，不用整段纯文本替换。未处理项列出位置。
- 版式修改复核文字、表格、图形、域、批注、上标和分页。用渲染结果检查换页与截断。未渲染时明确说明。
- 模拟数据、原始数据和正式结果分开。公式、图表和摘要按相同单位与分母复算。

## 工具

从当前真实路径确定仓库根。使用绝对路径和未占用的输出名，参数和限制见 docs/WORKFLOW.md。

- `scripts/manuscript.py` 只读检查 Markdown 或 DOCX 的静态数字引用。不能自动判定原文支持程度。
- `scripts/word_fonts.py` 在新副本中设置普通正文和表格字体。保护动态域及修订内容。
- `scripts/research_quality_gate.ps1` 保留 PowerShell 调用方式。
- `scripts/check_codex_skills.py` 与 `scripts/check_nature_skills.py` 用于仓库维护。
