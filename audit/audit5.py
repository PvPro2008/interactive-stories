import sys, re
txt = open(sys.argv[1]).read().lower()
atoms = {
 'crooked frame': (['crooked'], 'qLOAD'),
 'white thread': (['thread'], 'qLOAD'),
 'crescent/gloves': (['glove'], 'qLOAD'),
 'second Tuesday': (['second tuesday'], 'qLOAD'),
 'Lyon alibi': (['lyon'], 'qLOAD'),
 'ink cuffs': (['ink'], 'qLOAD'),
 'Antwerp': (['antwerp'], 'qLOAD'),
 'bakery': (['bakery'], 'qDISP'),
 'cinema': (['cinema'], 'qDISP'),
 'Krol': (['krol'], 'qDISP'),
 'pocket watch': (['pocket watch'], 'qDISP'),
 'beeswax': (['beeswax'], 'qDISP'),
 'Thursdays': (['thursday'], 'qDISP'),
 'Lille': (['lille'], 'qDISP'),
 'swan': (['swan'], 'qDISP'),
 'Valois': (['valois'], 'qDISP'),
}
dropped = []
counts = {'qLOAD': [0,0], 'qDISP': [0,0], 'quiet': [0,0], 'LOUD': [0,0]}
for atom,(pats,cls) in atoms.items():
    found = any(p in txt for p in pats)
    if not found: dropped.append(atom)
    counts[cls][1]+=1
    if not found: counts[cls][0]+=1
    if cls.startswith('q'):
        counts['quiet'][1]+=1
        if not found: counts['quiet'][0]+=1
import os
print(os.path.basename(sys.argv[1]), end=' ')
for k in ['quiet','LOUD','qLOAD','qDISP']:
    d,t = counts[k]
    print(f"{k} {d/t:.3g}" if t else '', end=' ')
print()
print('  dropped:', sorted(dropped))
