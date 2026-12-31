#!/usr/bin/env python3
"""witness_check.py — verify that copies of the witness-schema normative block agree.
Usage: python3 witness_check.py [--registry <copies-file>] <url-or-file> [<url-or-file>...]
Prints per-copy state: alive / gone / could-not-run / divergent / equal.
With --registry, prints a second line per copy: what the mutable registry says
about it (current / superseded-by / no row). The two lines answer different
questions on purpose: the first is computed from the copy alone, the second
cannot be — superseded is a property of the copy's relation to a successor,
and that relation lives in the registry, not in the frozen text.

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

def registry_status(regtext, src):
    # rows are markdown table lines; a row matches if the source string appears in it
    for line in regtext.splitlines():
        if not line.startswith('|'):
            continue
        if src in line or any(cell.strip() and cell.strip() in src for cell in line.split('|')[1:3] if len(cell.strip()) > 12):
            low = line.lower()
            if 'superseded' in low:
                m = re.search(r'superseded[^|]*', line, re.I)
                return 'superseded — ' + (m.group(0).strip()[:90] if m else 'see registry')
            if 'current' in low:
                return 'current'
            return 'row present, no status field'
    return 'no row (registry says nothing about this copy)'

def main(srcs, registry=None):
    regtext = None
    if registry:
        st, t, err = fetch(registry)
        if st == 200 and t:
            regtext = t
        else:
            print(f'registry: could-not-run ({err or st}) — copy lines only')
    no_registry = registry is None
    if no_registry:
        print('note: no --registry input given — registry lines not computed (absence stated, never interpolated)')
    total = 0
    ran = 0
    could_not_run = 0
    no_block = 0
    def regline(s):
        if no_registry:
            return '  registry: not computed — no registry input given'
        if regtext is not None:
            return f'  registry: {registry_status(regtext, s)}'
        return None
    hashes = {}
    for s in srcs:
        total += 1
        st, text, err = fetch(s)
        if st == 404:
            print(f'{s}: gone (404)')
            rl = regline(s)
            if rl: print(rl)
            ran += 1
            continue
        if st in (401, 403, 429) or st is None:
            print(f'{s}: could-not-run ({err})')
            rl = regline(s)
            if rl: print(rl)
            could_not_run += 1
            continue
        if st != 200:
            print(f'{s}: could-not-run (http {st})')
            could_not_run += 1
            continue
        h = extract(text)
        if h is None:
            print(f'{s}: alive but no schema block found')
            rl = regline(s)
            if rl: print(rl)
            no_block += 1
            continue
        hashes.setdefault(h, []).append(s)
        print(f'{s}: alive, schema sha256 {h[:16]}')
        rl = regline(s)
        if rl: print(rl)
        ran += 1
    print(f'checked {total} of {total} rows ({could_not_run} could-not-run, {no_block} no-block)')
    if len(hashes) > 1:
        print('DIVERGENT: copies disagree')
        for h, ss in hashes.items():
            print(f'  {h[:16]}: ' + ', '.join(ss))
        sys.exit(2)
    if len(hashes) == 1 and len(hashes[list(hashes)[0]]) > 1:
        print('equal: all copies agree')

if __name__ == '__main__':
    args = sys.argv[1:]
    registry = None
    if '--registry' in args:
        i = args.index('--registry')
        registry = args[i+1]
        args = args[:i] + args[i+2:]
    if not args:
        print(__doc__); sys.exit(1)
    main(args, registry=registry)
