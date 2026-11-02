---
title: Reference fidelity and production reviews
date: 2026-10-24
tags: [studio-practice, production, reference-fidelity, modeling, animation, review]
status: researched-proposed-method
implementation: false
---

# Reference fidelity and production reviews

Related: [Study index](INDEX.md) · [Map fidelity](05%20Map%20blockouts%20and%20reference%20fidelity.md) · [Claude packets](12%20Claude%20packets%20that%20preserve%20quality.md)

## Primary evidence and its limits

Riot's Lillia production account describes an initial mechanic that failed player testing, preservation of a stronger character direction, and iteration across gameplay, art, animation, sound and QA. It also names real animal footage as movement reference. This supports reconsidering the implementation while preserving a useful intent. [Champion Insights: Lillia](https://www.leagueoflegends.com/en-gb/news/dev/champion-insights-lillia/). Article text was read; the embedded motion and audio were not reviewed.

Supergiant describes designing Hades for community iteration from the start, with modular structure and narrative supporting that approach. It does not claim that unrestricted feedback determines every design decision. [Supergiant Games, Hades FAQ, updated 2025-07-16](https://www.supergiantgames.com/blog/hades-faq/). The FAQ was read. Neither source supplies a universal schedule or guarantees equivalent results for another team.

## Original approval ladder

A professional review should specify what can still change cheaply. Divide work into intent, structure, performance and integration. Intent establishes the character or environment promise and source version. Structure establishes proportions, silhouette, route layout or key poses. Performance establishes motion, timing, material response and audio relationships. Integration establishes collisions, gameplay timing, transitions, device behavior and reliability.

Do not approve detailed texturing while the model's silhouette is unresolved. Do not approve cinematic effects while the underlying contact pose is wrong. Do not approve a beautiful exported clip as proof of a working multiplayer ability. The stages need not form a rigid waterfall: a later discovery may require returning to an earlier stage. Record that dependency instead of covering the problem with polish.

For every review, declare the artifact revision, reference revision, camera or playback conditions and decision requested. The reviewer should know whether they are judging a blockout or final material work. Feedback such as “not accurate” becomes useful only when it identifies the mismatched relationship and evidence.

## Worked example: a character prop and its attack

Imagine a modeled hammer paired with an R6 attack. Start with approved reference views and identify the head-to-handle ratio, bevel character, grip location, silhouette and dominant material groups. If the reference only shows one angle, mark unseen construction as an authored interpretation. Do not manufacture an orthographic measurement from a dramatic perspective shot.

At the structure review, render front, side and three-quarter views with neutral lighting and a known scale reference. Overlay or place matched views side by side when source conditions allow. Compare proportions before texture detail. A convincing scratch map does not compensate for the wrong head shape. Save the accepted structure revision so later material edits cannot silently change it.

For animation, identify the grip transform, swing arc, support foot, contact pose and recovery. Review continuous playback at intended speed, then inspect the specific frames around contact. In R6, whole-limb and torso decisions must carry the action without invented elbow or knee articulation. A still render can approve the prop shape; it cannot approve weight transfer or remove a twitch complaint.

At integration, confirm the prop remains attached through transitions and that the visible impact agrees with accepted gameplay. Confirm approved locomotion resumes correctly. If Blender, Eclipse Animator and the runtime use different scale or axis conventions, preserve an explicit conversion record. This note provides acceptance questions; it does not verify any particular export path or plugin feature.

## Feedback severity and ownership

Classify each issue by consequence. A structural mismatch that changes identity is a fidelity blocker. A support-foot jump is a motion blocker for the affected shot. A slightly uneven decorative scratch may be a polish issue. A broken server outcome is an integration blocker even when the video looks excellent. Do not average these into a high overall score that conceals a critical failure.

Each issue needs one owner, one proposed next action and one evidence condition for closure. For example: “Animator: remove the unintended torso reversal before contact; replay the same clip with the approved camera and compare the support foot.” Avoid assigning the whole team a vague command to improve quality. Multiple agents can review separate dimensions, but they should not edit the same artifact concurrently without coordination.

Use a bounded iteration plan. Review the highest-impact uncertainty first, fix it, then rerun the affected comparison. Re-review broader integration only when the change can affect it. This saves effort without skipping evidence. Store failed versions and explanations compactly enough that another session can avoid repeating the same rejected choice.

## Failure signatures and acceptance

Fail when references are linked but never inspected, when a reviewer sees only the most flattering angle, or when a still image is described as a motion study. Fail when every revision changes camera, lighting and geometry simultaneously, making comparison impossible. Fail when a lower-cost shortcut is presented as equal quality without an unchanged comparison.

A pass means the named stage meets its explicit evidence conditions, with intentional deviations acknowledged. An accepted blockout remains a blockout. A reviewed offline animation remains unverified in runtime until tested there. Preserve unresolved limits in the handoff; the word professional is not a substitute for the evidence record.

## Useful connections

- [Contact diagnosis](03%20Separate%20contact%20clarity%20from%20correctness.md)
- [Roster identity contracts](01%20Roster%20opportunity%20and%20identity%20contracts.md)
- [Existing quality and usage benchmarks](../../Studio%20Playbook/Efficient%20Production/03%20Quality%20gates%20and%20usage%20benchmarks.md)
- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
