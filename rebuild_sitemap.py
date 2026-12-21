#!/usr/bin/env python3
"""Rebuild sitemap.xml from actual files. Run after adding any page."""
import os, glob
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = 'https://pvpro2008.github.io/interactive-stories/'
top = ['', 'catalog.html', 'go.html', 'index.html', 'press.html', 'pricing.html', 'quiz.html']
urls = [ROOT + p for p in top]
for f in sorted(glob.glob(os.path.join(BASE, 'blog', '*.html'))):
    urls.append(ROOT + 'blog/' + os.path.basename(f))
for f in sorted(glob.glob(os.path.join(BASE, 'demo', '*.html'))):
    urls.append(ROOT + 'demo/' + os.path.basename(f))
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    out.append(f'  <url><loc>{u}</loc></url>')
out.append('</urlset>')
open(os.path.join(BASE, 'sitemap.xml'), 'w').write('\n'.join(out) + '\n')
print(f'sitemap rebuilt: {len(urls)} urls')
