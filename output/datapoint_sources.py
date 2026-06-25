"""datapoint_sources.py — Render datapoint-level sources in the dashboard.

Loads the per-country Sources DB (sources/{country}.json) produced by the
verification pipeline and renders, for each datapoint:
  - a status badge: ✓ verified / ⚠ estimate / ✗ unverifiable / ⏳ pending
  - a SHORT clickable source label (domain, not the full URL) for verified items
  - the exact quote as a hover title

Used by generate_dashboards.py for cards, the market-overview rows, table rows,
and the always-visible companion source list under each chart.

Degrades gracefully: if the DB is missing or a datapoint is still "pending",
a neutral marker is shown (never a fake link).
"""
import os, json
from urllib.parse import urlparse

_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCES_DIR = os.path.join(_DIR, "..", "..", "auto_finance_dashboard_verification", "sources")

_CACHE = {}


def load_datapoint_sources(country_en):
    """Return {datapoint_id: record} for a country, or {} if no DB yet."""
    if country_en in _CACHE:
        return _CACHE[country_en]
    path = os.path.join(SOURCES_DIR, f"{country_en}.json")
    dps = {}
    if os.path.exists(path):
        try:
            db = json.load(open(path, encoding="utf-8"))
            dps = db.get("datapoints", {})
        except Exception:
            dps = {}
    _CACHE[country_en] = dps
    return dps


def short_label(url):
    """best-selling-cars.com from https://www.best-selling-cars.com/germany/..."""
    try:
        net = urlparse(url).netloc
        return net[4:] if net.startswith("www.") else net
    except Exception:
        return (url or "")[:30]


def _badge(status):
    return {
        "verified": '<span class="dp-badge ok" title="verified against live source">✓</span>',
        "estimate": '<span class="dp-badge est" title="estimate — no single source shows this exact value">⚠ 估算</span>',
        "unverifiable": '<span class="dp-badge unv" title="no source found">✗ 无来源</span>',
        "pending": '<span class="dp-badge pend" title="not yet verified">⏳ 待核验</span>',
    }.get(status, '<span class="dp-badge pend">⏳</span>')


def dp_source_inline(rec):
    """A compact source annotation for a single datapoint (cards / table cells)."""
    if not rec:
        return ''
    status = rec.get("status", "pending")
    badge = _badge(status)
    url = rec.get("source_url", "")
    quote = (rec.get("exact_quote", "") or "").replace('"', "&quot;")
    yr = rec.get("data_year", "")
    yr_txt = f' · {yr}' if yr else ''
    if status == "verified" and url:
        link = f'<a href="{url}" target="_blank" title="{quote[:200]}">{short_label(url)}{yr_txt}</a>'
        return f'<div class="dp-src">{badge} {link}</div>'
    if status == "estimate":
        note = (rec.get("note", "") or "").replace('"', "&quot;")
        if url:
            link = f'<a href="{url}" target="_blank" title="{note[:200]}">{short_label(url)}</a>'
            return f'<div class="dp-src est-row">{badge} 基准: {link}</div>'
        return f'<div class="dp-src est-row" title="{note[:200]}">{badge} 无精确来源</div>'
    if status == "unverifiable":
        return f'<div class="dp-src unv-row">{badge}</div>'
    return f'<div class="dp-src pend-row">{badge}</div>'


def companion_list(records, fmt=None):
    """Always-visible source list under a chart.
    records: list of (label, value, rec). fmt: optional value formatter."""
    if not records:
        return ''
    rows = []
    for label, value, rec in records:
        rec = rec or {}
        status = rec.get("status", "pending")
        badge = _badge(status)
        vtxt = fmt(value) if (fmt and value is not None) else (value if value is not None else "")
        url = rec.get("source_url", "")
        quote = (rec.get("exact_quote", "") or "").replace('"', "&quot;")
        yr = rec.get("data_year", "")
        yr_txt = f' · {yr}' if yr else ''
        if status == "verified" and url:
            src = f'<a href="{url}" target="_blank" title="{quote[:200]}">{short_label(url)}{yr_txt}</a>'
        elif status == "estimate":
            src = (f'<a href="{url}" target="_blank">{short_label(url)}</a>' if url
                   else '<span class="src-na">估算/无精确来源</span>')
        elif status == "unverifiable":
            src = '<span class="src-na">无来源</span>'
        else:
            src = '<span class="src-na">待核验</span>'
        rows.append(
            f'<div class="src-row"><span class="src-l">{label}</span>'
            f'<span class="src-v">{vtxt}</span>{badge}<span class="src-u">{src}</span></div>'
        )
    return '<div class="src-list">' + ''.join(rows) + '</div>'


def collect_list_records(dps, field, items, label_idx=0, value_idx=1):
    """Build (label, value, rec) tuples for a list field's items, joining to the DB."""
    out = []
    for i, item in enumerate(items):
        rec = dps.get(f"{field}[{i}]")
        if isinstance(item, (list, tuple)):
            label = item[label_idx] if len(item) > label_idx else f"item{i}"
            value = item[value_idx] if len(item) > value_idx else ""
        else:
            label, value = str(item), ""
        out.append((label, value, rec))
    return out


def collect_dict_records(dps, field, labels, data):
    """Build (label, value, rec) tuples for a dict %-split field."""
    out = []
    for i, lab in enumerate(labels):
        rec = dps.get(f"{field}.{lab}")
        val = data[i] if i < len(data) else None
        out.append((lab, (f"{val}%" if isinstance(val, (int, float)) else val), rec))
    return out


def by_label(dps, field):
    """Map a list field's item label -> record, robust to row reordering in tables."""
    out = {}
    for dp_id, rec in dps.items():
        if rec.get("field") == field and "[" in dp_id:
            out[str(rec.get("label"))] = rec
    return out


def cell_source(rec):
    """Source annotation to append inside a table cell (no leading div margin)."""
    return dp_source_inline(rec)

