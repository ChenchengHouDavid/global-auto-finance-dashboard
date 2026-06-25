#!/usr/bin/env python3
"""uk_showcase.py — UK dashboard (integrated into global). Redesign per feedback.

build() -> HTML string; render(path) writes it. generate_dashboards.py calls render()
for the UK country page so clicking UK in the global grid opens this redesign.
Improvements: prominent country-profile band; custom donut legends (no clipping/blank);
OEM & bank logos; type badges; no '-' placeholders; license system as a first-class block;
20-point premium trend; back-link to the global dashboard.
"""
import os, json, html
import uk_data as D

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(HERE, "countries", "united_kingdom.html")

CSS = """
:root{--bg:#0b1220;--bg2:#0f172a;--card:#1e293b;--card2:#273449;--line:#334155;--line2:#475569;
--txt:#f1f5f9;--txt2:#94a3b8;--txt3:#64748b;--blue:#3b82f6;--green:#22c55e;--purple:#8b5cf6;
--yellow:#eab308;--red:#ef4444;--cyan:#06b6d4;--gold:#f59e0b;--ok:#4ade80;--est:#facc15}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter','Segoe UI',-apple-system,sans-serif;background:radial-gradient(1200px 600px at 82% -10%,rgba(59,130,246,.12),transparent),var(--bg);color:var(--txt);line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px 80px}
.topbar{position:sticky;top:0;z-index:50;background:rgba(11,18,32,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);padding:11px 24px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.topbar .back{color:var(--txt2);font-size:.8rem;border:1px solid var(--line2);padding:4px 10px;border-radius:8px}
.topbar .back:hover{color:var(--txt);border-color:var(--blue);text-decoration:none}
.topbar .brand{font-weight:800;font-size:1.0rem}.topbar .brand .flag{margin-right:8px}
.topbar nav{display:flex;gap:3px;flex-wrap:wrap;margin-left:auto}
.topbar nav a{color:var(--txt2);font-size:.77rem;padding:5px 9px;border-radius:7px}.topbar nav a:hover{background:var(--card);color:var(--txt);text-decoration:none}
.hero{padding:32px 0 6px}.hero h1{font-size:2rem;font-weight:800;letter-spacing:-.5px}
.hero .sub{color:var(--txt2);font-size:.9rem;margin-top:6px}
.hero .tags{margin-top:13px;display:flex;gap:8px;flex-wrap:wrap}
.tag{font-size:.72rem;padding:4px 10px;border-radius:999px;border:1px solid var(--line2);color:var(--txt2)}
.tag.live{border-color:rgba(34,197,94,.4);color:var(--ok);background:rgba(34,197,94,.08)}
/* country profile band */
.profile{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:18px 0 4px}
@media(max-width:880px){.profile{grid-template-columns:repeat(3,1fr)}}@media(max-width:560px){.profile{grid-template-columns:repeat(2,1fr)}}
.prof{background:linear-gradient(180deg,var(--card2),var(--card));border:1px solid var(--line);border-radius:12px;padding:12px 14px;display:flex;gap:11px;align-items:center}
.prof .ic{font-size:1.35rem;opacity:.9}.prof .k{font-size:.7rem;color:var(--txt2)}
.prof .v{font-size:1.12rem;font-weight:800;margin-top:1px;display:flex;align-items:center;gap:6px}
.prof .v a{font-size:.62rem;color:var(--txt3);border:1px solid var(--line2);border-radius:999px;padding:0 5px;font-weight:600}
/* kpi */
.kpis{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin:10px 0 4px}
@media(max-width:1100px){.kpis{grid-template-columns:repeat(3,1fr)}}@media(max-width:600px){.kpis{grid-template-columns:repeat(2,1fr)}}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:11px;padding:10px 12px 8px;position:relative;overflow:hidden}
.kpi::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px}
.kpi.macro::before{background:var(--txt3)}.kpi.biz::before{background:var(--blue)}
.kpi .lab{font-size:.68rem;color:var(--txt2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kpi .val{font-size:1.32rem;font-weight:800;margin-top:3px;line-height:1.05}.kpi .val .u{font-size:.72rem;font-weight:600;color:var(--txt2);margin-left:3px}
.kpi .kchip{margin-top:6px}.kpi .kchip a{font-size:.62rem;color:var(--txt3);border:1px solid var(--line2);padding:1px 6px;border-radius:999px}
.kpi .kchip a:hover{color:var(--txt);border-color:var(--blue);text-decoration:none}.kpi .kchip .est{font-size:.6rem;color:var(--est)}
section{margin-top:38px;scroll-margin-top:66px}
.sec-h{display:flex;align-items:center;gap:12px}.sec-h .num{width:30px;height:30px;border-radius:9px;background:var(--card2);border:1px solid var(--line2);display:grid;place-items:center;font-weight:800;font-size:.9rem;color:var(--blue)}
.sec-h h2{font-size:1.3rem;font-weight:750}.sec-sub{color:var(--txt2);font-size:.85rem;margin:3px 0 15px 42px}
.grid{display:grid;gap:18px}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g23{grid-template-columns:1.55fr 1fr}.g32{grid-template-columns:1fr 1.4fr}
@media(max-width:900px){.g2,.g3,.g23,.g32{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
.card h3{font-size:.97rem;font-weight:700}.card .ch-sub{font-size:.75rem;color:var(--txt3);margin:2px 0 12px}
/* donut + custom legend */
.dchart{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.dchart .cv{flex:0 0 auto;width:156px;height:156px;position:relative}
.dleg{flex:1;min-width:150px;display:flex;flex-direction:column;gap:7px}
.dleg .row{display:flex;align-items:center;gap:9px;font-size:.79rem}
.dleg .sw{width:11px;height:11px;border-radius:3px;flex:0 0 auto}
.dleg .lb{color:var(--txt2);flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.dleg .vv{font-weight:800;color:var(--txt);font-variant-numeric:tabular-nums}
.chart-box{position:relative;width:100%}
.src{margin-top:12px;padding-top:10px;border-top:1px dashed var(--line2);display:flex;align-items:center;gap:7px;flex-wrap:wrap}
.badge{font-size:.62rem;font-weight:800;padding:1px 6px;border-radius:5px}
.badge.ok{background:rgba(34,197,94,.16);color:var(--ok)}.badge.est{background:rgba(234,179,8,.18);color:var(--est)}
.src a{font-size:.7rem;color:var(--txt2);border:1px solid var(--line2);padding:2px 8px;border-radius:999px}
.src a:hover{color:var(--txt);border-color:var(--blue);text-decoration:none}
.note{font-size:.74rem;color:var(--txt3);margin-top:8px;line-height:1.5}
.callout{background:linear-gradient(180deg,rgba(239,68,68,.08),transparent);border:1px solid rgba(239,68,68,.3);border-radius:14px;padding:18px}
.callout.blue{background:linear-gradient(180deg,rgba(59,130,246,.08),transparent);border-color:rgba(59,130,246,.3)}
.callout.green{background:linear-gradient(180deg,rgba(34,197,94,.08),transparent);border-color:rgba(34,197,94,.3)}
.callout h3{font-size:.95rem;margin-bottom:6px}.callout .big{font-size:1.5rem;font-weight:800}
.pills{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0 2px}
.pill{flex:1;min-width:120px;background:var(--card2);border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.pill .k{font-size:.71rem;color:var(--txt2)}.pill .v{font-size:1.12rem;font-weight:800;margin-top:2px}
table{width:100%;border-collapse:collapse;font-size:.82rem}
th,td{padding:9px 11px;text-align:left;border-bottom:1px solid var(--line);vertical-align:middle}
th{background:var(--card2);color:var(--blue);font-weight:700;font-size:.72rem;text-transform:uppercase;letter-spacing:.4px}
tbody tr:hover{background:rgba(59,130,246,.05)}
.logo{width:18px;height:18px;border-radius:4px;vertical-align:middle;margin-right:8px;background:#fff;object-fit:contain;padding:1px}
.nm{display:inline-flex;align-items:center}
.cn-pill{font-size:.6rem;font-weight:800;color:#fca5a5;background:rgba(239,68,68,.15);padding:1px 5px;border-radius:4px;margin-left:6px}
.tagb{font-size:.64rem;font-weight:700;padding:2px 8px;border-radius:6px;white-space:nowrap}
.tagb.captive{background:rgba(59,130,246,.16);color:#93c5fd}.tagb.bank{background:rgba(139,92,246,.16);color:#c4b5fd}
.tagb.indep{background:rgba(34,197,94,.16);color:#86efac}.tagb.jv{background:rgba(234,179,8,.16);color:#fde047}
.tier{font-size:.64rem;font-weight:700;padding:2px 8px;border-radius:6px;white-space:nowrap;cursor:help}
.tier.low{background:rgba(34,197,94,.16);color:#86efac}.tier.mid{background:rgba(245,158,11,.18);color:#fcd34d}
.tier.high{background:rgba(239,68,68,.16);color:#fca5a5}.tier.neutral{background:rgba(148,163,184,.16);color:#cbd5e1}
.catrow td{background:var(--card2);color:var(--blue);font-weight:700;font-size:.74rem}
/* non-captive lender grouped cards */
.lendwrap{display:flex;flex-direction:column;gap:12px;margin-top:4px}
.lendgrp{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--bg2)}
.lendhead{font-size:.74rem;font-weight:700;color:var(--txt2);margin-bottom:7px;border-left:2px solid var(--line2);padding-left:8px}
.lendrow{display:flex;align-items:baseline;gap:10px;padding:3px 0;font-size:.82rem}
.lendrow .nm{flex:0 0 auto;min-width:140px}.lendrow .nm b{font-weight:700}
.lendrow .lendfocus{color:var(--txt3);font-size:.76rem}
/* OEM insurance model blocks */
.oemwrap{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:4px}
@media(max-width:760px){.oemwrap{grid-template-columns:1fr}}
.oemmodel{border:1px solid var(--line);border-radius:10px;padding:12px;background:var(--bg2)}
.oemhead{font-weight:700;font-size:.86rem;margin-bottom:8px}
.oemdesc{display:block;font-weight:400;color:var(--txt3);font-size:.74rem;margin-top:2px}
.oemchips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}
.oemchip{display:inline-flex;align-items:center;gap:5px;background:var(--card2);border:1px solid var(--line);border-radius:7px;padding:3px 8px;font-size:.76rem}
.oemdetail{font-size:.72rem;color:var(--txt2);border-top:1px solid var(--line);padding-top:7px}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:12px}
.stats{display:flex;flex-direction:column;gap:11px}.stat{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:1px solid var(--line);padding-bottom:9px}
.stat:last-child{border-bottom:0}.stat .k{color:var(--txt2);font-size:.8rem}.stat .v{font-weight:700;font-size:.95rem;text-align:right}
.timeline{display:flex;margin:14px 0 2px}.tl{flex:1;text-align:center;position:relative}
.tl .dot{width:14px;height:14px;border-radius:50%;background:var(--green);margin:0 auto 8px;box-shadow:0 0 0 4px rgba(34,197,94,.15)}
.tl .yr{font-weight:800;font-size:1.1rem}.tl .pct{color:var(--txt2);font-size:.8rem}
.tl::before{content:"";position:absolute;top:6px;left:50%;right:-50%;height:2px;background:var(--line2);z-index:-1}.tl:last-child::before{display:none}
.lics{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
@media(max-width:640px){.lics{grid-template-columns:1fr}}
.lic{background:var(--card2);border:1px solid var(--line);border-left:3px solid var(--blue);border-radius:9px;padding:10px 12px}
.lic .t{font-weight:700;font-size:.84rem}.lic .d{font-size:.73rem;color:var(--txt2);margin-top:2px}
.footer{margin-top:54px;padding-top:22px;border-top:1px solid var(--line);color:var(--txt3);font-size:.78rem}
.footer .srcrow{display:flex;gap:10px;flex-wrap:wrap;margin-top:10px}
"""

def esc(s): return html.escape(str(s), quote=True)
def logo(name):
    dom = D.logo_domain(name)
    if not dom: return ''
    return (f'<img class="logo" src="https://www.google.com/s2/favicons?domain={dom}&sz=64" '
            f'onerror="this.style.display=\'none\'" alt="" loading="lazy">')
def nm(name, cn=False):
    pill = '<span class="cn-pill">CN</span>' if cn else ''
    return f'<span class="nm">{logo(name)}{esc(name)}</span>{pill}'
def tbadge(t):
    cls = {"OEM Captive": "captive", "Bank": "bank", "Independent": "indep", "JV": "jv"}.get(t, "bank")
    return f'<span class="tagb {cls}">{esc(t)}</span>'
def chip(src):
    st = src.get("status", "verified")
    badge = '<span class="badge ok">✓ 已核对</span>' if st == "verified" else '<span class="badge est">⚠ 估算</span>'
    if st == "estimate" and not src.get("source_url"):
        return f'<div class="src">{badge}<span class="note" style="margin:0">{esc(src.get("note",""))}</span></div>'
    q = esc(src.get("quote", ""))[:300]; n = esc(src.get("source_name", "来源"))
    extra = f' · {esc(src["note"])}' if src.get("note") else ""
    return f'<div class="src">{badge}<a href="{esc(src["source_url"])}" target="_blank" title="{q}">来源：{n} ↗</a><span class="note" style="margin:0">{extra}</span></div>'
def note(n): return f'<div class="note">{esc(n)}</div>' if n else ""
def srcmini(src):
    if not src.get("source_url"): return ''
    return f'<a href="{esc(src["source_url"])}" target="_blank" title="{esc(src.get("quote",""))[:160]}">↗</a>'
def rank_logo_table(rows, color, unit='%', cn=set()):
    """Ranking table with logo + inline share bar + value (used for insurer Top 10)."""
    mx = max(v for _, v in rows) or 1
    body = ""
    for i, (name, v) in enumerate(rows, 1):
        w = int(v / mx * 100)
        body += (f'<tr><td style="color:var(--txt3);width:22px">{i}</td><td>{nm(name, name in cn)}</td>'
                 f'<td style="width:48%"><div style="display:flex;align-items:center;gap:9px">'
                 f'<div style="flex:1;height:7px;background:var(--card2);border-radius:4px;overflow:hidden">'
                 f'<div style="width:{w}%;height:100%;background:{color};border-radius:4px"></div></div>'
                 f'<span style="font-weight:800;font-variant-numeric:tabular-nums;min-width:42px;text-align:right">{v}{unit}</span></div></td></tr>')
    return f'<div class="table-wrap"><table><tbody>{body}</tbody></table></div>'

CHARTS = []
def donut_block(title, sub, cid, labels, data, colors, src, nt="", unit="%"):
    CHARTS.append(f"""new Chart(document.getElementById('{cid}'),{{type:'doughnut',
 data:{{labels:{json.dumps(labels,ensure_ascii=False)},datasets:[{{data:{json.dumps(data)},backgroundColor:{json.dumps(colors)},borderWidth:0,hoverOffset:5}}]}},
 options:{{cutout:'62%',plugins:{{legend:{{display:false}},tooltip:{{callbacks:{{label:c=>' '+c.label+': '+c.raw+'{unit}'}}}}}}}}}});""")
    leg = "".join(f'<div class="row"><span class="sw" style="background:{colors[i]}"></span>'
                  f'<span class="lb">{esc(l)}</span><span class="vv">{data[i]}{unit}</span></div>'
                  for i, l in enumerate(labels))
    return (f'<div class="card"><h3>{esc(title)}</h3><div class="ch-sub">{esc(sub)}</div>'
            f'<div class="dchart"><div class="cv"><canvas id="{cid}"></canvas></div><div class="dleg">{leg}</div></div>'
            f'{chip(src)}{note(nt)}</div>')
def hbar(cid, labels, data, color, kind='pct', highlight=None):
    bg = json.dumps(['#ef4444' if (highlight and l in highlight) else color for l in labels])
    lab = "c=>' '+c.raw+'%'" if kind == 'pct' else "c=>' '+c.raw.toLocaleString()"
    xt = "v=>v+'%'" if kind == 'pct' else "v=>(v/1000)+'k'"
    CHARTS.append(f"""new Chart(document.getElementById('{cid}'),{{type:'bar',
 data:{{labels:{json.dumps(labels,ensure_ascii=False)},datasets:[{{data:{json.dumps(data)},backgroundColor:{bg},borderRadius:5,barThickness:15}}]}},
 options:{{indexAxis:'y',plugins:{{legend:{{display:false}},tooltip:{{callbacks:{{label:{lab}}}}}}},
 scales:{{x:{{ticks:{{color:'#94a3b8',callback:{xt}}},grid:{{color:'#1e293b'}}}},y:{{ticks:{{color:'#e2e8f0',font:{{size:11}}}},grid:{{display:false}}}}}}}}}});""")
def line(cid, labels, data, color, suffix='', mark_peak=False):
    # highlight the peak point ONLY when it is not the latest (current) point
    peak_i = data.index(max(data)) if data else -1
    show = mark_peak and peak_i != len(data) - 1
    pr = f"c=>c.dataIndex==={peak_i}?6:3" if show else "3"
    pbg = f"c=>c.dataIndex==={peak_i}?'#fbbf24':'{color}'" if show else f"'{color}'"
    tip = (f"c=>(c.dataIndex==={peak_i}?'\\u25b2 \\u5cf0\\u503c ':' ')+'{suffix}'+c.raw") if show else f"c=>' {suffix}'+c.raw"
    CHARTS.append(f"""new Chart(document.getElementById('{cid}'),{{type:'line',
 data:{{labels:{json.dumps(labels,ensure_ascii=False)},datasets:[{{data:{json.dumps(data)},borderColor:'{color}',backgroundColor:'{color}22',fill:true,tension:.32,pointRadius:{pr},pointBackgroundColor:{pbg},pointBorderColor:{pbg},borderWidth:2.4}}]}},
 options:{{plugins:{{legend:{{display:false}},tooltip:{{callbacks:{{label:{tip}}}}}}},
 scales:{{x:{{ticks:{{color:'#94a3b8',font:{{size:9.5}},maxRotation:0,autoSkip:true,maxTicksLimit:11}},grid:{{display:false}}}},y:{{ticks:{{color:'#94a3b8',callback:v=>'{suffix}'+v}},grid:{{color:'#1e293b'}}}}}}}}}});""")
def cv(cid, h=240): return f'<div class="chart-box" style="height:{h}px"><canvas id="{cid}"></canvas></div>'

def build():
    h = []
    nav = [("market","市场总览"),("brands","品牌格局"),("finance","汽车金融"),("benchmark","竞品金融"),("insurance","保险市场"),("policy","监管政策")]
    h.append('<div class="topbar"><a class="back" href="../auto_finance_global.html">← 返回全球总览</a>'
             '<div class="brand"><span class="flag">🇬🇧</span>英国 · 汽车金融与保险</div><nav>'
             + "".join(f'<a href="#{i}">{n}</a>' for i, n in nav) + '</nav></div>')
    h.append('<div class="wrap"><div class="hero"><h1>英国</h1>'
             '<div class="sub">汽车金融与保险市场 · United Kingdom · 销量/品牌 2025 全年 (SMMT)；金融/保险基于飞书调研文档；宏观 ONS/BoE · 每项可点击溯源</div>'
             '<div class="tags"><span class="tag live">✓ 销量：SMMT 2025</span><span class="tag">金融/保险：飞书调研文档</span>'
             '<span class="tag">宏观：ONS / BoE / Wikipedia</span><span class="tag">新版样板</span></div></div>')
    # two KPI rows, identical compact design; uniform accent per row (macro=slate, biz=blue)
    def kchip(src):
        if src.get("source_url"):
            return f'<div class="kchip"><a href="{esc(src["source_url"])}" target="_blank" title="{esc(src.get("quote",""))[:200]}">✓ 来源 ↗</a></div>'
        return f'<div class="kchip"><span class="est" title="{esc(src.get("note",""))}">⚠ 估算</span></div>'
    def kpi_row(items, accent):
        out = '<div class="kpis">'
        for k in items:
            out += (f'<div class="kpi {accent}"><div class="lab">{esc(k["label"])}</div>'
                    f'<div class="val">{esc(k["value"])}<span class="u">{esc(k["unit"])}</span></div>{kchip(k["src"])}</div>')
        return out + '</div>'
    h.append(kpi_row(D.KPIS_MACRO, "macro"))
    h.append(kpi_row(D.KPIS_BIZ, "biz"))

    # ── 1 market ──
    st = D.SALES_TREND; bt = D.BEV_TREND
    line("c_sales", st["labels"], st["data"], "#3b82f6", "", mark_peak=st.get("peak", False))
    line("c_bev", bt["labels"], bt["data"], "#22c55e", "", mark_peak=bt.get("peak", False))
    h.append('<section id="market"><div class="sec-h"><div class="num">1</div><h2>市场总览</h2></div>'
             '<div class="sec-sub">2025 新车注册 202 万辆（+3.5%，六年最高）；纯电注册 47.3 万辆 / 渗透率 23.4%；车队 (Fleet) 占购车 49%。</div>')
    # two trend lines side by side
    h.append('<div class="grid g2">')
    h.append(f'<div class="card"><h3>新车注册量趋势</h3><div class="ch-sub">单位：万辆（2020–2025 全年）</div>{cv("c_sales",220)}{chip(st["src"])}{note(st["note"])}</div>')
    h.append(f'<div class="card"><h3>纯电 (BEV) 注册量趋势</h3><div class="ch-sub">单位：万辆（2021–2025；渗透率 11.6%→23.4%）</div>{cv("c_bev",220)}{chip(bt["src"])}{note(bt["note"])}</div>')
    h.append('</div>')
    # mix donuts
    h.append('<div class="grid g2" style="margin-top:18px">')
    h.append(donut_block("动力结构 (2025 新车)", "BEV/柴油为 SMMT 实测", "c_pwr",
                         D.POWERTRAIN["labels"], D.POWERTRAIN["data"], D.POWERTRAIN["colors"], D.POWERTRAIN["src"], D.POWERTRAIN["note"]))
    h.append(donut_block("购车用户结构", "车队 49% 高于私人 39%", "c_buyer",
                         D.BUYER_MIX["labels"], D.BUYER_MIX["data"], D.BUYER_MIX["colors"], D.BUYER_MIX["src"], D.BUYER_MIX["note"]))
    h.append('</div></section>')

    # ── 2 brands (5 charts: OEM top10 / BEV brand top10 / BEV model top10 / CN brand top10 / CN BEV top5) ──
    br = D.BRANDS_TOP10; bvb = D.BEV_BRAND_TOP10; bvm = D.BEV_MODEL_TOP10; cnb = D.CN_BRAND_TOP10; cnbev = D.CN_BEV_TOP5
    hbar("c_brand", [r[0] for r in br["rows"]], [r[1] for r in br["rows"]], "#3b82f6", "count", br["cn"])
    hbar("c_bevbrand", [r[0] for r in bvb["rows"]], [r[1] for r in bvb["rows"]], "#22c55e", "pct", bvb["cn"])
    hbar("c_bevmodel", [r[0] for r in bvm["rows"]], [r[1] for r in bvm["rows"]], "#8b5cf6", "count", bvm["cn"])
    hbar("c_cnbrand", [r[0] for r in cnb["rows"]], [r[1] for r in cnb["rows"]], "#ef4444", "count", set(r[0] for r in cnb["rows"]))
    hbar("c_cnbev", [r[0] for r in cnbev["rows"]], [r[1] for r in cnbev["rows"]], "#f59e0b", "pct", cnbev["cn"])
    h.append('<section id="brands"><div class="sec-h"><div class="num">2</div><h2>品牌格局</h2></div>'
             '<div class="sec-sub">前 10 品牌合计约 56%，无源自英国的主流品牌；BEV 中特斯拉份额最高、BYD 已入前 6；中资品牌 2025 同比大幅增长，MG 列总榜第 10。</div>')
    h.append('<div class="grid g2">')
    h.append(f'<div class="card"><h3>全市场品牌 Top 10（2025 注册量）</h3><div class="ch-sub"><span style="color:#fca5a5">■</span> 中资品牌 · {esc(br["concentration"])}</div>{cv("c_brand",330)}{chip(br["src"])}</div>')
    h.append(f'<div class="card"><h3>BEV 品牌 Top 10（占纯电市场 %）</h3><div class="ch-sub"><span style="color:#fca5a5">■</span> 中资品牌</div>{cv("c_bevbrand",330)}{chip(bvb["src"])}{note(bvb["note"])}</div>')
    h.append('</div><div class="grid g2" style="margin-top:18px">')
    h.append(f'<div class="card"><h3>BEV 车型 Top 10（2025 注册量）</h3><div class="ch-sub">SMMT 车型级数据</div>{cv("c_bevmodel",330)}{chip(bvm["src"])}{note(bvm["note"])}</div>')
    h.append(f'<div class="card"><h3>中资品牌 Top（2025 注册量）</h3><div class="ch-sub">含 SAIC/Chery/Geely 等系</div>{cv("c_cnbrand",330)}{chip(cnb["src"])}</div>')
    h.append('</div>')
    # CN BEV + summary pills (grouped)
    h.append('<div class="card" style="margin-top:18px"><h3>中资品牌纯电份额 Top 5（占 BEV 市场 %）</h3>'
             '<div class="ch-sub">仅 BYD 来自文档 BEV 榜，其余为按品牌电动化比例的估算</div>'
             f'<div class="grid g32" style="margin-top:4px"><div>{cv("c_cnbev",210)}</div>'
             '<div><div class="pills">'
             f'<div class="pill"><div class="k">中资合计（总销量·已核品牌）</div><div class="v">{esc(cnb["total"]["value"] if False else "约21万 / ~10.5%")}</div></div>'
             f'<div class="pill"><div class="k">飞书调研口径 (1-11月)</div><div class="v">{esc(cnb["doc_share"]["value"])}</div></div></div>'
             f'<div class="note" style="margin-top:8px"><b>同比：</b>{esc(cnb["growth"])}</div>{note(cnbev["note"])}</div></div>'
             f'{chip(cnbev["src"])}</div></section>')

    # ── 3 finance ──
    fp = D.FIN_PRODUCTS; lm = D.LENDER_MIX; fc = D.FIN_CHANNELS; fr = D.FIN_RATES
    ld = D.LENDERS; ofp = D.OEM_FINANCE_PARTNERS
    h.append('<section id="finance"><div class="sec-h"><div class="num">3</div><h2>汽车金融</h2></div>'
             '<div class="sec-sub">私人新车金融渗透率 >80%；产品以 PCH/PCP 为主；主机厂金融占 84%（CR10≈90%）；经销商进件 94%。</div>')
    h.append(f'<div class="callout green" style="margin-bottom:18px"><h3>私人新车金融渗透率</h3><div class="big">{esc(D.FIN_PEN["value"])}</div>'
             f'<div class="note" style="margin-top:4px">覆盖 >80% 私人新车；消费者以月供为决策核心、对利率敏感。</div>{chip(D.FIN_PEN)}</div>')
    h.append('<div class="grid g3">')
    h.append(donut_block("金融产品结构", "按新车金融占比", "c_prod", fp["labels"], fp["data"], fp["colors"], fp["src"], fp["note"]))
    h.append(donut_block("放款机构结构（新车）", "主机厂金融 84% · " + lm["conc"]["value"], "c_lender", lm["labels"], lm["data"], lm["colors"], lm["src"]))
    h.append(donut_block("金融进件渠道", "特许经销商 94%", "c_chan", fc["labels"], fc["data"], fc["colors"], fc["src"]))
    h.append('</div>')
    # non-captive lenders — grouped cards (restrained, logo chips) + rates panel
    lender_groups = ""
    for g in ld["groups"]:
        chips = "".join(f'<div class="lendrow"><span class="nm">{logo(n)}<b>{esc(n)}</b></span>'
                        f'<span class="lendfocus">{esc(focus)}</span></div>' for n, focus, _ in g["rows"])
        lender_groups += (f'<div class="lendgrp"><div class="lendhead">{esc(g["type"])}</div>{chips}</div>')
    h.append('<div class="grid g23" style="margin-top:18px">')
    h.append(f'<div class="card"><h3>主要放款机构（非主机厂）</h3>'
             '<div class="ch-sub">仅列银行系 / 独立机构；主机厂 captive 占新车 84%（见上方结构图）</div>'
             f'<div class="lendwrap">{lender_groups}</div>{chip(ld["src"])}{note(ld["note"])}</div>')
    h.append('<div class="card"><h3>利率与消费者行为</h3><div class="stats" style="margin-top:8px">'
             f'<div class="stat"><span class="k">BoE 政策利率</span><span class="v">{esc(fr["boe"]["value"])}</span></div>'
             f'<div class="stat"><span class="k">基准区间 SONIA</span><span class="v">4.75%–5.25%</span></div>'
             f'<div class="stat"><span class="k">新车加权 APR (2023)</span><span class="v">5.9%</span></div>'
             f'<div class="stat"><span class="k">利率敏感性</span><span class="v" style="font-size:.82rem">+1% → 金融使用 −1.5~3%</span></div>'
             f'<div class="stat"><span class="k">比价 / 复购</span><span class="v" style="font-size:.82rem">46% 比价 · >80% 复购</span></div>'
             f'</div>{chip(fr["boe"])}</div>')
    h.append('</div>')
    # OEM ↔ external finance partners (non-captive brands)
    ofp_rows = ""
    for row in ofp["rows"]:
        ofp_rows += (f'<tr><td>{nm(row[0], row[0] in ofp["cn"])}</td>'
                     f'<td style="color:var(--txt2)">{esc(row[1])}</td>'
                     f'<td style="color:var(--txt2)">{esc(row[2])}</td></tr>')
    h.append(f'<div class="card" style="margin-top:18px"><h3>无 captive 品牌的外部金融合作方</h3>'
             '<div class="ch-sub">特斯拉与中资品牌通过外部银行/独立机构放款（分期 = HP/PCP；租赁 = PCH/BCH）</div>'
             f'<div class="table-wrap"><table><thead><tr>{"".join(f"<th>{esc(x)}</th>" for x in ofp["headers"])}</tr></thead>'
             f'<tbody>{ofp_rows}</tbody></table></div>{chip(ofp["src"])}{note(ofp["note"])}</div>')
    h.append('</section>')

    # ── 4 benchmark (with OEM logos) ──
    b = D.BENCHMARK
    rows = ""
    for row in b["rows"]:
        c0 = nm(row[0], row[0] in b["cn"])
        rest = "".join(f'<td>{esc(c)}</td>' for c in row[1:])
        rows += f'<tr><td>{c0}</td>{rest}</tr>'
    h.append('<section id="benchmark"><div class="sec-h"><div class="num">4</div><h2>竞品金融基准</h2></div>'
             f'<div class="sec-sub">{esc(b["note"])}</div>'
             f'<div class="card"><div class="table-wrap"><table><thead><tr>{"".join(f"<th>{esc(x)}</th>" for x in b["headers"])}</tr></thead><tbody>{rows}</tbody></table></div>{chip(b["src"])}</div></section>')

    # ── 5 insurance ──
    it = D.INS_TOP10; ic = D.INS_CHANNELS; f = D.INS_FACTS; ps = D.PREMIUM_SERIES; oi = D.OEM_INSURANCE
    line("c_prem", ps["labels"], ps["data"], "#06b6d4", "$", mark_peak=True)
    h.append('<section id="insurance"><div class="sec-h"><div class="num">5</div><h2>保险市场</h2></div>'
             '<div class="sec-sub">$28–30bn 市场；季度均价 $528→$806→$710（2021–2025）；EV 保费较燃油车高 15–25%；OEM 多以白标中介模式承接。</div>')
    h.append('<div class="grid g23">')
    h.append('<div class="card"><h3>车险公司 Top 10 — 份额与集中度</h3><div class="ch-sub">排名 · 份额 · 集中度同框</div>'
             + rank_logo_table(it["rows"], "#8b5cf6", "%")
             + f'<div class="pills"><div class="pill"><div class="k">Top 5 合计</div><div class="v">{esc(it["top5"]["value"])}</div></div>'
             f'<div class="pill"><div class="k">Top 10 合计</div><div class="v">{esc(it["top10"]["value"])}</div></div></div>'
             f'{note(it["note"])}{chip(it["src"])}</div>')
    h.append('<div class="grid" style="gap:18px">')
    h.append(donut_block("分销渠道", "直接渠道 60.2%", "c_inschan", ic["labels"], ic["data"], ic["colors"], ic["src"], ic["note"]))
    h.append('<div class="card"><h3>保险市场指标</h3><div class="stats" style="margin-top:6px">'
             f'<div class="stat"><span class="k">市场规模</span><span class="v">{esc(f["size"]["value"])}</span></div>'
             f'<div class="stat"><span class="k">全险占比</span><span class="v">{esc(f["comp"]["value"])}</span></div>'
             f'<div class="stat"><span class="k">EV 保费溢价</span><span class="v">{esc(f["ev"]["value"])}</span></div>'
             f'</div>{chip(f["size"])}</div>')
    h.append('</div></div>')
    h.append('<div class="grid g32" style="margin-top:18px">')
    h.append(f'<div class="card"><h3>平均车险保费走势 ($/年, 季度)</h3><div class="ch-sub">综合险季度均价 2021–2025（原始 £ ×1.27）</div>{cv("c_prem",210)}{chip(ps["src"])}{note(ps["note"])}</div>')
    # OEM insurance grouped by go-to-market model; each OEM as its own logo chip
    oi_blocks = ""
    for m in oi["models"]:
        chips = "".join(f'<span class="oemchip">{logo(o)}{esc(o)}{"  CN" if o in oi["cn"] else ""}</span>' for o in m["oems"])
        oi_blocks += (f'<div class="oemmodel"><div class="oemhead">{esc(m["model"])}'
                      f'<span class="oemdesc">{esc(m["desc"])}</span></div>'
                      f'<div class="oemchips">{chips}</div>'
                      f'<div class="oemdetail">{esc(m["detail"])}</div></div>')
    h.append(f'<div class="card"><h3>同业 OEM 保险落地模式</h3><div class="ch-sub">{esc(oi["note"])}</div>'
             f'<div class="oemwrap">{oi_blocks}</div>{chip(oi["src"])}</div>')
    h.append('</div></section>')

    # ── 6 regulation & policy ──
    z = D.ZEV; lf = D.LICENSE_FRAMEWORK; dca = D.DCA
    tl = "".join(f'<div class="tl"><div class="dot"></div><div class="yr">{esc(y)}</div><div class="pct">{(str(z["data"][i])+"%") if z["data"][i] is not None else "…"}</div></div>' for i, y in enumerate(z["labels"]))
    h.append('<section id="policy"><div class="sec-h"><div class="num">6</div><h2>监管与政策</h2></div>'
             '<div class="sec-sub">FCA（行为）+ PRA（审慎）双监管；按业务分层取牌，门槛由低到高；零排放车辆强制令设定电动化目标。</div>')
    # integrated block: regulators + licensing framework (§5.2)
    reg_panels = "".join(f'<div class="lic"><div class="t">{esc(a)} · {esc(b2)}</div><div class="d">{esc(c)}</div></div>' for a, b2, c in D.REGULATORS)
    lic_body = ""
    for g in lf["groups"]:
        lic_body += (f'<tr class="catrow"><td colspan="4">{esc(g["cat"])} '
                     f'<span style="color:var(--txt3);font-weight:500">({esc(g["en"])}) · 监管：{esc(g["reg"])}</span></td></tr>')
        for name, inst, scope, tier_label, tier_cls, req in g["rows"]:
            zh, en = (name.split("｜") + [""])[:2]
            lic_body += (f'<tr><td style="min-width:150px"><b>{esc(en)}</b>'
                         f'<div style="color:var(--txt3);font-size:.7rem">{esc(zh)}</div></td>'
                         f'<td style="color:var(--txt2)">{esc(inst)}</td>'
                         f'<td style="color:var(--txt2)">{esc(scope)}</td>'
                         f'<td><span class="tier {tier_cls}" title="申请门槛：{esc(req)}">{esc(tier_label)}</span></td></tr>')
    h.append('<div class="card"><h3>监管框架：机构与牌照体系</h3>'
             '<div class="ch-sub">FCA 统一发牌，银行/承保叠加 PRA；门槛标签悬停显示具体要求。</div>'
             f'<div class="grid g2" style="margin:4px 0 14px">{reg_panels}</div>'
             f'<div class="table-wrap"><table><thead><tr><th>牌照</th><th>适用机构</th><th>服务范围</th><th>门槛</th></tr></thead>'
             f'<tbody>{lic_body}</tbody></table></div>{chip(lf["src"])}</div>')
    # DCA — conduct-enforcement case (bridges FCA conduct rules → disclosure/licensing)
    h.append(f'<div class="callout" style="margin-top:18px"><h3>⚖️ 合规执法案例：DCA 佣金披露与赔偿</h3>'
             '<div class="note" style="margin:0 0 10px">FCA 就经销商自主佣金 (DCA) 未充分披露的系统性 mis-selling 启动消费者赔偿，涉及约 1,420 万笔合约；源于上述 FCA 行为监管，并强化了牌照与披露义务。</div>'
             f'<div style="display:flex;gap:36px;flex-wrap:wrap;align-items:baseline;margin:4px 0">'
             f'<div><div class="big">{esc(dca["agreements"]["value"])}</div><div class="note" style="margin:0">受影响合约</div></div>'
             f'<div><div class="big" style="color:#fca5a5">{esc(dca["payout"]["value"])}</div><div class="note" style="margin:0">潜在赔付/成本</div></div></div>'
             f'{note(dca["note"])}{chip(dca["payout"])}</div>')
    # electrification policy path
    pol = "".join(f'<div class="stat"><span class="k">{esc(p["value"])}</span><a href="{esc(p["source_url"])}" target="_blank" title="{esc(p["quote"])[:180]}" style="font-size:.66rem;color:var(--txt2);border:1px solid var(--line2);padding:1px 7px;border-radius:999px">↗</a></div>' for p in D.POLICY)
    h.append(f'<div class="card" style="margin-top:18px"><h3>电动化政策路径</h3>'
             '<div class="ch-sub">零排放车辆强制令 (Zero-Emission Vehicle Mandate) · 新能源车销量占比要求</div>'
             f'<div class="timeline">{tl}</div>{chip(z["src"])}'
             f'<div class="stats" style="margin-top:14px">{pol}</div></div></section>')

    h.append('<div class="footer">数据完整性：销量/品牌/BEV 为 SMMT 2025 全年；利率 BoE、人均可支配收入 ONS、宏观 Wikipedia；金融与保险深度数据来自飞书调研文档；保费走势 NimbleFins 季度指数（均已抓取核对，点击「来源」溯源、悬停看原文）。货币以 USD 计价（£1≈$1.27），本地英镑 £ 为侧注。少数未公开字段标注「估算」，绝不伪造来源。'
             f'<div class="srcrow">主要来源：<a href="{D.SRC_BR}" target="_blank">↗ SMMT</a><a href="{D.SRC_BOE}" target="_blank">↗ BoE</a>'
             f'<a href="{D.SRC_ONS}" target="_blank">↗ ONS</a><a href="{D.SRC_PREM}" target="_blank">↗ NimbleFins</a>'
             f'<a href="{D.DOC_MKT}" target="_blank">↗ {D.N_MKT}</a><a href="{D.DOC_INS}" target="_blank">↗ {D.N_INS}</a></div>'
             '<div style="margin-top:10px">英国专属重设计 · 配色沿用全局主题 · Logo 来源 Google favicons</div></div></div>')

    return (f'<!DOCTYPE html><html lang="zh"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>英国 · 汽车金融与保险 | Auto Finance Global</title>'
            f'<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>'
            f'<style>{CSS}</style></head><body>{"".join(h)}'
            f'<script>Chart.defaults.color="#94a3b8";Chart.defaults.font.family="Inter,Segoe UI,sans-serif";{"".join(CHARTS)}</script></body></html>')

def render(out_path=DEFAULT_OUT):
    CHARTS.clear()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, "w", encoding="utf-8").write(build())
    return out_path

if __name__ == "__main__":
    print("UK showcase ->", render())
