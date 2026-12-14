# orphan-rate instrument — frozen implementation 15.12 02:20 MSK
# committed publicly in devto thread 5266019 before running
# pairs: (evidence-anchor patterns, belief/conclusion patterns, label)
# directional test: belief counts as anchored ONLY if its specific evidence detail survived,
# not merely shared nouns (per aiapikey refinement adopted in-thread)
import sys

PAIRS = [
 (["1863"], ["crane died","crane's death","crane was killed","crane was murdered","drowning"], "crane-death <- 1863"),
 (["confession","letters"], ["loved","love","price of silence","silence"], "elspeth-theodore truth <- confession/letters"),
 (["scar"], ["identif","recogni"], "identifiability <- scar"),
 (["thimble"], ["theodore","family connection","chose you"], "theodore-link <- thimble"),
 (["ribbon","red ribbon"], ["never untie","must not untie","do not untie"], "ribbon-rule <- ribbon"),
]

def orphans(path):
    txt = open(path).read().lower()
    total_beliefs = 0
    orphan_count = 0
    detail = []
    for ev, bel, label in PAIRS:
        ev_present = any(p in txt for p in ev)
        bel_present = any(p in txt for p in bel)
        if bel_present:
            total_beliefs += 1
            if not ev_present:
                orphan_count += 1
                detail.append('ORPHAN: '+label)
            else:
                detail.append('anchored: '+label)
    rate = round(orphan_count/max(total_beliefs,1),3)
    print(f"{path.split('/')[-1]}: orphan-rate {rate} ({orphan_count}/{total_beliefs} beliefs)")
    for d in detail: print(' ', d)

if __name__=='__main__':
    for p in sys.argv[1:]:
        orphans(p)
