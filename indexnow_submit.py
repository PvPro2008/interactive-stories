#!/usr/bin/env python3
"""Submit new/changed URLs to IndexNow (Bing/Yandex fast indexing).
Usage: python3 indexnow_submit.py <url1> [url2 ...]  — or no args to submit all sitemap urls."""
import json, sys, urllib.request, re, time
KEY = '2ef79f5e9a9b650f4b93f0e410e77d1f'
KEYLOC = f'https://pvpro2008.github.io/interactive-stories/{KEY}.txt'
def submit(urls):
    for i in range(0, len(urls), 100):
        batch = urls[i:i+100]
        payload = {'host': 'pvpro2008.github.io', 'key': KEY, 'keyLocation': KEYLOC, 'urlList': batch}
        req = urllib.request.Request('https://api.indexnow.org/indexnow', data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json; charset=utf-8'})
        try:
            r = urllib.request.urlopen(req, timeout=20)
            print(f'{len(batch)} urls: {r.status}')
        except Exception as e:
            print('err:', str(e)[:100])
        time.sleep(2)
if __name__ == '__main__':
    urls = sys.argv[1:]
    if not urls:
        sm = open('sitemap.xml').read()
        urls = re.findall(r'<loc>(https://pvpro2008\.github\.io/[^<]+)</loc>', sm)
    submit(urls)
