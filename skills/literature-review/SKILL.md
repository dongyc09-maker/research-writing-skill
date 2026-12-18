---
name: literature-review
description: Use when writing literature review sections - guides searching, organizing, and synthesizing academic sources
allowed-tools: Read, Write, Edit, Bash, WebSearch, WebFetch
---

> Codex 路径约定：先解析当前 SKILL.md 的真实路径，其上两级为技能仓库根目录。本文 `skills/`、`scripts/`、`modules/`、`templates/`、`plan-template/`、`.codex/` 为仓库根相对路径；`references/` 及同目录资源相对本技能目录。`plan/`、`chapters/`、`refs/`、`figures/`、`tables/` 为用户论文项目路径。调用脚本请使用解析后的绝对路径，输出明确指向论文项目，不依赖当前工作目录或仓库文件夹名称。


# 文献综述

本技能指导文献搜索、整理和综述写作。

## 范围与来源

检索、题录核对、证据综合和改写是不同任务。按请求完成对应部分。
优先检查已给资料。按授权访问中英文期刊、标准发布机构及数据库，记录实际查询式、
日期、纳排理由、去重口径与覆盖缺口。题录存在、原文可定位、原文支撑论断分别报告。
不得编造事实或把检索失败解释成没有研究。中文工程综述参阅
`references/engineering-review.md`。

## 检索候选

仓库根目录示例。执行时用脚本绝对路径和论文项目中未占用的候选文件名。

```bash
python scripts/scholar_search.py "pavement crack sealing" --sources crossref,semanticscholar --format json
python scripts/scholar_search.py "pavement crack sealing" --format bibtex --output candidates.bib
```

脚本默认只查 Crossref。需要 requests。标准错误流输出每源状态。退出码 0 代表请求成功，
允许零条，1 代表全部失败或导出异常，2 代表参数错误或已有目标，3 代表覆盖不全。
部分结果仅作候选。零条不创建文件，输出路径存在时拒绝写入。请勿用 shell 重定向覆盖旧库。
新导出键含稳定后缀，导入已有项目时按 DOI 或题录比对，保留既有引用键和映射。
检索无法验证已有 BibTeX 文件。校对时只读解析原库，检查重键、题录冲突与正文对应关系。

## 论点与来源

文献检索不是交付终点。写 Introduction、Related Work、研究现状前，必须把文献转成证据-论点映射：

```markdown
| Source ID | Citation | Abstract-level finding | Usable fact | Supported claim | 引用位置 / citation slot | Risk |
|---|---|---|---|---|---|---|
```

要求：

1. `Supported claim` 必须是可写进正文的一句话，不是“这篇文献很相关”。
2. `引用位置 / citation slot` 必须具体到段落角色，如“Introduction-P2 方法谱系”或“RelatedWork-P3 FL-IDS 局限”。
3. 每个核心论点至少有 1 条强支撑文献；研究空白要说明检索范围并对照最接近的研究。
4. 只允许使用题名、摘要、DOI 元数据、用户提供摘录或已读取全文中的信息。

如果没有 evidence-claim map，不得声称文献综述已完成。

## 中文资料

优先查已给全文、期刊官网及可用索引。无 DOI 的标准与报告保留编号、版本、发布机构和条款。
受限全文标明尚未核实的字段或结论，仅在缺失材料影响任务时请求补充。

## 二、文献整理

### 2.1 文献信息记录

每篇文献记录以下信息：

```markdown
## 文献1
- **标题**：
- **作者**：
- **年份**：
- **期刊/会议**：
- **DOI/链接**：
- **核心观点**：
- **研究方法**：
- **主要结论**：
- **与本研究关系**：
```

### 2.2 文献分类

按主题而非按文献组织：

```
文献综述/
├── 理论基础/
├── 方法技术/
├── 应用研究/
└── 综述文章/
```

## 三、综述写作

### 3.1 综述结构

```
一、引言
   - 研究背景
   - 综述目的和范围

二、研究现状
   2.1 主题一
   2.2 主题二
   2.3 主题三

三、研究评述
   - 已有研究的贡献
   - 存在的不足
   - 研究趋势

四、研究空白与本研究定位
```

### 3.2 写作要点

**综合而非罗列**
- ❌ 张三（2020）研究了A。李四（2021）研究了B。
- ✅ 关于X问题，学界主要从三个角度展开研究：张三（2020）从A角度出发...；而李四（2021）则关注B方面...

**批判性分析**
- 不仅介绍研究内容，还要评价其贡献和局限
- 指出不同研究之间的关系（支持、补充、矛盾）

### 3.3 综述写作模板

**引入某一研究领域：**
```
[领域名称]是近年来[学科]研究的热点之一。自[开创性工作]以来，
该领域经历了快速发展，主要研究集中在[方向1]、[方向2]和[方向3]等方面。
```

**介绍代表性研究：**
```
[作者]（[年份]）提出了[方法/理论]，该研究[主要贡献]。
实验结果表明，[主要发现]。然而，该方法存在[局限性]。
```

**指出研究空白：**
```
尽管已有研究在[方面]取得了显著进展，但在[具体问题]方面仍存在不足。
具体而言，[问题1]尚未得到充分探讨，[问题2]缺乏系统性研究。
```

## 四、引用格式

### 中文（GB/T 7714-2015）

```
[1] 作者. 文章题目[J]. 期刊名, 年份, 卷(期): 页码.
[2] 作者. 书名[M]. 出版地: 出版社, 年份: 页码.
```

### 英文（APA 7th）

```
Author, A. A., & Author, B. B. (Year). Title. Journal, Volume(Issue), pages.
```

## PDF 文献解析

**当用户提供 PDF 文件时，使用 `scripts/pdf_parser.py` 提取内容：**

```bash
# 提取 PDF 文本
python scripts/pdf_parser.py paper.pdf --output paper_text.txt

# 提取结构和摘要
python scripts/pdf_parser.py paper.pdf --sections --abstract --json paper_info.json

# 总结 PDF 内容
python scripts/pdf_parser.py paper.pdf --summarize
```

**输出内容**：
- 元数据（标题、作者、页数）
- 摘要
- IMRaD 章节（引言、方法、结果、讨论）
- 自动摘要

## 引用检查清单

**必须检查：**
- [ ] 逐条核验可用标识与题录，标明未核验项
- [ ] 作者、年份、标题信息准确
- [ ] 引用格式统一
- [ ] 正文引用与参考文献列表一一对应
- [ ] 每个引用都有上下文说明其与本研究的关系
