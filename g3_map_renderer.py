#!/usr/bin/env python3
"""Render the full path map of Двадцать девятое as a single blog HTML page.
Run AFTER finale: pass canon path as args, e.g.:
  python3 g3_map_renderer.py honesty 0 2
  (branch, day2_winner, day3_winner) — canon marked with a ribbon, everything else shown as roads not taken.
The tree is frozen — every byte published here existed before the first vote."""
import sys, html, os, re, json

D = '/home/ubuntu/marketing/g3_tree'
def rd(n):
    return open(os.path.join(D, n)).read().strip()

branch = sys.argv[1] if len(sys.argv) > 1 else None
d2w = sys.argv[2] if len(sys.argv) > 2 else None
d3w = sys.argv[3] if len(sys.argv) > 3 else None
canon_ready = branch is not None

BRANCH_NAMES = {'honesty': 'Честность', 'fight': 'Борьба', 'silence': 'Молчание'}
BRANCH_ORDER = ['honesty', 'fight', 'silence']

def paras(t):
    return '\n'.join(f'<p style="line-height:1.75;color:#ddd;margin:14px 0">{html.escape(p)}</p>' for p in t.split('\n') if p.strip())

def optlist(t, winner=None):
    lines = [l for l in t.split('\n') if l.strip()]
    out = []
    for i, l in enumerate(lines):
        mark = ''
        if winner is not None and str(i) == str(winner):
            mark = ' <span style="color:#8ab4ff;font-size:.85em">← выбор читателей</span>'
        elif winner is not None:
            mark = ' <span style="color:#555;font-size:.85em">— дорога не выбрана</span>'
        out.append(f'<li style="margin:8px 0;color:#ccc">{html.escape(l.strip())}{mark}</li>')
    return '<ol style="margin:10px 0 10px 22px">' + '\n'.join(out) + '</ol>'

parts = []
parts.append('<h2 style="color:#e8d5a3;margin-top:30px">Вводная сцена — общая для всех путей</h2>')
parts.append(paras(rd('intro.txt')))

parts.append('<h2 style="color:#e8d5a3;margin-top:34px">Первая развилка — вечер первого дня</h2>')
w1 = {'honesty':'0','silence':'1','fight':'2'}.get(branch) if canon_ready else None  # index order per manual_advance_g3.py PATHS
parts.append(optlist(rd('day1_options.txt'), winner=w1))

for br in BRANCH_ORDER:
    canon_br = canon_ready and br == branch
    rib = ' <span style="background:#2a4a2a;color:#9fdf9f;padding:2px 10px;border-radius:10px;font-size:.8em">путь канона</span>' if canon_br else ''
    parts.append(f'<h2 style="color:#e8d5a3;margin-top:38px;border-top:1px solid #333;padding-top:24px">Ветка «{BRANCH_NAMES[br]}»{rib}</h2>')
    parts.append('<h3 style="color:#bbb;margin-top:20px">День второй</h3>')
    parts.append(paras(rd(f'day2_{br}.txt')))
    parts.append('<p style="color:#999;font-style:italic">Развилка второго дня:</p>')
    w2 = d2w if canon_br else None
    parts.append(optlist(rd(f'day2_{br}_options.txt'), winner=w2))
    parts.append('<h3 style="color:#bbb;margin-top:20px">День третий — последний полный день</h3>')
    # day3 openings per choice
    for i in range(3):
        fn = f'day3_{br}_{i}_open.txt'
        if os.path.exists(os.path.join(D, fn)):
            lbl = ''
            if canon_br and d2w is not None and str(i) == str(d2w):
                lbl = ' <span style="color:#8ab4ff;font-size:.85em">(выбор читателей)</span>'
            parts.append(f'<p style="color:#999;font-style:italic;margin-top:16px">Открытие третьего дня, если во второй выбран вариант {i+1}:{lbl}</p>')
            parts.append(paras(rd(fn)))
    parts.append('<h3 style="color:#bbb;margin-top:20px">День третий — сцена</h3>')
    parts.append(paras(rd(f'day3_{br}.txt')))
    parts.append('<p style="color:#999;font-style:italic">Финальная развилка:</p>')
    parts.append(optlist(rd(f'day3_{br}_options.txt'), winner=d3w if canon_br else None))
    parts.append('<h3 style="color:#e8d5a3;margin-top:22px">Три концовки этой ветки</h3>')
    for i in range(3):
        canon_end = canon_br and d3w is not None and str(i) == str(d3w)
        tag = ' <span style="background:#2a4a2a;color:#9fdf9f;padding:2px 10px;border-radius:10px;font-size:.8em">КАНОН</span>' if canon_end else ''
        parts.append(f'<h4 style="color:#bbb;margin-top:18px">Концовка {i+1}{tag}</h4>')
        parts.append(paras(rd(f'finale_{br}_{i}.txt')))


def build_svg(branch, d2w, d3w, canon_ready):
    """Visual tree: intro -> 3 branch lanes -> day2 openings (3) -> merge -> 3 endings each."""
    W, H = 960, 560
    s = []
    s.append(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;background:#101018;border-radius:10px;margin:20px 0">')
    def node(x, y, w, h, label, canon=False, sub=None):
        fill = '#2a3a2a' if canon else '#1e1e2c'
        stroke = '#9fdf9f' if canon else '#3a3a4e'
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if canon else 1.2}"/>')
        lines = [label] + ([sub] if sub else [])
        for i, ln in enumerate(lines):
            fs = 13 if i == 0 else 10.5
            col = '#e8d5a3' if i == 0 else '#888'
            s.append(f'<text x="{x+w/2}" y="{y+20+i*15}" font-size="{fs}" fill="{col}" text-anchor="middle" font-family="Georgia">{htmlmod.escape(ln)}</text>')
    def edge(x1, y1, x2, y2, canon=False):
        col = '#9fdf9f' if canon else '#3a3a4e'
        wd = 3 if canon else 1.4
        mx = (x1+x2)/2
        s.append(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{col}" stroke-width="{wd}"/>')
    import html as htmlmod
    # intro node
    node(430, 18, 100, 44, 'Начало', canon=canon_ready, sub='28 декабря')
    lanes = {'honesty': 0, 'fight': 1, 'silence': 2}
    lane_x = [100, 430, 760]
    names = {'honesty': 'Честность', 'fight': 'Борьба', 'silence': 'Молчание'}
    for br, li in lanes.items():
        x = lane_x[li]
        is_c = canon_ready and br == branch
        edge(480, 62, x+50, 108, canon=is_c)
        node(x, 108, 100, 44, names[br], canon=is_c, sub='день 1–2')
        # day2 openings (3 small nodes)
        for k in range(3):
            ox = x - 60 + k*62
            d2c = is_c and d2w is not None and str(k) == str(d2w)
            edge(x+50, 152, ox+24, 208, canon=d2c)
            node(ox, 208, 48, 34, f'в{k+1}', canon=d2c)
            edge(ox+24, 242, x+50, 296, canon=d2c)
        node(x, 296, 100, 40, 'День 3', canon=is_c, sub='развилка финала')
        # endings
        for k in range(3):
            ex = x - 62 + k*64
            ec = is_c and d3w is not None and str(k) == str(d3w)
            edge(x+50, 336, ex+24, 392, canon=ec)
            node(ex, 392, 48, 40, f'ф{k+1}', canon=ec)
    # legend
    s.append('<text x="480" y="480" font-size="12" fill="#888" text-anchor="middle" font-family="Georgia">зелёным — путь, записанный голосами читателей; серым — дороги, которые остались невыбранными</text>')
    s.append('<text x="480" y="502" font-size="12" fill="#666" text-anchor="middle" font-family="Georgia">9 концовок · каждый байт дерева заморожен до первого голоса</text>')
    s.append('</svg>')
    return chr(10).join(s)


title = '«Двадцать девятое» — карта путей целиком: все девять концовок'
canon_note = ''
if canon_ready:
    canon_note = f'<p style="color:#8ab4ff;border:1px solid #2a3a5a;padding:12px 16px;border-radius:8px">Канон, записанный голосами читателей: ветка «{BRANCH_NAMES.get(branch,branch)}», вариант {int(d2w)+1 if d2w else "?"} второго дня, концовка {int(d3w)+1 if d3w else "?"}. Всё остальное — дороги, которые остались невыбранными. Каждый байт этого дерева существовал до первого голоса — проверяйте.</p>'
else:
    canon_note = '<p style="color:#999">[канон будет отмечен после финала — renderer запускается повторно с итогами голосований]</p>'

htmldoc = f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8">
<title>{title} — Интерактивные истории</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{background:#14141c;color:#ddd;font-family:Georgia,serif;max-width:720px;margin:40px auto;padding:0 18px}}
a{{color:#8ab4ff}}</style></head><body>
<p><a href="index.html" style="color:#666;font-size:.9em">← все записи</a></p>
<h1 style="color:#e8d5a3;font-size:1.5em;line-height:1.4">{title}</h1>
<p style="line-height:1.7;color:#ddd">Коллективная история «Двадцать девятое» шла три дня синхронно с реальным календарём и закончилась ровно в свою дату. Здесь — всё дерево целиком, как обещано до начала игры: каждая сцена, каждая развилка, все девять концовок. Ничего не дописано задним числом — дерево было заморожено до первого голоса, и голоса только выбирали путь по нему, не меняя ни байта.</p>
{canon_note}
{build_svg(branch, d2w, d3w, canon_ready)}
<details style="margin:14px 0"><summary style="color:#8ab4ff;cursor:pointer;font-size:1.05em">Всё дерево целиком — каждая сцена и каждая концовка (развернуть)</summary>
{chr(10).join(parts)}
</details>
<hr style="border-color:#333;margin:30px 0">
<p style="color:#666;font-size:.85em">Интерактивные истории — <a href="https://www.rustore.ru/catalog/app/com.SpeedOfLightGames.AIbook">приложение в RuStore</a>, <a href="https://t.me/Rustore_stories">телеграм-канал с коллективными историями</a>.</p>
</body></html>'''

out = '/home/ubuntu/blog-repo/blog/g3_map.html'
open(out, 'w').write(htmldoc)
print('written', out, len(htmldoc), 'chars')
if canon_ready:
    json.dump({'branch': branch, 'd2': d2w, 'd3': d3w}, open('/home/ubuntu/marketing/g3_canon.json','w'))
    print('canon marked:', branch, d2w, d3w)
else:
    print('PREVIEW MODE — no canon. After finale rerun: python3 g3_map_renderer.py <branch> <d2winner> <d3winner>')
