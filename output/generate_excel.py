#!/usr/bin/env python3
"""
全球汽车市场与金融保险横向对比 Excel 报告生成器
数据来源：7个集群研究数据 + excel_sales_data.json
"""

import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ============================================================
# 1. 数据定义（从 markdown 文件手工提取）
# ============================================================

# ---------- 全球横向对比表 ----------
global_comparison = [
    # [集群, 国家, 人口(万), 人均GDP($), 货币, 总销量(万), BEV销量(万), BEV渗透率%, 燃油占比%, 混动占比%,
    #  金融渗透率%, 基准利率%, 新车贷款利率%, 坏账率%, 监管机构]
    # 集群1-西欧
    ["西欧", "德国", 8450, 52824, "EUR", 281.5, 38.0, 13.5, 42, 38, "55-60%", "2.75%", "4.5-6.5%", "0.3-0.5%", "BaFin"],
    ["西欧", "英国", 6830, 48910, "GBP", 195.3, 38.1, 19.5, 38, 28, "~90%", "4.50%", "6.5-8.5%", "0.5-0.8%", "FCA"],
    ["西欧", "法国", 6800, 44915, "EUR", 172.0, 30.2, 17.5, 40, 28, "65-70%", "2.75%", "4.0-5.5%", "0.4-0.6%", "ACPR"],
    ["西欧", "荷兰", 1780, 57101, "EUR", 37.0, 13.3, 35.9, 25, 22, "55-60%", "2.75%", "4.0-5.5%", "0.3-0.4%", "DNB/AFM"],
    ["西欧", "比利时", 1170, 53380, "EUR", 32.0, 9.3, 29.0, 40, 22, "60-65%", "2.75%", "4.5-6.0%", "0.3-0.5%", "NBB/FSMA"],
    ["西欧", "卢森堡", 66, 126500, "EUR", 4.5, 1.2, 27.0, 40, 25, "50-55%", "2.75%", "3.5-5.0%", "0.2-0.3%", "CSSF"],
    ["西欧", "奥地利", 910, 53660, "EUR", 22.0, 4.5, 20.3, 42, 25, "50-55%", "2.75%", "4.0-5.5%", "0.3-0.4%", "FMA"],
    ["西欧", "瑞士", 880, 93260, "CHF", 23.0, 4.8, 20.9, 38, 28, "45-50%", "0.25%", "3.0-4.5%", "0.2-0.3%", "FINMA"],
    # 集群2-南欧
    ["南欧", "意大利", 5893, 39277, "EUR", 156.6, 5.6, 3.6, 38, 58, "55-60%", "2.65%", "5.5-7.5%", "1.2-1.8%", "Banca d'Italia"],
    ["南欧", "西班牙", 4932, 33493, "EUR", 101.0, 4.5, 4.5, 52, 43, "60-65%", "2.65%", "5.0-7.0%", "1.0-1.5%", "Banco de Espana"],
    ["南欧", "葡萄牙", 1075, 27635, "EUR", 17.5, 1.2, 6.9, 50, 43, "45-50%", "2.65%", "4.5-6.5%", "1.5-2.0%", "Banco de Portugal"],
    ["南欧", "爱尔兰", 515, 106819, "EUR", 12.1, 2.5, 20.7, 32, 47, "65-70%", "2.65%", "4.0-6.0%", "0.8-1.2%", "CBI"],
    # 集群3-北欧
    ["北欧", "挪威", 555, 105877, "NOK", 12.8, 11.7, 91.6, 3, 3, "55-60%", "4.25%", "5.5-7.0%", "0.3-0.5%", "Finanstilsynet"],
    ["北欧", "瑞典", 1060, 70676, "SEK", 30.5, 17.8, 58.4, 12, 18, "50-55%", "1.75%", "3.5-5.0%", "0.4-0.6%", "Finansinspektionen"],
    ["北欧", "丹麦", 600, 83445, "DKK", 17.2, 8.9, 51.5, 18, 25, "60-65%", "1.60%", "3.0-4.5%", "0.3-0.5%", "Finanstilsynet"],
    ["北欧", "芬兰", 565, 60130, "EUR", 11.5, 5.7, 49.6, 15, 20, "45-50%", "2.00%", "4.0-5.5%", "0.4-0.6%", "Finanssivalvonta"],
    # 集群4-中东欧
    ["中东欧", "波兰", 3750, 21500, "PLN", 31.0, 1.5, 5.0, 42, 18, "50-60%", "5.75%", "7-12%", "3-5%", "KNF"],
    ["中东欧", "捷克", 1090, 31000, "CZK", 25.5, 1.0, 4.0, 47, 15, "45-55%", "4.75%", "5-9%", "2-3%", "CNB"],
    ["中东欧", "匈牙利", 960, 22000, "HUF", 13.5, 0.6, 4.5, 57, 15, "35-45%", "7.50%", "8-15%", "2-4%", "MNB"],
    ["中东欧", "罗马尼亚", 1905, 18750, "RON", 16.5, 0.6, 4.0, 57, 12, "30-40%", "5.50%", "7-12%", "3-4%", "BNR/ASF"],
    # 集群5-亚太发达
    ["亚太发达", "澳大利亚", 2700, 65000, "AUD", 121.0, 10.8, 8.9, 75, 14, "70-75%", "4.35%", "5.5-7.5%", "0.8-1.2%", "ASIC"],
    ["亚太发达", "新西兰", 530, 48000, "NZD", 10.5, 0.67, 6.4, 78, 12, "75-80%", "5.50%", "6.5-8.5%", "0.6-1.0%", "FMA/RBNZ"],
    ["亚太发达", "韩国", 5200, 34000, "KRW", 175.0, 18.0, 10.3, 65, 22, "70-75%", "3.50%", "4.5-6.5%", "0.5-0.8%", "FSC/FSS"],
    ["亚太发达", "新加坡", 590, 88000, "SGD", 4.5, 1.2, 27.0, 55, 18, "60-65%", "3.50%", "2.5-4.0%", "0.3-0.5%", "MAS"],
    ["亚太发达", "中国香港", 750, 49000, "HKD", 4.8, 1.6, 33.0, 48, 14, "55-60%", "5.75%", "3.5-5.5%", "0.4-0.7%", "HKMA"],
    ["亚太发达", "以色列", 980, 55000, "ILS", 28.0, 5.6, 20.0, 60, 17, "60-65%", "4.50%", "5.0-7.0%", "0.8-1.2%", "Bank of Israel"],
    # 集群6-东南亚
    ["东南亚", "菲律宾", 11400, 3985, "PHP", 47.5, 1.2, 2.5, 97, 2, "70-75%", "5.50%", "6-15%", "N/A", "BSP"],
    ["东南亚", "马来西亚", 3437, 11867, "MYR", 80.0, 3.8, 4.8, 90, 6, "85-90%", "3.00%", "2.8-5.0%", "N/A", "BNM"],
    ["东南亚", "泰国", 6583, 7345, "THB", 53.0, 7.6, 14.3, 76, 9, "80-85%", "2.25%", "3-8%", "N/A", "BOT"],
    ["东南亚", "印度尼西亚", 28800, 4925, "IDR", 86.6, 4.3, 5.0, 93, 3, "70-75%", "6.00%", "5-12%", "N/A", "BI/OJK"],
    # 集群7-中东
    ["中东", "阿联酋", 1103, 54214, "AED", 32.5, 3.0, 9.2, 89, 4, "55-65%", "4.40%", "2.49-5.49%", "2.0-3.0%", "CBUAE"],
]

# ---------- 集群详情数据 ----------
cluster_details = {
    "集群1-西欧": {
        "德国": {
            "品牌TOP10": [
                ("Volkswagen", 525000), ("BMW", 260000), ("Mercedes-Benz", 250000),
                ("Audi", 215000), ("Skoda", 155000), ("Opel", 125000),
                ("Ford", 120000), ("Hyundai", 105000), ("Toyota", 100000), ("Porsche", 85000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 29896), ("Skoda Enyaq", 25262), ("VW ID.4/ID.5", 21611),
                ("VW ID.3", 20101), ("Seat/Cupra Born", 16640), ("VW ID.7", 14554),
                ("Audi Q4 e-tron", 12871), ("BMW iX1", 12640), ("MG MG4", 12004), ("Mercedes EQA", 11476)
            ],
            "金融产品": [
                ("子弹贷(Balloon Rate)", "~40%", "低月供+大尾款"),
                ("传统车贷(Standard Loan)", "~25%", "等额本息，固定利率"),
                ("租赁(Leasing)", "~25%", "月租低，到期归还/购买"),
                ("运营租赁(Operational Lease)", "~8%", "完全外包，含维护"),
                ("连接融资(Connected Finance)", "~2%", "与车联网、OTA捆绑"),
            ],
            "保险": {
                "主要玩家": "Allianz, AXA, HUK-Coburg, ERGO, R+V",
                "渠道占比": "独立代理人35%、专属代理人20%、直销25%、比价平台20%",
                "平均年保费": "600-900 EUR",
            }
        },
        "英国": {
            "品牌TOP10": [
                ("Volkswagen", 190000), ("BMW", 175000), ("Ford", 150000),
                ("Audi", 130000), ("Mercedes-Benz", 125000), ("Kia", 115000),
                ("Hyundai", 105000), ("Toyota", 100000), ("Vauxhall", 95000), ("Nissan", 80000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 32610), ("Tesla Model 3", 17272), ("Audi Q4 e-tron", 15987),
                ("MG MG4", 14540), ("BMW i4", 11903), ("Mercedes EQA", 10850),
                ("Skoda Enyaq", 10766), ("Hyundai Kona", 10195), ("Volvo EX30", 9317), ("Mercedes EQB", 8450)
            ],
            "金融产品": [
                ("PCP(个人合同购买)", "~55%", "低月供+大尾款(限里程)"),
                ("HP(分期购买)", "~20%", "等额本息，到期拥有"),
                ("Leasing(Contract Hire)", "~15%", "月租制，到期归还"),
                ("运营租赁(Business Lease)", "~10%", "企业用车，含维护"),
            ],
            "保险": {
                "主要玩家": "Admiral, Aviva, Direct Line, AXA UK",
                "渠道占比": "比价平台40%、直接25%、代理人20%、经纪人15%",
                "平均年保费": "800-1,200 GBP",
            }
        },
        "法国": {
            "品牌TOP10": [
                ("Stellantis(合计)", 350000), ("Renault", 300000), ("Peugeot", 180000),
                ("Citroen", 100000), ("Volkswagen", 110000), ("BMW", 90000),
                ("Mercedes-Benz", 75000), ("Dacia", 75000), ("Toyota", 70000), ("Fiat", 60000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 28576), ("Peugeot e-208", 23602), ("Renault Megane", 16800),
                ("Fiat 500e", 14695), ("Tesla Model 3", 11617), ("Renault Twingo", 11009),
                ("Renault 5", 9880), ("BMW iX1", 8940), ("Renault Scenic", 8853), ("Peugeot e-2008", 8192)
            ],
            "金融产品": [
                ("LOA(Location avec Option)", "~40%", "类似PCP，低月供+尾款可选购买"),
                ("Credit Auto(传统车贷)", "~30%", "等额本息"),
                ("LLD(Location Longue Duree)", "~20%", "长期租赁，无购买选项"),
                ("Leasing Professionnel", "~10%", "企业租赁"),
            ],
            "保险": {
                "主要玩家": "AXA France, MAIF, MACIF, Groupama",
                "渠道占比": "专属代理人40%、独立代理人25%、直销20%、比价平台15%",
                "平均年保费": "500-800 EUR",
            }
        },
        "荷兰": {
            "品牌TOP10": [
                ("Volkswagen", 40000), ("Tesla", 30000), ("Volvo", 28000),
                ("BMW", 25000), ("Kia", 22000), ("Hyundai", 20000),
                ("Audi", 18000), ("Peugeot", 15000), ("Skoda", 14000), ("Mercedes-Benz", 13000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 19183), ("Volvo EX30", 10811), ("Tesla Model 3", 10762),
                ("Kia Niro", 5385), ("Volvo XC40", 4872), ("Audi Q4 e-tron", 4166),
                ("BMW iX1", 3877), ("Skoda Enyaq", 3790), ("Hyundai Kona", 3063), ("Volvo EX40", 2800)
            ],
            "金融产品": [
                ("Financial Lease(Bijkoopcontract)", "~35%", "类似PCP，低月供+尾款"),
                ("Operational Lease", "~35%", "全包月租，企业用车主流"),
                ("Private Lease", "~15%", "个人租赁，近年快速增长"),
                ("车贷(Persoonlijke Lening)", "~15%", "传统固定利率车贷"),
            ],
            "保险": {
                "主要玩家": "Nationale-Nederlanden, Centraal Beheer, ABN AMRO",
                "渠道占比": "独立代理人35%、比价平台30%、直销20%、经纪人15%",
                "平均年保费": "400-700 EUR",
            }
        },
    },
    "集群2-南欧": {
        "意大利": {
            "品牌TOP10": [
                ("Fiat", 266000), ("Volkswagen", 141000), ("Toyota", 110000),
                ("Renault", 102000), ("Ford", 94000), ("Peugeot", 86000),
                ("BMW", 78000), ("Dacia", 70000), ("Mercedes-Benz", 63000), ("Hyundai", 55000)
            ],
            "BEV_TOP10": [
                ("Fiat 500e", 8500), ("Tesla Model Y", 5200), ("Dacia Spring", 4800),
                ("VW ID.4", 3500), ("MG MG4", 3200), ("Tesla Model 3", 2800),
                ("Opel Corsa-e", 2500), ("Peugeot e-208", 2200), ("Hyundai IONIQ 5", 2000), ("MINI Cooper SE", 1800)
            ],
            "金融产品": [
                ("传统分期贷款", "45%", "固定利率，3-7年期"),
                ("PCP(个人合同购买)", "25%", "低月供+尾款选择权"),
                ("运营租赁", "20%", "全服务租赁，含保险/保养"),
                ("租赁购买", "10%", "租赁期满后可购买"),
            ],
            "保险": {
                "主要玩家": "Generali, UnipolSai, Allianz, Vittoria",
                "渠道占比": "代理55%、比价网站25%、直销15%、银行5%",
                "平均年保费": "500-700 EUR",
            }
        },
        "西班牙": {
            "品牌TOP10": [
                ("Dacia", 91000), ("SEAT", 81000), ("Hyundai", 71000),
                ("Toyota", 66000), ("Volkswagen", 61000), ("Renault", 56000),
                ("Peugeot", 51000), ("BMW", 45000), ("Kia", 43000), ("Mercedes-Benz", 40000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 5800), ("Tesla Model 3", 3500), ("MG MG4", 3200),
                ("VW ID.4", 2800), ("Dacia Spring", 2500), ("BYD Atto 3", 2200),
                ("Hyundai IONIQ 5", 2000), ("Fiat 500e", 1800), ("BMW iX1", 1500), ("Volvo EX30", 1400)
            ],
            "金融产品": [
                ("传统分期贷款", "40%", "固定/浮动利率，3-7年期"),
                ("PCP/PPV(Plan de Ahorro)", "30%", "低月供+尾款"),
                ("运营租赁", "20%", "全服务租赁"),
                ("租赁购买", "10%", "租赁期满后可购买"),
            ],
            "保险": {
                "主要玩家": "MAPFRE, Mutua Madrilena, AXA Spain",
                "渠道占比": "代理60%、比价网站25%、直销10%、银行5%",
                "平均年保费": "400-600 EUR",
            }
        },
    },
    "集群3-北欧": {
        "挪威": {
            "品牌TOP10": [
                ("Tesla", 24000), ("Volkswagen", 11500), ("Skoda", 8500),
                ("Volvo", 8200), ("Hyundai", 7800), ("BMW", 7500),
                ("Toyota", 6800), ("Kia", 6200), ("Mercedes-Benz", 5800), ("BYD", 3500)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 18500), ("Tesla Model 3", 12000), ("VW ID.4", 5800),
                ("Skoda Enyaq", 5200), ("Volvo EX30", 4800), ("Hyundai IONIQ 5", 4500),
                ("BMW iX1", 3500), ("Volvo EX40", 3200), ("Kia EV6", 2800), ("BYD Atto 3", 2500)
            ],
            "金融产品": [
                ("传统分期贷款", "35-45%", "固定利率，2-7年期"),
                ("融资租赁(Finance Lease)", "30-40%", "月租低，到期可买断/退还"),
                ("PCP(个人合同购买)", "10-15%", "弹性尾款，到期三选一"),
                ("余额贷款(Balloon Loan)", "5-10%", "类似PCP但无尾款选择"),
            ],
            "保险": {
                "主要玩家": "If, Gjensidige, Tryg, Codan",
                "渠道占比": "直销35%、Dealership30%、经纪人20%、线上15%",
                "平均年保费": "8,000-12,000 NOK",
            }
        },
        "瑞典": {
            "品牌TOP10": [
                ("Volvo", 52000), ("Tesla", 28000), ("Volkswagen", 22000),
                ("BMW", 18000), ("Kia", 16500), ("Toyota", 15000),
                ("Mercedes-Benz", 13500), ("Hyundai", 13000), ("Audi", 12000), ("Skoda", 11500)
            ],
            "BEV_TOP10": [
                ("Volvo EX30", 18000), ("Tesla Model Y", 15000), ("VW ID.4", 6500),
                ("Volvo EX40", 6000), ("Tesla Model 3", 8000), ("Skoda Enyaq", 4500),
                ("Hyundai IONIQ 5", 4000), ("Kia EV6", 3500), ("BMW iX1", 3200), ("Polestar 2", 2800)
            ],
            "金融产品": [
                ("传统分期贷款", "35-45%", "固定利率，2-7年期"),
                ("融资租赁(Finance Lease)", "30-40%", "月租低，到期可买断/退还"),
                ("PCP(个人合同购买)", "10-15%", "弹性尾款"),
                ("余额贷款(Balloon Loan)", "5-10%", "低月供+大尾款"),
            ],
            "保险": {
                "主要玩家": "Folksam, Lansforsakringar, If, Tryg",
                "渠道占比": "直销40%、Dealership25%、经纪人20%、线上15%",
                "平均年保费": "8,000-12,000 SEK",
            }
        },
    },
    "集群4-中东欧": {
        "波兰": {
            "品牌TOP10": [
                ("Toyota", 47500), ("Skoda", 40000), ("Volkswagen", 30000),
                ("Kia", 23500), ("Hyundai", 21500), ("BMW", 19000),
                ("Mercedes-Benz", 16500), ("Audi", 14000), ("Ford", 13000), ("Dacia", 11000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 2750), ("Tesla Model 3", 2000), ("Skoda Enyaq", 1350),
                ("VW ID.4", 900), ("BMW iX1", 700), ("Hyundai IONIQ 5", 600),
                ("Kia EV6", 500), ("BYD Atto 3", 400), ("VW ID.3", 350), ("BMW i4", 300)
            ],
            "金融产品": [
                ("传统贷款(Loan)", "35-40%", "固定利率，3-7年期"),
                ("融资租赁(Finance Lease)", "30-35%", "月租，到期可购买"),
                ("经营租赁(Operating Lease)", "15-20%", "全包月租"),
                ("PCP(个人合同购买)", "5-8%", "低月供+尾款"),
                ("订阅制(Subscription)", "2-3%", "灵活月付，含保险保养"),
            ],
            "保险": {
                "主要玩家": "PZU, Warta, Ergo Hestia",
                "渠道占比": "代理人45-50%、银行保险25-30%、直销15-20%、线上10-15%",
                "平均年保费": "N/A",
            }
        },
    },
    "集群5-亚太发达": {
        "澳大利亚": {
            "品牌TOP10": [
                ("Toyota", 235000), ("Ford", 108000), ("Mazda", 102000),
                ("Hyundai", 98000), ("Kia", 85000), ("Mitsubishi", 72000),
                ("MG", 58000), ("Volkswagen", 55000), ("Subaru", 52000), ("Mercedes-Benz", 42000)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 28000), ("Tesla Model 3", 19000), ("MG ZS EV", 8000),
                ("BYD Atto 3", 7000), ("BMW iX1", 5000), ("Hyundai IONIQ 5", 4500),
                ("Volvo EX30", 4000), ("BYD Seal", 3500), ("Kia EV6", 3000), ("Mercedes EQA", 2500)
            ],
            "金融产品": [
                ("固定利率贷款", "~40%", "利率锁定，月供固定"),
                ("浮动利率贷款", "~15%", "利率随RBA调整"),
                ("尾款贷款(Balloon)", "~20%", "期末大额尾款，月供低"),
                ("商业租赁", "~15%", "企业用户，税务优化"),
                ("运营租赁", "~10%", "全包服务，到期归还"),
            ],
            "保险": {
                "主要玩家": "RACV, NRMA, Allianz, QBE, Suncorp",
                "渠道占比": "比价网站35%、经销商25%、直接投保25%、经纪15%",
                "平均年保费": "N/A",
            }
        },
    },
    "集群6-东南亚": {
        "泰国": {
            "品牌TOP10": [
                ("Toyota", 159000), ("Isuzu", 74200), ("Honda", 47700),
                ("BYD", 31800), ("Mitsubishi", 26500), ("MG", 26500),
                ("Ford", 21200), ("Nissan", 15900), ("Mazda", 15900), ("GWM", 15900)
            ],
            "BEV_TOP10": [
                ("BYD Dolphin", 22000), ("BYD Atto 3", 12000), ("MG ZS EV", 8000),
                ("Tesla Model 3", 7000), ("Neta V", 6000), ("BYD Seal", 5000),
                ("GWM Ora Good Cat", 4000), ("BYD Ming Plus", 3000), ("MG MG4", 2500), ("Tesla Model Y", 2000)
            ],
            "金融产品": [
                ("银行贷款(Bank Loan)", "45-50%", "传统分期，5-7年期"),
                ("OEM金融(OEM Finance)", "30-35%", "日系金融公司主导"),
                ("融资租赁(Finance Lease)", "10-15%", "企业客户为主"),
                ("经营租赁(Operating Lease)", "5-8%", "全包服务"),
            ],
            "保险": {
                "主要玩家": "Viriyah Insurance, Dhipaya Insurance",
                "渠道占比": "经销商40%、银行保险25%、代理20%、直销15%",
                "平均年保费": "N/A",
            }
        },
    },
    "集群7-中东": {
        "阿联酋": {
            "品牌TOP10": [
                ("Toyota", 75000), ("Nissan", 45000), ("Hyundai", 40000),
                ("Kia", 35000), ("MG", 30000), ("Mercedes-Benz", 22500),
                ("BMW", 20000), ("Lexus", 17500), ("Mitsubishi", 13500), ("Ford", 12500)
            ],
            "BEV_TOP10": [
                ("Tesla Model Y", 4500), ("Tesla Model 3", 3500), ("BYD Atto 3", 1750),
                ("BMW iX3", 1000), ("Mercedes EQE", 750), ("Hyundai IONIQ 5", 650),
                ("BYD Seal", 600), ("BMW i4", 500), ("Porsche Taycan", 400), ("Mercedes EQS SUV", 300)
            ],
            "金融产品": [
                ("传统银行汽车贷款", "45-50%", "利率最低，审批严格"),
                ("伊斯兰金融(Murabaha)", "25-30%", "成本加成销售，Sharia合规"),
                ("经销商/Captive Finance", "15-20%", "常有贴息促销"),
                ("融资租赁(Ijarah)", "5-8%", "伊斯兰银行产品"),
                ("余额贷/再融资", "3-5%", "降低月供"),
            ],
            "保险": {
                "主要玩家": "AXA Gulf, Oman Insurance(Sukoon), ADNIC",
                "渠道占比": "保险经纪35-40%、银行20-25%、经销商15-20%、在线10-15%、直销5-10%",
                "平均年保费": "N/A",
            }
        },
    },
}

# ---------- 竞品车型对比数据 ----------
competitor_vehicles = {
    "Tesla Model Y": {
        "德国": 29896, "英国": 32610, "法国": 28576, "荷兰": 19183, "比利时": 13000,
        "挪威": 18500, "瑞典": 15000, "丹麦": 12000, "芬兰": 7500,
        "瑞士": 6548, "奥地利": 5500, "爱尔兰": 4500, "意大利": 5200, "西班牙": 5800,
        "葡萄牙": 1800, "波兰": 2750, "捷克": 1350, "匈牙利": 900, "罗马尼亚": 700,
        "澳大利亚": 28000, "新西兰": 1800, "韩国": 15000, "新加坡": 1800,
        "中国香港": 3200, "以色列": 5500, "阿联酋": 4500,
    },
    "Tesla Model 3": {
        "德国": 7012, "英国": 17272, "法国": 11617, "荷兰": 10762, "比利时": 4500,
        "挪威": 12000, "瑞典": 8000, "丹麦": 5000, "芬兰": 3000,
        "瑞士": 1879, "奥地利": 1200, "爱尔兰": 3200, "意大利": 2800, "西班牙": 3500,
        "葡萄牙": 1200, "波兰": 2000, "捷克": 900, "匈牙利": 700, "罗马尼亚": 500,
        "澳大利亚": 19000, "新西兰": 600, "韩国": 7000, "新加坡": 800,
        "中国香港": 3500, "以色列": 4500, "阿联酋": 3500,
    },
    "VW ID.4": {
        "德国": 21611, "英国": 8345, "法国": 4632, "荷兰": 1500, "比利时": 5500,
        "挪威": 5800, "瑞典": 6500, "丹麦": 5500, "芬兰": 3500,
        "瑞士": 975, "奥地利": 3000, "爱尔兰": 1500, "意大利": 3500, "西班牙": 2800,
        "葡萄牙": 600, "波兰": 900, "捷克": 600, "匈牙利": 350, "罗马尼亚": 250,
        "澳大利亚": 2000, "新西兰": 400, "韩国": 2500, "新加坡": 150,
        "中国香港": 100, "以色列": 800, "阿联酋": 115,
    },
    "VW ID.3": {
        "德国": 20101, "英国": 6086, "法国": 7112, "荷兰": 1875, "比利时": 3800,
        "瑞士": 1785, "奥地利": 2500, "意大利": 2200, "西班牙": 1800,
        "葡萄牙": 600, "波兰": 350, "捷克": 350, "匈牙利": 175, "罗马尼亚": 125,
        "以色列": 600, "阿联酋": 45,
    },
    "BMW iX1": {
        "德国": 12640, "英国": 4500, "法国": 8940, "荷兰": 3877, "比利时": 3000,
        "挪威": 3500, "瑞典": 3200, "丹麦": 3000, "芬兰": 1800,
        "瑞士": 1348, "奥地利": 2800, "意大利": 2500, "西班牙": 2200,
        "葡萄牙": 450, "波兰": 700, "捷克": 400, "匈牙利": 215, "罗马尼亚": 125,
        "澳大利亚": 5000, "韩国": 3000, "新加坡": 400, "中国香港": 800, "以色列": 800,
    },
    "Mercedes EQA": {
        "德国": 11476, "英国": 10850, "法国": 1800, "荷兰": 800, "比利时": 3200,
        "挪威": 1800, "瑞典": 1500, "丹麦": 1800, "芬兰": 1200,
        "瑞士": 965, "奥地利": 1000, "意大利": 1200, "西班牙": 1000,
        "葡萄牙": 300, "中国香港": 500,
    },
    "BYD Seal": {
        "德国": 1800, "英国": 2800, "法国": 500, "荷兰": 1200, "比利时": 600,
        "挪威": 1500, "瑞典": 2000, "丹麦": 2000, "芬兰": 600,
        "瑞士": 10, "奥地利": 1500, "意大利": 1500, "西班牙": 1800,
        "葡萄牙": 300, "波兰": 200, "捷克": 115, "匈牙利": 140, "罗马尼亚": 90,
        "澳大利亚": 3500, "韩国": 8000, "新加坡": 1200, "中国香港": 1500, "以色列": 5000,
    },
    "Polestar 2": {
        "德国": 1800, "英国": 6232, "法国": 800, "荷兰": 1635, "比利时": 2600,
        "挪威": 1500, "瑞典": 2800, "丹麦": 800, "芬兰": 1000,
        "瑞士": 400, "奥地利": 600, "意大利": 600, "西班牙": 500,
        "葡萄牙": 100, "波兰": 100, "捷克": 65, "匈牙利": 45, "罗马尼亚": 30,
        "澳大利亚": 1800, "新西兰": 150, "韩国": 1200, "新加坡": 200, "中国香港": 250, "以色列": 500,
    },
    "Hyundai IONIQ 5": {
        "德国": 3500, "英国": 4500, "法国": 3000, "荷兰": 2500, "比利时": 2000,
        "挪威": 4500, "瑞典": 4000, "丹麦": 3500, "芬兰": 2000,
        "瑞士": 1695, "奥地利": 1500, "意大利": 2000, "西班牙": 2000,
        "葡萄牙": 500, "波兰": 600, "捷克": 700, "匈牙利": 425, "罗马尼亚": 300,
        "澳大利亚": 4500, "韩国": 38000, "新加坡": 600, "中国香港": 300, "以色列": 2500,
    },
    "Skoda Enyaq": {
        "德国": 25262, "英国": 10766, "法国": 3000, "荷兰": 3790, "比利时": 4092,
        "挪威": 5200, "瑞典": 4500, "丹麦": 4000, "芬兰": 2500,
        "瑞士": 3201, "奥地利": 3000, "波兰": 1350, "捷克": 2250, "匈牙利": 500, "罗马尼亚": 350,
    },
}

# 金融产品对比数据
finance_comparison = [
    ["德国", "子弹贷(Balloon Rate)", "3.99-4.50% APR", "~40%", "个人用户，低月供偏好"],
    ["德国", "传统车贷(Standard Loan)", "固定利率", "~25%", "保守型用户"],
    ["德国", "租赁(Leasing)", "月租制", "~25%", "企业/高端用户"],
    ["英国", "PCP(个人合同购买)", "6.9-7.5% APR", "~55%", "个人用户，换车频繁"],
    ["英国", "HP(分期购买)", "固定利率", "~20%", "偏好拥有权的用户"],
    ["英国", "Contract Hire", "月租制", "~15%", "企业用户"],
    ["法国", "LOA(Location avec Option)", "4.50% APR", "~40%", "个人用户，类似PCP"],
    ["法国", "Credit Auto", "固定利率", "~30%", "传统贷款偏好"],
    ["法国", "LLD(Location Longue Duree)", "长期租赁", "~20%", "企业用户"],
    ["荷兰", "Financial Lease", "4.20% APR", "~35%", "个人/企业用户"],
    ["荷兰", "Operational Lease", "全包月租", "~35%", "企业用车主流"],
    ["荷兰", "Private Lease", "个人租赁", "~15%", "个人用户增长快"],
    ["比利时", "Operational Lease", "全包月租", "~40%", "企业用车主流"],
    ["比利时", "Financial Lease", "含尾款", "~25%", "个人/企业用户"],
    ["奥地利", "Ratenkredit(分期贷款)", "4.0-5.5% APR", "~35%", "传统用户"],
    ["奥地利", "Autoleasing", "融资/经营租赁", "~35%", "企业用户"],
    ["瑞士", "Autokredit(传统车贷)", "3.0-4.5% APR", "~40%", "最常见产品"],
    ["瑞士", "Leasing", "融资/经营租赁", "~30%", "企业用户"],
    ["挪威", "融资租赁(Finance Lease)", "5.5-7.0% APR", "30-40%", "增长最快"],
    ["挪威", "传统分期贷款", "固定利率", "35-45%", "银行主导"],
    ["瑞典", "融资租赁(Finance Lease)", "3.5-5.0% APR", "30-40%", "多元化"],
    ["瑞典", "传统分期贷款", "固定利率", "35-45%", "四大行主导"],
    ["丹麦", "融资租赁(Leasing)", "3.0-4.5% APR", ">60%", "租赁文化盛行"],
    ["芬兰", "传统分期贷款", "4.0-5.5% APR", "45-50%", "银行贷款为主"],
    ["意大利", "传统分期贷款", "5.5-7.5% APR", "45%", "4-6年期为主"],
    ["意大利", "PCP(个人合同购买)", "APR", "25%", "年轻群体增长"],
    ["西班牙", "传统分期贷款", "5.0-7.0% APR", "40%", "偏好固定利率"],
    ["西班牙", "PCP/PPV", "APR", "30%", "年轻群体增长快"],
    ["爱尔兰", "PCP(个人合同购买)", "4.0-6.0% APR", "45%", "欧洲PCP渗透率最高"],
    ["澳大利亚", "固定利率贷款", "5.5-7.5% APR", "~40%", "利率锁定"],
    ["澳大利亚", "尾款贷款(Balloon)", "APR", "~20%", "月供低"],
    ["韩国", "固定利率贷款", "4.5-6.5% APR", "~35%", "Hyundai Capital主导"],
    ["新加坡", "银行汽车贷款", "2.5-4.0% APR", "~50%", "利率低，LTV限制"],
    ["泰国", "银行贷款", "3-8% APR", "45-50%", "日系金融主导"],
    ["马来西亚", "Hire Purchase(HP)", "2.8-5.0% APR", "85-90%", "伊斯兰金融发达"],
    ["阿联酋", "传统银行贷款", "2.49-5.49% APR", "45-50%", "审批严格"],
    ["阿联酋", "伊斯兰金融(Murabaha)", "Sharia合规", "25-30%", "穆斯林客群"],
]


# ============================================================
# 2. 样式定义
# ============================================================
HEADER_FONT = Font(name="Microsoft YaHei", bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
HEADER_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)
CELL_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_ALIGN = Alignment(horizontal="left", vertical="center", wrap_text=True)
THIN_BORDER = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9"),
)
GREEN_FILL = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
RED_FILL = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
GREEN_FONT = Font(color="006100")
RED_FONT = Font(color="9C0006")
ALT_ROW_FILL = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")


def style_header_row(ws, row_num, max_col):
    for col in range(1, max_col + 1):
        cell = ws.cell(row=row_num, column=col)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGN
        cell.border = THIN_BORDER


def style_data_rows(ws, start_row, end_row, max_col, left_cols=None):
    if left_cols is None:
        left_cols = set()
    for row in range(start_row, end_row + 1):
        is_alt = (row - start_row) % 2 == 1
        for col in range(1, max_col + 1):
            cell = ws.cell(row=row, column=col)
            cell.border = THIN_BORDER
            if col in left_cols:
                cell.alignment = LEFT_ALIGN
            else:
                cell.alignment = CELL_ALIGN
            if is_alt:
                cell.fill = ALT_ROW_FILL


def auto_width(ws, max_col, min_width=10, max_width=32):
    for col in range(1, max_col + 1):
        max_len = min_width
        letter = get_column_letter(col)
        for row in ws.iter_rows(min_col=col, max_col=col, values_only=False):
            for cell in row:
                if cell.value:
                    val = str(cell.value)
                    length = sum(2 if ord(c) > 0x4E00 else 1 for c in val)
                    if length > max_len:
                        max_len = length
        ws.column_dimensions[letter].width = min(max_len + 2, max_width)


# ============================================================
# 3. 生成工作簿
# ============================================================
wb = Workbook()

# ---------- Sheet 1: 全球横向对比 ----------
ws1 = wb.active
ws1.title = "全球横向对比"
headers1 = [
    "集群", "国家", "人口(万)", "人均GDP($)", "货币",
    "总销量(万辆)", "BEV销量(万辆)", "BEV渗透率(%)",
    "燃油占比(%)", "混动占比(%)", "金融渗透率",
    "基准利率(%)", "新车贷款利率(%)", "坏账率(%)", "监管机构"
]
ws1.append(headers1)
style_header_row(ws1, 1, len(headers1))

for row_data in global_comparison:
    ws1.append(row_data)

last_row = len(global_comparison) + 1

style_data_rows(ws1, 2, last_row, len(headers1), left_cols={1, 2, 15})

# Conditional formatting: BEV penetration col 8
for row in range(2, last_row + 1):
    cell = ws1.cell(row=row, column=8)
    val = cell.value
    if isinstance(val, (int, float)):
        if val >= 30:
            cell.fill = GREEN_FILL
            cell.font = GREEN_FONT
        elif val < 5:
            cell.fill = RED_FILL
            cell.font = RED_FONT

ws1.freeze_panes = "A2"
auto_width(ws1, len(headers1))
ws1.auto_filter.ref = f"A1:{get_column_letter(len(headers1))}{last_row}"


# ---------- Sheet 2-8: 集群详情 ----------
def create_cluster_sheet(wb, cluster_name, countries_data):
    ws = wb.create_sheet(title=cluster_name[:31])
    current_row = 1

    for country_name, cdata in countries_data.items():
        # Country header
        ws.cell(row=current_row, column=1, value=f"=== {country_name} ===")
        ws.cell(row=current_row, column=1).font = Font(bold=True, size=13, color="2F5496")
        ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=6)
        current_row += 1

        # --- 品牌TOP10 ---
        ws.cell(row=current_row, column=1, value="品牌销量TOP 10")
        ws.cell(row=current_row, column=1).font = Font(bold=True, size=11)
        current_row += 1
        for col_idx, h in enumerate(["排名", "品牌", "销量(万辆)"], 1):
            cell = ws.cell(row=current_row, column=col_idx, value=h)
            cell.font = HEADER_FONT
            cell.fill = HEADER_FILL
            cell.alignment = HEADER_ALIGN
            cell.border = THIN_BORDER
        current_row += 1

        for rank, (brand, sales) in enumerate(cdata["品牌TOP10"], 1):
            ws.cell(row=current_row, column=1, value=rank).border = THIN_BORDER
            ws.cell(row=current_row, column=2, value=brand).border = THIN_BORDER
            c = ws.cell(row=current_row, column=3, value=sales)
            c.border = THIN_BORDER
            c.number_format = "#,##0"
            current_row += 1
        current_row += 1

        # --- BEV TOP10 ---
        ws.cell(row=current_row, column=1, value="BEV销量TOP 10")
        ws.cell(row=current_row, column=1).font = Font(bold=True, size=11)
        current_row += 1
        for col_idx, h in enumerate(["排名", "车型", "销量(辆)"], 1):
            cell = ws.cell(row=current_row, column=col_idx, value=h)
            cell.font = HEADER_FONT
            cell.fill = HEADER_FILL
            cell.alignment = HEADER_ALIGN
            cell.border = THIN_BORDER
        current_row += 1

        for rank, (model, sales) in enumerate(cdata["BEV_TOP10"], 1):
            ws.cell(row=current_row, column=1, value=rank).border = THIN_BORDER
            ws.cell(row=current_row, column=2, value=model).border = THIN_BORDER
            c = ws.cell(row=current_row, column=3, value=sales)
            c.border = THIN_BORDER
            c.number_format = "#,##0"
            current_row += 1
        current_row += 1

        # --- 金融产品 ---
        ws.cell(row=current_row, column=1, value="主流金融产品")
        ws.cell(row=current_row, column=1).font = Font(bold=True, size=11)
        current_row += 1
        for col_idx, h in enumerate(["产品类型", "占比", "特点"], 1):
            cell = ws.cell(row=current_row, column=col_idx, value=h)
            cell.font = HEADER_FONT
            cell.fill = HEADER_FILL
            cell.alignment = HEADER_ALIGN
            cell.border = THIN_BORDER
        current_row += 1

        for prod_type, share, feature in cdata["金融产品"]:
            ws.cell(row=current_row, column=1, value=prod_type).border = THIN_BORDER
            ws.cell(row=current_row, column=2, value=share).border = THIN_BORDER
            ws.cell(row=current_row, column=3, value=feature).border = THIN_BORDER
            current_row += 1
        current_row += 1

        # --- 保险 ---
        ws.cell(row=current_row, column=1, value="保险市场")
        ws.cell(row=current_row, column=1).font = Font(bold=True, size=11)
        current_row += 1
        ins = cdata["保险"]
        for key, val in ins.items():
            ws.cell(row=current_row, column=1, value=key).border = THIN_BORDER
            ws.cell(row=current_row, column=1).font = Font(bold=True)
            ws.cell(row=current_row, column=2, value=val).border = THIN_BORDER
            ws.merge_cells(start_row=current_row, start_column=2, end_row=current_row, end_column=6)
            current_row += 1
        current_row += 2

    auto_width(ws, 6)
    ws.freeze_panes = "A2"


for cluster_name, countries in cluster_details.items():
    create_cluster_sheet(wb, cluster_name, countries)


# ---------- Sheet 9: 竞品车型对比 ----------
ws9 = wb.create_sheet(title="竞品车型对比")
all_competitor_countries = sorted(
    set(c for model_data in competitor_vehicles.values() for c in model_data.keys())
)
headers9 = ["车型"] + all_competitor_countries + ["合计"]
ws9.append(headers9)
style_header_row(ws9, 1, len(headers9))

for model_name, country_sales in competitor_vehicles.items():
    row_data = [model_name]
    total = 0
    for c in all_competitor_countries:
        val = country_sales.get(c, None)
        row_data.append(val if val else None)
        if val:
            total += val
    row_data.append(total)
    ws9.append(row_data)

last_row9 = len(competitor_vehicles) + 1
for row in range(2, last_row9 + 1):
    for col in range(2, len(headers9) + 1):
        cell = ws9.cell(row=row, column=col)
        if cell.value and isinstance(cell.value, (int, float)):
            cell.number_format = "#,##0"

style_data_rows(ws9, 2, last_row9, len(headers9), left_cols={1})
ws9.freeze_panes = "B2"
auto_width(ws9, len(headers9))
ws9.auto_filter.ref = f"A1:{get_column_letter(len(headers9))}{last_row9}"


# ---------- Sheet 10: 金融产品对比 ----------
ws10 = wb.create_sheet(title="金融产品对比")
headers10 = ["国家", "产品类型", "利率/特点", "占比", "适用客群"]
ws10.append(headers10)
style_header_row(ws10, 1, len(headers10))

for row_data in finance_comparison:
    ws10.append(row_data)

last_row10 = len(finance_comparison) + 1
style_data_rows(ws10, 2, last_row10, len(headers10), left_cols={1, 2, 3, 5})
ws10.freeze_panes = "A2"
auto_width(ws10, len(headers10))
ws10.auto_filter.ref = f"A1:{get_column_letter(len(headers10))}{last_row10}"


# ============================================================
# 4. 保存
# ============================================================
output_path = "/Users/zhouzhou/output/auto_finance_global.xlsx"
wb.save(output_path)
print(f"Excel report saved to: {output_path}")
print(f"Sheets: {wb.sheetnames}")
