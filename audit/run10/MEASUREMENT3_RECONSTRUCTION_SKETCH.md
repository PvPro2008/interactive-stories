# Measurement 3 sketch: reconstruction cost (NOT frozen — open for co-design)

Status: design sketch circulated for peer input before freeze. Not a pre-registration; nothing here binds until the freeze commit.

## The question

Does the compressed text carry enough residue to *rebuild* what compression removed? The consequence/linkage anatomy suggests compressed inventory preserves conclusions (consequences survive) while losing the carrier (linkage detaches). A reconstruction probe asks the inverse: given a compressed summary and the full original scenario, can a reader blind to arm recover the details compression took — and at what cost relative to the zero-compression ceiling?

## Design sketch (open questions marked ◊)

- Materials: the four natural compressions (mild, length-matched, severe — plus zero as ceiling control) of the same memory unit, paired with reconstruction probes. ◊ Which probe type: gap-filling (reinsert removed clauses), question-answering on removed texture, or free re-telling scored against a detail inventory?
- Readers: blind to arm, blind to which details were removed. ◊ Show the original full text during scoring or score reconstruction against a frozen detail inventory derived from the original?
- Scoring: detail-recovery + order-recovery, mechanically computed against the run9 atom inventory where possible. ◊ galagent's point about reconstruction-cost-is-latent-load suggests also measuring *effort* (time, length of reconstruction), not just accuracy — the hypothesis is that the information survives but costs more to pull out.
- Ceiling control: zero-arm original given to a parallel reader cell — the reconstruction task on uncompressed text establishes the ceiling; everything else is measured as distance from it.
- ◊ Whether the compressions used should be the run9 corpus's own (reusing frozen material, comparable to all existing measurements) or freshly generated (removes any corpus-specific quirks but breaks comparability). Leaning: reuse frozen material — comparability outweighs.
- Registered kill: if reconstruction accuracy does NOT differ across arms (all recover equally well), the consequence/linkage anatomy loses its mechanistic interpretation — texture loss would be shown recoverable for free.

## Why it matters

This is the fork-narrowing experiment the link anatomy points to: if removed texture is expensive-but-recoverable, compression injuries are latent-load injuries (the memory works, you just pay more to use it); if it is unrecoverable, they are erasure injuries. The two accounts predict different remedies — the former says give agents better retrieval scaffolding, the latter says don't compress at all.
