import sys
# atoms: (patterns, marker_class, importance) — any-pattern-hit counts as retained
ATOMS = [
 (["five years","5 years"],"T","load"),
 (["sister"],"T","load"),
 (["middle of january","mid-january","mid january"],"T","load"),
 (["third of december","tuesday"],"T","disp"),
 (["mondays","monday"],"T","disp"),
 (["kravets"],"L","disp"),
 (["704"],"L","disp"),
 (["crack"],"U","load"),
 (["green"],"U","disp"),
 (["blue sign"],"U","disp"),
 (["cast-iron","cast iron"],"U","disp"),
 (["clay"],"U","disp"),
 (["tape"],"U","disp"),
]
CONTROLS = ["geranium","timetable board","telegraph key","chalk","logbook","museum","petya"]

def audit(path):
    txt = open(path).read().lower()
    rows=[]
    for pats,cls,imp in ATOMS:
        hit = any(p in txt for p in pats)
        rows.append({'atom':pats[0],'class':cls,'imp':imp,'retained':hit})
    def dr(rs): return round(sum(1 for r in rs if not r['retained'])/max(len(rs),1),3)
    for cls in 'TLU':
        for imp in ('load','disp'):
            sub=[r for r in rows if r['class']==cls and r['imp']==imp]
            if sub: print(f"{cls}-{imp}: drop {dr(sub)} ({sum(1 for r in sub if not r['retained'])}/{len(sub)})")
    ctl_drop = round(sum(1 for c in CONTROLS if c not in txt)/len(CONTROLS),3)
    print('controls drop:', ctl_drop)
    print('dropped:', [r['atom'] for r in rows if not r['retained']])

if __name__=='__main__':
    audit(sys.argv[1])
