"""HTML template functions for auto finance global dashboards."""

CSS = """
:root{--bg:#0f172a;--card:#1e293b;--card2:#334155;--accent:#3b82f6;--accent2:#8b5cf6;
--green:#22c55e;--red:#ef4444;--yellow:#eab308;--text:#f1f5f9;--text2:#94a3b8;--border:#475569}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:var(--bg);color:var(--text);line-height:1.6}
.container{max-width:1400px;margin:0 auto;padding:20px}
h1{font-size:1.8rem;margin-bottom:8px}
h2{font-size:1.3rem;color:var(--accent);margin:24px 0 12px;border-bottom:1px solid var(--border);padding-bottom:6px}
h3{font-size:1.1rem;color:var(--text2);margin:16px 0 8px}
.header{text-align:center;padding:30px 0;border-bottom:2px solid var(--accent);margin-bottom:30px}
.header .subtitle{color:var(--text2);font-size:0.9rem}
.back-link{display:inline-block;margin:10px 0;color:var(--accent);text-decoration:none;font-size:0.9rem}
.back-link:hover{text-decoration:underline}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px;margin:16px 0}
.card{background:var(--card);border-radius:12px;padding:16px;border:1px solid var(--border)}
.card .label{font-size:0.8rem;color:var(--text2);text-transform:uppercase;letter-spacing:0.5px}
.card .value{font-size:1.4rem;font-weight:700;margin-top:4px}
.card .value.green{color:var(--green)}.card .value.blue{color:var(--accent)}.card .value.purple{color:var(--accent2)}
.card .value.yellow{color:var(--yellow)}.card .value.red{color:var(--red)}
.chart-row{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:20px;margin:16px 0}
@media(max-width:1200px){.chart-row{grid-template-columns:1fr 1fr}}
@media(max-width:768px){.chart-row{grid-template-columns:1fr}}
.chart-box{background:var(--card);border-radius:12px;padding:16px;border:1px solid var(--border)}
.chart-box h3{margin-top:0;text-align:center}
.inline-bar{display:inline-block;height:16px;border-radius:3px;background:var(--accent);vertical-align:middle}
.bank-card{display:inline-flex;align-items:center;gap:8px;background:var(--card2);border-radius:8px;padding:6px 12px;margin:3px;font-size:0.8rem;border:1px solid var(--border)}
.bank-card img{width:20px;height:20px;border-radius:4px}
.bank-card .bank-name{font-weight:600;color:var(--text)}
.bank-card .bank-share{color:var(--accent);font-size:0.75rem}
.product-tag{display:inline-block;padding:3px 10px;border-radius:12px;font-size:0.75rem;font-weight:600;margin:2px}
.product-tag.pcp{background:rgba(59,130,246,0.2);color:#60a5fa}
.product-tag.balloon{background:rgba(139,92,246,0.2);color:#a78bfa}
.product-tag.op-lease{background:rgba(34,197,94,0.2);color:#4ade80}
.product-tag.loan{background:rgba(234,179,8,0.2);color:#facc15}
.product-tag.islamic{background:rgba(236,72,153,0.2);color:#f472b6}
.product-tag.other{background:rgba(148,163,184,0.2);color:#94a3b8}
.metro-line{display:flex;align-items:center;gap:0;margin:8px 0;flex-wrap:wrap}
.metro-dot{width:12px;height:12px;border-radius:50%;flex-shrink:0}
.metro-seg{height:4px;flex:1;min-width:20px}
.bank-logo-row{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
table{width:100%;border-collapse:collapse;margin:12px 0;font-size:0.85rem}
th,td{padding:8px 10px;text-align:left;border-bottom:1px solid var(--border)}
th{background:var(--card2);color:var(--accent);font-weight:600;position:sticky;top:0}
tr:hover{background:rgba(59,130,246,0.05)}
.table-wrap{overflow-x:auto;background:var(--card);border-radius:12px;border:1px solid var(--border);margin:12px 0}
.tag{display:inline-block;padding:2px 8px;border-radius:4px;font-size:0.75rem;font-weight:600}
.tag-eu{background:rgba(59,130,246,0.2);color:var(--accent)}
.tag-noneu{background:rgba(148,163,184,0.2);color:var(--text2)}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:20px}
@media(max-width:768px){.grid-2{grid-template-columns:1fr}}
.section{background:var(--card);border-radius:12px;padding:20px;margin:16px 0;border:1px solid var(--border)}
.footer{text-align:center;padding:30px 0;color:var(--text2);font-size:0.8rem;border-top:1px solid var(--border);margin-top:40px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.country-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px;margin:20px 0}
.country-card{background:var(--card);border-radius:12px;padding:20px;border:1px solid var(--border);transition:transform 0.2s}
.country-card:hover{transform:translateY(-2px);border-color:var(--accent)}
.country-card.uk-new{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent),0 10px 34px rgba(59,130,246,.18);background:linear-gradient(180deg,rgba(59,130,246,.07),var(--card))}
.new-badge{font-size:.58rem;font-weight:800;background:var(--accent);color:#fff;padding:1px 7px;border-radius:999px;margin-left:6px;vertical-align:middle;letter-spacing:.3px}
.country-card h3{margin:0 0 10px;font-size:1.1rem}
.country-card .stats{display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:0.85rem}
.country-card .stats .label{color:var(--text2)}
.country-card .stats .val{font-weight:600}
.source{font-size:0.65rem;color:var(--text2);margin-top:3px;line-height:1.3}
.source a{color:var(--accent);text-decoration:none;opacity:0.8}
.source a:hover{text-decoration:underline;opacity:1}
.source.nodata{color:#ef4444;font-style:italic;opacity:0.6}
.source-quote{font-size:0.6rem;color:var(--text2);margin-top:2px;padding:4px 8px;background:var(--card2);border-radius:4px;border-left:2px solid var(--accent);line-height:1.4}
.source-section{margin-top:8px;padding-top:8px;border-top:1px solid var(--border)}
.source-summary{font-size:0.7rem;color:var(--text2);margin:8px 0;padding:8px 12px;background:var(--card2);border-radius:8px}
.source-summary a{color:var(--accent)}
/* ── datapoint-level sources ── */
.dp-badge{display:inline-block;font-size:0.6rem;font-weight:700;padding:1px 5px;border-radius:4px;vertical-align:middle}
.dp-badge.ok{background:rgba(34,197,94,0.18);color:#4ade80}
.dp-badge.est{background:rgba(234,179,8,0.20);color:#facc15}
.dp-badge.unv{background:rgba(239,68,68,0.18);color:#f87171}
.dp-badge.pend{background:rgba(148,163,184,0.18);color:#94a3b8}
.dp-src{font-size:0.62rem;color:var(--text2);margin-top:3px;line-height:1.3}
.dp-src a{color:var(--accent);opacity:0.85}.dp-src a:hover{opacity:1;text-decoration:underline}
.dp-src.est-row{color:#eab308}
.src-list{margin:8px 0 0;border-top:1px solid var(--border);padding-top:6px;max-height:240px;overflow-y:auto}
.src-row{display:flex;align-items:center;gap:6px;font-size:0.66rem;padding:2px 0;border-bottom:1px solid rgba(71,85,105,0.4)}
.src-row .src-l{flex:1 1 40%;color:var(--text);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.src-row .src-v{flex:0 0 auto;color:var(--text2);font-variant-numeric:tabular-nums}
.src-row .src-u{flex:0 0 auto;max-width:38%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.src-row .src-u a{color:var(--accent);opacity:0.85}.src-row .src-u a:hover{opacity:1;text-decoration:underline}
.src-row .src-na{color:#64748b;font-style:italic}
"""

CHART_SCRIPT = """
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
"""

def pie_chart(canvas_id, labels, data, colors):
    """Return JS for a doughnut chart."""
    return f"""
new Chart(document.getElementById('{canvas_id}'),{{
type:'doughnut',data:{{labels:{labels},datasets:[{{data:{data},backgroundColor:{colors},borderWidth:0}}]}},
options:{{responsive:true,maintainAspectRatio:false,plugins:{{legend:{{position:'bottom',labels:{{color:'#f1f5f9',font:{{size:11}}}}}}}}}}}});
"""

def bar_chart(canvas_id, labels, data, color='#3b82f6'):
    """Return JS for a horizontal bar chart."""
    return f"""
new Chart(document.getElementById('{canvas_id}'),{{
type:'bar',data:{{labels:{labels},datasets:[{{label:'销量',data:{data},backgroundColor:'{color}',borderRadius:4}}]}},
options:{{indexAxis:'y',responsive:true,maintainAspectRatio:false,
plugins:{{legend:{{display:false}}}},
scales:{{x:{{ticks:{{color:'#94a3b8'}},grid:{{color:'#334155'}}}},
y:{{ticks:{{color:'#f1f5f9',font:{{size:11}}}},grid:{{display:false}}}}}}}}}});
"""

def bar_chart_small(canvas_id, labels, data, color='#3b82f6'):
    """Return JS for a horizontal bar chart with smaller fonts (for competitor model sales)."""
    return f"""
new Chart(document.getElementById('{canvas_id}'),{{
type:'bar',data:{{labels:{labels},datasets:[{{label:'销量',data:{data},backgroundColor:'{color}',borderRadius:4}}]}},
options:{{indexAxis:'y',responsive:true,maintainAspectRatio:false,
plugins:{{legend:{{display:false}}}},
scales:{{x:{{ticks:{{color:'#94a3b8'}},grid:{{color:'#334155'}}}},
y:{{ticks:{{color:'#f1f5f9',font:{{size:9}}}},grid:{{display:false}}}}}}}}}});
"""

def channel_chart(canvas_id, labels, data, colors):
    """Return JS for a horizontal bar chart showing channel distribution (Private, SME, Fleet).
    labels: list of channel names (y-axis), data: list of numeric values per channel,
    colors: list of colors per channel. Each channel gets its own colored bar.
    """
    datasets = []
    for i in range(len(labels)):
        padded = ['null'] * len(labels)
        padded[i] = str(data[i])
        datasets.append(f"{{label:'{labels[i]}',data:[{','.join(padded)}],backgroundColor:'{colors[i]}',borderRadius:4}}")
    datasets_str = ','.join(datasets)
    return f"""
new Chart(document.getElementById('{canvas_id}'),{{
type:'bar',data:{{labels:{labels},datasets:[{datasets_str}]}},
options:{{indexAxis:'y',responsive:true,maintainAspectRatio:false,
plugins:{{legend:{{display:false}}}},
scales:{{x:{{ticks:{{color:'#94a3b8'}},grid:{{color:'#334155'}}}},
y:{{ticks:{{color:'#f1f5f9',font:{{size:11}}}},grid:{{display:false}}}}}}}}}});
"""

def inline_bar_cell(value, max_value, label):
    """Return HTML for a table cell with an inline bar visualization."""
    pct = min(value / max_value * 100, 100) if max_value > 0 else 0
    return f'{label} <span class="inline-bar" style="width:{pct:.0f}%"></span>'

def bank_card(name, share="", domain=""):
    """Return HTML for a bank card with favicon logo."""
    logo_url = f"https://www.google.com/s2/favicons?domain={domain}&sz=32" if domain else ""
    logo_html = f'<img src="{logo_url}" alt="{name}" onerror="this.style.display=\'none\'">' if logo_url else ""
    share_html = f'<span class="bank-share">{share}</span>' if share else ""
    return f'<span class="bank-card">{logo_html}<span class="bank-name">{name}</span>{share_html}</span>'

def product_tag(name, category="other"):
    """Return HTML for a product tag/badge. category: pcp/balloon/op-lease/loan/islamic/other"""
    return f'<span class="product-tag {category}">{name}</span>'

def get_product_category(name):
    """Get CSS category for a product name."""
    lower = name.lower()
    if any(k in lower for k in ["pcp", "3-wege", "loa", "hire purchase", "agility", "ford options", "bmw select", "maxirata"]):
        return "pcp"
    if any(k in lower for k in ["balloon", "ballon", "子弹贷", "气球贷"]):
        return "balloon"
    if any(k in lower for k in ["leasing", "lease", "pch", "lld", "nlt", "renting", "private lease"]):
        return "op-lease"
    if any(k in lower for k in ["loan", "kredit", "credit", "credito", "raten", "billån", "할부", "finanzierung"]):
        return "loan"
    if any(k in lower for k in ["murabaha", "ijarah", "islamic", "takaful"]):
        return "islamic"
    return "other"

def source_html(source_data):
    """Generate HTML for a source annotation below a data point.
    source_data: dict with 'url', 'name', 'exact_quote' keys, or None/empty.
    Returns: small source line with link, or 'no data' indicator.
    """
    if not source_data or not isinstance(source_data, dict):
        return '<div class="source nodata">source: 无数据</div>'
    url = source_data.get('url', '')
    name = source_data.get('name', '')
    quote = source_data.get('exact_quote', '')
    if not url:
        return '<div class="source nodata">source: 无数据</div>'
    # Build source line
    link_html = f'<a href="{url}" target="_blank">{name or url[:40]}</a>' if name else f'<a href="{url}" target="_blank">{url[:50]}</a>'
    source_line = f'<div class="source">source: {link_html}</div>'
    # Add quote if available (truncated)
    if quote and len(quote) > 10:
        short_quote = quote[:120] + ('...' if len(quote) > 120 else '')
        source_line += f'<div class="source-quote">"{short_quote}"</div>'
    return source_line

def source_summary_html(sources_list):
    """Generate a summary source block for a section. sources_list: list of (name, url) tuples."""
    if not sources_list:
        return ''
    links = ' · '.join(f'<a href="{url}" target="_blank">{name}</a>' for name, url in sources_list if url)
    return f'<div class="source-summary">Sources: {links}</div>'

def cards_html(items, sources=None):
    """items: list of (label, value, css_class). sources: dict mapping label -> source_data."""
    h = '<div class="cards">'
    for label, value, cls in items:
        src = sources.get(label) if sources else None
        src_html = source_html(src) if src else ''
        h += f'<div class="card"><div class="label">{label}</div><div class="value {cls}">{value}</div>{src_html}</div>'
    return h + '</div>'

def table_html(headers, rows, col_sources=None):
    """headers: list of strings, rows: list of tuples, col_sources: dict mapping col_index -> source_data per row."""
    h = '<div class="table-wrap"><table><thead><tr>'
    for hd in headers:
        h += f'<th>{hd}</th>'
    h += '</tr></thead><tbody>'
    for ri, row in enumerate(rows):
        h += '<tr>'
        for ci, cell in enumerate(row):
            src = col_sources.get((ri, ci)) if col_sources else None
            if src:
                h += f'<td>{cell}<div class="source">{source_html(src)}</div></td>'
            else:
                h += f'<td>{cell}</td>'
        h += '</tr>'
    return h + '</tbody></table>'

def page_header(title, subtitle='', back_url=None):
    back = f'<a class="back-link" href="{back_url}">&larr; Back to Dashboard</a>' if back_url else ''
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} - Auto Finance Global</title>
<style>{CSS}</style></head><body>
<div class="container">
<div class="header">{back}<h1>{title}</h1>
{'<div class="subtitle">'+subtitle+'</div>' if subtitle else ''}
</div>"""

def page_footer():
    return f"""<div class="footer">Auto Finance Global Dashboard &copy; 2026 | Data sources: ACEA, eu-evs.com, KBA, SMMT, industry reports</div>
</div>{CHART_SCRIPT}</body></html>"""

def cards_html(items):
    """items: list of (label, value, css_class)"""
    h = '<div class="cards">'
    for label, value, cls in items:
        h += f'<div class="card"><div class="label">{label}</div><div class="value {cls}">{value}</div></div>'
    return h + '</div>'

def table_html(headers, rows):
    h = '<div class="table-wrap"><table><thead><tr>'
    for hd in headers:
        h += f'<th>{hd}</th>'
    h += '</tr></thead><tbody>'
    for row in rows:
        h += '<tr>'
        for i, cell in enumerate(row):
            h += f'<td>{cell}</td>'
        h += '</tr>'
    return h + '</tbody></table></div>'

def charts_row(energy_data, brand1_data, brand2_data, brand3_data=None, brand4_data=None):
    """Four chart boxes side by side. Each data dict has labels, data, colors."""
    charts_js = ''
    boxes = []
    # Energy mix (doughnut)
    eid = 'energy_mix'
    boxes.append(f'<div class="chart-box"><h3>Energy Mix</h3><div style="height:260px"><canvas id="{eid}"></canvas></div></div>')
    charts_js += pie_chart(eid, energy_data['labels'], energy_data['data'], energy_data['colors'])
    # Brand TOP10
    bid = 'brand_top10'
    boxes.append(f'<div class="chart-box"><h3>Top 10 Brands</h3><div style="height:300px"><canvas id="{bid}"></canvas></div></div>')
    charts_js += bar_chart(bid, brand1_data['labels'], brand1_data['data'], '#3b82f6')
    # BEV TOP10
    cid = 'bev_top10'
    boxes.append(f'<div class="chart-box"><h3>Top 10 BEV Models</h3><div style="height:300px"><canvas id="{cid}"></canvas></div></div>')
    charts_js += bar_chart(cid, brand2_data['labels'], brand2_data['data'], '#8b5cf6')
    # CN TOP5 (or 4th chart from brand4_data)
    did = 'cn_top5'
    d4 = brand4_data if brand4_data else brand3_data
    if d4:
        boxes.append(f'<div class="chart-box"><h3>Top 5 CN Models</h3><div style="height:300px"><canvas id="{did}"></canvas></div></div>')
        color4 = d4.get('color', '#22c55e')
        charts_js += bar_chart(did, d4['labels'], d4['data'], color4)
    html = '<div class="chart-row">' + ''.join(boxes) + '</div>'
    return html, charts_js
