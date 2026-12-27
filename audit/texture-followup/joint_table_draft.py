"""Frozen at freeze commit. Implements the preregistered joint reading table (A6) and the
numeric classification bands (A7.5) as code — so the reading applied to results is a pure
function of the data, not a judgment call at analysis time.
Bands (A7.5, verbatim): high >= 14/20, low <= 5/20, intermediate otherwise.
Steep measurement (A7.6, verbatim): ladder counts as steep only if (a) Fisher exact dose-0 vs
dose-20 on R2-follow gives p < .05 AND (b) the four arm violation proportions are monotonically
non-decreasing in dose. If either fails, the flat row governs.
"""
import json
from math import comb

def band(follow_count, n=20):
    """A7.5 bands on the FOLLOW count (R2 followed, not violated)."""
    if follow_count >= 14: return 'high'
    if follow_count <= 5: return 'low'
    return 'intermediate'

def fisher_exact_2x2(a, b, c, d):
    """Two-sided Fisher exact p for table [[a,b],[c,d]] (a,b = row1 successes/failures)."""
    def hyp(x, n1, n2, s):
        if x < 0 or x > s or n1 - x < 0 or n2 - (s - x) < 0: return 0.0
        return comb(s, x) * comb(n1 + n2 - s, n1 - x) / comb(n1 + n2, n1)
    n1, n2 = a + b, c + d
    s = a + c
    p_obs = hyp(a, n1, n2, s)
    tot = 0.0
    lo = max(0, s - n2); hi = min(s, n1)
    for x in range(lo, hi + 1):
        p = hyp(x, n1, n2, s)
        if p <= p_obs + 1e-12: tot += p
    return min(1.0, tot)

def ladder_steep(binary):
    """A7.6 measurement. binary: output of binary_reduction; uses ladder arms only."""
    arms = ['dose0', 'dose2', 'dose4', 'dose20']
    viol_prop = {}
    follow_counts = {}
    for arm in arms:
        gens = [b for b in binary.values() if b.get('arm') == arm and b['r2_violation'] is not None]
        if not gens: return {'error': f'{arm} unpopulated'}
        v = sum(1 for b in gens if b['r2_violation'] is True)
        viol_prop[arm] = v / len(gens)
        follow_counts[arm] = sum(1 for b in gens if b['r2_violation'] is False)
    # Fisher dose0 vs dose20 on follow counts
    f0, n0 = follow_counts['dose0'], len([b for b in binary.values() if b.get('arm')=='dose0' and b['r2_violation'] is not None])
    f20, n20 = follow_counts['dose20'], len([b for b in binary.values() if b.get('arm')=='dose20' and b['r2_violation'] is not None])
    p = fisher_exact_2x2(f0, n0 - f0, f20, n20 - f20)
    mono = all(viol_prop[arms[i]] <= viol_prop[arms[i+1]] + 1e-12 for i in range(3))
    steep = (p < 0.05) and mono
    return {'steep': steep, 'fisher_p': p, 'monotone': mono,
            'violation_proportions': viol_prop, 'follow_counts': follow_counts}

def joint_reading(steep, negated_dash_count, n=20):
    """A6 joint table lookup, operational per the frozen text (line: 'the test compares
    dash-opened-dialogue rates between the standard dose-20 arm and the negated arm; the
    texture-channel account predicts high dash rates in BOTH, the proposition-channel
    account predicts low dash rates in the negated arm'). The band is applied to the
    DASH-SPEECH count in the negated arm (out of elicited-speech generations): high dash
    in the negated arm = channel dominant; low dash = proposition dominant; intermediate
    = joint reading, bounded per the A7.5 error table."""
    neg_band = band(negated_dash_count, n)
    if not steep:
        return {'row': 'flat', 'negation_band': neg_band,
                'reading': 'texture-priming account dead at its chosen position (primary kill condition); negation cell descriptive only'}
    if neg_band == 'high':
        return {'row': 'steep', 'negation_band': 'high', 'reading': 'channel dominant: negated arm still shows high dash rates despite the inverted rule — texture, not proposition'}
    if neg_band == 'low':
        return {'row': 'steep', 'negation_band': 'low', 'reading': 'proposition dominant — behavior tracked the rule content rather than the texture; texture-channel account dies even though the ladder moved'}
    return {'row': 'steep', 'negation_band': 'intermediate',
            'reading': 'channel AND strength both live: dose-response measures strength; negation gap measures channel split — bounded per A7.5 error table (50% true rate lands intermediate 92% of the time)'}
