"""Arrange unchanged source images and labels; requires Inkscape for PNG exports."""
from pathlib import Path
import html, json, math, subprocess, textwrap

ROOT=Path(__file__).resolve().parent
items=json.loads((ROOT/'source-roster.json').read_text())
for page in range(2):
    group=items[page*12:(page+1)*12]
    width=1200;cell=400;row_height=468;height=54+4*row_height
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}">', '<rect width="100%" height="100%" fill="#f4f1e9"/>',f'<text x="14" y="32" font-family="DejaVu Sans,sans-serif" font-size="24">Bestsellers batch 02 · references {page*12+1}–{page*12+12}</text>']
    for i,p in enumerate(group):
        x=i%3*cell;y=54+i//3*row_height
        parts.append(f'<image x="{x+8}" y="{y}" width="384" height="384" preserveAspectRatio="xMidYMid meet" xlink:href="{html.escape(p["image"])}"/>')
        parts.append(f'<text x="{x+10}" y="{y+407}" font-family="DejaVu Sans,sans-serif" font-size="16" font-weight="bold">{p["id"]} · {html.escape(p["shop_name"])}</text>')
        for n,line in enumerate(textwrap.wrap(p['title'],width=48)[:2]):
            parts.append(f'<text x="{x+10}" y="{y+430+n*19}" font-family="DejaVu Sans,sans-serif" font-size="13">{html.escape(line)}</text>')
    parts.append('</svg>')
    svg=ROOT/f'retained-{page+1}.svg';svg.write_text('\n'.join(parts)+'\n')
    subprocess.run(['inkscape',str(svg),'--export-filename='+str(svg.with_suffix('.png'))],check=True,capture_output=True)
    print(svg.with_suffix('.png').name)
