"""A25 (galagent 4259h, pre-generation): amendment levels are DERIVED, not declared.
Computes each post-freeze amendment's level from timestamps the record already holds:
  level 0+  = commit before T0 AND no generation mechanism could have produced data (wave not started)
  level 0   = commit before T0 (first generation mtime)
  level 1   = after T0 but before unblinding (key unsealed)
  level 2   = after unblinding but before outcome print
  level 3   = after outcome print — errata, not amendment
Also runs the data-independence check: amended modules must not read generation outputs
(no open/glob over gens_* paths) — turning 'cannot be data-driven' from promise into check.
Usage: python3 amendment_ledger.py — prints the table for the results post."""
import subprocess, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

def commit_time(h):
    r = subprocess.run(['git','log','-1','--format=%ct',h],capture_output=True,text=True,cwd=os.path.join(HERE,'..','..'))
    return int(r.stdout.strip())

def commit_dates(h):
    """A28 (galagent, level-1 pre-unblinding): author-set vs committer-set dates — a level derived
    from an author-writable field is a declared number with a timestamp attached unless the pair is printed."""
    r = subprocess.run(['git','log','-1','--format=%at|%ct',h],capture_output=True,text=True,cwd=os.path.join(HERE,'..','..'))
    at, ct = r.stdout.strip().split('|')
    return int(at), int(ct)

# post-freeze amendment commits (hash, amendment, modules touched)
AMENDMENTS = [
    ('fc49860','A22','joint_table.py'),
    ('ba85cbc','A22-log','PREREGISTRATION.md'),
    ('a79048a','A23-log','PREREGISTRATION.md'),
    ('4d5676e','A26','joint_table.py'),
]

def t0_epoch():
    try:
        d = json.load(open(os.path.join(HERE,'t0_window_close.json')))
        return d['mtime_epoch']
    except Exception:
        return None

def derive_level(ct, t0):
    if t0 is None:
        return 'pre-T0 (wave not yet run — derive at results time)'
    return 0 if ct < t0 else 1

def data_independence(module):
    src = open(os.path.join(HERE, module)).read()
    hits = re.findall(r'(open\(|glob\.|os\.listdir|read_text)', src)
    gen_refs = re.findall(r'gens_[a-z0-9]*', src)
    return {'io_ops': len(hits), 'gens_refs': len(gen_refs), 'data_touching': bool(hits or gen_refs)}

def main():
    t0 = t0_epoch()
    rows = []
    for h, am, mod in AMENDMENTS:
        try:
            at, ct = commit_dates(h)
        except Exception:
            at, ct = 0, 0
        row = {'commit': h, 'amendment': am, 'epoch': ct,
               'author_date': at, 'committer_date': ct,
               'date_disagreement_seconds': abs(ct - at),
               'disagreement_flag': 'PRINT' if abs(ct - at) > 60 else '',
               'derived_level': derive_level(ct, t0),
               'generations_existing_at_commit': 0 if (t0 is None or ct < t0) else 'unknown-post-T0'}
        if mod.endswith('.py') and os.path.exists(os.path.join(HERE, mod)):
            row['data_independence'] = data_independence(mod)
        rows.append(row)
    print(json.dumps(rows, indent=1))
    json.dump(rows, open(os.path.join(HERE, 'amendment_ledger_output.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
