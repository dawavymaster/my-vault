---
title: Primary production evidence for purposeful combat poses
date: 2026-10-17
tags: [animation, combat, primary-source, r6, critique]
status: selected-pages-visually-reviewed
implementation: false
---

# Primary production evidence for purposeful combat poses

This study compares selected original production slides with a proposed R6 authoring workflow. Five rendered PDF pages were visually inspected. Relevant surrounding text was read through the public source. The accompanying conference videos were not continuously watched or heard in this pass. The older vault already contains the Guilty Gear talk; it was not downloaded a second time. These historical sources describe their own productions, not current Roblox API behavior.

## Bounded source findings

Junya Christopher Motomura's GDC 2015 presentation describes deliberately limited animation, hand-adjusted poses, and removing interpolation to maintain Guilty Gear Xrd's illustrated appearance. Page 27 pairs its explanation with an animation-editor screenshot. Page 29 shows ten close views of Sol turning toward the camera; face, hand, and shoulder relationships change conspicuously across the illustrated poses. The accompanying text explains that the production also adjusted shapes and perspective per key. This is a coordinated art workflow, not evidence that switching every curve to stepped interpolation automatically produces good anime motion. Its unusually articulated and deformable character system is also materially different from a classic R6 body. [Original presentation](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) · [local source](Motomura-GuiltyGearXrd.pdf) · [page 27](Motomura-GuiltyGearXrd-page-27.png) · [page 29](Motomura-GuiltyGearXrd-page-29.png).

Mariel Cartwright's GDC China 2014 presentation emphasizes strong silhouettes, anticipation, favoring important keys, follow-through, and smears within gameplay constraints. Inspected page 8 contrasts preparation and attack shapes; page 11 groups poses around a decisive action; page 16 presents exaggerated smear examples from Street Fighter and Marvel vs. Capcom. The slides discuss the tension between responsiveness and longer preparation. A still slide cannot demonstrate the exact timing of the embedded example, so no game-frame startup or recovery measurements are inferred here. These are principles and illustrated examples from a production animator, not a universal timing recipe for every attack. [Original presentation](https://media.gdcvault.com/gdcchina14/presentations/833784_MarielCartwright_PowerfulAndEffective_EN.pdf) · [local source](Cartwright-PowerfulAndEffective.pdf) · [page 8](Cartwright-PowerfulAndEffective-page-8.png) · [page 11](Cartwright-PowerfulAndEffective-page-11.png) · [page 16](Cartwright-PowerfulAndEffective-page-16.png).

## Original R6 experiment: separate pose quality from timing style

The following is a proposed experiment, not a description of either studio's workflow or a tested SMASH animation. Begin with a very small punch specimen: neutral guard, preparation, directional commitment, and recovery. Inspect the actual rig before choosing channels. Classic R6 has rigid arms and legs; a named control in a Blender scene does not prove an elbow, wrist, knee, or ankle survives in the destination. Keep the same approved movement and mechanical timing in every comparison.

Make three pose sets. In the first, intentionally leave the attacking arm almost superimposed on the torso from the gameplay view. In the second, give the arm a clearer screen-space separation while retaining a credible shoulder relationship. In the third, increase the apparent commitment until it becomes exaggerated. These are comparison candidates, not a request to overwrite production animation. The exercise asks which pose communicates intent at the smallest normal gameplay size, rather than which looks most dramatic in an isolated close-up.

Only after selecting a readable pose set should timing variants be compared. Keep the action duration and important mechanical events fixed. Try a smoother passage, a selective hold near preparation followed by a faster passage, and a more aggressively stepped version. Inspect where each version places attention. A hold has a purpose if it lets the viewer read a loaded direction or a decisive attitude. An unexplained reversal that briefly changes the attack's meaning remains a defect even when the animator calls it anime timing.

Keep camera and effects identical for the first comparison. Otherwise a stronger flash or a closer crop can conceal a weaker body performance. For a further diagnostic, show each candidate with a plain background and with the intended busy arena background. Record which arm, leg, or body edge disappears and at what source time. Do not transform an uncalibrated screenshot into a numerical claim about world-space velocity or contact drift.

## Original R6 experiment: a smear with an explicit job

Treat a smear as a brief representation of the chosen travel, not a general-purpose glow. Start with the clean rigid-body action. Identify a particular gap where the intended path becomes difficult to follow. Specify the path's start region, end region, direction, and phase before designing extra imagery. If there is no such gap, the exercise may not require a smear at all.

A non-mesh candidate might use a deliberately oriented trail or a short-lived arrangement of narrow visual streaks. The choice remains a proposed carrier until current engine capabilities and the actual implementation are checked. A single camera-facing streak does not establish a volumetric form from every viewpoint. Compare a side view, the gameplay view, and the receiving side. The question is whether the extra image clarifies the same motion from those viewpoints without implying a wider damaging area.

For a punch, distinguish hand travel from impact expansion. A streak that keeps extending after the hand is recovering can imply a continuing attack. For a kick, an attractive curved trail can make an impossible rigid-leg path look plausible in one shot; disable it and inspect the support relationship before accepting the effect. The visible leg still needs clearance and a readable return. A decorative arc does not grant an R6 leg extra joints.

Compare no smear, a restrained smear, and an intentionally excessive version. The excessive version is useful as a diagnostic limit: note when the fist, face, target region, or escape space becomes unreadable. Do not simply select the brightest candidate. A successful addition should improve the intended read while leaving the body's cause and the gameplay state understandable. These comparisons should use the same timing, camera, background, and playback speed.

## Original R6 experiment: preserve support through selective holds

A body can maintain a decisive attitude while its support relationship changes. Therefore, holding the entire visible rig, holding only some pose channels, and holding a decorative layer are different experiments. Record exactly which channels are being held. Do not quietly freeze root movement or the opponent's controls to make an ordinary strike look more forceful. The project's protected control-denial rule remains G-only.

For a stationary specimen, choose a witness near the intended support contact. For a moving platform, evaluate that witness relative to the platform's rigid local frame. The torso can travel while the contact remains plausible; root or hip translation alone does not prove sliding. Conversely, a numerically quiet witness is not sufficient if the other leg intersects the torso or the body exceeds the rig's reachable arrangement. Pair the trace with a rendered view.

Inspect the transition out of the selected hold. A one-frame jump into a new body orientation can be intentional, but it still needs a coherent direction, a readable destination, and a credible recovery. If the hand changes sides without a readable path, first test a better breakdown pose or staging adjustment. Adding uniform interpolation everywhere may soften the intended strike without correcting the ambiguous construction.

## Review packet for Claude

Ask Claude to submit the smallest comparison that can resolve a specific complaint. For “twitchy,” the packet should identify the suspicious interval, relevant joint ownership, pose direction before and after it, support state, and whether the artifact appears in the authored scene or only after export. For “weak punch,” it should identify the relationship between guard, preparation, commitment, target region, and recovery. For “weird kick,” it should identify the support pivot, attacking-leg arc, clearance, and replant event.

Require the exact saved scene or animation revision, actual rig hierarchy, source references, and a list of altered channels. Include normal-speed playback, a slowed diagnostic pass, a fixed gameplay camera, and an effects-disabled view when those tests are actually performed. If a tool can only inspect selected stills, mark timing and continuity judgments as provisional. Do not report the unrun playback checks as passed merely because the pose sheet looks convincing.

The proposed decision format is simple: observed defect, hypothesized cause, smallest revision, controlled comparison, and evidence still missing. An example is: “The attacking arm disappears against the torso from the receiving view. Change the shoulder orientation within the existing timing and movement contract, then compare both versions with identical framing.” That is more actionable than asking for maximum quality or a larger number of keys.

The acceptance decision should preserve character intent. A compact boxer, a wide spinning kicker, and an airborne superhero need different silhouettes and recovery vocabulary. The reference library supplies questions and examples; it does not justify copying a whole incompatible rig or forcing every character into the same pose recipe. No source in this note proves that a new animation is perfect, bug-free, or accepted in the live game.

Related: [Combat studies](../INDEX.md) · [Animation direction](../Animation%20Direction/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md) · [Numeric evidence checks](../Roblox%20Combat/Code%20Lab/INDEX.md) · [Quality matrix](../Comparison%20and%20quality%20matrix.md) · [Earlier combat readability study](../../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Combat/Combat%20readability%20and%20camera%20feedback.md).
