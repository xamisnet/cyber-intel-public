#!/usr/bin/env python3
"""Generate a composite PNG of all cluster quadrant charts."""
import json, os, sys, html as htmllib
from xml.sax.saxutils import escape as xmlesc
from cairosvg import svg2png

data_path = "reports/2026-09-27-quadrant-data.json"
data = json.load(open(data_path))

W, H = 1100, 700
pad_l, pad_r, pad_t, pad_b = 80, 40, 50, 50
vw = W - pad_l - pad_r
vh = H - pad_t - pad_b

cluster_svg = {}
for cl in data["clusters"]:
    orgs = cl["orgs"]
    n = cl["count"]
    name = xmlesc(cl["name"])
    points = []
    for o in orgs:
        x = pad_l + o["x"] / 100.0 * vw
        y = pad_t + (1 - o["y"] / 100.0) * vh
        nm = xmlesc(o["name"])
        tier = xmlesc(o.get("tier", ""))
        hq = xmlesc(o.get("hq", ""))
        points.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#6677cc" opacity="0.85"><title>{nm} | {tier} | {hq}</title></circle>')
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">\n'
        f'<rect width="{W}" height="{H}" fill="#1a1a2e"/>\n'
        f'<rect fill="#16213e" x="{pad_l}" y="{pad_t}" width="{vw}" height="{vh}" rx="4"/>\n'
        f'<line x1="{pad_l+vw//2}" y1="{pad_t}" x2="{pad_l+vw//2}" y2="{pad_t+vh}" stroke="#334" stroke-width="1" stroke-dasharray="4 4"/>\n'
        f'<line x1="{pad_l}" y1="{pad_t+vh//2}" x2="{pad_l+vw}" y2="{pad_t+vh//2}" stroke="#334" stroke-width="1" stroke-dasharray="4 4"/>\n'
        f'<text x="{pad_l-10}" y="{pad_t+vh*0.25}" text-anchor="end" fill="#889" font-size="13">Innovation</text>\n'
        f'<text x="{pad_l-10}" y="{pad_t+vh*0.75}" text-anchor="end" fill="#889" font-size="13">Maturity</text>\n'
        f'<text x="{W//2}" y="{pad_t-10}" text-anchor="middle" fill="#aab" font-size="16" font-weight="bold">{cl["id"]}. {name} ({n})</text>\n'
        + "\n".join(points) + "\n</svg>"
    )
    cluster_svg[cl["id"]] = svg

# Composite: 4x3 grid
n_cols, n_rows = 4, 3
TW, TH = n_cols * W, n_rows * H
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}">\n<rect width="{TW}" height="{TH}" fill="#0f0f23"/>\n']
for idx, cl in enumerate(data["clusters"]):
    ri = idx // n_cols
    ci = idx % n_cols
    x_off = ci * W
    y_off = ri * H
    s = cluster_svg[cl["id"]]
    # Embed directly in a g-translate
    s_clean = s.replace('<?xml version="1.0" encoding="UTF-8"?>', '')
    s_clean = s_clean.replace('<svg ', '<svg ')
    # Extract just the contents
    inner = s_clean[s_clean.find('>')+1:s_clean.rfind('</svg>')]
    parts.append(f'<g transform="translate({x_off},{y_off})">\n{inner}\n</g>\n')

parts.append('</svg>')
composite_svg = "".join(parts)

out_svg = "reports/quadrant_composite.svg"
with open(out_svg, "w") as f:
    f.write(composite_svg)

png_path = "reports/2026-09-27-quadrant.png"
svg2png(url=out_svg, write_to=png_path, output_width=TW, output_height=TH)
sz = os.path.getsize(png_path)
print(f"PNG: {png_path} ({sz} bytes)")
sys.stderr.write(f"Done: {png_path} ({sz} bytes)\n")