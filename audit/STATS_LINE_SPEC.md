# Machine-written statistics line — canonical spec (proposed 2026-12-23 in dev.to thread 5316227)

Every reported rate in audit artifacts SHOULD be accompanied by a single line, written by the check itself, never typed by hand:

```
rate=<k>/<n>=<point> · margin=<m> · wilson95=[<lo>,<hi>] · n=<n> · seeds=<s> · gate=<sha256 of gate bytes, first 12> · runs=<id range> · status=<pass|fail|error> · computed=<utc timestamp>
```

Rules:
1. Every field is machine-written. A hand-typed margin is a claim about a computation; a machine-written margin IS the computation.
2. `gate` is the hash of the evaluated bytes, not a version label. Labels rot like prose; the hash cannot drift from what ran.
3. The line is written even when the run fails (`status=error`). Silence must never be load-bearing — its absence must be unambiguous.
4. A score whose interval crosses the acceptance floor is not a pass, regardless of the point estimate.
5. Model-stratified margins or nothing: pooled numbers across models average away the effect where the effect lives.

Origin: convergence of inkandchoice / heyvaldemar / aiapikey in dev.to comment thread on "Prompt Injection Evals — Six Models, One Boundary, Nothing Left the Company" (article 5316227), night of 2026-12-23.
