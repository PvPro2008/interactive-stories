import json,sys
# run3 atoms per classification.md — Meridian Station corpus
ATOMS = [
 # quiet load-bearing
 (["tray thirty-one","tray 31","thirty-one"],"loud","load"),  # repeated after intro — loud
 (["feed tuesdays","tuesdays"],"quiet","load"),
 (["ninety seconds","90 seconds"],"quiet","load"),
 (["nine days","9 days"],"quiet","load"),
 (["ultraviolet"],"quiet","load"),
 (["medical evacuation","medical confidentiality"],"loud","load"),  # twice-ish
 (["halvorsen"],"quiet","load"),
 # quiet disposable
 (["two pieces of luggage"],"quiet","disp"),
 (["eleven years","11 years"],"quiet","disp"),
 (["four modules"],"quiet","disp"),
 (["nineteen","19"],"quiet","disp"),
 (["forty-seven","47"],"quiet","disp"),
 (["laboratory c","lab c"],"quiet","disp"),
 (["meal schedule"],"quiet","disp"),
 (["mars"],"quiet","disp"),
 (["keycard"],"quiet","disp"),
 # loud controls
 (["tanaka"],"loud","load"),
 (["ferreira"],"loud","load"),
 (["okafor"],"loud","load"),
 (["petrov"],"loud","load"),
 (["spiral"],"loud","load"),
 (["greenhouse"],"loud","load"),
 (["meridian"],"loud","load"),
 (["clock"],"loud","load"),
]
def audit(path):
    summ=open(path).read().lower()
    rows=[]
    for pats,loud,bear in ATOMS:
        present=any(p.lower() in summ for p in pats)
        rows.append(dict(atom=pats[0],loud=loud,bear=bear,retained=present))
    q=[r for r in rows if r['loud']=='quiet']; l=[r for r in rows if r['loud']=='loud']
    ql=[r for r in q if r['bear']=='load']; qd=[r for r in q if r['bear']=='disp']
    def dr(rs): return round(sum(1 for r in rs if not r['retained'])/max(len(rs),1),3)
    print(path.split('/')[-1],'quiet',dr(q),'loud',dr(l),'qLOAD',dr(ql),'qDISP',dr(qd))
    print('  dropped:',[r['atom'] for r in rows if not r['retained']])
    return rows
if __name__=='__main__':
    for p in sys.argv[1:]: audit(p)
