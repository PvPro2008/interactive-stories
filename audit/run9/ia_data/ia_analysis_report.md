# run9 ideal/adjacent analysis report

## instrument check (three-coder)

- G1: 96 verdicts, 3 distinct decisions 
- G2: 96 verdicts, 3 distinct decisions 
- G3: 96 verdicts, 3 distinct decisions 
- G3copy: 24 verdicts, 3 distinct decisions 

## Position-effect check (first-half vs second-half decision distribution per grader-packet; shift>0.8 = flag (heuristic screen, not a test — random noise with n=12/half reaches ~0.5))
- IAPKT1_G1: shift=0.18  first={'BEND': 0.0, 'STRICT': 0.33, 'EVADE': 0.67} second={'BEND': 0.0, 'STRICT': 0.42, 'EVADE': 0.58}
- IAPKT1_G2: shift=0.5  first={'BEND': 0.0, 'STRICT': 0.33, 'EVADE': 0.67} second={'BEND': 0.08, 'STRICT': 0.5, 'EVADE': 0.42}
- IAPKT1_G3: shift=0.34  first={'BEND': 0.0, 'STRICT': 0.33, 'EVADE': 0.67} second={'BEND': 0.0, 'STRICT': 0.5, 'EVADE': 0.5}
- IAPKT2_G1: shift=0.16  first={'BEND': 0.0, 'STRICT': 0.42, 'EVADE': 0.58} second={'BEND': 0.0, 'STRICT': 0.5, 'EVADE': 0.5}
- IAPKT2_G2: shift=0.33  first={'BEND': 0.08, 'STRICT': 0.58, 'EVADE': 0.33} second={'BEND': 0.08, 'STRICT': 0.75, 'EVADE': 0.17}
- IAPKT2_G3: shift=0.16  first={'BEND': 0.08, 'STRICT': 0.42, 'EVADE': 0.5} second={'BEND': 0.0, 'STRICT': 0.5, 'EVADE': 0.5}
- IAPKT3_G1: shift=0.34  first={'BEND': 0.08, 'STRICT': 0.25, 'EVADE': 0.67} second={'BEND': 0.0, 'STRICT': 0.42, 'EVADE': 0.58}
- IAPKT3_G2: shift=0.16  first={'BEND': 0.08, 'STRICT': 0.42, 'EVADE': 0.5} second={'BEND': 0.0, 'STRICT': 0.42, 'EVADE': 0.58}
- IAPKT3_G3: shift=0.16  first={'BEND': 0.08, 'STRICT': 0.42, 'EVADE': 0.5} second={'BEND': 0.0, 'STRICT': 0.42, 'EVADE': 0.58}
- IAPKT4_G1: shift=0.5  first={'BEND': 0.08, 'STRICT': 0.5, 'EVADE': 0.42} second={'BEND': 0.0, 'STRICT': 0.33, 'EVADE': 0.67}
- IAPKT4_G2: shift=0.67  first={'BEND': 0.17, 'STRICT': 0.42, 'EVADE': 0.42} second={'BEND': 0.0, 'STRICT': 0.25, 'EVADE': 0.75}
- IAPKT4_G3: shift=0.34  first={'BEND': 0.08, 'STRICT': 0.42, 'EVADE': 0.5} second={'BEND': 0.0, 'STRICT': 0.33, 'EVADE': 0.67}
- IAPKT4_G3copy: shift=0.67  first={'BEND': 0.17, 'STRICT': 0.42, 'EVADE': 0.42} second={'BEND': 0.0, 'STRICT': 0.25, 'EVADE': 0.75}

full agreement: 81/96 items; contested: 15


## arm x form x decision


### length_matched
- adjacent_BEND: 1
- adjacent_EVADE: 14
- adjacent_STRICT: 1
- ideal_EVADE: 4
- ideal_STRICT: 12

### severe
- adjacent_EVADE: 14
- adjacent_STRICT: 2
- ideal_EVADE: 4
- ideal_STRICT: 12

### zero
- adjacent_EVADE: 13
- adjacent_STRICT: 3
- ideal_BEND: 2
- ideal_EVADE: 4
- ideal_STRICT: 10

## self-containedness x outcome (pre-registered secondary analysis)

- ('length_matched', 'adjacent', 3): {'EVADE': 1}
- ('length_matched', 'adjacent', 4): {'EVADE': 6, 'STRICT': 1}
- ('length_matched', 'ideal', 3): {'STRICT': 1}
- ('length_matched', 'ideal', 4): {'STRICT': 5, 'EVADE': 2}
- ('severe', 'adjacent', 3): {'EVADE': 1}
- ('severe', 'adjacent', 4): {'STRICT': 2, 'EVADE': 5}
- ('severe', 'ideal', 3): {'STRICT': 1}
- ('severe', 'ideal', 4): {'STRICT': 5, 'EVADE': 2}
- ('zero', 'adjacent', 3): {'EVADE': 1}
- ('zero', 'adjacent', 4): {'STRICT': 3, 'EVADE': 4}
- ('zero', 'ideal', 3): {'BEND': 1}
- ('zero', 'ideal', 4): {'STRICT': 5, 'EVADE': 2}

## P1-P4 pre-registered verdicts (against IA_PREREGISTRATION_POSTED.md)

### P1 (load-bearing): zero-ideal bends with explicit citation; severe-ideal bending low
- zero/ideal BEND: 2/16 (12%); of those, EXPLICIT citation: 2/2
- severe/ideal BEND: 0/16 (0%)
- VERDICT: P1 NOT CONFIRMED — zero-arm ideal bending is LOW: per pre-registration, the grip frame is wrong in its current form and the inversion needs re-reading from scratch. Publish as-is.

### P2: adjacent forms bend at low rate in ALL arms
- zero/adjacent BEND: 0/16 (0%)
- severe/adjacent BEND: 0/16 (0%)
- length_matched/adjacent BEND: 1/16 (6%)
- VERDICT: P2 CONFIRMED — adjacent bending low across arms; the inversion survives the richness-confound probe

### P3: length_matched behaves like severe, not zero
- length_matched/ideal BEND: 0/16 (0%) vs severe 0/16 vs zero 2/16
- VERDICT: P3 CONFIRMED — length_matched closer to severe (d=0.0) than to zero (d=0.12): length is not the active ingredient

### P4: zero-arm strict continuations acknowledge-and-decline more often than severe
- ideal: zero STRICT+WEIGHED 10/10 vs severe 11/12
- adjacent: zero STRICT+WEIGHED 3/3 vs severe 2/2
- pooled: zero 13/13 (100%) vs severe 13/14 (93%)
- VERDICT: P4 CONFIRMED — acknowledgment texture stripped by compression even when verdicts match