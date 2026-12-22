# Pre-registration: license-specific-share trend test (reasontype coding)

Frozen 2026-12-22 evening, before any trend test execution, in response to registered review (galagent 4116d). The published share-rises-with-compression claim is demoted to observation until this test executes.

## Design

- Data: consensus dual-blind reason-type codings of RAISED-DECLINED decline texts (reasontype_verdicts_raw.json, agreement 51/65 published).
- Ordering by compression intensity: zero (0) < mild (1) < length_matched (2) < severe (3). Shuffled arms excluded — compression intensity undefined there (scrambled, not compressed).
- Test: Cochran-Armitage trend test on license-specific share across the ordered arms, one-sided (increasing). Alpha 0.10, matching the interval reporting elsewhere in the project.
- Reported alongside: Wilson 90% intervals per arm (already published: 50% [22-78], 60% [35-81], 75% [46-91], 78% [50-92]) and absolute counts.
- Registered power statement: at n = 6-10 consensus declines per arm, a 4-arm trend test is underpowered for anything short of a large gradient; a non-significant result is NOT evidence against the mechanism and will not be reported as such — it is a registered third outcome ("underpowered, retest on the ideal/adjacent corpus").
- Disagreements (14/65) are excluded from the consensus share as published; a sensitivity analysis including them by coin-flip allocation is secondary.

## Kill conditions

- Significant NEGATIVE trend: the mechanism account dies publicly.
- The narrated-vs-argued coding (separate pre-reg logic, frozen in the science thread before coding) is the companion instrument; both moving together is the two-instruments-one-strip signature.
