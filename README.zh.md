# 🌍 Global Auto Finance Dashboard

> 全球汽车金融市场调研看板 — 覆盖 35 个国家/地区、7 个区域集群

**数据口径：** 销量 2025 全年 · 金融 & 保险 2025–2026

---

## 🔗 在线访问

**GitHub Pages → [点击打开看板](https://chenchenghouDavid.github.io/global-auto-finance-dashboard/)**

## 📊 看板概览

基于 Chart.js 构建的深色主题交互式看板，提供：

### 全局总览 (index.html) — 11 个板块
| # | 板块 | 内容 |
|---|------|------|
| 1 | Country Overview | 35 国卡片网格（含国旗 emoji） |
| 2 | Auto Finance Cross-Country | 基准利率 / 渗透率 / NPL / 贷款利率四图对比 |
| 3 | Finance & Insurance Comparison | 完整跨国金融保险对比表 |
| 4 | Insurance Cross-Country | 保险费率 & 玩家对比 |
| 5 | Tesla Model 3 vs VW ID.7 | 月供对比图 (Leasing / PCP / Loan) |
| 6 | Sales Overview | 总销量 / BEV / 渗透率组合图 |
| 7 | CN Brand BEV Sales | 中资品牌 BEV 销量 |
| 8 | Top Financial Institutions | 金融机构份额 + CR3 集中度 |
| 9 | Financial Product Mix | 产品分类饼图 + 标准化详情 |
| 10 | Insurance Market | 保险产品明细表 |
| 11 | Competitor Model Matrix | 27+ 车型跨国销量矩阵 |

### 国家详情页 (output/countries/*.html)
每国独立页面，包含 6 大板块：基础指标 · 能源 & 渠道结构 · 品牌 TOP10 · 竞品车型销量 · 金融 & 保险 · Tesla vs VW 基准对比

## 🌐 覆盖国家 (35 国)

| 集群 | 国家 |
|------|------|
| 🇪🇺 西欧 | 🇩🇪 Germany · 🇫🇷 France · 🇬🇧 UK · 🇮🇹 Italy · 🇪🇸 Spain · 🇳🇱 Netherlands · 🇧🇪 Belgium · 🇱🇺 Luxembourg |
| 🏛️ 南欧 | 🇵🇹 Portugal · 🇬🇷 Greece (pending) |
| ❄️ 北欧 | 🇸🇪 Sweden · 🇩🇰 Denmark · 🇫🇮 Finland · 🇳🇴 Norway |
| 🏗️ 东欧 | 🇵🇱 Poland · 🇨🇿 Czechia · 🇭🇺 Hungary · 🇷🇴 Romania |
| 🌏 亚太 | 🇦🇺 Australia · 🇳🇿 New Zealand · 🇰🇷 South Korea · 🇭🇰 Hong Kong · 🇮🇱 Israel · 🇮🇪 Ireland |
| 🌴 东南亚 | 🇹🇭 Thailand · 🇲🇾 Malaysia · 🇸🇬 Singapore · 🇮🇩 Indonesia · 🇵🇭 Philippines · 🇰🇭 Cambodia · 🇱🇦 Laos · 🇲🇲 Myanmar |
| 🕌 中东 | 🇦🇪 UAE · 🇸🇦 Saudi Arabia |

## 🏗️ 项目结构

```
├── index.html                     # 🏠 全局总览看板 (GitHub Pages 入口)
├── output/
│   ├── countries/                 # 35 个独立国家页面
│   │   ├── germany.html
│   │   ├── united_kingdom.html
│   │   └── ...
│   ├── auto_finance_global.xlsx   # Excel 报告
│   ├── country_data.py           # Python 数据源 (35 国结构化数据)
│   ├── generate_dashboards.py    # HTML 生成脚本
│   ├── generate_excel.py         # Excel 生成脚本
│   ├── html_template.py          # CSS + HTML 模板函数
│   ├── datapoint_sources.py      # 数据点来源验证渲染
│   ├── uk_data.py               # 英国市场专有数据 (带来源)
│   └── uk_showcase.py           # 英国定制看板页面
├── research/                     # 调研文档 (35 篇)
│   ├── cluster_1_western_europe.md ~ cluster_7_middle_east.md
│   ├── deep_finance_*.md         # 各国深度金融调研
│   ├── oem_finance_*.md          # OEM 官网金融产品
│   └── cross_regional_analysis.md
├── docs/                         # 项目设计文档
├── adac_id7.json                 # ADAC VW ID.7 数据
└── allianz_auto.json             # Allianz 汽车保险数据
```

## 🔧 重新生成看板

```bash
cd output
python3 generate_dashboards.py     # 生成全部 HTML
python3 generate_excel.py          # 生成 Excel 报告
```

依赖：`openpyxl`（仅 Excel 生成需要）

## 📐 产品分类标准化

看板将 35 国的本地金融产品名称统一映射为 5 大标准类别：

| 标准分类 | 说明 | 对应本地产品示例 |
|---------|------|---------------|
| Financial Leasing (PCP) | 融资租赁（期末可退还/购买/续租） | PCP, 3-Wege, LOA, HP, Agility |
| Balloon Loan | 气球贷（低月供 + 大额尾款） | Balloon, Ballonfinanzierung |
| Operational Leasing | 经营租赁（到期归还） | PCH, LLD, NLT, Renting, Private Lease |
| Standard Loan | 标准分期贷款 | Ratenkredit, Crédit Auto, Billån |
| Islamic Finance | 伊斯兰金融 | Murabaha, Ijarah, AITAB |

## 📖 数据来源

1. **飞书研报** — 英国、中东、欧洲市场扫描
2. **tracedataresearch.com** — Playwright 自动化爬取
3. **Bing 搜索** — 交叉验证
4. **深度调研文件** — WebSearch + WebFetch
5. **官方机构** — SMMT, Bank of England, ACEA, KBA, eu-evs.com, FCAI, RBA 等

---

*Built with Chart.js · 2026*
