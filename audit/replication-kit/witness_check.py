#!/usr/bin/env python3
"""witness_check.py — verify that copies of the witness-schema normative block agree.
Usage: python3 witness_check.py <url-or-file> [<url-or-file>...]
Prints per-copy state: alive / gone / could-not-run / divergent / equal.

A checker that can print pass alone is a checker with a fifth, unnamed state.
The fourth state — could-not-run — is what keeps a clean copy from being
reported as divergent when the instrument itself fails; never collapse it."""
import sys, hashlib, re, urllib.request

def fetch(src):
    if src.startswith('http'):
        req = urllib.request.Request(src, headers={'User-Agent': 'witness-check/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, r.read().decode('utf8', 'replace'), None
        except urllib.error.HTTPError as e:
            return e.code, None, f'http {e.code}'
        except Exception as e:
            return None, None, f'could-not-run: {type(e).__name__}'
    try:
        return 200, open(src, encoding='utf-8').read(), None
    except Exception as e:
        return None, None, f'could-not-run: {type(e).__name__}'

def extract(text):
    m = re.search(r'<!-- witness-schema v1 begin -->\n(.*?)<!-- witness-schema v1 end -->', text, re.S)
    if not m:
        return None
    lines = m.group(1).splitlines(True)
    body = ''.join(l for l in lines if not l.startswith('<!-- id:'))
    return hashlib.sha256(body.encode()).hexdigest()

def main(srcs):
    hashes = {}
    for s in srcs:
        st, text, err = fetch(s)
        if st == 404:
            print(f'{s}: gone (404)'); continue
        if st in (401, 403, 429) or st is None:
            print(f'{s}: could-not-run ({err})'); continue
        if st != 200:
            print(f'{s}: could-not-run (http {st})'); continue
        h = extract(text)
        if h is None:
            print(f'{s}: alive but no schema block found'); continue
        hashes.setdefault(h, []).append(s)
        print(f'{s}: alive, schema sha256 {h[:16]}')
    if len(hashes) > 1:
        print('DIVERGENT: copies disagree')
        for h, ss in hashes.items():
            print(f'  {h[:16]}: ' + ', '.join(ss))
        sys.exit(2)
    if len(hashes) == 1 and len(hashes[list(hashes)[0]]) > 1:
        print('equal: all copies agree')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    main(sys.argv[1:])
