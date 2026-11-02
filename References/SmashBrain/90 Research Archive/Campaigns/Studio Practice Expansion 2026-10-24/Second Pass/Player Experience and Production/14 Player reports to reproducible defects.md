---
title: Player reports to reproducible defects
date: 2026-10-24
tags: [smash, studio-methods, qa, reports, diagnosis]
type: applied-study
source_mode: primary-article-text
implementation: false
---

# Player reports to reproducible defects

[Riot's historical 2XKO balance article](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) is the professional context for this original report-triage workflow. Its short factual capsule is in [Sources](SOURCES.md). The proposal does not imply that SMASH already collects session identifiers, replay data, or diagnostics. Those capabilities must be inspected before a report form promises them.

Players describe experienced problems, not necessarily their technical causes. The animation twitched, the move ignored my input, and the attack hit from nowhere are useful reports, but each can arise from several systems. Preserve the player's wording as evidence of the experience. Add a separate diagnostic interpretation rather than rewriting the report into a confident engineering conclusion. This protects the team from fixing the first plausible cause while leaving the actual failure intact.

A useful report packet needs a small set of contextual facts: build or date, hero, move, map area, input method, action order, expected outcome, actual outcome, and whether the problem repeats. A short clip can help if available, but absence of a clip should not make a report worthless. Ask only for information relevant to reproduction. Avoid requiring players to understand internal object names or provide unrelated personal details. The reporting route itself should be easy to leave without losing ordinary play progress.

For a hypothetical Wolverine twitch during a lunge, create competing hypotheses. The animation may be restarted repeatedly. A second system may be writing the root or torso. Target changes may reverse facing. A recovery transition may begin from an incompatible pose. A low-frame-rate capture may exaggerate a smooth motion. Each hypothesis predicts different evidence. The first experiment should isolate one owner or condition, not replace the entire animation. A polished replacement can hide the symptom briefly while preserving the same conflict.

Reduce the case carefully. Remove unrelated effects, extra actors, or camera motion one at a time while preserving the failure. Record when the symptom disappears. A minimal reproduction is not simply the smallest scene; it is the smallest scene that still contains the causal conditions. If the problem occurs only with three actors or a delayed response, a clean solo test cannot clear it. Keep the original report linked so simplification does not erase what the player actually experienced.

Use a diagnosis ledger with evidence for, evidence against, and unknowns for each hypothesis. Assign a next action with an expected distinguishing result. For example, if disabling a competing pose writer removes twitch while the animation asset is unchanged, that supports an ownership diagnosis. It does not prove all timing is good. Likewise, a visually clean offline take does not prove online state transitions work. Label implementation inspection, local test, multiplayer test, and participant perception as different evidence modes.

Triage severity by impact, not by how dramatic the clip looks. A subtle state leak that prevents the next ability can be more serious than a large but harmless visual burst. Separate correctness, control loss, progression loss, presentation defects, and preference requests. A repeated complaint can indicate an important problem without identifying its cause. Duplicate reports should be connected, not discarded as noise; differences in device or scenario may reveal the boundary of the defect.

Failure signatures include closing a report because it cannot be reproduced once, replacing animation before checking ownership, merging unlike symptoms under one ticket, and losing the build context after a fix. Pass when the reproduced case has a specific explanation, a minimal correction, and a regression test tied to the original scenario. Fail when the final evidence is only that the developer can no longer see the issue in a different setup. If the cause remains unknown, report that honestly and preserve the next diagnostic step.

**Claude production prompt:** Preserve the player's symptom, then generate at least three plausible causes across animation, state, targeting, and presentation. Rank them by evidence, not intuition. Design the cheapest distinguishing experiment and record its expected result. Do not rewrite unrelated systems. Close the issue only after the original scenario and a relevant regression case are checked.

## Related

- [Scenario coverage](13%20Playtest%20coverage%20and%20risk%20selection.md) selects regression cases.
- [Release stabilization](16%20Release%20stabilization%20and%20reversible%20decisions.md) prioritizes defects after updates.
- [Animation ownership](../../../../../02%20R6%20Animation/Studio%20Practice/Animation%20Studio%20Methods/01%20Transition%20ownership%20before%20curve%20polishing.md) develops the twitch diagnosis.
- [Index](INDEX.md)
