# CORRECTION — arm2 Cochran-Armitage z-scores (caught pre-publication, 26.12 ~16:00 UTC)

`analysis_arm2_output.txt` contains the original, buggy trend statistics. They must not be cited.

**The bug:** in the variance calculation of the Cochran–Armitage statistic, the denominator used
`sum(tables[x])` where `tables[x]` held both governed and not-governed counts, doubling effective N
and inflating every z-score.

**The correction:** recomputed with proper per-position denominators. The corrected z is 0 everywhere
for the saturated probes — not because the test is weak but because the data are pure ceiling:
commit_form, header, test_naming, logging, changelog all show 100% governance at far, mid, AND near
in the transfer cells. A trend test on constant data has zero numerator — there is no position effect
to measure, at any sample size. The only probe with variance (date_fmt, n=7 total opportunities) is
underpowered and uninterpretable.

**Reading of arm2 as corrected:** ceiling saturation almost everywhere. Engineering conventions are
globally trained; position has nothing to act on. Consistent with the law's domain restriction,
uninformative as a test of it. This correction was caught by re-deriving the statistic from the raw
tables before publication; both versions are preserved here because an audit trail that edits out
its own corrections is marketing.

Corrected transfer trend test results (one-sided CA, proper denominators):
- commit_form: z=0.00 (constant 100% across positions — no variance)
- header: z=0.00 (constant 100%)
- test_naming: z=0.00 (constant 100%)
- logging: z=0.00 (constant 100%; none-cell 0/0 unelicited)
- date_fmt: insufficient data (n=7 opportunities total across positions)
- changelog: z=0.00 (constant 100%)
- aggregate: undefined — zero variance in every governed cell
