# 科研写作工作流与验收

规则入口见 [AGENTS.md](../AGENTS.md)，完整分工见[任务路由](../skills/using-research-writing/SKILL.md)。
以下示例从技能仓库根运行。工作材料放在独立的私有论文项目中，脚本接收明确路径。
Python 3.9 以上。使用 UTF-8，Windows 建议启用 Python UTF-8 模式。脚本不自动安装依赖。

## 按任务选择检查范围

| 任务 | 最少检查 | 不应触发 |
|---|---|---|
| 保留标题，消除某一节与前文重复 | 比较相邻段、数字、限定语与引用 | 固定问答、强制建立计划 |
| 将“可能相关”改成“导致” | 回到试验设计和原文位置，缺少证据时保留原强度 | 无依据的因果升级 |
| 汇总已有 R1、R2、R3 意见 | 保留编号、冲突、修改位置和复验标准 | 新建虚构评审 |
| 中文综述或道路材料研究 | [证据核查](../skills/literature-review/references/engineering-review.md)或[试验方案](../skills/experiment-results-planning/references/road-materials.md) | 无关的机器学习指标 |
| 全稿顺排并更换字体 | 先保存原编号与来源对应，再编辑同一副本，复查映射与版面 | 直接覆盖原稿或纯文本替换自动域 |

## 保护文献库

```bash
python scripts/scholar_search.py "pavement crack sealing" --sources crossref,semanticscholar --format json
python scripts/scholar_search.py "pavement crack sealing" --format bibtex --output /private/paper/candidates.bib
```

以上仅为用户要求检索时的示例，需 requests 和可用网络。候选导出使用新路径。
标准错误流中的 sources 记录各源状态。0 为完整请求含零命中，1 为全失败或导出失败，
2 为参数或目标路径问题，3 为部分失败。部分结果也可能写入新文件，须注明覆盖局限。
空结果不写文件。新键附稳定后缀。保留既有文献库和已使用的键，按 DOI 或题录映射后再合并。
不要用重定向写入已有文件。搜索命令不能核验已有库的内容。

## 稿件检查与 Word 副本

```bash
python scripts/manuscript.py /private/paper/manuscript.docx
python scripts/manuscript.py /private/paper/combined.md --submission
python scripts/manuscript.py /private/paper
python scripts/word_fonts.py /private/paper/original.docx /private/paper/formatted.docx
```

- 单文件读取 Markdown 或 DOCX 主文档普通段落，包括表格和正文图注。识别静态数字引文、混合区间、全角标点和独立“参考文献”标题后逐条编号的文献。Markdown 引文用方括号。含方括号的非引文数字可能需要复核。每条记录宜独立成段。
- 结果字段 occurrences 是展开后的总引用次数，unique 是唯一编号数。first_use 为旧编号首次出现顺序。citation_locations 与 entry_locations 提供 Markdown 行号或 DOCX 主文档段落序号。只读检查不自动改号，不验证文献真实性。重排时按来源 ID 对照引用位置，勿仅比较计数。
- 未覆盖项包括自动域、修订、自动编号、文本框、脚注和尾注等。作者年份制、LaTeX 和非标准列表另按实际格式核验。仅核对脚本明示的范围。0 表示所检查规则未发现阻断项，1 表示有错误，2 表示未覆盖或无法读取。投稿模式将未覆盖、占位和乱序提升为错误。
- 项目目录模式读 chapters/ 下的 Markdown 与 refs/evidence-map.md 或 plan/evidence-map.md。只检查证据表存在且非空，需另核对论点与原始证据。声明 results 角色时还检查[试验资料](../skills/experiment-results-planning/SKILL.md)。投稿时同时复核实验表结构和图数据清单中的模拟标记与占位。单文件模式仅查文件内容。不能把单文件通过等同于项目通过。
- 可选 plan/chapter-architecture.md 每行如 `- chapters/06_结论.md | role=conclusion | placeholders=no`。清单须包含全部章节，按给定顺序处理。支持 intro、methods、results、review、discussion、abstract、conclusion、references、body。未声明角色时按文件名或标题推断，避免单纯按编号推断。旧 min_chars 为提示，显式 agent=required 仍要求旧验收记录。取消旧分工时按作者意图迁移清单。
- Word 脚本仅设置普通正文和表格文字的东亚字体与西文字体，默认宋体和 Times New Roman。可传 --cjk 与 --latin。要求常规 w 命名空间和支持硬链接的文件系统。保护字段和修订，跳过内容控件与文本框。签名包拒绝处理，页眉、页脚和批注等其他文件保持原内容。运行后检查实际字库、目录、断行及分页。未渲染不能确认版式。
- Windows 兼容入口仍支持 `scripts/research_quality_gate.ps1 -ProjectPath <path> [-Submission]` 及 `-SelfTest`。需要 python 在 PATH 中。未迁移旧的机械字数、文献数量及固定英文文件名阈值。

## 跨轮项目与迁移

只在需要跨轮时维护进度。完整项目可用 `bash scripts/init_plan.sh /private/paper` 初始化，不覆盖已有记录。
[阶段定义](../plan-template/stage-gates.md)统一使用语义名称。旧记录不自动重写。

| 旧来源 | S0 | S1 | S2 | S2.5 | S3 | S4 | S5 | S6 | S7 |
|---|---|---|---|---|---|---|---|---|---|
| paper-orchestration | scope | synthesis 或 search | methods | — | methods | draft | review | — | — |
| stage-gates | scope | scope | search | synthesis | methods | draft | review | delivery | revision |

来源未知的旧阶段按上下文核对。原 D0–D5 记录保留供项目追溯。确认只针对作者要求的里程碑或关键歧义。
模拟评审与已有意见汇总分开处理。共用上下文时标注多角度自审，不宣称独立互盲。

## 仓库维护

```bash
python -m unittest discover -s tests -v
python scripts/check_codex_skills.py
python scripts/check_nature_skills.py
python scripts/smoke_nature_skills.py
mkdir -p work/codex-home
CODEX_HOME="$PWD/work/codex-home" python scripts/probe_codex_discovery.py
python scripts/check_codex_skills.py --discovery-json work/discovery.json
python scripts/check_nature_skills.py --discovery-json work/discovery.json
```

Windows 完整性入口 `scripts/check_skill_integrity.ps1` 调用同一 Python 检查与回归测试。
分别记录静态校验、CLI 原生发现和已实际执行的工作流。离线测试不证明线上检索、Word 渲染和实际模型路由。
维护时另看 [Nature 资源与许可](NATURE_SKILLS_INSTALL_REPORT.zh-CN.md) 和 [find-skills 来源与依赖](FIND_SKILLS_INSTALL_REPORT.zh-CN.md)。
固定上游字节和许可，升级单独审查。不要自动运行上游安装、升级或联网预检。搜索空结果需区分网络错误。
