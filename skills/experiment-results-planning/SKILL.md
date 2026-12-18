---
name: experiment-results-planning
description: Design experimental protocols, controls, result tables and figure data for empirical studies, including road materials. Keep planning examples separate from observed results.
---

# 试验设计与结果

- 先明确比较问题、试验对象、变量与对照、独立重复、指标与单位、主要结局和分析方法。
- 道路材料项目按 `references/road-materials.md` 检查批次、处理顺序、加载条件和破坏模式。
- 机器学习研究按实际任务选择数据划分、基线、随机种子、消融和泛化试验。非独立同分布与可解释性只在相应研究问题下核对。
- 单项方案可直接用表格给出。完整实验项目按论文目录维护以下材料，逐项标记不适用的理由。

| 位置 | 内容 |
|---|---|
| plan/experiment-protocol.md | 试验对象、工况、对照、统计口径和复现条件 |
| plan/review/method-experiment-traceability.md | 主张对应的试验、观测、限制与允许结论 |
| tables/table-schema.md | 原始变量、单位、计算公式及舍入规则 |
| figures/data-manifest.md | 数据文件、来源、处理脚本与图表编号 |

## 数据边界

真实结果可定位到原始观测。按同一统计单位复算正文、图表和摘要。
仅为布局或方案演示时允许模拟值。文件以 mock_ 或 synthetic_ 开头，含
`PLANNING DATA - replace before submission` 标记。草稿标出待替换处。
模拟值不得支持实证结论，投稿包移除全部演示数据和占位。
