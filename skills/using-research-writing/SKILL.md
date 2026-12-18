---
name: using-research-writing
description: Resolve ambiguous or combined research-writing requests. Select a primary skill for each deliverable when the task spans several specialties.
---

# 按交付物选择工作路径

直接操作已有稿件时沿用作者指定的标题、术语和格式。先读已有材料，再处理影响交付的缺口。
同一份成果只有一个主责。组合任务按依赖先后执行，复用同一证据表和文件副本。
明确指定专项时尊重其输出约定，不默认叠加第二套模板。下面的路径从仓库根解析。

| 交付物或条件 | 主责 | 适用范围 |
|---|---|---|
| 多种交付目标难以分流 | using-research-writing | 确定修改范围与先后次序后直接转入对应工作 |
| 新课题或关键研究方向未定 | brainstorming-research | 比较影响研究设计的选择 |
| 多阶段整稿、跨章大修 | paper-orchestration | 主稿状态、证据依赖和最终复核 |
| 章节起草、消重和逻辑调整 | writing-chapters | 保留指定标题，核对相邻章节 |
| 新增论断、证据强度核查 | evidence-driven-writing | 定位原文，记录支持范围 |
| 综述框架、纳排和证据综合 | literature-review | 先查已有资料，按主题组织争议 |
| 多源检索和题录格式转换 | nature-academic-search | 记录实际检索范围 |
| 核对作者、年份、卷页和标识 | nature-ref-verifier | 不能替代原文论点核查 |
| 全文对照、原文问答 | nature-reader | 保留原文锚点 |
| 公式与推理精读 | nature-paper-xray | 判断推理有效范围 |
| 结构化精读卡 | nature-paper-card | 复用可用的 source map |
| 指定 Nature 风格写作 | nature-writing | 先对齐用户指定的期刊 |
| 现有文字润色、翻译或压缩 | nature-polishing | 守住数字、条件和结论强度 |
| 索要可复用提示词 | prompts-collection | 只在明确索要模板时使用 |
| 通用文风参考 | writing-core | 只读相关规范 |
| 人文社科写作 | writing-humanities | 按领域选用 |
| 法学写作 | writing-law | 按领域选用 |
| 医学写作 | writing-medical | 按领域选用 |
| 实验设计和结果组织 | experiment-results-planning | 按研究对象选试验协议 |
| 统计分析 | statistical-analysis | 复核样本单位和独立性 |
| 可复算数据图 | figures-python | 关联真实数据、脚本与单位 |
| 概念图或流程图提示词 | figures-diagram | 精确判据另核对分支与标签 |
| 投稿多面板图及渲染 | nature-figure | 按专项检查成图 |
| 日常自审或汇总已有审稿意见 | peer-review | 汇总保留原编号，禁止虚构新评审 |
| 指定 Nature 式模拟评审 | nature-reviewer | 有隔离条件才可宣称互盲 |
| Word 排版、数字引文顺排与交付检查 | verification | 副本编辑，按文件类型说明检查边界 |
| LaTeX 项目交付 | latex-output | 模板和编译检查 |
| 环境故障 | environment-setup | 按需诊断，不自动安装 |
| 明确寻找或扩展技能 | find-skills | 候选评估与安装授权分离 |
| Nature 共享资源 | nature-shared | 只作依赖，不单独启动 |

## 分流示例

- 保留标题重写一节时直接读本节和相邻段落。若把相关性改成因果关系，单独核验证据。
- 统一全文字体是专项编辑，覆盖每一处普通正文即可，无需重新讨论选题。
- 先核对引文再排版时，对同一副本生成旧号、来源标识与新号的对应关系，复核后交付。
- 新综述涉及选题、检索、写作和投稿时才维护跨阶段状态。缺少资料时继续能独立完成的部分。

## 资源加载

本库技能位于 skills/ 下。Nature 在 third_party/nature-skills/skills/ 下，须解析真实路径、
manifest.yaml、always_load 和本次片段。find-skills 位于 .agents/skills/ 下。
没有对应库时使用本地可用能力并说明限制，不冒充已执行上游流程。
