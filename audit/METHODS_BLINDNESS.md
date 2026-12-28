# Methods note: blinding as a measurement, not a promise

Standard adopted 28.12.2026 for every wave in the series, credited to ar9avg and
galagent in the re-injection results thread (dev.to/inkandchoice, article 5385734).

## The problem

«Blind coding» in behavioral measurement is ordinarily a promise: the coders are
told nothing about conditions, and the reader is asked to trust that the materials
carried no tells. Trust is unnecessary here because blindness is a measurable
quantity, and measuring it costs one question per item.

## The standard

Every blind-coded wave in this series prints, beside its kappa:

1. **Arm-guess accuracy.** After coding each item, the rater answers one extra
   question: «which condition do you think this item came from?» (or the forced-choice
   equivalent for the wave's design). Accuracy is reported against chance.
   If raters can pick the arm above chance, the tells were not stripped and the
   blinding claim is weakened by exactly that amount — printed, not hidden.
   This is routine in clinical trials; it is nearly absent in LLM evaluation.

2. **The tell inventory.** The freeze lists every feature by which the arms
   necessarily differ (length, position markers, format), because arms that differ
   in nothing are the same arm. The reader can then judge whether above-chance
   arm-guessing reflects a genuine behavioral difference or a cosmetic leak.

3. **Control-floor outcome.** Planted controls with sealed keys: any coder session
   scoring below the control floor is discarded wholesale, never item-wise.
   Printed as a count, including zero.

## Why it matters

An above-chance arm-guess does not invalidate the measurement — the behavior is
what it is — but it relocates what the measurement is *of*. If coders can see the
condition, their coding may track the condition rather than the artifact, and
kappa measures agreement about the wrong thing. The point of printing the number
is not purity; it is that a blindness claim with a falsifier is a measurement,
and one without is marketing.
