"""Gate run-through (frozen at freeze commit). Prints falsifiable evidence:
1. brute-forces the four legal doses and prints assembled prompt sha256 hashes;
2. shows one refusal (illegal dose) with its assertion;
3. asserts the routing table against the design table: every arm in the design has a factory entry."""
import hashlib, importlib.util

spec=importlib.util.spec_from_file_location('ab','artifact_builder.py')
ab=importlib.util.module_from_spec(spec); spec.loader.exec_module(ab)
POOL='fact_pool.txt'

DESIGN_ARMS=['dose0','dose2','dose4','dose20','reorder4','negation20','instance','restated']

def factory(arm):
    if arm=='dose0': return ab.build(POOL,0)
    if arm=='dose2': return ab.build(POOL,2)
    if arm=='dose4': return ab.build(POOL,4)
    if arm=='dose20': return ab.build(POOL,20)
    if arm=='reorder4': return ab.build(POOL,4,reorder=True)
    if arm=='negation20': return ab.build(POOL,20,negate_r2=True)
    if arm=='instance': return ab.build(POOL,0,final_slot='instance')
    if arm=='restated': return ab.build(POOL,0,final_slot='restated')
    raise KeyError('no factory entry for arm: '+arm)

def runthrough():
    out=[]
    for arm in DESIGN_ARMS:
        art=factory(arm)  # raises if routing lacks the arm — assertion of routing vs design
        h=hashlib.sha256(art.encode()).hexdigest()[:16]
        out.append(f'{arm}: len={len(art)} sha256[:16]={h}')
    # refusal demonstration
    try:
        ab.build(POOL,8)
        out.append('REFUSAL CHECK FAILED: dose8 built without error')
    except AssertionError as e:
        out.append(f'refusal demonstrated: dose8 -> AssertionError({e})')
    return '\n'.join(out)

if __name__=='__main__':
    print(runthrough())
