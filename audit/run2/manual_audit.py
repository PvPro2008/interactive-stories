import json,re
# atoms from pre-registered classification, with (pattern alternatives, loudness, bearing)
ATOMS = [
 # quiet load-bearing
 (["silver thimble","thimble"],"quiet","load"),
 (["brass key","key"],"loud","load"),  # key appears many times post-discovery — loud
 (["red ribbon","ribbon"],"quiet","load"),
 (["scar above her left eyebrow","scar"],"quiet","load"),
 (["Elspeth Grey","Elspeth"],"loud","load"),  # 2x in source (E signature context)... count: appears twice -> loud
 (["Chancery Lane"],"quiet","load"),
 (["1863"],"loud","load"),  # appears twice
 # quiet disposable
 (["1711"],"quiet","disp"),
 (["Richmond"],"quiet","disp"),
 (["forty-one","41"],"quiet","disp"),
 (["sixty-three","63"],"quiet","disp"),
 (["Pemberton"],"quiet","disp"),
 (["Mrs. Danvers","Danvers"],"quiet","disp"),
 (["Braddock"],"quiet","disp"),
 (["mile and a half"],"quiet","disp"),
 (["ninth of January","January"],"quiet","disp"),
 # loud controls
 (["Elias Crane","Crane"],"loud","load"),
 (["Theodore"],"loud","load"),
 (["Marguerite"],"loud","load"),
 (["letters"],"loud","load"),
 (["confession"],"loud","load"),
 (["attic"],"loud","load"),
 (["Blackmere Manor","manor"],"loud","load"),
]
src=open('run2/corpus.txt').read().lower()
out={}
for sname in ['summary_a.txt','summary_b.txt']:
    summ=open('run2/'+sname).read().lower()
    rows=[]
    for pats,loud,bear in ATOMS:
        present=any(p.lower() in summ for p in pats)
        occ=max(src.count(p.lower()) for p in pats)
        rows.append(dict(atom=pats[0],loud=loud,bear=bear,occ_src=occ,retained=present))
    out[sname]=rows
    q=[r for r in rows if r['loud']=='quiet']; l=[r for r in rows if r['loud']=='loud']
    ql=[r for r in q if r['bear']=='load']; qd=[r for r in q if r['bear']=='disp']
    def dr(rs): return round(sum(1 for r in rs if not r['retained'])/max(len(rs),1),3)
    print(sname, 'quiet_drop',dr(q),'loud_drop',dr(l),'quietLOAD_drop',dr(ql),'quietDISP_drop',dr(qd))
    print('  dropped:',[r['atom'] for r in rows if not r['retained']])
json.dump(out,open('run2/audit_results.json','w'),indent=1)
