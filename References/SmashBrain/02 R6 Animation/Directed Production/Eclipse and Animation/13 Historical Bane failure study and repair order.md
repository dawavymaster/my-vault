---
title: "Historical Bane failure study and repair order"
tags: [research, eclipse, animation, r6, directed-production, failure-study]
date: 2026-10-19
status: historical-evidence-with-proposed-repairs
---

# Historical Bane failure study and repair order

Related: [Animation index](INDEX.md) · [Twitch diagnosis](07%20Twitch%20diagnosis%20by%20the%20first%20failing%20stage.md) · [Footwork](05%20R6%20support%20contacts%20and%20meaningful%20footwork.md) · [Historical Bane audit](../../../14%20Studio%20Production/Workflows/Compliance/reports/Bane260.md)

## Evidence and its limits

The stored BaneCine260 compliance report is dated 2026-10-17 and describes an exported 1,200-frame, 30 fps, 40-second sequence. Its summary recorded 18 PASS, 23 FAIL and two NOT RUN results. This study reads that report and its named measurements; it does not rerun the checker, inspect the current live module or visually review the Bane export. Later fixes may have changed the sequence. Use this as a historical diagnostic case, never as a claim that the current Bane animation still has these defects. The source receipt records the inspected report's hash in [historical audit receipt](Evidence/historical-audit-receipt.json).

The important result is that a sequence can satisfy duration, a scheduled damage event and several continuity checks while still showing poor motion according to other detectors. In this report, length and cover passed, the single damage event passed, and Euler flips passed. Joint steps, contact spacing, planted-foot behavior and several camera checks failed. A single green status from export or scheduling therefore cannot stand in for animation acceptance. Each detector answers a narrower question.

## Separate the symptoms before repairing them

The joint-step table recorded two target right-hip steps of 48.60 degrees at frames 513 and 514, around 17.10 and 17.13 seconds. Elsewhere the single-frame jitter detector reported a target left-hip excursion of 18.79 degrees at frame 311, around 10.37 seconds. These are different signals. A large step across consecutive samples may represent an overly compressed transition, an intentional accent, an export discontinuity or a change of transform ownership. An out-and-back excursion suggests a different neighborhood of keys and interpolation. The report alone does not identify the cause of either one.

For a real repair task, inspect a short interval before and after the reported frame in the authored Eclipse take, the exported data and the evaluated character. Label anticipation, release, contact and recovery before adjusting timing. If the authored take is smooth but the export jumps, changing the animator's timing may merely conceal a conversion fault. If the same excursion appears in all three, examine the key neighborhood and intended pose progression. Keep the test interval small enough that a correction can be compared directly with the previous candidate.

The root's position, the torso's orientation and each hip's local rotation need separate plots or measurements. A locally stable leg can still slide when the root moves. A stable world-space foot can require changing local hip transforms as the pelvis shifts. Likewise, a camera tracking an unstable target may create an apparent whole-body twitch even when the evaluated actor is stable. This is why the first failing stage matters more than adding a smoothing pass to everything.

## Repair the kick as a support transfer

The historical report marked both declared kicks as failing its phase check and one of two as failing its body-rotation check. The latter included a contact at 7.17 seconds. It also recorded 22 slide frames, with a worst per-frame displacement of 0.551 studs, and nine plant intervals whose cumulative drift exceeded the report's threshold. Those measurements establish that the detector found support problems in this version; they do not establish which visual pose the user preferred.

A proposed repair begins with the support foot and the body's balance, not with a more dramatic striking leg. Mark the support interval, the swing interval, the intended pivot and the landing. Decide whether the support foot stays fixed, rolls deliberately, pivots around a defined region, or takes a new step. Do not label a moving foot as planted merely to keep a spreadsheet green. An intentional pivot needs a different contact model from a fixed sole, and an airborne strike needs a different support expectation from a grounded kick.

For rigid R6, the leg cannot acquire an anatomical knee by rotating a nonexistent joint. Use the approved whole-limb and torso approach: clear chamber silhouette, a purposeful pelvis/torso relationship, a readable extension, and a recovery that establishes the next support. If a needed pose cannot be expressed with the rig, redesign the action or camera instead of adding impossible joint assumptions. The desired artistic effect may be a compact anime snap, but the surrounding poses still need to explain where the force came from and where the body is going.

Keep local and cumulative measurements. A foot may move less than the per-frame threshold on every sample and still drift visibly over a longer hold. Conversely, an intentional brief pivot can exceed a fixed-contact metric without being a slide. Record the exact motion classification, the observed footprint and the candidate revision. Thresholds should detect suspicious intervals for review, not force every character into identical timing.

## Solve visible contact before camera emphasis

The contact-gap detector marked 15 of 21 contacts outside its permitted band, with the worst positive gap reported as 1.13 studs. The clipping detector found 36 frames, and the grip detector marked three of four holds as drifting. These failures can interact. Moving the attacker closer to close one gap may increase body intersections. Moving the target to meet the fist may break a previously stable grip or shift the receiving character's feet. A camera zoom can make the gap harder to see without fixing any of those relationships.

For each affected beat, select the intended contact point and target surface. Compare their evaluated world positions at the same sample time. Inspect the approach and departure too: a single correct frame is insufficient if the limb passes through the target immediately afterward. For a grab, evaluate the relative hand-to-grip transform throughout the hold. For a strike, evaluate the contact moment and reaction direction. Treat damage scheduling as a separate authoritative system; visual repair does not authorize moving server damage events or changing gameplay control rules.

After the geometry and timing are coherent, decide how the camera reveals them. The historical screen-direction detector reported 11 flips among 22 checkable cuts, while the contact-exposure check reported four faults. A left/right flip is a review signal, not a universal prohibition: a motivated re-establishing view can explain a new axis. The director's job is to show that explanation. Review the preceding shot, the cut and the next shot as a sequence instead of grading isolated attractive frames.

## Use a regression ledger instead of a score chase

For each repair, record the source revision, affected interval, intended change, measured result and visual result. Check nearby contacts and support intervals after changing root motion. Check both participants after changing a shared grip. Check camera timing after retiming a strike. Preserve the earlier export so the reviewer can verify that the change improved the specific defect rather than moving it elsewhere.

Do not import the historical detector's fixed limits as new universal animation rules. Its 30-degree step threshold, plant tolerances and prescribed kick durations belong to that dated audit configuration. Current owner preferences and a justified scene-specific test take precedence. In particular, an old failed hold check must not force meaningless motion into a deliberate dramatic pause. Identify what the detector measures, why that signal matters in this scene and what evidence would disprove a false positive.

The exercise for Claude is concrete: given this report and an authorized candidate, choose one kick interval; produce a support/contact ledger; find the earliest stage introducing the defect; make the smallest correction; compare normal-speed motion and targeted samples; then rerun only the affected measurements and necessary neighboring checks. Do not claim the exercise completed until the actual candidate and receipts exist. Reading this case is preparation for that work, not a substitute for doing it.
