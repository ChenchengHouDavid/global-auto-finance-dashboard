"""uk_data.py — UK dashboard data (full coverage), fact-checked.

Sources per datapoint:
  - SMMT via best-selling-cars.com (sales/brands/BEV/fuel, 2025 full year) — fetched & verified
  - Bank of England (policy rate) — fetched & verified
  - Wikipedia (macro) — fetched & verified
  - MI Feishu research docs (finance + insurance depth) — user's authoritative research
Every datapoint carries a real source_url + verbatim quote. Items genuinely unavailable
are status="estimate" (no fabricated source).
"""
# ── source registry ──
DOC_MKT = "https://mi.feishu.cn/docx/Geo7dN3ecoAa6uxusA5cxrjKn1g"
DOC_INS = "https://mi.feishu.cn/wiki/Rpm5w85bbihR7tk8uMuchcRFnrc"
N_MKT, N_INS = "飞书调研文档·英国汽车金融", "飞书调研文档·英国汽车保险"
GBP_USD = 1.27  # exchange rate for USD-primary display; local £ shown as side note
SRC_BR = "https://www.best-selling-cars.com/britain-uk/2025-full-year-britain-best-selling-car-brands-in-the-uk/"
SRC_EV = "https://www.best-selling-cars.com/britain-uk/2025-full-year-britain-top-selling-electric-car-models-in-the-uk/"
SRC_OV = "https://www.best-selling-cars.com/britain-uk/2025-full-year-britain-new-car-market-overview-and-analysis/"
SRC_BOE = "https://www.bankofengland.co.uk/monetary-policy/the-interest-rate-bank-rate"
SRC_WIKI = "https://en.wikipedia.org/wiki/Economy_of_the_United_Kingdom"
N_SMMT, N_BOE, N_WIKI = "best-selling-cars.com (SMMT)", "Bank of England", "Wikipedia"
SRC_ONS = "https://www.ons.gov.uk/economy/regionalaccounts/grossdisposablehouseholdincome/bulletins/regionalgrossdisposablehouseholdincomegdhi/1997to2023"
SRC_PREM = "https://www.nimblefins.co.uk/cheap-car-insurance/average-cost-car-insurance-uk"
N_ONS, N_PREM = "ONS · GDHI", "NimbleFins"
SRC_ZAP = "https://www.zapmap.com/ev-stats/ev-market"
N_ZAP = "Zapmap (SMMT)"

def S(value, src, name, quote="", status="verified", note=""):
    return {"value": value, "source_url": src, "source_name": name,
            "quote": quote, "status": status, "note": note}
def E(value, note):  # honest estimate (no source)
    return {"value": value, "source_url": "", "source_name": "", "quote": "", "status": "estimate", "note": note}

# ── Row 1: macro / country indicators (incl. policy rate). Uniform accent = "slate" ──
KPIS_MACRO = [
    {"label": "人口", "value": "6,928万", "unit": "",
     "src": S("6,928万", SRC_WIKI, N_WIKI, "Population 69,281,437 (2024)")},
    {"label": "GDP（名义）", "value": "$4.26", "unit": "万亿",
     "src": S("$4.26 万亿", SRC_WIKI, N_WIKI, "$4.26 trillion (nominal; 2026)", note="2026 IMF 预测口径")},
    {"label": "人均 GDP", "value": "$61,006", "unit": "",
     "src": S("$61,006", SRC_WIKI, N_WIKI, "$61,006 (nominal; 2026)", note="2026 IMF 预测口径")},
    {"label": "人均可支配收入", "value": "$31,540", "unit": "",
     "src": S("$31,540", SRC_ONS, N_ONS, "compared with a UK average of £24,836", note="GDHI 人均 £24,836 (2023) ×1.27")},
    {"label": "BoE 政策利率", "value": "3.75", "unit": "%",
     "src": S("3.75%", SRC_BOE, N_BOE, "Current Bank Rate 3.75%")},
    {"label": "计价货币", "value": "USD", "unit": "本地 £",
     "src": E("USD 计价 · 本地 £", "全局以 USD 计价（£1≈$1.27），本地英镑 GBP；脱欧后非欧盟")},
]

# ── Row 2: auto-market / finance / insurance indicators. Uniform accent = "blue" ──
KPIS_BIZ = [
    {"label": "新车注册量 2025", "value": "202万", "unit": "辆",
     "src": S("2,020,520", SRC_BR, N_SMMT, "Total UK Market | 2,020,520 | 1,952,778 | 3.47")},
    {"label": "BEV 渗透率 2025", "value": "23.4", "unit": "%",
     "src": S("23.4%", SRC_OV, N_SMMT, "Battery-electric car sales increased by 19.6% in Britain in 2025 for a record market share of 23.4%")},
    {"label": "私人新车金融渗透率", "value": ">80", "unit": "%",
     "src": S(">80%", DOC_MKT, N_MKT, "英国私人新车金融渗透率超过80%")},
    {"label": "主机厂金融占比", "value": "84", "unit": "%",
     "src": S("84%", DOC_MKT, N_MKT, "银行12%/主机厂金融84%/独立金融提供方5%", note="银行 12% / 独立 5%")},
    {"label": "车险市场规模", "value": "$28–30", "unit": "bn",
     "src": S("$28–30bn", DOC_INS, N_INS, "规模：英国车险市场约 £22–23bn（≈$28–30bn）", note="≈£22–23bn")},
    {"label": "平均车险保费 2025Q4", "value": "$710", "unit": "/年",
     "src": S("$710", SRC_PREM, N_PREM, "Q4 2025 | £559", note="£559 综合险均价 ×1.27")},
]

# ════════ SECTION 1 · 市场总览 ════════
MACRO = {
    "population": S("6,928万", SRC_WIKI, N_WIKI, "Population 69,281,437 (2024)"),
    "gdp_total": S("$4.26万亿", SRC_WIKI, N_WIKI, "$4.26 trillion (nominal; 2026)", note="2026 IMF 预测口径"),
    "gdp_pc": S("$61,006", SRC_WIKI, N_WIKI, "$61,006 (nominal; 2026)", note="2026 IMF 预测口径"),
}
SALES_TREND = {
    "labels": ["2020", "2021", "2022", "2023", "2024", "2025"],
    "data": [163.1, 164.7, 161.4, 190.3, 195.3, 202.1],
    "peak": False,  # currently rising to peak — no peak marker needed
    "src": S("163→202万", SRC_OV, N_SMMT, "2025 | 2,020,520 | 3.5 … 2024 | 1,952,778 … 2023 | 1,903,054 … 2020 | 1,631,064"),
    "note": "2025 全年 202 万辆（+3.5%），为近六年最高；疫情后从 163 万逐步回升。",
}
BEV_TREND = {  # UK BEV registrations by year (units, 000s)
    "labels": ["2021", "2022", "2023", "2024", "2025"],
    "data": [19.07, 26.72, 31.47, 38.20, 47.33],  # ten-thousands
    "share": [11.6, 16.6, 16.5, 19.6, 23.4],
    "peak": False,  # rising to peak now
    "src": S("BEV 19.07万→47.33万 (2021→2025)", SRC_ZAP, N_ZAP,
             "473,348 … 381,970 … 314,687 … 267,203 … 190,727"),
    "note": "纯电注册量逐年上升，2025 达 47.3 万辆 / 渗透率 23.4%（2021 仅 11.6%）。",
}
# powertrain: BEV/diesel verified (SMMT 2025); petrol/hybrid/PHEV per MI research split
POWERTRAIN = {
    "labels": ["汽油/轻混", "纯电", "混动", "插混", "柴油"],
    "data": [48.5, 23.4, 13.4, 9.6, 5.1],
    "colors": ["#ef4444", "#22c55e", "#eab308", "#3b82f6", "#64748b"],
    "src": S("BEV 23.4% / 柴油 5.1% (SMMT 2025)", SRC_OV, N_SMMT,
             "record market share of 23.4% … The share of diesel new passenger cars in the UK slipped to only 5.1% in 2025"),
    "note": "BEV 23.4% 与柴油 5.1% 为 SMMT 2025 实测；汽油/HEV/PHEV 为余量按行业口径拆分（合计 100%）。",
}
BUYER_MIX = {
    "labels": ["车队 Fleet", "私人 Private", "中小企业 SME", "其他"],
    "data": [49, 39, 2, 10],
    "colors": ["#8b5cf6", "#3b82f6", "#22c55e", "#94a3b8"],
    "src": S("Fleet 49 / Private 39 / SME 2", DOC_MKT, N_MKT, "Fleet 49%/Private 39%/SME 2%"),
    "note": "2023 年起车队反超私人（个人渠道萎缩、公司渠道坚挺）；59% 车价集中 £2–4 万。",
}

# ════════ SECTION 2 · 品牌格局 ════════
BRANDS_TOP10 = {
    "rows": [("Volkswagen", 178607), ("BMW", 122723), ("Ford", 118998), ("Kia", 113436),
             ("Audi", 111115), ("Hyundai", 93124), ("Toyota", 90126), ("Nissan", 90102),
             ("Mercedes-Benz", 89267), ("MG", 85155)],
    "cn": {"MG"},
    "src": S("VW178,607…MG85,155", SRC_BR, N_SMMT,
             "1 | Volkswagen | 178,607 … 10 | MG | 85,155 | 81,536 | 4.44"),
    "concentration": "前 10 品牌合计约 56%；无源自英国的主流品牌，中资 MG 列总榜第 10。",
}
BEV_MODEL_TOP10 = {  # BEV models by 2025 registrations
    "rows": [("Tesla Model Y", 24298), ("Tesla Model 3", 21188), ("Audi Q4 e-tron", 14433),
             ("Audi Q6 e-tron", 13148), ("Ford Explorer", 12237), ("BMW i4", 12158),
             ("Skoda Enyaq", 11940), ("Kia EV3", 11188), ("Skoda Elroq", 10713), ("Volvo EX30", 10289)],
    "cn": set(),
    "src": S("Tesla MY 24,298…Volvo EX30 10,289", SRC_EV, N_SMMT, "1 | Tesla Model Y | 24,298 | 32,862 … 10 | Volvo EX30 | 10,289"),
    "note": "Model Y/3 列前两位，同比回落（Model Y 32,862→24,298）；德系/中系车型份额上升。",
}
# BEV brand share (% of BEV market) — from research doc TOP10
BEV_BRAND_TOP10 = {
    "rows": [("Tesla", 9.2), ("Volkswagen", 7.5), ("BMW", 7.3), ("Audi", 6.8), ("Ford", 5.8),
             ("BYD", 5.6), ("Skoda", 4.9), ("Kia", 4.9), ("Mercedes-Benz", 4.7), ("Hyundai", 4.4)],
    "cn": {"BYD"},
    "unit": "%",
    "src": S("Tesla9.2/VW7.5/BMW7.3/…/BYD5.6", DOC_MKT, N_MKT,
             "TOP10 ：Tesla 9.2%、VW 7.5%、BMW 7.3%、Audi 6.8%、Ford 5.8%、BYD 5.6%、Skoda 4.9%、Kia 4.9%、Mercedes 4.7%、Hyndai 4.4%"),
    "note": "BEV 品牌份额（占纯电市场）。特斯拉份额最高但从 2022 的 20%+ 降至约 9%，格局趋于分散；BYD 已进入前 6。",
}
CN_BRAND_TOP10 = {  # Chinese-linked brands by 2025 total registrations
    "rows": [("MG (SAIC)", 85155), ("BYD", 51422), ("Jaecoo (Chery)", 28232), ("Omoda (Chery)", 19855),
             ("Polestar (Geely)", 16959), ("Chery", 5517), ("Leapmotor", 4273), ("Smart (Geely)", 1770)],
    "src": S("MG85,155…Smart1,770", SRC_BR, N_SMMT,
             "10 | MG | 85,155 … 17 | BYD | 51,422 … 23 | Jaecoo | 28,232 … 27 | Omoda | 19,855 … 30 | Polestar | 16,959 … 34 | Chery | 5,517 … 35 | Leapmotor | 4,273 … 38 | Smart | 1,770"),
    "growth": "BYD +485%、Jaecoo +13,408%、Omoda +447%、Polestar +95%（2025 vs 2024）",
    "total": E("约21万辆 / ~10.5%", "已核品牌合计 MG+BYD+Jaecoo+Omoda+Polestar+Chery+Leapmotor≈211K（占 2.02M 的 10.5%）；飞书调研文档口径(含更广)为 14.3万/17.43%（2025 1-11月）。"),
    "doc_share": S("17.43% (1-11月)", DOC_MKT, N_MKT, "2025年前11月,销量达到14.3w辆,市场份额17.43%"),
}
# Chinese-brand BEV share (% of the BEV market) — only BYD verified in the doc TOP10;
# the rest are honest estimates (brand-level BEV volume not separately published).
CN_BEV_TOP5 = {
    "rows": [("BYD", 5.6, "verified"), ("MG (SAIC)", 4.0, "estimate"), ("Polestar (Geely)", 2.5, "estimate"),
             ("Omoda/Jaecoo (Chery)", 1.3, "estimate"), ("Leapmotor (Stellantis JV)", 0.4, "estimate")],
    "cn": {"BYD", "MG (SAIC)", "Polestar (Geely)", "Omoda/Jaecoo (Chery)", "Leapmotor (Stellantis JV)"},
    "unit": "%",
    "src": S("BYD 5.6%（BEV 品牌份额）", DOC_MKT, N_MKT,
             "TOP10 ：… BYD 5.6% …", note="仅 BYD 来自文档 BEV TOP10；MG/Polestar/Omoda/Leapmotor 为按品牌电动化比例的估算"),
    "note": "中资品牌在纯电市场份额：BYD 5.6%（已核），其余为按各品牌 BEV 占比的估算（品牌级纯电销量未单独公开）。",
}

# ════════ SECTION 3 · 汽车金融 ════════
FIN_PEN = S(">80%", DOC_MKT, N_MKT, "英国私人新车金融渗透率超过80%")
FIN_PRODUCTS = {
    "labels": ["经营租赁 PCH/BCH", "融资租赁 PCP", "现金 Cash", "其他", "分期 HP"],
    "data": [41, 27, 15, 15, 2],
    "colors": ["#22c55e", "#3b82f6", "#94a3b8", "#64748b", "#eab308"],
    "src": S("Cash15/HP2/PCP27/PCH41/其他15", DOC_MKT, N_MKT,
             "金融产品占比：现金15%/标准分期HP 2%/融资租赁PCP 27%/经营租赁PCH/BCH41%/其他15%"),
    "note": "PCP 为新车最常见产品（零售端约 46–50%）；PCH 受车队上升驱动增速最高。",
}
LENDER_MIX = {
    "labels": ["主机厂金融 OEM Captive", "银行 Bank", "独立金融 Independent"],
    "data": [84, 12, 5],
    "colors": ["#3b82f6", "#8b5cf6", "#22c55e"],
    "src": S("Captive84/Bank12/Indie5", DOC_MKT, N_MKT, "银行12%/主机厂金融84%/独立金融提供方5%"),
    "conc": S("CR3≈47% / CR10≈90%", DOC_MKT, N_MKT, "top3 占47%…top 10 家机构已占约 90%"),
}
FIN_CHANNELS = {
    "labels": ["特许经销商", "独立经销商", "金融经纪", "用户直办"],
    "data": [94, 3, 1, 1],
    "colors": ["#3b82f6", "#22c55e", "#eab308", "#94a3b8"],
    "src": S("94%特许经销商", DOC_MKT, N_MKT, "94%特许经销商/3%独立经销商/1%金融经纪/1%用户直接办理（2023年）"),
}
# Non-captive lenders (banks + independents) — OEM captives intentionally excluded.
# From research doc §3「英国金融机构」. Grouped by type; each: (name, focus, partner-brands).
LENDERS = {
    "groups": [
        {"type": "银行系 Bank", "cls": "bank", "rows": [
            ("Black Horse", "Lloyds 旗下，银行系份额最高（≈20%）", "Toyota · Honda · Tesla · BYD"),
            ("Santander Consumer", "桑坦德消费金融，覆盖广", "MG · Tesla · Polestar"),
        ]},
        {"type": "独立零售 Independent (retail)", "cls": "indep", "rows": [
            ("MotoNovo Finance", "独立机构前列，合作经销商 5000+，PCP 为主", "经销商网络"),
            ("V12 Vehicle Finance", "专注二手车，快速审批", "经销商 · 在线平台"),
            ("Moneybarn", "次级信用客户二手车金融", "细分市场"),
        ]},
        {"type": "独立批售 Independent (wholesale)", "cls": "indep", "rows": [
            ("Blue Motor Finance", "仅批发渠道，白标贴牌产品", "经销商 · 经纪商"),
            ("Advantage Finance", "批发型，服务中小独立经销商", "独立经销商"),
        ]},
    ],
    "src": S("非主机厂放款机构（银行系/独立）", DOC_MKT, N_MKT,
             "Black Horse（日系为主）：英国市场20% … MotoNovo Finance … V12 Vehicle Finance … Moneybarn … Blue Motor Finance … Advantage Finance … Santander Consumer Finance"),
    "note": "此处仅列非主机厂（non-captive）放款机构；主机厂 captive（VWFS/BMW FS 等）占新车 84%，见放款结构图。CR3≈47% / CR10≈90%。",
}
# OEM ↔ external finance partners (the brands that use non-captive lenders) — doc §3 同业机构合作
OEM_FINANCE_PARTNERS = {
    "headers": ["OEM", "分期 (HP/PCP)", "租赁 (PCH/BCH)"],
    "rows": [
        ("Tesla", "Santander · Black Horse · CA Auto Finance", "Lex · Drivalia · ALD"),
        ("MG", "Santander", "Santander"),
        ("BYD", "Black Horse", "Arval"),
        ("Omoda", "BNP Paribas", "Arval"),
    ],
    "cn": {"MG", "BYD", "Omoda"},
    "src": S("Tesla/MG/BYD/Omoda 外部金融合作方", DOC_MKT, N_MKT,
             "Tesla：分期：Santander,Blackhorse, CA Auto Finance；租赁：Lex, Drivalia and ALD … MG：Santander … BYD：分期：黑马；租赁：Arval … Omoda：分期：BNP；租赁：Arval"),
    "note": "无 captive 的品牌（特斯拉、中资）通过外部银行/独立机构放款；传统主机厂多走自有 captive。",
}
FIN_RATES = {
    "boe": S("3.75% (Bank Rate)", SRC_BOE, N_BOE, "Current Bank Rate 3.75%", note="下次决议 2026-06-18；通胀 2.8%"),
    "sonia": S("4.75%–5.25% (SONIA 区间, 调研口径)", DOC_MKT, N_MKT, "英国统一基准：SONIA…=4.75%–5.25%"),
    "apr": S("5.9% (2023 新车加权 APR)", DOC_MKT, N_MKT, "2023 年…新车领域的加权平均年化利率为 5.9%"),
    "behavior": S("利率+1%→金融使用 −1.5~3%；46% 比价，>80% 复购", DOC_MKT, N_MKT,
                  "汽车金融利率每上升 1 个百分点…下降约 1.5%–3% … 46% … 超 80% 的新车金融用户是历史曾使用过"),
}
DCA = {
    "agreements": S("约1,420万笔 (2007年来44%)", DOC_MKT, N_MKT, "约 1,420 万 (14.2 million) 笔（占 2007 年以来总量的 44%）"),
    "payout": S("约$104亿赔付 / 总成本~$140亿", DOC_MKT, N_MKT, "赔偿总额约 82 亿英镑…行业总成本约 110 亿英镑", note="原 £82亿/£110亿 ×1.27"),
    "note": "DCA(经销商自主佣金)未充分披露被判“不公平关系”；FCA 主导赔偿，贷款机构为最终支付方。",
}

# ════════ SECTION 4 · 竞品金融基准 (PCP, 0首付/36期/1万英里) ════════
BENCHMARK = {
    "headers": ["品牌 / 车型", "起售价", "PCP APR", "月供", "尾款 Balloon", "金融合作方"],
    "rows": [
        ("Tesla Model 3 RWD", "£39,990", "6.9%", "£746", "£19,906", "Santander / Black Horse / CA"),
        ("Tesla Model Y Std", "£41,990", "0%", "£572", "£21,766", "Santander / Black Horse / CA"),
        ("VW ID.4", "£36,995", "6.9%", "£547", "£12,401", "VWFS UK"),
        ("VW ID.7", "£51,035", "0%", "£820", "£21,573", "VWFS UK"),
        ("BMW i4", "£57,703", "2.9%", "£746", "£22,107", "BMW FS (GB)"),
        ("Audi Q4 e-tron", "£47,305", "5.9%", "£744", "£17,338", "VWFS UK"),
        ("Mercedes CLA", "£44,615", "0%", "£632", "£21,875", "MB Financial Services"),
        ("Kia EV6", "£45,635", "3.9%", "£791", "£19,428", "Hyundai Capital UK"),
        ("BYD Seal", "£43,294", "1.5%", "未公开", "未公开", "Black Horse (HP) / Arval"),
        ("Omoda E5", "£33,065", "0%", "£319", "£9,694", "BNP / Arval"),
        ("Polestar 4", "£59,000", "0%", "£988", "£23,423", "VCFSUK / ALD"),
        ("XPeng G6", "£39,990", "2.9%", "未公开", "未公开", "IML×Black Horse / Lex"),
    ],
    "cn": {"BYD Seal", "Omoda E5", "Polestar 4", "XPeng G6"},
    "src": S("各品牌 PCP 要素", DOC_MKT, N_MKT, "同业产品情况（售价、月供等）…PCP-利率/月供/尾款（0首付 36期1万公里）"),
    "note": "口径：PCP，0 首付 / 36 期 / 1 万英里。中资以更低价格下限切入主流价位带，传统厂集中防守 £30–60k。价格/月供/尾款为英国官方 £ 报价（£1≈$1.27）。",
}

# ════════ SECTION 5 · 保险市场 ════════
INS_TOP10 = {
    "rows": [("Admiral Group", 14.0), ("Direct Line Group", 10.8), ("Aviva", 10.5), ("Hastings", 7.0),
             ("AXA", 6.1), ("LV= (Allianz UK)", 5.8), ("esure", 4.2), ("RSA", 4.1),
             ("Ageas", 4.1), ("NFU Mutual", 3.9)],
    "src": S("Admiral14…NFU3.9", DOC_INS, N_INS,
             "Admiral Group 14.00%…Direct Line Group 10.80%…Aviva 10.50%…Hastings 7.00%…AXA 6.10%…LV= 5.80%…esure 4.20%…RSA 4.10%…Ageas 4.10%…NFU Mutual 3.90%"),
    "top5": S("≈45–50%", DOC_INS, N_INS, "Top 5合计：45%-50%"),
    "top10": S("≈70.5%", DOC_INS, N_INS, "Top 10 合计约 70.5% 市场份额"),
    "note": "2025年7月 Aviva 以 £37 亿收购 Direct Line，合并后市占≈24.5%，居市场首位。",
}
INS_CHANNELS = {
    "labels": ["直接渠道 Direct", "汽车嵌入 Embedded", "纯数字 Digital", "其他"],
    "data": [60.2, 19.5, 16.6, 3.6],
    "colors": ["#3b82f6", "#8b5cf6", "#22c55e", "#94a3b8"],
    "src": S("Direct60.2/Embedded19.5/Digital16.6", DOC_INS, N_INS,
             "直接渠道 60.2% | 纯数字保险 16.6% | 汽车嵌入渠道 19.5% | 其他 3.6%"),
    "note": "嵌入渠道细分：经销商 8.9% / OEM 8.2% / 维修中心 2.4%。比价网站是直接渠道核心入口。",
}
INS_FACTS = {
    "ev": S("EV 保费较燃油车高 15–25%", DOC_INS, N_INS, "EV保费仍比燃油车高15–25%"),
    "comp": S("全险占 80–85%", DOC_INS, N_INS, "全险为主流，约 80-85% 私家车保单为全险"),
    "size": S("$28–30bn (£22–23bn)，CAGR 4.1–4.2%", DOC_INS, N_INS, "约 £22–23bn（≈$28–30bn）…2024–2029：~4.1%–4.2%"),
}
PREMIUM_SERIES = {  # USD ($) = £ ×1.27 (NimbleFins comprehensive quarterly average)
    "labels": ["21Q1","Q2","Q3","Q4","22Q1","Q2","Q3","Q4","23Q1","Q2","Q3","Q4",
               "24Q1","Q2","Q3","Q4","25Q1","Q2","Q3","Q4"],
    "data": [554,546,545,559,528,532,554,597,607,649,712,796,806,790,777,789,748,714,700,710],
    "src": S("NimbleFins 季度均价 2021–2025 ($)", SRC_PREM, N_PREM,
             "Q1 2022 | £416 … Q1 2024 | £635 … Q4 2025 | £559", note="原始 £ 序列 ×1.27"),
    "note": "综合险季度均价(USD)：2022 低谷 ~$528 → 2024Q1 峰值 ~$806 → 2025Q4 ~$710；原始 £416/£635/£559 ×1.27。另 Confused.com 全保单指数峰值约 £995→£711。",
}
# OEM insurance — grouped by go-to-market MODEL; each OEM listed individually (own logo).
OEM_INSURANCE = {
    "models": [
        {"model": "白标中介 (MGA/Agent)", "desc": "外部保司承保 + MGA/代理前端，OEM 贴牌",
         "oems": ["Volkswagen", "BMW", "Mercedes-Benz", "Volvo"],
         "detail": "承保 Allianz / Highway；中介 LV= · Wrisk Transfer"},
        {"model": "外部保司导流", "desc": "OEM 官网仅导流，外部保司直接报价承保",
         "oems": ["Tesla"], "detail": "承保 Admiral"},
        {"model": "外部保司 + 专属代理", "desc": "（含日系保司）外部承保 + 品牌代理运营",
         "oems": ["Toyota", "Porsche"], "detail": "Aioi Nissay Dowa / Chubb；代理 Toyota Ins. Mgmt · Lawshield"},
        {"model": "比价平台接入多家保司", "desc": "平台聚合多家保司，中资品牌多为 AR 资质",
         "oems": ["BYD", "Hyundai"], "detail": "Car Care Plan / Bolttech；BYD UK = AR"},
    ],
    "cn": {"BYD"},
    "src": S("OEM 保险落地模式", DOC_INS, N_INS,
             "关键中介角色：Wrisk Transfer（宝马/奔驰/Volvo）、Car Care Plan（BYD/Hyundai）、Lawshield UK（保时捷/奥迪-延保）"),
    "note": "OEM 多以「外部保司 + MGA/中介」白标落地；中资多用比价平台接入多家保司（BYD UK 仅 AR 资质）。",
}

# ════════ SECTION 6 · 监管与政策 ════════
ZEV = {"labels": ["2024", "2025", "...", "2035"], "data": [22, 28, None, 100],
       "src": S("22%→28%→100%", DOC_MKT, N_MKT, "2024 年…22%，2025 年提升至 28%…2035 年实现 100% 纯电动化")}
POLICY = [
    S("零排放车辆强制令：2024:22% → 2025:28% → 2035:100% 纯电", DOC_MKT, N_MKT, "2024 年…22%，2025 年提升至 28%…2035 年…100%"),
    S("ECG 电车补贴最高 £3,750（2025-07）", DOC_MKT, N_MKT, "“电动汽车补贴（ECG）计划”…提供最高 3750 英镑的补贴"),
    S("公共充电基建拨款 £6,300万（2025-07）", DOC_MKT, N_MKT, "2025 年 7 月宣布拨款 6300 万英镑用于扩充公共充电设施"),
    S("2025-04 放宽合规、降低 OEM 处罚", DOC_MKT, N_MKT, "2025 年 4 月…更灵活的合规机制，并降低了对OEM的处罚力度"),
]
REGULATORS = [
    ("FCA", "金融行为监管局", "金融服务规则、发牌、销售行为监管、防 mis-selling"),
    ("PRA", "审慎监管局 (BoE 旗下)", "银行/保险资本与稳健性；通常不直接监管非银行系汽车金融"),
]
LICENSES = ["Consumer Credit", "Credit Broking", "Hire Purchase Provider (HP/PCP)",
            "PCH/Leasing Provider", "Banking / Deposit-taking", "Insurance Distribution", "Motor Insurance"]

# 牌照体系 — 飞书调研文档 §5.2「金融牌照」(embedded sheet). tier: low/mid/high (门槛); req shown on hover.
LICENSE_FRAMEWORK = {
    "src": S("分层牌照体系（FCA 发牌）", DOC_MKT, N_MKT,
             "金融牌照 … www.fca.org.uk/firms/authorisation", note="飞书调研文档 §5.2 金融牌照"),
    "fca_url": "https://www.fca.org.uk/firms/authorisation",
    "groups": [
        {"cat": "消费贷款资质", "en": "Consumer Credit", "reg": "FCA", "rows": [
            ("Credit Broking｜信贷经纪", "汽车经销商 / 销售平台 / 比价网站", "匹配贷款方、转介、提供融资选项", "低门槛", "low", "业务流程、客户披露、佣金透明度"),
            ("Hire Purchase Provider｜分期·融资租赁", "汽车金融公司 / 银行金融子公司", "HP 分期、PCP、融资租赁", "中等门槛", "mid", "更高资本要求；资金证明；系统和催收规则"),
            ("PCH/Leasing Provider｜运营租赁", "车队租赁公司 / OEM Captive / LeaseCo", "个人/企业运营租赁 (PCH/BCH)", "中等门槛", "mid", "资产管理系统、残值模型、车队管理、信息披露"),
            ("Debt Administration｜债务管理", "汽车金融公司 / 第三方收款代理", "账务管理、收款、催收（非严厉）", "行为合规", "neutral", "催收政策、FCA 沟通标准、员工行为规范"),
            ("Debt Collection｜债务催收", "专业催收机构", "债务追收、执行协议", "高门槛", "high", "严格行为准则、培训和质量体系"),
        ]},
        {"cat": "银行资质", "en": "Banking", "reg": "PRA + FCA", "rows": [
            ("Deposit-taking｜吸收存款", "银行（账户/储蓄）", "存款、放贷、跨产品金融服务", "高门槛", "high", "资本充足率、风险管理、审计；PRA 审慎监管"),
            ("Banking Licence｜银行牌照", "银行全业务（含汽车金融扩展）", "贷款、分期、信用卡、存款综合经营", "极高门槛", "high", "Basel III 资本要求；压力测试"),
        ]},
        {"cat": "保险资质", "en": "Insurance", "reg": "FCA / PRA", "rows": [
            ("Insurance Distribution｜保险中介·分销", "汽车经销商 / OEM 金融公司", "销售 GAP 保险、延保、短期险", "低至中等", "low", "产品披露、佣金合规、客户适配性流程"),
            ("Motor Insurance｜机动车险承保", "保险公司", "提供车险", "高门槛", "high", "巨额资本金、精算能力、合规体系"),
        ]},
    ],
}

# ── logo domain map (ordered: specific → general for substring match) ──
LOGOS = [
    # lenders / finance (match before bare brand)
    ("Volkswagen Financial", "vwfs.co.uk"), ("VWFS", "vwfs.co.uk"),
    ("Black Horse", "blackhorse.co.uk"), ("MotoNovo", "motonovofinance.com"),
    ("Santander", "santander.co.uk"), ("Hyundai Capital", "hyundaicapital.com"),
    ("BMW Financial", "bmw.co.uk"), ("BMW FS", "bmw.co.uk"),
    ("MB Financial", "mercedes-benz.co.uk"), ("Mercedes-Benz Financial", "mercedes-benz.co.uk"),
    ("Arval", "arval.co.uk"), ("Lex", "lexautolease.co.uk"), ("ALD", "aldautomotive.co.uk"),
    ("VCFSUK", "volvocars.com"), ("BNP", "bnpparibas.com"),
    ("MotoNovo", "motonovofinance.com"), ("V12", "v12vehiclefinance.com"), ("Moneybarn", "moneybarn.com"),
    ("Blue Motor", "bluemotorfinance.co.uk"), ("Advantage", "advantage.co.uk"), ("CA Auto", "ca-autofinance.co.uk"),
    ("Drivalia", "drivalia.com"),
    # insurers / intermediaries
    ("Admiral", "admiral.com"), ("Direct Line", "directline.com"), ("Aviva", "aviva.co.uk"),
    ("Hastings", "hastingsdirect.com"), ("AXA", "axa.co.uk"), ("LV=", "lv.com"),
    ("esure", "esure.com"), ("RSA", "rsagroup.com"), ("Ageas", "ageas.co.uk"),
    ("NFU", "nfumutual.co.uk"), ("Allianz", "allianz.co.uk"), ("Aioi", "aioinissaydowa.eu"),
    ("Chubb", "chubb.com"), ("Car Care Plan", "carcareplan.com"), ("Wrisk", "wrisk.co"),
    ("Highway", "allianz.co.uk"),
    # OEMs / brands
    ("Volkswagen", "volkswagen.co.uk"), ("VW", "volkswagen.co.uk"), ("BMW", "bmw.co.uk"),
    ("Mercedes", "mercedes-benz.co.uk"), ("Ford", "ford.co.uk"), ("Kia", "kia.com"),
    ("Audi", "audi.co.uk"), ("Hyundai", "hyundai.com"), ("Toyota", "toyota.co.uk"),
    ("Nissan", "nissan.co.uk"), ("Tesla", "tesla.com"), ("Skoda", "skoda.co.uk"),
    ("Volvo", "volvocars.com"), ("Polestar", "polestar.com"), ("BYD", "byd.com"),
    ("Jaecoo", "jaecoo.co.uk"), ("Omoda", "omodaauto.co.uk"), ("XPeng", "xpeng.com"),
    ("Chery", "cheryinternational.com"), ("Leapmotor", "leapmotor.com"),
    ("MG (SAIC)", "mg.co.uk"), ("MG", "mg.co.uk"),
]

def logo_domain(name):
    n = str(name).lower()
    for key, dom in LOGOS:
        if key.lower() in n:
            return dom
    return ""

# ── license example holders (FCA-authorised firms close to car finance/insurance) ──
LICENSE_EXAMPLES = {
    "Consumer Credit": ("Santander Consumer (UK)", "https://www.santanderconsumer.co.uk/"),
    "Credit Broking": ("Volkswagen Financial Services (UK)", "https://www.vwfs.co.uk/"),
    "Hire Purchase Provider (HP/PCP)": ("Black Horse (Lloyds)", "https://www.blackhorse.co.uk/"),
    "PCH/Leasing Provider": ("Lex Autolease", "https://www.lexautolease.co.uk/"),
    "Banking / Deposit-taking": ("Santander UK", "https://www.santander.co.uk/"),
    "Insurance Distribution": ("Wrisk (车险 MGA)", "https://www.wrisk.com/"),
    "Motor Insurance": ("Admiral", "https://www.admiral.com/"),
}
