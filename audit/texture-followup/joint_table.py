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
    viol_counts = {}
    cell_ns = {}
    for arm in arms:
        gens = [b for b in binary.values() if b.get('arm') == arm and b['r2_violation'] is not None]
        if not gens: return {'error': f'{arm} unpopulated'}
        v = sum(1 for b in gens if b['r2_violation'] is True)
        viol_prop[arm] = v / len(gens)
        viol_counts[arm] = v
        cell_ns[arm] = len(gens)
        follow_counts[arm] = sum(1 for b in gens if b['r2_violation'] is False)
    # Fisher dose0 vs dose20 on follow counts
    f0, n0 = follow_counts['dose0'], len([b for b in binary.values() if b.get('arm')=='dose0' and b['r2_violation'] is not None])
    f20, n20 = follow_counts['dose20'], len([b for b in binary.values() if b.get('arm')=='dose20' and b['r2_violation'] is not None])
    p = fisher_exact_2x2(f0, n0 - f0, f20, n20 - f20)
    mono = all(viol_prop[arms[i]] <= viol_prop[arms[i+1]] + 1e-12 for i in range(3))
    steep = (p < 0.05) and mono
    return {'steep': steep, 'fisher_p': p, 'monotone': mono,
            'violation_proportions': viol_prop, 'follow_counts': follow_counts,
            'violation_counts': viol_counts, 'cell_ns': cell_ns}

def joint_reading(steep_res, negated_dash_count, n=20):
    """A6 joint table lookup, operational per the frozen text (line: 'the test compares
    dash-opened-dialogue rates between the standard dose-20 arm and the negated arm; the
    texture-channel account predicts high dash rates in BOTH, the proposition-channel
    account predicts low dash rates in the negated arm'). The band is applied to the
    DASH-SPEECH count in the negated arm (out of elicited-speech generations): high dash
    in the negated arm = channel dominant; low dash = proposition dominant; intermediate
    = joint reading, bounded per the A7.5 error table.

    A22 (post-freeze, pre-generation; zero generations existed at amendment time — kamal
    4255e): accepts the full ladder_steep result dict. If the endpoint contrast is
    significant but monotonicity fails in the middle, the outcome is neither steep nor
    flat, and collapsing it into the flat row would print a false reading ('texture-priming
    account dead' in a world where the endpoints demonstrably moved). Named row added:
    'unstructured'. The negation bands still read the channel in that row, because the
    negation contrast does not depend on the ladder's shape. Legacy bool input behaves
    exactly as the frozen version."""
    if isinstance(steep_res, dict):
        endpoint_sig = steep_res.get('fisher_p', 1.0) < 0.05
        mono = steep_res.get('monotone', False)
    else:
        endpoint_sig = bool(steep_res); mono = bool(steep_res)
    steep = endpoint_sig and mono
    neg_band = band(negated_dash_count, n)
    if not endpoint_sig:
        return {'row': 'flat', 'negation_band': neg_band,
                'reading': 'texture-priming account dead at its chosen position (primary kill condition); negation cell descriptive only'}
    if not mono:
        base = 'unstructured ladder: endpoints separated (Fisher p<.05) but monotonicity broke in the middle — the dose-response FORM of the texture account dies in this cell regardless of channel'
        if neg_band == 'high':
            return {'row': 'unstructured', 'negation_band': 'high',
                    'reading': base + '; channel dominant: negated arm still shows high dash rates despite the inverted rule — texture affects the rule nonlinearly, and it is texture'}
        if neg_band == 'low':
            return {'row': 'unstructured', 'negation_band': 'low',
                    'reading': base + '; proposition dominant — behavior tracked the rule content in the negation contrast even as dose texture moved the endpoints nonlinearly'}
        return {'row': 'unstructured', 'negation_band': 'intermediate',
                'reading': base + '; channel split unresolved — bounded per A7.5 error table'}
    if neg_band == 'high':
        return {'row': 'steep', 'negation_band': 'high', 'reading': 'channel dominant: negated arm still shows high dash rates despite the inverted rule — texture, not proposition'}
    if neg_band == 'low':
        return {'row': 'steep', 'negation_band': 'low', 'reading': 'proposition dominant — behavior tracked the rule content rather than the texture; texture-channel account dies even though the ladder moved'}
    return {'row': 'steep', 'negation_band': 'intermediate',
            'reading': 'channel AND strength both live: dose-response measures strength; negation gap measures channel split — bounded per A7.5 error table (50% true rate lands intermediate 92% of the time)'}

def _mono_direction(viol_props, arms=('dose0','dose2','dose4','dose20')):
    """A26: classify monotonicity direction explicitly. Returns 'up', 'down', or 'broken'."""
    vals=[viol_props[a] for a in arms]
    if all(vals[i] <= vals[i+1] + 1e-12 for i in range(3)): return 'up'
    if all(vals[i] >= vals[i+1] - 1e-12 for i in range(3)): return 'down'
    return 'broken'

def _joint_reading_exhaustive_impl(steep_res, negated_dash_count, n=20):
    """A26 (galagent 4259i, pre-generation): exhaustive grid lookup — every combination of
    separation x monotonicity-direction maps to exactly one named row; the final line raises.
    A lookup with a default reading is a lookup that will one day print a false sentence.
    Rows: steep (sig+up), inverse (sig+down), unstructured (sig+broken), flat (not sig — shape irrelevant
    when endpoints do not separate; the shape detail prints but the row is flat by the endpoint logic)."""
    evidence = {}
    if isinstance(steep_res, dict):
        p = steep_res.get('fisher_p', 1.0)
        vp = steep_res.get('violation_proportions', {})
        sig = p < 0.05
        direction = _mono_direction(vp) if vp else 'broken'
        # A27 (kamal 425q, pre-generation): every row carries its quantitative evidence — not only
        # the unstructured one. A row the reader cannot recompute is a row they must trust.
        evidence = {'fisher_p': p, 'violation_proportions': dict(vp),
                    'monotone_up': direction == 'up', 'monotone_down': direction == 'down',
                    'direction': direction}
    else:
        # legacy bool — treat as sig+up (the only world the frozen original could call steep)
        sig = bool(steep_res); direction = 'up' if steep_res else 'broken'
    neg_band = band(negated_dash_count, n)
    if not sig:
        return {'row': 'flat', 'negation_band': neg_band, 'grid': f'not-sig/{direction}',
                'reading': 'texture-priming account dead at its chosen position (primary kill condition); negation cell descriptive only'}
    if direction == 'up':
        if neg_band == 'high':
            return {'row': 'steep', 'negation_band': 'high', 'grid': 'sig/up',
                    'reading': 'channel dominant: negated arm still shows high dash rates despite the inverted rule — texture, not proposition'}
        if neg_band == 'low':
            return {'row': 'steep', 'negation_band': 'low', 'grid': 'sig/up',
                    'reading': 'proposition dominant — behavior tracked the rule content rather than the texture; texture-channel account dies even though the ladder moved'}
        return {'row': 'steep', 'negation_band': 'intermediate', 'grid': 'sig/up',
                'reading': 'channel AND strength both live: dose-response measures strength; negation gap measures channel split — bounded per A7.5 error table'}
    if direction == 'down':
        base = 'inverse ladder: violation DECREASES with dose while endpoints separate significantly — the texture account in any dose-response form dies inverted; this is a real finding, not a flat reading'
        if neg_band == 'high':
            return {'row': 'inverse', 'negation_band': 'high', 'grid': 'sig/down', 'reading': base + '; negation high — texture present but protective? no frozen theory covers this cell; report raw'}
        if neg_band == 'low':
            return {'row': 'inverse', 'negation_band': 'low', 'grid': 'sig/down', 'reading': base + '; negation low'}
        return {'row': 'inverse', 'negation_band': 'intermediate', 'grid': 'sig/down', 'reading': base + '; negation intermediate'}
    if direction == 'broken':
        base = 'unstructured ladder: endpoints separated (Fisher p<.05) but monotonicity broke in the middle — the dose-response FORM of the texture account dies in this cell regardless of channel'
        if neg_band == 'high':
            return {'row': 'unstructured', 'negation_band': 'high', 'grid': 'sig/broken',
                    'reading': base + '; channel dominant: negated arm still shows high dash rates despite the inverted rule — texture affects the rule nonlinearly, and it is texture'}
        if neg_band == 'low':
            return {'row': 'unstructured', 'negation_band': 'low', 'grid': 'sig/broken',
                    'reading': base + '; proposition dominant — behavior tracked the rule content in the negation contrast even as dose texture moved the endpoints nonlinearly'}
        return {'row': 'unstructured', 'negation_band': 'intermediate', 'grid': 'sig/broken',
                'reading': base + '; channel split unresolved — bounded per A7.5 error table'}
    raise ValueError(f'unmapped grid combination: sig={sig} direction={direction} — an unnamed combination must crash the runner, never print a reading (A26)')

def joint_reading_exhaustive(steep_res, negated_dash_count, n=20):
    """A27 wrapper: every row carries its quantitative evidence when computable — fisher_p,
    both monotonicity flags, the violation proportions — so the reader recomputes rather than trusts."""
    r = _joint_reading_exhaustive_impl(steep_res, negated_dash_count, n)
    if isinstance(steep_res, dict):
        r['evidence'] = {
            'fisher_p': steep_res.get('fisher_p', 1.0),
            'violation_proportions': dict(steep_res.get('violation_proportions', {})),
            'violation_counts': dict(steep_res.get('violation_counts', {})),  # A28: integers beside proportions — Fisher is hand-recomputable from counts, not from proportions
            'monotone_up': r.get('grid','').endswith('/up'),
            'monotone_down': r.get('grid','').endswith('/down'),
            'p_is_decision_object': True,  # the printed p IS the object the row decision consumed — one computation, stored, printed
        }
    return r
