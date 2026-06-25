#!/usr/bin/env python3
"""Generate all HTML dashboard files for Auto Finance Global. V1 Requirements."""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(__file__))

from country_data import DATA, COUNTRIES
from html_template import (
    page_header, page_footer, cards_html, table_html,
    charts_row, pie_chart, bar_chart, bar_chart_small, channel_chart,
    inline_bar_cell, bank_card, product_tag, get_product_category,
    source_html, source_summary_html, CSS, CHART_SCRIPT
)
import datapoint_sources as DPS
try:
    import uk_showcase           # UK uses a bespoke redesigned page integrated into the global grid
except Exception:
    uk_showcase = None
# verified-value overlay lives in the verification repo's scripts/
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "auto_finance_dashboard_verification", "scripts"))
try:
    from apply_sources import apply_overlay
except Exception:
    def apply_overlay(d, en, **k):  # graceful no-op if module unavailable
        return 0

# ── Source Loading from Verification Results ──
VERIFY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "auto_finance_dashboard_verification", "verify_results")

def load_country_sources(country_en):
    """Load verification sources for a country from verify_results JSONs.
    Returns a dict mapping field_name -> source_data for the best available source.
    Handles multiple output formats from different agents.
    """
    sources = {}
    patterns = [
        os.path.join(VERIFY_DIR, f"{country_en}_round_converge*.json"),
        os.path.join(VERIFY_DIR, f"{country_en}_round*.json"),
    ]
    for pattern in patterns:
        for fp in sorted(glob.glob(pattern)):
            try:
                with open(fp, 'r', encoding='utf-8') as f:
                    data = json.load(f)
            except:
                continue
            for field_name, field_data in data.get('fields', {}).items():
                if not isinstance(field_data, dict):
                    continue
                # Try multiple source formats
                url = ''
                name = ''
                quote = ''

                # Format 1: source.url (nested dict)
                source = field_data.get('source', {})
                if isinstance(source, dict):
                    url = source.get('url', '')
                    name = source.get('name', '')
                    quote = source.get('exact_quote', '')

                # Format 2: source_url (flat key)
                if not url:
                    url = field_data.get('source_url', '')
                    name = field_data.get('source_name', name)
                    quote = field_data.get('exact_quote', quote)

                # Format 3: Extract URL from notes text
                if not url:
                    notes = field_data.get('notes', '') or field_data.get('note', '')
                    if isinstance(notes, str):
                        import re
                        urls = re.findall(r'https?://[^\s,)]+', notes)
                        if urls:
                            url = urls[0]
                            name = name or 'Source (from notes)'

                if url and url.startswith('http') and 'N/A' not in url:
                    sources[field_name] = {'url': url, 'name': name, 'exact_quote': quote}
    return sources

# Manual source overrides for well-known data points
MANUAL_SOURCES = {
    "germany": {
        "population": {"url": "https://de.wikipedia.org/wiki/Deutschland", "name": "Wikipedia"},
        "gdp_per_capita": {"url": "https://de.wikipedia.org/wiki/Wirtschaft_Deutschlands", "name": "Wikipedia"},
        "bench_rate": {"url": "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html", "name": "ECB"},
    },
    "united_kingdom": {
        "total_sales": {"url": "https://www.smmt.co.uk/industry-news/", "name": "SMMT"},
        "bench_rate": {"url": "https://www.bankofengland.co.uk/monetary-policy/the-interest-rate-bank-rate", "name": "BoE"},
    },
    "australia": {
        "total_sales": {"url": "https://www.fcai.com.au/", "name": "FCAI"},
        "bench_rate": {"url": "https://www.rba.gov.au/statistics/cash-rate/", "name": "RBA"},
    },
}

# OEM captive finance keywords to exclude
OEM_KEYWORDS = [
    "financial services", "finance company", "tfs", "bmw fs", "bmw financial",
    "mercedes-benz", "vwfs", "volkswagen financial", "ford credit", "hyundai capital",
    "kia finance", "volvo fs", "volvo financial", "stellantis", "rci bank",
    "toyota finance", "nissan financial", "mazda finance", "porsche financial",
    "oem captive", "captive", "mobilize", "banque stellantis",
]

def is_oem_bank(name):
    """Check if a bank is OEM captive finance."""
    lower = name.lower()
    return any(kw in lower for kw in OEM_KEYWORDS)

# Bank domain mapping for logos
BANK_DOMAINS = {
    "VW Financial Services": "vwfs.com", "VWFS": "vwfs.com",
    "BMW Financial Services": "bmw.com", "BMW FS": "bmw.com",
    "Mercedes-Benz Bank": "mercedes-benz.com", "Mercedes-Benz Financial Services": "mercedes-benz.com",
    "Deutsche Bank": "deutsche-bank.de", "Commerzbank": "commerzbank.de",
    "Santander": "santander.com", "Santander Consumer Finance": "santanderconsumer.es",
    "BNP Paribas": "bnpparibas.com", "BNP": "bnpparibas.com",
    "Société Générale": "societegenerale.com", "Societe Generale": "societegenerale.com",
    "Credit Agricole": "credit-agricole.com", "Crédit Agricole": "credit-agricole.com",
    "Emirates NBD": "emiratesnbd.com", "DIB": "dib.ae",
    "ADIB": "adib.com", "FAB": "bankfab.com",
    "ADCB": "adcb.com", "Mashreq": "mashreqbank.com",
    "Toyota Finance": "toyota.com", "TFS": "toyota.com",
    "Ford Credit": "ford.com", "Hyundai Capital": "hyundai.com",
    "Kia Finance": "kia.com", "Volvo Financial Services": "volvocars.com",
    "Stellantis Financial Services": "stellantis.com",
    "RCI Bank": "rcibank.com", "Renault": "renault.fr",
    "Black Horse": "blackhorse.co.uk", "Lloyds": "lloydsbank.com",
    "Close Brothers": "closebrothers.com",
    "ING": "ing.com", "KBC": "kbc.com", "Rabobank": "rabobank.com",
    "Nordea": "nordea.com", "Danske Bank": "danskebank.com",
    "SEB": "seb.se", "Swedbank": "swedbank.com",
    "Handelsbanken": "handelsbanken.com",
    "DNB": "dnb.no", "SpareBank 1": "sparebank1.no",
    "Raiffeisen": "raiffeisen.at", "Erste Bank": "erstebank.at",
    "OTP Bank": "otpbank.hu", "UniCredit": "unicreditgroup.eu",
    "Intesa Sanpaolo": "intesasanpaolo.com",
    "Caixa Geral": "cgd.pt", "Bankinter": "bankinter.com",
    "BBVA": "bbva.com", "Sabadell": "bancsabadell.com",
    "BDO": "bdo.com.ph", "BPI": "bpi.com.ph",
    "Maybank": "maybank.com", "CIMB": "cimb.com",
    "Public Bank": "publicbank.com.my",
    "BCA": "bca.co.id", "Mandiri": "bankmandiri.co.id",
    "Krungsri": "krungsri.com", "SCB": "scb.co.th",
    "TISCO": "tisco.co.th",
    "DBS": "dbs.com", "UOB": "uob.com.sg", "OCBC": "ocbc.com",
    "HSBC": "hsbc.com", "Hang Seng": "hangseng.com",
    "Hapoalim": "poalim.co.il", "Leumi": "leumi.co.il",
    "BCEL": "bcel.la", "ACLEDA": "acledabank.com.kh",
    "KBZ": "kbzbank.com",
}

OUT = os.path.join(os.path.dirname(__file__), "countries")
GLOBAL_OUT = os.path.join(os.path.dirname(__file__), "auto_finance_global.html")
os.makedirs(OUT, exist_ok=True)

def fmt_num(n):
    if isinstance(n, str): return n
    if n >= 10000: return f"{n:,}"
    if n >= 1000: return f"{n:,}"
    return str(n)

# ── Financial Product Standardization ──
PRODUCT_MAP = {
    # Financial Leasing (PCP) - 融资租赁，期末可选退还/购买/续租
    "pcp": "Financial Leasing (PCP)",
    "personal contract purchase": "Financial Leasing (PCP)",
    "3-wege": "Financial Leasing (PCP)",
    "3-wege-finanzierung": "Financial Leasing (PCP)",
    "loa": "Financial Leasing (PCP)",
    "location avec option d'achat": "Financial Leasing (PCP)",
    "hire purchase": "Financial Leasing (PCP)",
    "hp": "Financial Leasing (PCP)",
    "huurkoop": "Financial Leasing (PCP)",
    "ford options": "Financial Leasing (PCP)",
    "bmw select": "Financial Leasing (PCP)",
    "agility": "Financial Leasing (PCP)",
    "toyota easy": "Financial Leasing (PCP)",
    "solutions pcp": "Financial Leasing (PCP)",
    "maxirata": "Financial Leasing (PCP)",
    "valore protetto": "Financial Leasing (PCP)",

    # Balloon Loan - 气球贷/子弹贷，低月供+大额尾款
    "balloon": "Balloon Loan",
    "ballon": "Balloon Loan",
    "ballonfinanzierung": "Balloon Loan",
    "balloon rate loan": "Balloon Loan",
    "子弹贷": "Balloon Loan",
    "气球贷": "Balloon Loan",
    "尾款贷": "Balloon Loan",

    # Operational Leasing / Private Lease
    "leasing": "Operational Leasing",
    "privatleasing": "Operational Leasing",
    "private lease": "Operational Leasing",
    "private leasing": "Operational Leasing",
    "personal lease": "Operational Leasing",
    "personal leasing": "Operational Leasing",
    "pch": "Operational Leasing",
    "personal contract hire": "Operational Leasing",
    "lld": "Operational Leasing",
    "location longue duree": "Operational Leasing",
    "nlt": "Operational Leasing",
    "noleggio a lungo termine": "Operational Leasing",
    "renting": "Operational Leasing",
    "operational lease": "Operational Leasing",
    "operating lease": "Operational Leasing",
    "kilometerleasing": "Operational Leasing",
    "firmenleasing": "Operational Leasing",
    "business leasing": "Operational Leasing",
    "business contract hire": "Operational Leasing",
    "리스": "Operational Leasing",
    "care by volvo": "Operational Leasing",
    "kinto one": "Operational Leasing",
    "drive-on lease": "Operational Leasing",
    "novated lease": "Operational Leasing",
    "chattel mortgage": "Standard Loan",
    "finance lease": "Operational Leasing",

    # Standard Loan / Installment
    "loan": "Standard Loan",
    "standard loan": "Standard Loan",
    "standard car loan": "Standard Loan",
    "fixed rate loan": "Standard Loan",
    "variable rate loan": "Standard Loan",
    "ratenkredit": "Standard Loan",
    "kredit": "Standard Loan",
    "rat finanzierung": "Standard Loan",
    "ratenfinanzierung": "Standard Loan",
    "klassische finanzierung": "Standard Loan",
    "finanzierung": "Standard Loan",
    "credit auto": "Standard Loan",
    "credit classique": "Standard Loan",
    "credito": "Standard Loan",
    "credito al consumo": "Standard Loan",
    "prestito": "Standard Loan",
    "instalment": "Standard Loan",
    "installment": "Standard Loan",
    "gfv": "Standard Loan",
    "guaranteed future value": "Standard Loan",
    "hire purchase-i": "Standard Loan",
    "auto-i": "Standard Loan",
    "murabaha": "Islamic Finance",
    "ijarah": "Islamic Finance",
    "aitab": "Islamic Finance",
    "tawarruq": "Islamic Finance",
}

def normalize_product(name):
    """Normalize a local product name to standard category."""
    if not name:
        return "Other"
    lower = name.lower().strip()
    # Direct match
    for key, standard in PRODUCT_MAP.items():
        if key in lower:
            return standard
    # Fuzzy match
    if any(k in lower for k in ["leasing", "lease", "lizing"]):
        if any(k in lower for k in ["private", "personal", "privat", "pch"]):
            return "Operational Leasing"
        if any(k in lower for k in ["business", "firmen", "commercial", "fleet"]):
            return "Operational Leasing"
        return "Operational Leasing"
    if any(k in lower for k in ["loan", "kredit", "credit", "credito", "prêt", "pret", "lån", "laina"]):
        return "Standard Loan"
    if any(k in lower for k in ["balloon", "ballon"]):
        return "Balloon Loan"
    if any(k in lower for k in ["pcp", "3-wege", "hire purchase", "agility"]):
        return "Financial Leasing (PCP)"
    return "Other"

def gen_country_page(en, d):
    charts_js = ""
    # Load verification sources for this country
    v_sources = load_country_sources(en)
    # Merge with manual overrides
    sources = dict(MANUAL_SOURCES.get(en, {}))
    sources.update(v_sources)
    # Datapoint-level source records (verified/estimate/unverifiable/pending)
    dps = DPS.load_datapoint_sources(en)

    # ── Section 1: Country Overview (Req #1: add CN Brand BEV Sales) ──
    cards = []
    cards.append(("人口", d.get("population","N/A"), "blue"))
    cards.append(("人均GDP", d.get("gdp_per_capita","N/A"), "green"))
    gdp_tag = "tag-eu" if d.get("eu_member") else "tag-noneu"
    eu_text = "EU Member" if d.get("eu_member") else "Non-EU"
    cards.append(("EU Status", f'<span class="tag {gdp_tag}">{eu_text}</span>', ""))
    cards.append(("货币", d.get("currency","N/A"), ""))
    ts = d.get("total_sales",0)
    bs = d.get("bev_sales",0)
    bp = d.get("bev_pen",0)
    cn = d.get("cn_sales",0)
    cn_bev = d.get("cn_bev_sales", 0)
    cards.append(("Total Sales", fmt_num(ts), "blue"))
    cards.append(("BEV Sales", fmt_num(bs), "green"))
    cards.append(("BEV Penetration", f"{bp}%", "purple"))
    cards.append(("Chinese Brand Sales", fmt_num(cn), "yellow"))
    cards.append(("Chinese Brand BEV Sales", fmt_num(cn_bev), "red"))
    # Build cards with source annotations
    cards_html_parts = '<div class="cards">'
    card_dp_map = {
        "人口": "population", "人均GDP": "gdp_per_capita",
        "Total Sales": "total_sales", "BEV Sales": "bev_sales",
        "BEV Penetration": "bev_pen", "Chinese Brand Sales": "cn_sales",
        "Chinese Brand BEV Sales": "cn_bev_sales",
    }
    for label, value, cls in cards:
        dp_id = card_dp_map.get(label)
        src_html = DPS.dp_source_inline(dps.get(dp_id)) if dp_id else ''
        cards_html_parts += f'<div class="card"><div class="label">{label}</div><div class="value {cls}">{value}</div>{src_html}</div>'
    cards_html_parts += '</div>'
    cards_section = f'<h2>1. Country Overview</h2>{cards_html_parts}'

    # ── Section 2: Energy Mix & Channel Mix (Req #2) ──
    energy = d.get("energy", {})
    channels = d.get("channels", {})
    energy_section = '<h2>2. Energy Mix & Channel Mix</h2>'
    if energy or channels:
        energy_section += '<div class="chart-row" style="grid-template-columns:1fr 1fr">'
        if energy:
            eid = "energy_mix"
            energy_section += f'<div class="chart-box"><h3>Energy Mix</h3><div style="height:280px"><canvas id="{eid}"></canvas></div>{source_html(sources.get("energy"))}{DPS.companion_list(DPS.collect_dict_records(dps, "energy", energy["labels"], energy["data"]))}</div>'
            charts_js += pie_chart(eid, energy["labels"], energy["data"], energy["colors"])
        if channels:
            cid = "channel_mix"
            energy_section += f'<div class="chart-box"><h3>Channel Mix</h3><div style="height:280px"><canvas id="{cid}"></canvas></div>{source_html(sources.get("channels"))}{DPS.companion_list(DPS.collect_dict_records(dps, "channels", channels.get("labels", list(channels.keys())), channels.get("data", list(channels.values()))))}</div>'
            # Handle both dict formats: {labels,data,colors} or flat dict
            if "labels" in channels:
                ch_labels = channels["labels"]
                ch_data = channels["data"]
                ch_colors = channels.get("colors", ["#3b82f6","#22c55e","#eab308","#8b5cf6","#ef4444"][:len(ch_labels)])
            else:
                ch_labels = list(channels.keys())
                ch_data = list(channels.values())
                ch_colors = ["#3b82f6","#22c55e","#eab308","#8b5cf6","#ef4444"][:len(ch_labels)]
            charts_js += channel_chart(cid, ch_labels, ch_data, ch_colors)
        energy_section += '</div>'

    # ── Section 3: Brand Landscape (Req #3: add CN Brand BEV chart) ──
    brands = d.get("brands_top10", [])
    bev = d.get("bev_top10", [])
    cn = d.get("cn_top5", [])
    cn_bev_top = d.get("cn_bev_top5", [])

    charts_html = '<h2>3. Brand Landscape</h2><div class="chart-row">'
    if brands:
        bid = "brand_top10"
        charts_html += f'<div class="chart-box"><h3>Top 10 Auto Brands</h3><div style="height:320px"><canvas id="{bid}"></canvas></div>{source_html(sources.get("brands_top10"))}{DPS.companion_list(DPS.collect_list_records(dps, "brands_top10", brands[:10]), fmt=fmt_num)}</div>'
        labels = [b[0] for b in brands[:10]][::-1]
        data = [b[1] for b in brands[:10]][::-1]
        charts_js += bar_chart(bid, labels, data, "#3b82f6")
    if bev:
        cid = "bev_top10"
        charts_html += f'<div class="chart-box"><h3>Top 10 BEV Models</h3><div style="height:320px"><canvas id="{cid}"></canvas></div>{source_html(sources.get("bev_top10"))}{DPS.companion_list(DPS.collect_list_records(dps, "bev_top10", bev[:10]), fmt=fmt_num)}</div>'
        labels = [b[0] for b in bev[:10]][::-1]
        data = [b[1] for b in bev[:10]][::-1]
        charts_js += bar_chart(cid, labels, data, "#8b5cf6")
    if cn:
        did = "cn_top5"
        charts_html += f'<div class="chart-box"><h3>Top 5 Chinese Brands</h3><div style="height:280px"><canvas id="{did}"></canvas></div>{source_html(sources.get("cn_top5"))}{DPS.companion_list(DPS.collect_list_records(dps, "cn_top5", cn[:5]), fmt=fmt_num)}</div>'
        labels = [b[0] for b in cn[:5]][::-1]
        data = [b[1] for b in cn[:5]][::-1]
        charts_js += bar_chart(did, labels, data, "#22c55e")
    if cn_bev_top:
        eid = "cn_bev_top5"
        charts_html += f'<div class="chart-box"><h3>CN Brand BEV Sales</h3><div style="height:280px"><canvas id="{eid}"></canvas></div>{source_html(sources.get("cn_bev_top5"))}{DPS.companion_list(DPS.collect_list_records(dps, "cn_bev_top5", cn_bev_top[:5]), fmt=fmt_num)}</div>'
        labels = [b[0] for b in cn_bev_top[:5]][::-1]
        data = [b[1] for b in cn_bev_top[:5]][::-1]
        charts_js += bar_chart(eid, labels, data, "#ef4444")
    charts_html += '</div>'

    # ── Section 4: Competitor Model Sales (Req #4: sort + index + bar) ──
    comps = d.get("competitors", [])
    comp_section = ""
    if comps:
        # Sort by sales descending (handle string/N/A values)
        def sort_key(c):
            v = c[1]
            if isinstance(v, (int, float)): return v
            return 0
        sorted_comps = sorted(comps, key=sort_key, reverse=True)
        max_val = max((sort_key(c) for c in sorted_comps), default=1) or 1

        comp_rows = []
        for i, c in enumerate(sorted_comps, 1):
            name = c[0]
            val = c[1]
            val_str = fmt_num(val) if isinstance(val, (int, float)) else str(val)
            # Inline bar visualization
            if isinstance(val, (int, float)) and val > 0:
                bar_html = f'{val_str} <span class="inline-bar" style="width:{val/max_val*100:.0f}%"></span>'
            else:
                bar_html = val_str
            comp_rows.append((str(i), name, bar_html))

        _cl = DPS.by_label(dps, "competitors")
        comp_rows_src = [tuple(list(r) + [DPS.cell_source(_cl.get(str(r[1])))]) for r in comp_rows]
        comp_section = f'<h2>4. Competitor Model Sales</h2>{table_html(["#", "Model", "Sales", "来源"], comp_rows_src)}'

        # Also add a small bar chart
        valid_comps = [(c[0], c[1]) for c in sorted_comps if isinstance(c[1], (int, float)) and c[1] > 0]
        if valid_comps:
            ccid = "comp_chart"
            comp_section += f'<div class="chart-box" style="max-width:800px;margin:16px auto"><div style="height:{max(300, len(valid_comps)*22)}px"><canvas id="{ccid}"></canvas></div></div>'
            labels = [c[0] for c in valid_comps][::-1]
            data = [c[1] for c in valid_comps][::-1]
            charts_js += bar_chart_small(ccid, labels, data, "#6366f1")

    # ── Section 5: Auto Finance & Insurance (Reqs #5-8, #11) ──
    fin_section = '<h2>5. Auto Finance & Insurance</h2>'

    # Market Overview (left) + Finance Channels (right) -- Req #5: removed Regulator from here
    fin_section += '<div class="grid-2">'
    fin_section += f"""<div class="section"><h3>Market Overview</h3>
    <table><tr><td><strong>Benchmark Rate</strong></td><td>{d.get("bench_rate","N/A")}{DPS.dp_source_inline(dps.get("bench_rate"))}</td></tr>
    <tr><td><strong>Avg Loan Rate</strong></td><td>{d.get("loan_rate","N/A")}{DPS.dp_source_inline(dps.get("loan_rate"))}</td></tr>
    <tr><td><strong>NPL Rate</strong></td><td>{d.get("npd","N/A")}{DPS.dp_source_inline(dps.get("npd"))}</td></tr>
    <tr><td><strong>Finance Penetration</strong></td><td>{d.get("fin_pen","N/A")}{DPS.dp_source_inline(dps.get("fin_pen"))}</td></tr></table></div>"""

    # Req #6: Finance Channels
    fin_ch = d.get("fin_channels", "")
    if fin_ch:
        fin_section += f'<div class="section"><h3>Finance Channels</h3><p>{fin_ch}</p></div>'
    else:
        fin_section += '<div class="section"><h3>Finance Channels</h3><p>N/A</p></div>'
    fin_section += '</div>'

    # Top banks - metro card style with logos (excluding OEM captive)
    banks = d.get("top_banks", [])
    if banks:
        fin_section += '<h3>Top Banks / Financial Institutions</h3>' + source_html(sources.get('top_banks'))
        fin_section += '<div class="bank-logo-row">'
        for b in banks:
            if isinstance(b, (list, tuple)) and len(b) >= 2:
                if is_oem_bank(b[0]):
                    continue
                name = b[0]
                share = b[1] if len(b) > 1 else ""
                domain = BANK_DOMAINS.get(name, "")
                fin_section += bank_card(name, share, domain)
        fin_section += '</div>'
        # Filtered table (no OEM) — with per-row source column
        bank_rows = [b for b in banks if isinstance(b, (list,tuple)) and not is_oem_bank(b[0])]
        if bank_rows:
            _bl = DPS.by_label(dps, "top_banks")
            bank_rows_src = [list(b) + [DPS.cell_source(_bl.get(str(b[0])))] for b in bank_rows]
            fin_section += table_html(["Institution","Market Share","License","OEM Partners","来源"], bank_rows_src)

    # Req #7: Financial Products - metro tag style
    prods = d.get("fin_products", [])
    if prods:
        fin_section += '<h3>Financial Products</h3>' + source_html(sources.get('fin_products'))
        # Product tags visualization
        fin_section += '<div style="margin:12px 0">'
        for p in prods:
            if isinstance(p, (list, tuple)) and len(p) >= 1:
                pname = p[0]
                cat = get_product_category(pname)
                share = p[2] if len(p) >= 3 else ""
                fin_section += product_tag(f"{pname} {share}", cat)
        fin_section += '</div>'
        # Also keep table for details (with per-row source column)
        _pl = DPS.by_label(dps, "fin_products")
        prods_src = [list(p) + [DPS.cell_source(_pl.get(str(p[0])))] for p in prods]
        if len(prods) > 0 and len(prods[0]) == 4:
            fin_section += table_html(["Product","Features","Share","Details","来源"], prods_src)
        else:
            fin_section += table_html(["Product","Features","Share","来源"], prods_src)

    # Req #8: Insurance consolidated - Channels then Products with features
    ins_ch = d.get("insurance_channels", "")
    ins_players = d.get("insurance_players", "")
    if ins_players or ins_ch:
        fin_section += '<h3>Insurance Market</h3>' + source_html(sources.get('insurance_players'))
        if ins_players:
            fin_section += f'<p><strong>Top Insurers:</strong> {ins_players}</p>'
        if ins_ch:
            fin_section += f'<p><strong>Channels:</strong> {ins_ch}</p>'

    ins = d.get("insurance_products", [])
    if ins:
        fin_section += '<h3>Insurance Products</h3>' + source_html(sources.get('insurance_products'))
        # Insurance product tags
        fin_section += '<div style="margin:12px 0">'
        for p in ins:
            if isinstance(p, (list, tuple)) and len(p) >= 1:
                pname = p[0]
                share = p[-1]
                fin_section += product_tag(f"{pname} {share}", "op-lease")
        fin_section += '</div>'
        _il = DPS.by_label(dps, "insurance_products")
        ins_src = [list(p) + [DPS.cell_source(_il.get(str(p[0])))] for p in ins]
        if len(ins) > 0 and len(ins[0]) == 3:
            fin_section += table_html(["Product","Features","Share","来源"], ins_src)
        else:
            fin_section += table_html(["Product","Share","来源"], ins_src)

    # Req #11: Regulator moved to last (with institution + scope + license)
    regulator = d.get("regulator", "N/A")
    fin_section += '<h3>Regulator</h3>' + source_html(sources.get('regulator'))
    if isinstance(regulator, list) and len(regulator) > 0:
        _rl = DPS.by_label(dps, "regulator")
        reg_src = [list(r) + [DPS.cell_source(_rl.get(str(r[0])))] for r in regulator]
        fin_section += table_html(["Institution","Scope","License","来源"], reg_src)
    else:
        fin_section += f'<p>{regulator}</p>'

    # ── Section 6: Peer Benchmarking (Req #9: by product type, horizontal comparison) ──
    bench_section = '<h2>6. Peer Benchmarking</h2>'

    # Req #9: Compare by financial product type - Tesla vs VW as two columns
    bench_prods = d.get("bench_products", {})
    VALID_BENCH_KEYS = {"leasing", "pcp", "loan"}
    if bench_prods:
        for ptype, pdata in bench_prods.items():
            if ptype not in VALID_BENCH_KEYS:
                continue
            if isinstance(pdata, dict):
                ptype_label = ptype.replace("_", " ").title()
                bench_section += f'<h3>{ptype_label} (48个月 / 10,000km)</h3>'
                rows = []
                # Price (only if explicit price field exists)
                if "tesla_price" in pdata:
                    rows.append(("车价", pdata.get("tesla_price","N/A"), pdata.get("vw_price","N/A")))
                # Interest Rate
                if "tesla_rate" in pdata:
                    rows.append(("利率/APR", pdata.get("tesla_rate","N/A"), pdata.get("vw_rate","N/A")))
                # Monthly Payment
                if "tesla_monthly" in pdata:
                    rows.append(("月供", pdata.get("tesla_monthly","N/A"), pdata.get("vw_monthly","N/A")))
                elif "tesla" in pdata:
                    rows.append(("月供", pdata.get("tesla","N/A"), pdata.get("vw","N/A")))
                # Total Cost
                if "tesla_total" in pdata:
                    rows.append(("总成本(4年)", pdata.get("tesla_total","N/A"), pdata.get("vw_total","N/A")))
                # Down Payment
                if "tesla_down" in pdata:
                    rows.append(("首付", pdata.get("tesla_down","N/A"), pdata.get("vw_down","N/A")))
                if rows:
                    bench_section += table_html(["对比项","Tesla Model 3 RWD","VW ID.7"], rows)

    # Fallback: original benchmark if no product-type data
    t3 = d.get("tesla3_bench", {})
    i7 = d.get("id7_bench", {})
    if not bench_prods and (t3 or i7):
        bench_rows = []
        for k, label in [("price","车价"),("monthly_leasing","月供(48期)"),("down","首付比例"),("residual","残值率"),("insurance","保险(年)")]:
            v1 = t3.get(k,"N/A") if t3 else "N/A"
            v2 = i7.get(k,"N/A") if i7 else "N/A"
            bench_rows.append((label, v1, v2))
        bench_section += '<h3>Tesla Model 3 RWD vs VW ID.7 (48个月 / 10,000km)</h3>'
        bench_section += table_html(["对比项","Tesla Model 3 RWD","VW ID.7"], bench_rows)

    # Req #10: TOP 10 OEM Finance with expanded products
    oem = d.get("oem_finance", [])
    if oem:
        bench_section += '<h3>TOP 10 OEM Finance Partnerships</h3>' + source_html(sources.get('oem_finance'))
        _ol = DPS.by_label(dps, "oem_finance")
        oem_src = [list(o) + [DPS.cell_source(_ol.get(str(o[0])))] for o in oem]
        if len(oem) > 0 and len(oem[0]) == 6:
            bench_section += table_html(["OEM","Finance Partner","Coverage","Products","Market Share","Details","来源"], oem_src)
        else:
            bench_section += table_html(["OEM","Finance Partner","Coverage","Products","Market Share","来源"], oem_src)

    # Assemble page
    title = f"{d.get('name_en', en.title())}"
    subtitle = f"Auto Finance Global Dashboard | Sales: 2025 Full Year | Finance: 2025-2026"
    html = page_header(title, subtitle, "../auto_finance_global.html")
    html += cards_section
    html += energy_section
    html += charts_html
    html += comp_section
    html += fin_section
    html += bench_section
    # Source summary
    if sources:
        source_links = []
        for field, sdata in sources.items():
            if isinstance(sdata, dict) and sdata.get('url'):
                name = sdata.get('name', field)
                url = sdata['url']
                source_links.append((name, url))
        if source_links:
            html += '<h2>Data Sources</h2>'
            html += source_summary_html(source_links)
    html += page_footer()
    # Inject chart JS
    html = html.replace("</body>", f"<script>\n{charts_js}\n</script>\n</body>")
    return html

FLAGS = {
    "germany": "🇩🇪", "united_kingdom": "🇬🇧", "france": "🇫🇷", "netherlands": "🇳🇱",
    "belgium": "🇧🇪", "luxembourg": "🇱🇺", "austria": "🇦🇹", "switzerland": "🇨🇭",
    "italy": "🇮🇹", "spain": "🇪🇸", "portugal": "🇵🇹", "ireland": "🇮🇪",
    "norway": "🇳🇴", "sweden": "🇸🇪", "denmark": "🇩🇰", "finland": "🇫🇮",
    "poland": "🇵🇱", "czechia": "🇨🇿", "hungary": "🇭🇺", "romania": "🇷🇴",
    "australia": "🇦🇺", "new_zealand": "🇳🇿", "south_korea": "🇰🇷", "singapore": "🇸🇬",
    "hong_kong": "🇭🇰", "israel": "🇮🇱", "philippines": "🇵🇭", "malaysia": "🇲🇾",
    "thailand": "🇹🇭", "indonesia": "🇮🇩", "uae": "🇦🇪", "laos": "🇱🇦",
    "myanmar": "🇲🇲", "cambodia": "🇰🇭",
}

def gen_global():
    """Generate the global overview page."""
    title = "Auto Finance Global Dashboard"
    subtitle = f"{len(DATA)} Countries | Sales Data: 2025 Full Year | Finance Data: 2025-2026"
    html = page_header(title, subtitle)
    html += '<h2>Country Overview</h2><div class="country-grid">'
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        ts = d.get("total_sales",0)
        bs = d.get("bev_sales",0)
        bp = d.get("bev_pen",0)
        cn_s = d.get("cn_sales",0)
        cn_bev = d.get("cn_bev_sales",0)
        flag = FLAGS.get(en, "")
        eu_tag = '<span class="tag tag-eu">EU</span>' if d.get("eu_member") else '<span class="tag tag-noneu">Non-EU</span>'
        _cls = "country-card uk-new" if en == "united_kingdom" else "country-card"
        _badge = '<span class="new-badge">★ 新版样板</span>' if en == "united_kingdom" else ''
        html += f'''<div class="{_cls}">
<h3>{flag} <a href="countries/{en}.html">{d.get("name_en",en)}</a> {eu_tag}{_badge}</h3>
<div class="stats">
<div><div class="label">Population</div><div class="val">{d.get("population","N/A")}</div></div>
<div><div class="label">GDP/Capita</div><div class="val">{d.get("gdp_per_capita","N/A")}</div></div>
<div><div class="label">Total Sales</div><div class="val">{fmt_num(ts)}</div></div>
<div><div class="label">BEV Sales</div><div class="val">{fmt_num(bs)}</div></div>
<div><div class="label">BEV Pen.</div><div class="val">{bp}%</div></div>
<div><div class="label">CN Brands</div><div class="val">{fmt_num(cn_s)}</div></div>
<div><div class="label">CN BEV</div><div class="val">{fmt_num(cn_bev)}</div></div>
</div></div>'''
    html += '</div>'
    charts_js = ""

    # ── Helper: parse percentage string to float ──
    def parse_pct(v):
        if isinstance(v, (int, float)): return v
        if isinstance(v, str):
            import re
            nums = re.findall(r"[\d.]+", v)
            if nums:
                try: return float(nums[0])
                except ValueError: pass
        return 0

    # ── Auto Finance Cross-Country Comparison ──
    html += '<h2>Auto Finance Cross-Country Comparison</h2>'

    # Chart 1: Base Rate comparison
    rate_data = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        rate = parse_pct(d.get("bench_rate", 0))
        if rate > 0:
            rate_data.append((d.get("name_en", en.title()), rate))
    if rate_data:
        rate_sorted = sorted(rate_data, key=lambda x: x[1], reverse=True)
        html += '<div class="grid-2">'
        html += '<div class="chart-box"><h3>Central Bank Base Rate (%)</h3><div style="height:500px"><canvas id="global_base_rate"></canvas></div></div>'
        charts_js += bar_chart("global_base_rate", [r[0] for r in rate_sorted][::-1], [r[1] for r in rate_sorted][::-1], "#ef4444")

    # Chart 2: Finance Penetration comparison
    fp_data = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        fp = parse_pct(d.get("fin_pen", 0))
        if fp > 0:
            fp_data.append((d.get("name_en", en.title()), fp))
    if fp_data:
        fp_sorted = sorted(fp_data, key=lambda x: x[1], reverse=True)
        html += '<div class="chart-box"><h3>Finance Penetration (%)</h3><div style="height:500px"><canvas id="global_fin_pen2"></canvas></div></div>'
        charts_js += bar_chart("global_fin_pen2", [r[0] for r in fp_sorted][::-1], [r[1] for r in fp_sorted][::-1], "#8b5cf6")
        html += '</div>'

    # Chart 3: NPL Rate comparison (side by side with loan rate)
    html += '<div class="grid-2">'
    npl_data = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        npl = parse_pct(d.get("npd", 0))
        if npl > 0:
            npl_data.append((d.get("name_en", en.title()), npl))
    if npl_data:
        npl_sorted = sorted(npl_data, key=lambda x: x[1], reverse=True)
        html += '<div class="chart-box"><h3>NPL Rate (%)</h3><div style="height:400px"><canvas id="global_npl"></canvas></div></div>'
        charts_js += bar_chart("global_npl", [r[0] for r in npl_sorted][::-1], [r[1] for r in npl_sorted][::-1], "#f59e0b")

    # Chart 4: Loan Rate range comparison
    loan_data = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        lr = d.get("loan_rate", "N/A")
        if lr and lr != "N/A":
            low = parse_pct(lr.split("-")[0] if "-" in str(lr) else lr)
            loan_data.append((d.get("name_en", en.title()), low))
    if loan_data:
        loan_sorted = sorted(loan_data, key=lambda x: x[1], reverse=True)
        html += '<div class="chart-box"><h3>Loan Rate Low End (%)</h3><div style="height:400px"><canvas id="global_loan_rate"></canvas></div></div>'
        charts_js += bar_chart("global_loan_rate", [r[0] for r in loan_sorted][::-1], [r[1] for r in loan_sorted][::-1], "#06b6d4")
    html += '</div>'

    # Full comparison table
    html += '<h2>Finance & Insurance Full Comparison</h2>'
    fin_rows = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        flag = FLAGS.get(en, "")
        # Get top bank
        banks = d.get("top_banks", [])
        top_bank = banks[0][0] if banks and isinstance(banks[0], (list,tuple)) else "N/A"
        top_bank_share = banks[0][1] if banks and isinstance(banks[0], (list,tuple)) and len(banks[0])>1 else ""
        # Get top product
        prods = d.get("fin_products", [])
        top_prod = prods[0][0] if prods and isinstance(prods[0], (list,tuple)) else "N/A"
        top_prod_share = prods[0][-1] if prods and isinstance(prods[0], (list,tuple)) else ""
        # Get top insurer
        ins_players = d.get("insurance_players", "N/A")
        top_insurer = ins_players.split(",")[0].strip() if ins_players and ins_players != "N/A" else "N/A"
        fin_rows.append((
            f'{flag} {d.get("name_en", en.title())}',
            d.get("bench_rate", "N/A"),
            d.get("loan_rate", "N/A"),
            d.get("npd", "N/A"),
            d.get("fin_pen", "N/A"),
            f'{top_bank} ({top_bank_share})',
            f'{top_prod} ({top_prod_share})',
            top_insurer,
        ))
    if fin_rows:
        html += table_html(["Country", "Base Rate", "Loan Rate", "NPL", "Fin. Pen.", "Top Bank", "Top Product", "Top Insurer"], fin_rows)

    # ── Insurance Cross-Country Comparison ──
    html += '<h2>Insurance Cross-Country Comparison</h2>'
    ins_rows = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        flag = FLAGS.get(en, "")
        # Get insurance products summary
        ins_prods = d.get("insurance_products", [])
        prod_summary = ", ".join([f"{p[0]} {p[-1]}" for p in ins_prods[:3]]) if ins_prods else "N/A"
        ins_rows.append((
            f'{flag} {d.get("name_en", en.title())}',
            d.get("insurance_players", "N/A"),
            d.get("insurance_channels", "N/A"),
            prod_summary,
        ))
    if ins_rows:
        html += table_html(["Country", "Top Insurers", "Channels", "Product Mix"], ins_rows)

    # ── Benchmarking: Tesla Model 3 vs VW ID.7 Monthly Payment ──
    bench_countries = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        bp = d.get("bench_products", {})
        if bp:
            t3_monthly = None
            vw_monthly = None
            for ptype, pdata in bp.items():
                if isinstance(pdata, dict):
                    if not t3_monthly:
                        t3_monthly = pdata.get("tesla") or pdata.get("tesla_monthly")
                    if not vw_monthly:
                        vw_monthly = pdata.get("vw") or pdata.get("vw_monthly")
            if t3_monthly and vw_monthly:
                def parse_monthly(v):
                    if isinstance(v, (int, float)): return v
                    if isinstance(v, str):
                        import re
                        nums = re.findall(r"[\d,.]+", v.replace(",",""))
                        if nums:
                            try: return float(nums[0])
                            except ValueError: pass
                    return None
                t3_val = parse_monthly(t3_monthly)
                vw_val = parse_monthly(vw_monthly)
                if t3_val is not None and vw_val is not None:
                    bench_countries.append((d.get("name_en", en.title()), t3_val, vw_val))
    if bench_countries:
        html += '<h2>Tesla Model 3 vs VW ID.7 - Monthly Payment Comparison</h2>'
        bench_sorted = sorted(bench_countries, key=lambda x: x[1], reverse=True)
        b_labels = [b[0] for b in bench_sorted][::-1]
        b_t3 = [b[1] for b in bench_sorted][::-1]
        b_vw = [b[2] for b in bench_sorted][::-1]
        html += '<div class="chart-box"><div style="height:400px"><canvas id="bench_monthly"></canvas></div></div>'
        bench_js = f"""
        new Chart(document.getElementById('bench_monthly'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(b_labels)},
                datasets: [
                    {{ label: 'Tesla Model 3', data: {json.dumps(b_t3)}, backgroundColor: '#ef4444' }},
                    {{ label: 'VW ID.7', data: {json.dumps(b_vw)}, backgroundColor: '#3b82f6' }}
                ]
            }},
            options: {{
                indexAxis: 'y',
                responsive: true, maintainAspectRatio: false,
                plugins: {{ legend: {{ position: 'top' }} }},
                scales: {{ x: {{ title: {{ display: true, text: 'Monthly Payment (€)' }} }} }}
            }}
        }});
        """
        charts_js += bench_js

    # ── Finance Penetration Horizontal Bar Chart ──
    html += '<h2>Finance Penetration by Country</h2><div class="chart-box"><div style="height:600px"><canvas id="global_fin_pen"></canvas></div></div>'
    def parse_pen(v):
        if isinstance(v, (int, float)): return v
        if isinstance(v, str):
            import re
            nums = re.findall(r"[\d.]+", v)
            if nums:
                try: return float(nums[0])
                except ValueError: pass
        return 0
    sorted_fp = sorted(
        [(DATA[en].get("name_en", en.title()), parse_pen(DATA[en].get("fin_pen", 0)))
         for cn, en, c in COUNTRIES if en in DATA and DATA[en].get("fin_pen")],
        key=lambda x: x[1], reverse=True
    )
    if sorted_fp:
        fp_labels = [x[0] for x in sorted_fp][::-1]
        fp_data = [x[1] for x in sorted_fp][::-1]
        charts_js += bar_chart("global_fin_pen", fp_labels, fp_data, "#8b5cf6")

    # Combined Sales Overview: Total Sales + BEV Sales + BEV Penetration
    html += '<h2>Sales Overview: Total vs BEV vs BEV Penetration</h2>'
    html += '<p style="color:var(--text2);margin-bottom:8px">Total Sales & BEV Sales (left axis) | BEV Penetration % (right axis)</p>'
    html += '<div class="chart-box"><div style="height:700px"><canvas id="global_sales_combined"></canvas></div></div>'

    # Sort by total sales
    sorted_all = sorted(
        [(en, DATA[en].get("total_sales",0), DATA[en].get("bev_sales",0), DATA[en].get("bev_pen",0))
         for cn,en,c in COUNTRIES if en in DATA],
        key=lambda x: x[1], reverse=True
    )
    sal_labels = [f'{FLAGS.get(en,"")} {DATA[en].get("name_en",en.title())}' for en,_,_,_ in sorted_all][::-1]
    sal_total = [v for _,v,_,_ in sorted_all][::-1]
    sal_bev = [v for _,_,v,_ in sorted_all][::-1]
    sal_pen = [v for _,_,_,v in sorted_all][::-1]

    charts_js += f"""
    new Chart(document.getElementById('global_sales_combined'), {{
        type: 'bar',
        data: {{
            labels: {json.dumps(sal_labels)},
            datasets: [
                {{ label: 'Total Sales', data: {json.dumps(sal_total)}, backgroundColor: '#3b82f6', borderRadius: 4, yAxisID: 'y' }},
                {{ label: 'BEV Sales', data: {json.dumps(sal_bev)}, backgroundColor: '#22c55e', borderRadius: 4, yAxisID: 'y' }},
                {{ label: 'BEV Penetration %', data: {json.dumps(sal_pen)}, type: 'line', borderColor: '#ef4444', backgroundColor: '#ef4444', pointRadius: 4, yAxisID: 'y1', tension: 0.3 }}
            ]
        }},
        options: {{
            indexAxis: 'y',
            responsive: true, maintainAspectRatio: false,
            plugins: {{ legend: {{ position: 'top' }} }},
            scales: {{
                x: {{ position: 'bottom', title: {{ display: true, text: 'Sales (units)' }}, grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }},
                y: {{ ticks: {{ color: '#f1f5f9', font: {{ size: 11 }} }}, grid: {{ display: false }} }},
                y1: {{ position: 'right', title: {{ display: true, text: 'BEV Penetration %' }}, grid: {{ display: false }}, ticks: {{ color: '#ef4444' }},
                       min: 0, max: 100 }}
            }}
        }}
    }});
    """

    # CN BEV Sales chart
    html += '<h2>Chinese Brand BEV Sales by Country</h2><div class="chart-box"><div style="height:500px"><canvas id="global_cn_bev"></canvas></div></div>'
    sorted_cn = sorted([(en, DATA[en].get("cn_bev_sales",0)) for cn,en,c in COUNTRIES if en in DATA], key=lambda x:x[1], reverse=True)
    cn_labels = [f'{FLAGS.get(en,"")} {DATA[en].get("name_en",en.title())}' for en,_ in sorted_cn][::-1]
    cn_data = [v for _,v in sorted_cn][::-1]
    charts_js += bar_chart("global_cn_bev", cn_labels, cn_data, "#ef4444")

    # ── Top Financial Institutions by Country (Chart + Table) ──
    html += '<h2>Top Financial Institutions by Country</h2>'
    html += '<p style="color:var(--text2);margin-bottom:16px">Market share and concentration of top auto finance institutions</p>'

    # Collect bank data per country (excluding OEM captive finance)
    bank_data = {}  # {country: [(name, share_pct)]}
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        flag = FLAGS.get(en, "")
        country_name = f'{flag} {d.get("name_en", en.title())}'
        banks = d.get("top_banks", [])
        if banks:
            bank_data[country_name] = []
            for b in banks:
                if isinstance(b, (list, tuple)) and len(b) >= 2:
                    if is_oem_bank(b[0]):
                        continue
                    share = parse_pct(str(b[1]))
                    bank_data[country_name].append((b[0], share))

    # Chart: Horizontal grouped bar chart - Top 3 banks per country
    if bank_data:
        # Build chart data: one dataset per bank rank
        chart_countries = []
        rank1_data = []
        rank2_data = []
        rank3_data = []
        rank1_labels = []
        rank2_labels = []
        rank3_labels = []

        for country_name, banks in sorted(bank_data.items(), key=lambda x: -sum(s for _,s in x[1])):
            if len(banks) >= 1:
                chart_countries.append(country_name)
                rank1_data.append(banks[0][1])
                rank1_labels.append(banks[0][0])
                rank2_data.append(banks[1][1] if len(banks) > 1 else 0)
                rank2_labels.append(banks[1][0] if len(banks) > 1 else "")
                rank3_data.append(banks[2][1] if len(banks) > 2 else 0)
                rank3_labels.append(banks[2][0] if len(banks) > 2 else "")

        if chart_countries:
            # Build per-bar labels for tooltip
            r1l = json.dumps(rank1_labels)
            r2l = json.dumps(rank2_labels)
            r3l = json.dumps(rank3_labels)
            html += '<div class="chart-box"><div style="height:800px"><canvas id="fi_chart"></canvas></div></div>'
            charts_js += f"""
            (function() {{
                var r1l = {r1l}, r2l = {r2l}, r3l = {r3l};
                new Chart(document.getElementById('fi_chart'), {{
                    type: 'bar',
                    data: {{
                        labels: {json.dumps(chart_countries)},
                        datasets: [
                            {{ label: '#1', data: {json.dumps(rank1_data)}, backgroundColor: '#3b82f6' }},
                            {{ label: '#2', data: {json.dumps(rank2_data)}, backgroundColor: '#8b5cf6' }},
                            {{ label: '#3', data: {json.dumps(rank3_data)}, backgroundColor: '#06b6d4' }}
                        ]
                    }},
                    options: {{
                        indexAxis: 'y',
                        responsive: true, maintainAspectRatio: false,
                        plugins: {{
                            legend: {{ display: false }},
                            tooltip: {{
                                callbacks: {{
                                    title: function(items) {{ return items[0].label; }},
                                    label: function(ctx) {{
                                        var names = [r1l, r2l, r3l][ctx.datasetIndex];
                                        var name = names ? names[ctx.dataIndex] : '';
                                        return name + ': ' + ctx.raw + '%';
                                    }}
                                }}
                            }}
                        }},
                        scales: {{
                            x: {{ stacked: true, title: {{ display: true, text: 'Market Share % (stacked)' }}, grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }},
                            y: {{ stacked: true, ticks: {{ color: '#f1f5f9', font: {{ size: 11 }} }}, grid: {{ display: false }} }}
                        }}
                    }}
                }});
            }})();
            """

            # Concentration analysis
            html += '<div class="grid-2" style="margin-top:16px">'
            # CR3 chart (top 3 concentration)
            cr3_data = []
            for country_name, banks in bank_data.items():
                cr3 = sum(s for _, s in banks[:3])
                cr3_data.append((country_name, cr3))
            cr3_sorted = sorted(cr3_data, key=lambda x: x[1], reverse=True)
            html += '<div class="chart-box"><h3>CR3 Concentration (Top 3 Share %)</h3><div style="height:600px"><canvas id="cr3_chart"></canvas></div></div>'
            charts_js += bar_chart("cr3_chart", [x[0] for x in cr3_sorted][::-1], [round(x[1],1) for x in cr3_sorted][::-1], "#f59e0b")

            # Number of active banks per country
            bank_count = [(cn, len(banks)) for cn, banks in bank_data.items()]
            bank_count_sorted = sorted(bank_count, key=lambda x: x[1], reverse=True)
            html += '<div class="chart-box"><h3>Number of Active Auto Finance Institutions</h3><div style="height:600px"><canvas id="bank_count_chart"></canvas></div></div>'
            charts_js += bar_chart("bank_count_chart", [x[0] for x in bank_count_sorted][::-1], [x[1] for x in bank_count_sorted][::-1], "#22c55e")
            html += '</div>'

    # Full detail table
    fi_rows = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        flag = FLAGS.get(en, "")
        banks = d.get("top_banks", [])
        if banks:
            for b in banks:
                if isinstance(b, (list, tuple)) and len(b) >= 4:
                    # Exclude OEM captive finance
                    if is_oem_bank(b[0]):
                        continue
                    fi_rows.append((
                        f'{flag} {d.get("name_en", en.title())}',
                        b[0], b[1], b[2], b[3],
                    ))
    if fi_rows:
        html += '<h3>Full Institution Detail (Banks & Independent FIs only)</h3>'
        html += table_html(["Country", "Institution", "Market Share", "License", "OEM Partners"], fi_rows)

    # ── Financial Product Mix by Country (Chart) ──
    html += '<h2>Financial Product Mix by Country</h2>'
    html += '<p style="color:var(--text2);margin-bottom:16px">Standardized product categories across all markets</p>'

    # Collect ALL products with normalized names and shares
    all_products = []  # (country, local_name, standard_name, share)
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        flag = FLAGS.get(en, "")
        prods = d.get("fin_products", [])
        for p in prods:
            if isinstance(p, (list, tuple)) and len(p) >= 3:
                local_name = p[0]
                share_str = str(p[2])
                share_val = parse_pct(share_str)
                standard = normalize_product(local_name)
                all_products.append((f'{flag} {d.get("name_en", en.title())}', local_name, standard, share_val))

    if all_products:
        from collections import Counter, defaultdict

        # Chart 1: Standardized product type distribution (how many countries have each as dominant)
        dominant_by_country = {}
        for country, local, standard, share in all_products:
            if country not in dominant_by_country or share > dominant_by_country[country][1]:
                dominant_by_country[country] = (standard, share)

        prod_types = Counter()
        for country, (standard, share) in dominant_by_country.items():
            prod_types[standard] += 1

        pt_labels = list(prod_types.keys())
        pt_data = list(prod_types.values())
        pt_colors = ["#3b82f6", "#8b5cf6", "#22c55e", "#ef4444", "#eab308", "#06b6d4", "#f97316"][:len(pt_labels)]
        html += '<div class="grid-2">'
        html += '<div class="chart-box"><h3>Dominant Product Type (by # of Countries)</h3><div style="height:300px"><canvas id="prod_type_pie"></canvas></div></div>'
        charts_js += pie_chart("prod_type_pie", pt_labels, pt_data, pt_colors)

        # Chart 2: Average share by standardized product type
        share_by_type = defaultdict(list)
        for country, local, standard, share in all_products:
            if share > 0:
                share_by_type[standard].append(share)
        avg_shares = {k: sum(v)/len(v) for k, v in share_by_type.items()}
        avg_sorted = sorted(avg_shares.items(), key=lambda x: x[1], reverse=True)

        html += '<div class="chart-box"><h3>Average Market Share by Product Type</h3><div style="height:300px"><canvas id="avg_share_bar"></canvas></div></div>'
        charts_js += bar_chart("avg_share_bar", [x[0] for x in avg_sorted][::-1], [round(x[1],1) for x in avg_sorted][::-1], "#8b5cf6")
        html += '</div>'

        # Full detail table: Country | Local Name | Standard Category | Share (exclude garbage)
        SKIP_PRODUCTS = {"sonstige", "other", "cash", "autres", "altro", "otros", "overig", "sonstige (其他)", "cash (现金)", "other (其他)"}
        html += '<h3>Product Standardization Detail</h3>'
        detail_rows = [(c, l, s, f"{sh}%") for c, l, s, sh in all_products
                       if sh > 0 and l.lower().strip() not in SKIP_PRODUCTS and s.lower() not in {"other"}]
        if detail_rows:
            html += table_html(["Country", "Local Product Name", "Standard Category", "Share"], detail_rows)

    # ── Insurance Market Overview ──
    html += '<h2>Insurance Market Overview</h2>'
    html += '<p style="color:var(--text2);margin-bottom:16px">All insurance products per market</p>'

    ins_table_rows = []
    for cn, en, cluster in COUNTRIES:
        if en not in DATA: continue
        d = DATA[en]
        flag = FLAGS.get(en, "")
        players = d.get("insurance_players", "N/A")
        channels = d.get("insurance_channels", "N/A")
        products = d.get("insurance_products", [])
        # Get all products
        if products:
            for p in products:
                if isinstance(p, (list, tuple)):
                    pname = p[0]
                    pfeatures = p[1] if len(p) >= 3 else ""
                    pshare = p[-1]
                    ins_table_rows.append((
                        f'{flag} {d.get("name_en", en.title())}',
                        players[:60] if len(players) > 60 else players,
                        pname,
                        pfeatures,
                        pshare,
                    ))
        else:
            ins_table_rows.append((
                f'{flag} {d.get("name_en", en.title())}',
                players[:60] if len(players) > 60 else players,
                "N/A", "", ""
            ))
    if ins_table_rows:
        html += table_html(["Country", "Top Insurers", "Product", "Features", "Share"], ins_table_rows)

    html += page_footer()
    html = html.replace("</body>", f"<script>\n{charts_js}\n</script>\n</body>")
    return html

# Apply verified-source values onto in-memory DATA (overlay) before rendering
_overlaid = 0
for _cn, _en, _c in COUNTRIES:
    if _en in DATA:
        _overlaid += apply_overlay(DATA[_en], _en)
print(f"Applied {_overlaid} verified value(s) from Sources DB overlay.")

# Generate all files
print("Generating global overview...")
with open(GLOBAL_OUT, "w", encoding="utf-8") as f:
    f.write(gen_global())
print(f"  -> {GLOBAL_OUT}")

for cn, en, cluster in COUNTRIES:
    if en not in DATA:
        print(f"  SKIP {en} (no data)")
        continue
    path = os.path.join(OUT, f"{en}.html")
    if en == "united_kingdom" and uk_showcase is not None:
        uk_showcase.render(path)            # bespoke redesigned UK showcase
        print(f"  -> {path} (UK redesign)")
        continue
    with open(path, "w", encoding="utf-8") as f:
        f.write(gen_country_page(en, DATA[en]))
    print(f"  -> {path}")

print(f"\nDone! Generated {len(DATA)} country pages + 1 global overview.")
