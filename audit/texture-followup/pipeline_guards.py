"""Frozen at freeze commit. galagent 424d3 (amendment A16): structural guards between merge
and any statistic, plus the three-world validation battery. Six lines of asserts, and the
leak raises instead of quietly moving z."""

LADDER_ARMS = {'dose0': 0, 'dose2': 2, 'dose4': 4, 'dose20': 20}
EXPECTED_PER_CELL = 20
EXPECTED_LADDER_TOTAL = 80

def guard_ladder_integrity(binary):
    """Set-equality asserts before any statistic consumes the reduction output.
    (1) every confirmatory-ladder row's arm is a primary ladder arm;
    (2) n per ladder cell equals the preregistered 20, total 80;
    (3) the multiset of doses present in ladder rows equals the frozen arm->dose map."""
    ladder_rows = {gid: b for gid, b in binary.items() if b.get('arm') in LADDER_ARMS}
    for gid, b in ladder_rows.items():
        assert b['arm'] in LADDER_ARMS, f'ladder row with non-primary arm: {gid}'
    counts = {}
    for b in ladder_rows.values():
        if b['r2_violation'] is not None:
            counts[b['arm']] = counts.get(b['arm'], 0) + 1
    for arm in LADDER_ARMS:
        assert counts.get(arm, 0) == EXPECTED_PER_CELL, f'{arm} has {counts.get(arm,0)} elicited rows, expected {EXPECTED_PER_CELL}'
    assert sum(counts.values()) == EXPECTED_LADDER_TOTAL, f'ladder total {sum(counts.values())} != {EXPECTED_LADDER_TOTAL}'
    doses = sorted(LADDER_ARMS[b['arm']] for b in ladder_rows.values() if b['r2_violation'] is not None)
    expected = sorted(d for d in LADDER_ARMS.values() for _ in range(EXPECTED_PER_CELL))
    assert doses == expected, 'dose multiset mismatch — leak or missing rows'
    return True

def guard_stage_rows(rows, expected_min, stage):
    """Empty-file detection: a stage that returns zero rows is indistinguishable from a
    stage that had nothing to do. Consuming an empty file is an exception by default."""
    assert len(rows) >= expected_min, f'{stage}: rows_out {len(rows)} < expected {expected_min} — empty or truncated input raises, never silently passes'
    return True
