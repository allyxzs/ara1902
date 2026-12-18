"""Deterministic SVG bar chart of days to expiry (clamped at 0, cap 90)."""

COLORS = {"expired": "#f87171", "expiring": "#fbbf24", "ok": "#4ade80"}


def grafico_svg(res):
    rows = [i for i in res["items"] if i["days_to_expiry"] is not None]
    h = 90 + len(rows) * 54
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d" font-family="sans-serif">' % h,
           '<rect width="760" height="%d" fill="#0b1220"/>' % h,
           '<text x="32" y="44" fill="#eef4fb" font-size="24" font-weight="bold">ARA 1902 · days to expiry</text>']
    for idx, item in enumerate(rows):
        y = 72 + idx * 54
        days = item["days_to_expiry"]
        w = min(max(days, 0), 90) / 90 * 380
        out.append('<text x="32" y="%d" fill="#c8d6e4" font-size="16">%s</text>' % (y + 20, item["name"]))
        out.append('<rect x="240" y="%d" width="%.1f" height="26" rx="13" fill="%s"/>'
                   % (y, max(w, 6), COLORS[item["status"]]))
        out.append('<text x="%.1f" y="%d" fill="#eef4fb" font-size="16" font-weight="bold">%d d</text>'
                   % (252 + max(w, 6), y + 20, days))
    out.append("</svg>")
    return "\n".join(out) + "\n"
