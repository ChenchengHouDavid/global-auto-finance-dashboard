# 汽车金融市场调研实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 完成32国汽车金融市场深度调研，产出飞书文档、Excel、HTML看板三种格式报告

**Architecture:** 采用集群并行+跨区域综合架构，7个集群研究Agent并行工作，1个综合Agent做数据标准化和横向对比，最后生成三种格式的输出

**Tech Stack:** WebSearch, WebFetch, Python(openpyxl), HTML/CSS/JS, 飞书MCP

---

## 文件结构

| 文件 | 职责 |
|------|------|
| `research/cluster_1_western_europe.md` | 集群1数据收集结果 |
| `research/cluster_2_southern_europe.md` | 集群2数据收集结果 |
| `research/cluster_3_nordic.md` | 集群3数据收集结果 |
| `research/cluster_4_eastern_europe.md` | 集群4数据收集结果 |
| `research/cluster_5_asia_pacific.md` | 集群5数据收集结果 |
| `research/cluster_6_southeast_asia.md` | 集群6数据收集结果 |
| `research/cluster_7_middle_east.md` | 集群7数据收集结果 |
| `research/cross_regional_analysis.md` | 跨区域综合分析 |
| `output/auto_finance_global.xlsx` | Excel输出 |
| `output/auto_finance_global.html` | HTML看板 |
| `output/feishu_docs/` | 飞书文档目录 |

---

## Task 1: 数据收集 - 集群1（西欧核心）

**国家：** 德国、英国、法国、荷兰、比利时、卢森堡、奥地利、瑞士

**Files:**
- Create: `research/cluster_1_western_europe.md`

- [ ] **Step 1: 创建研究目录**

```bash
mkdir -p research output/feishu_docs
```

- [ ] **Step 2: 搜索德国汽车市场数据**

使用 WebSearch 搜索以下数据：
- "Germany car sales 2024 2025 annual"
- "Germany BEV sales 2024 2025"
- "Germany automotive finance penetration rate"
- "Germany car loan interest rate 2024"
- "KBA Germany car registration statistics"

记录搜索结果，标注来源链接。

- [ ] **Step 3: 搜索德国金融保险数据**

使用 WebSearch 搜索：
- "Germany auto finance market major players"
- "Germany car insurance market share"
- "German banking auto loans market"
- "BaFin auto finance regulation"

- [ ] **Step 4: 搜索德国竞品车型销量**

使用 WebSearch 搜索：
- "Germany Tesla Model 3 Model Y sales 2024"
- "Germany BMW Mercedes Volkswagen EV sales 2024"
- "Germany BYD XPeng sales 2024"
- "Germany Polestar Porsche EV sales 2024"

- [ ] **Step 5: 重复步骤2-4 for 英国**

搜索关键词：
- "UK car sales 2024 2025 SMMT"
- "UK BEV sales statistics"
- "UK auto finance penetration rate"
- "UK car loan interest rates"
- "UK car insurance market"

- [ ] **Step 6: 重复步骤2-4 for 法国**

搜索关键词：
- "France car sales 2024 CCFA"
- "France VE ventes statistiques"
- "France auto credit taux"
- "France assurance auto marché"

- [ ] **Step 7: 重复步骤2-4 for 荷兰、比利时、卢森堡、奥地利、瑞士**

每个国家执行相同的数据搜索流程。

- [ ] **Step 8: 整理集群1数据**

将所有搜索结果整理到 `research/cluster_1_western_europe.md`，格式：

```markdown
# 集群1：西欧核心市场数据

## 德国
### 国家概况
- 人口：xxx万
- 人均GDP：xxx美元
- 欧盟成员：是
- 货币：欧元

### 汽车市场
- 总销量：xxx万辆
- BEV销量：xxx万辆
- 来源：[链接]

### 金融保险
- 基准利率：xxx%
- 汽车贷款利率：xxx%
- 金融渗透率：xxx%
- 主要玩家：[列表]
- 来源：[链接]

### 竞品车型销量
| 车型 | 销量 | 来源 |
|------|------|------|
| Tesla Model 3 | xxx | [链接] |
| ... | ... | ... |
```

- [ ] **Step 9: 验证数据一致性**

交叉验证德国、英国、法国的数据，确保：
- 销量数据来源一致（使用官方协会数据）
- 金融数据口径一致
- 标注数据年份

---

## Task 2: 数据收集 - 集群2（南欧+葡萄牙）

**国家：** 意大利、西班牙、葡萄牙、爱尔兰

**Files:**
- Create: `research/cluster_2_southern_europe.md`

- [ ] **Step 1: 搜索意大利汽车市场数据**

使用 WebSearch 搜索：
- "Italy car sales 2024 2025 UNRAE"
- "Italy BEV sales statistics"
- "Italy auto finance market"
- "Italy car loan rates"

- [ ] **Step 2: 搜索西班牙汽车市场数据**

搜索关键词：
- "Spain car sales 2024 ANFAC"
- "Spain EV sales statistics"
- "Spain auto finance penetration"
- "Spain car insurance market"

- [ ] **Step 3: 搜索葡萄牙和爱尔兰数据**

- [ ] **Step 4: 整理集群2数据到文件**

---

## Task 3: 数据收集 - 集群3（北欧）

**国家：** 挪威、瑞典、丹麦、芬兰

**Files:**
- Create: `research/cluster_3_nordic.md`

- [ ] **Step 1: 搜索挪威汽车市场数据**

搜索关键词：
- "Norway car sales 2024 OFV"
- "Norway EV sales percentage"
- "Norway Tesla sales statistics"
- "Norway auto finance market"

注意：挪威BEV渗透率全球最高，需要重点分析。

- [ ] **Step 2: 搜索瑞典、丹麦、芬兰数据**

- [ ] **Step 3: 整理集群3数据**

---

## Task 4: 数据收集 - 集群4（中东欧）

**国家：** 波兰、捷克、匈牙利、罗马尼亚

**Files:**
- Create: `research/cluster_4_eastern_europe.md`

- [ ] **Step 1: 搜索各国汽车市场数据**

搜索关键词模板：
- "[Country] car sales 2024 statistics"
- "[Country] BEV EV sales"
- "[Country] auto finance market"
- "[Country] car loan interest rate"

- [ ] **Step 2: 整理集群4数据**

---

## Task 5: 数据收集 - 集群5（亚太发达）

**国家：** 澳大利亚、新西兰、韩国、新加坡、中国香港、以色列

**Files:**
- Create: `research/cluster_5_asia_pacific.md`

- [ ] **Step 1: 搜索澳大利亚汽车市场数据**

搜索关键词：
- "Australia car sales 2024 FCAI"
- "Australia BEV EV sales statistics"
- "Australia auto finance market major players"
- "Australia car loan interest rates"

- [ ] **Step 2: 搜索韩国汽车市场数据**

搜索关键词：
- "South Korea car sales 2024 KAIDA"
- "Korea EV sales Hyundai"
- "Korea auto finance market"

- [ ] **Step 3: 搜索新西兰、新加坡、中国香港、以色列数据**

- [ ] **Step 4: 整理集群5数据**

---

## Task 6: 数据收集 - 集群6（东南亚）

**国家：** 菲律宾、马来西亚、泰国、印尼、老挝、缅甸、柬埔寨

**Files:**
- Create: `research/cluster_6_southeast_asia.md`

- [ ] **Step 1: 搜索泰国汽车市场数据**

搜索关键词：
- "Thailand car sales 2024 Toyota"
- "Thailand EV sales BYD"
- "Thailand auto finance market"
- "Thailand car loan rates"

- [ ] **Step 2: 搜索马来西亚、印尼、菲律宾数据**

- [ ] **Step 3: 搜索老挝、缅甸、柬埔寨数据**

注意：这些市场数据可能较少，需要标注数据可获得性。

- [ ] **Step 4: 整理集群6数据**

---

## Task 7: 数据收集 - 集群7（中东）

**国家：** 阿联酋

**Files:**
- Create: `research/cluster_7_middle_east.md`

- [ ] **Step 1: 搜索阿联酋汽车市场数据**

搜索关键词：
- "UAE car sales 2024 statistics"
- "UAE EV sales market"
- "UAE auto finance Islamic banking"
- "UAE car insurance market"

- [ ] **Step 2: 整理集群7数据**

---

## Task 8: 跨区域综合分析

**Files:**
- Create: `research/cross_regional_analysis.md`

- [ ] **Step 1: 数据标准化**

读取所有集群数据文件，统一格式：
- 销量单位统一（万辆）
- 货币单位统一（美元）
- 百分比格式统一

- [ ] **Step 2: 生成全球横向对比表**

创建对比表：
| 国家 | 总销量 | BEV销量 | BEV渗透率 | 金融渗透率 | 平均贷款利率 | ... |

- [ ] **Step 3: 识别关键洞察**

分析：
- 哪些市场BEV增长最快
- 哪些市场金融渗透率最高
- 中资品牌在各市场的表现差异
- 竞品车型的全球竞争格局

- [ ] **Step 4: 整理到综合分析文件**

---

## Task 9: Excel报告生成

**Files:**
- Create: `output/auto_finance_global.xlsx`

- [ ] **Step 1: 创建Python脚本**

```python
# output/generate_excel.py
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# 读取研究数据
# 生成Sheet 1: 全球横向对比
# 生成Sheet 2-N: 每个国家详情
```

- [ ] **Step 2: 实现全球横向对比Sheet**

```python
# 列：国家、总销量、BEV销量、BEV渗透率、金融渗透率...
# 行：32个国家
# 支持筛选和排序
```

- [ ] **Step 3: 实现各国详情Sheet**

每个国家一个Sheet，包含：
- 国家概况
- 品牌格局
- 竞品车型销量
- 金融保险数据

- [ ] **Step 4: 添加格式和样式**

- 表头加粗、背景色
- 数字格式化
- 列宽自适应
- 冻结首行

- [ ] **Step 5: 运行脚本生成Excel**

```bash
cd output && python generate_excel.py
```

---

## Task 10: HTML看板生成

**Files:**
- Create: `output/auto_finance_global.html`
- Create: `output/countries/[country].html` (32个文件)

- [ ] **Step 1: 创建HTML模板**

设计全球概览页面模板：
- 响应式布局
- 交互式图表（使用Chart.js或类似库）
- 国家选择器

- [ ] **Step 2: 实现全球概览看板**

```html
<!-- 全球关键指标卡片 -->
<!-- 各区域对比图表 -->
<!-- 国家列表（可点击进入详情） -->
```

- [ ] **Step 3: 创建各国独立入口页面**

每个国家页面包含：
- 关键指标卡片（高亮显示）
- 品牌销量图表
- 竞品车型对比图表
- 金融保险数据表格

- [ ] **Step 4: 添加交互功能**

- 国家间切换
- 数据筛选
- 图表hover显示详情

- [ ] **Step 5: 测试所有页面**

确保32个国家页面都能正常访问和显示。

---

## Task 11: 飞书文档生成

**Files:**
- Create: 飞书文档（通过MCP创建）

- [ ] **Step 1: 创建飞书总目录文档**

使用 `mcp__feishu-mcp-pro__doc_create` 创建总目录。

- [ ] **Step 2: 创建全球概览文档**

写入全球关键数据和洞察。

- [ ] **Step 3: 创建各集群和国家文档**

为每个集群和国家创建飞书文档，写入调研数据。

- [ ] **Step 4: 建立文档间链接**

在目录和各文档间建立导航链接。

---

## Task 12: 质量验证

- [ ] **Step 1: 数据来源验证**

抽查10个国家的关键数据，确认：
- 来源链接可访问
- 数据与来源一致
- 数据年份正确

- [ ] **Step 2: 跨国家一致性验证**

检查：
- 相邻国家数据量级是否合理
- 区域趋势是否符合预期
- 无明显异常值

- [ ] **Step 3: 格式验证**

检查：
- Excel文件能正常打开
- HTML看板所有页面可访问
- 飞书文档格式正确

- [ ] **Step 4: 修复发现的问题**

- [ ] **Step 5: 最终交付确认**

---

## 依赖关系

```
Task 1-7 (并行) → Task 8 → Task 9, 10, 11 (可并行) → Task 12
```

## 预计时间

- Task 1-7: 并行执行，约30-45分钟
- Task 8: 约15分钟
- Task 9-11: 并行执行，约30分钟
- Task 12: 约15分钟
- **总计: 约1.5-2小时**
