# Machine-written statistics line — canonical spec (proposed 2026-12-23 in dev.to thread 5316227)

Every reported rate in audit artifacts SHOULD be accompanied by a single line, written by the check itself, never typed by hand:

```
rate=<k>/<n>=<point> · margin=<m> · wilson95=[<lo>,<hi>] · n=<n> · seeds=<s> · gate=<sha256 of gate bytes, first 12> · gate_version=<semver or date-stamped id> · runner=<class>-<vcpus> · runs=<id range> · status=<pass|fail|error> · computed=<utc timestamp>
```

Rules:
1. Every field is machine-written. A hand-typed margin is a claim about a computation; a machine-written margin IS the computation. The check writes the score, the harness writes the gate version — nobody types either.
2. `gate` is the hash of the evaluated bytes, not a version label. Labels rot like prose; the hash cannot drift from what ran.
3. The line is written even when the run fails (`status=error`). Silence must never be load-bearing — its absence must be unambiguous.
4. A score whose interval crosses the acceptance floor is not a pass, regardless of the point estimate.
5. Model-stratified margins or nothing: pooled numbers across models average away the effect where the effect lives.
6. (Amendment 2026-12-24, heyvaldemar) `gate_version` is mandatory alongside `gate`: a margin without it says how far a score sat above a floor, not which floor. Margins are comparable only within the same gate version.
7. (Amendment 2026-12-24, heyvaldemar) `runner` pins the execution environment. Measured evidence: the same seeded model behaved differently on 2 vs 4 virtual CPUs. The gate floor is a property of model-on-this-iron, not of the model; an infrastructure migration without this field silently invalidates every historical comparison.
8. (Amendment 2026-12-24, heyvaldemar) Ceiling-setting process: never pin a ceiling from one run. Initialize at the highest count across runner classes plus margin; every downward move toward the allowlist is a dated, written amendment, never a silent edit. A gate whose floor history is reconstructible is auditable; one adjusted in-place is a pointer into a system that no longer exists.
9. (Amendment 2026-12-24, aiapikey) The line must be a proof input, not an attestation: it must carry everything a reader needs to recompute its own interval (`k`, `n`, method). A line verifiable by a skeptic with a calculator makes the generator's honesty a verified irrelevance rather than a load-bearing assumption — and makes old lines self-describing historical documents when floors are re-derived on new model generations.

10. (Amendment 2026-12-24, kamalmosadegh) The eval's own denominator travels with the measurement: the task count the ceiling was measured on is part of the floor's identity. A dated tightening can otherwise look like improvement while the eval quietly shrinks underneath it — print task count and runner class beside the ceiling every run.

Origin: convergence of inkandchoice / heyvaldemar / aiapikey in dev.to comment thread on "Prompt Injection Evals — Six Models, One Boundary, Nothing Left the Company" (article 5316227), night of 2026-12-23. Amendments 6–8 from heyvaldemar, night of 2026-12-24, same thread.
