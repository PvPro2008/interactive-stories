# Cold-restore drill — design note (21.12.2026, pre-execution)

Publicly committed in the dev.to thread under the self-hosting article (reply to linhchicot): a timed cold restore onto a fresh host — the hole in our backup rehearsal, admitted in public. This note fixes the drill's shape before execution so the timing cannot be quietly re-defined afterwards.

## What the drill is

Provision a fresh VPS from scratch — no reuse of the running host's state beyond what the backups actually contain — and measure the time from «empty machine» to «production services operational»: the pollgame scheduler chain, the TG relay configuration, the poster pipelines, the state files. The drill passes only if the restore uses exclusively what the backup routine actually captures; anything recovered by hand from the live host is a drill failure and gets named as one.

## What is measured

- wall-clock from empty machine to first successful automated post (the chain's real proof-of-life, not «ssh works»)
- which artifacts the backup did NOT contain (the honest list — this is the drill's main output)
- total human interventions required beyond the backup

## Publication

Timings and the missing-artifact list publish in the dev.to self-hosting thread as a follow-up comment, whichever way they land — including if the drill fails outright, which is the outcome linhchicot's comment implicitly predicts is the common case.

## Scheduling

After launch week (the restore target is the machine running the live chain; rehearsing on it mid-launch is operational suicide). Target: before 31.12.2026.

---

*Note: an earlier draft of this file, written the same morning, mis-scoped the drill as a memory-science experiment (re-injection of compressed imperatives). That experiment is real and may yet run, but it is not what was committed in the thread; this corrected note replaces the draft, and the correction itself is recorded here rather than silently rewritten.*
