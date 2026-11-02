---
title: "Accept art and animation through comparable evidence"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Accept art and animation through comparable evidence

## Evidence boundary

Team Asobi's interview connects art and animation to gameplay that has already been explored through prototypes and iteration. Riot's Sett development account also shows character design being revised around how the kit works and reads. These are production precedents for coordinated iteration, not a formula that certifies another project's quality. [Team Asobi interview](https://blog.playstation.com/2024/09/09/astro-bot-how-team-asobi-created-a-unified-vision-for-fun/) and [Sett development account](https://www.leagueoflegends.com/en-sg/news/dev/champion-insights-sett/).

## Original acceptance method

“Make it professional” is too weak to guide a revision because it does not say which evidence would change the decision. A useful acceptance brief identifies the intended player experience, the reference features that matter, the current constraints, and the viewing conditions. It also names the artifact being reviewed: a pose, motion take, material pass, playable move or delivered export. Approval of one is not approval of all the others.

Use independent gates for reference fidelity, motion, gameplay readability, behavior and delivery cost. Do not average them into one attractive score. Strong materials cannot compensate for the wrong movement; a smooth render cannot compensate for a broken in-game transition. A gate can be explicitly out of scope at an early stage, but it cannot disappear from final acceptance.

## A worked revision brief

The owner's Spider-Man X correction is specific: a high jump and spin into a super haymaker, not a low lunge. The desired motion includes whole-body coil and unwind, overlap, elasticity, apex hang and a settle. The effect direction is air/force and dust, not fire. This is an existing acceptance constraint, not a newly implemented change or a claim that a current clip was inspected here.

For a review, first inspect the actual reference and candidate from comparable viewpoints. Mark the action's start, rise, apex, strike and recovery. Ask whether the candidate preserves the required action structure before debating secondary detail. If it is still a low lunge, adjusting fingerless R6 hands or adding sparks cannot solve the primary failure. Record the mismatch with a timestamp or frame range only after viewing the relevant material.

Next inspect motion continuity using real playback. Look for abrupt ownership changes, planted feet sliding, unexplained root velocity, direction reversals and missing recovery. A still can reveal pose or silhouette problems but cannot prove smooth timing. R6 uses rigid limbs; do not invent knees or elbows to make a review pass. Preserve the approved locomotion baseline and the current scoped combat exceptions when proposing entry and exit tests.

Finally examine delivered behavior and presentation in the intended environment. Authoring software playback, export inspection and Roblox playback are separate evidence modes. A successful Blender render is not proof of an Eclipse handoff, and an imported clip is not proof of correct combat integration. State which boundary was actually checked.

## Art-detail review without endless polishing

For skins and models, begin with silhouette, proportions, recognizable costume structure and intended viewing distance. Add shading, seams and material distinctions that support those features; do not hide inaccurate anatomy inside a bulky block shell. Female heroes retain the approved blocky R6 body. Hair must use actual high-quality catalog or UGC hair, never modeled hair. Skin-specific props must follow their own scope, such as the OG Captain America heater shield requirement rather than applying one shield rule to every skin.

Freeze an accepted stage before revising the next one. If the silhouette is approved, a material iteration should preserve it unless evidence justifies reopening that decision. Keep a short revision record: problem, evidence, change, preserved features and result. This prevents an assistant from “improving” the entire asset every time and losing previously approved work.

## Failure signatures and pass/fail review

- **Moving target:** the reviewer changes the desired action after each pass. Reconcile the brief before more production.
- **Detail camouflage:** texture or effects increase while the main motion remains wrong. Return to the failed gate.
- **Uncomparable evidence:** different framing, speed or lighting conceals the mismatch. Capture controlled comparisons.
- **Stage confusion:** a pose render is presented as tested animation. Correct the evidence label.
- **Revision regression:** a fix removes an accepted feature. Include preservation checks in the revision brief.

Pass a stage when its named criteria are supported by comparable evidence and unresolved gates remain explicit. Fail a claim of perfection or studio-level mastery without observable work. No asset, animation or implementation was tested for this note.

## Compact Claude review prompt

“Read current preferences and inspect the reference plus candidate. Identify the first failed gate: fidelity, motion, readability, behavior or delivery. Cite visible evidence only where actually observed. Propose one bounded revision, list accepted features to preserve, and define a comparable review capture. Do not compensate for wrong action structure with more effects or details.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Protect character identity with a small set of playable promises](03%20Protect%20character%20identity%20with%20a%20small%20set%20of%20playable%20promises.md), [Realism as a consistent promise rather than a texture count](05%20Realism%20as%20a%20consistent%20promise%20rather%20than%20a%20texture%20count.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md)
