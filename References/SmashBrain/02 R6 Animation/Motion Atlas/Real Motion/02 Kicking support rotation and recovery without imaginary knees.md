---
title: "Kicking support rotation and recovery without imaginary knees"
date: 2026-10-17
tags: [animation, r6, real-motion, kicking, sampled-reference]
status: researched-proposed
implementation: false
continuous_viewing: false
audio_reviewed: false
---

# Kicking support rotation and recovery without imaginary knees

## Evidence and question

What makes a kick look like a whole-body action instead of a raised leg? [Kukkiwon's TAEGEUK 4JANG](https://www.youtube.com/watch?v=Lt917gacJho), uploaded 2020-10-15, credits the World Taekwondo Academy in its description. The channel identity matches the official channel named in [Kukkiwon's own press release](https://kukkiwon.or.kr/eng/board/read?boardManagementNo=49&boardNo=1720&menuLevel=2&menuNo=91&page=8&searchCategory=&searchType=&searchWord=).

Observed samples: at 119.519 seconds one foot is leaving the floor; at 119.753 the raised leg is folded; at 120.020 it is extended high; at 120.253 it is folded again. A replacement step follows at 120.754–121.021. In the explanation segment, 357.524–359.025 samples show sideward extension, trunk inclination, and return. On-screen text warns against an early supporting-heel twist. This does not supply measured joint angles, pressure, or competition-speed timings.

The separate [Kukkiwon kicking description](https://www.kukkiwon.or.kr/eng/board/read?boardManagementNo=56&boardNo=1368&menuLevel=3&menuNo=73&page=1&searchCategory=&searchType=&searchWord=) emphasizes rotation, ground interaction, and balance after kicking. A downloaded 2015 breaking-event clip was screened but its overview was obstructed; it is not the principal evidence.

Evidence sheets: [Chamber, extension and replacement](Media/Lt917gacJho/Frames/kick-116-122.jpg) · [Support explanation](Media/Lt917gacJho/Frames/support-explanation-354-362.jpg).

## Original production guidance: translate the chamber

The project requirement is the linked R6 crouch and kick owner standard. It permits and requires deliberate rigid-leg/torso overlap when that creates the crouch or chamber illusion. R6 still has no knee or ankle joint. An animator must solve the image with the actual hip transform, torso/root placement, and camera-visible silhouette. Do not reject all intersection as a defect; distinguish intended upper-leg overlap from unintended foot penetration, a leg passing through the opposite leg, or geometry that breaks the chosen view.

Design the chamber before the extension. A generic leg raised from standing can lack a visible change of intention. Proposed staging should gather the body toward a support, draw the kicking block toward the torso, set a clear trunk inclination, and establish the arm countershape. Because the human knee folds independently, the R6 block cannot preserve every human landmark at once. Name the priority: compact silhouette, target-facing direction, or support stability. Do not let an automatic retargeter make that choice invisibly.

Build a pose card with four separate drawings: anticipation, strike, contact presentation, recovery. Add an overhead support sketch and a side view of torso clearance. For a roundhouse or spinning brief, explain how facing changes through the strike. For a front-kick reference, do not claim its mechanics prove every roundhouse convention. The movement family matters. The common transferable lesson is coordinated staging and a planned return; exact human joint solutions do not transfer intact.

## Support rotation is a contact problem

A foot pivot is not the same as translating a foot across the floor. Define the intended witness before rotating the body. A useful authoring representation is a point on the floor plus an allowed orientation change. R6's rigid leg may make simultaneous sole flatness, body rotation, and exact witness position impossible over a large range. Solve within the actual rig, reduce or redistribute the requested motion, and review the sole silhouette. Do not silently add an ankle or stretch the leg to satisfy every constraint.

Differentiate three errors. In a sliding error, the claimed contact witness travels relative to the floor. In a penetration error, the block enters the floor even if the witness is stable. In a facing error, the body rotates in a way that makes the kick appear detached from its target. These need different corrections. A numerical slide pass cannot certify the other two. A bright ring or smoke plume can also conceal all three, so evaluate the unadorned animation first.

Apply the owner's numerical kick checks as owner checks. The anticipation, strike-frame range, contact hold, recovery range, pre-strike body change, and slide limit are not measurements from the Kukkiwon video. Record the chosen timeline frame rate and output cadence beside any frame-based quantity. In particular, a studs-per-frame threshold has no stable physical meaning without that cadence. Keep the original requirement visible and report both the frame result and a time-normalized diagnostic if useful.

When the support moves, use its local frame for the witness. When the character intentionally takes off, close the planted interval and begin an airborne interval. Leaving a foot “locked” after release will force corrective pops elsewhere. For a sliding fictional attack, declare the slide rather than labeling it a plant. A truthful contact ledger makes stylization easier to judge because it shows which apparent deviations are designed.

## Timing choices and a controlled exaggeration ladder

Prepare a conservative blockout using the owner phases, then add exaggeration in separate passes. First improve the contrast between compact preparation and extended strike. Next adjust the trunk countershape. Then refine arm timing. Only after those pass should the camera, trails, or impact accents change. This order provides an explanation when the result improves: the team can identify which addition helped instead of crediting a stack of simultaneous modifications.

A two-frame contact presentation is an authored hold, not evidence that a real foot is physically stationary on a target for that duration. Avoid placing a long game hold into the source footage's clock and claiming it was observed. Keep source timestamps, authoring frames, and runtime event times in separate columns. Any retime should preserve event order while openly documenting how much the game version exaggerates each phase.

Recovery has two tasks: restore a usable stance and close the visual action. The kicking block should return through a coherent path before or while taking its planned replacement position. If it simply snaps to the default standing transform, the audience sees a rig reset. If it floats while the root returns first, the body can appear weightless. Test both the isolated recovery and its transition into the existing idle or movement state.

## Diagnostic variants and Claude prompt

Make a side-view version with a visible floor grid and a fixed camera. Make a gameplay-view version with the actual field of view. Keep the same key poses and compare whether the chamber disappears behind the torso at normal distance. The owner allows overlap, but the overlap must still communicate a leg. A shape that works only in one promotional frame is insufficient for an arena animation that players see from many directions.

Ask Claude: “Identify the chamber, extension, return, and replacement step in the linked source samples. Propose a classic-R6 solution that uses approved torso-leg overlap without sideways splits. Show the support witness and torso change through the owner-required phases. Label every timing and angle as source-observed, owner-required, or proposed. Do not invent a knee, ankle, measured pressure, or an engine test.”

Reject leg-only motion, unplanned support-foot translation, a missing recovery destination, and a claim that a human pose can be copied exactly despite missing R6 joints. Request an explanation if requirements compete. Reduce the pose demand or change the artistic staging; do not manufacture evidence that an impossible solve succeeded. Ordinary kicks must not introduce opponent stun or other control denial. Only G can own those outcomes.

Final acceptance requires playback, contact/collision review, and transition review in the real rig. This study supplies primary reference, sampled observations, and a proposed production method. It did not animate an avatar, test a kick in Studio, listen to the source, or validate the eventual result.

## Related production notes

- [Owner requirements for crouches and kicks](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Judo balance and redirection as a two-body animation problem](03%20Judo%20balance%20and%20redirection%20as%20a%20two-body%20animation%20problem.md)
- [Landing and deceleration as contact then settling](04%20Landing%20and%20deceleration%20as%20contact%20then%20settling.md)
- [Boxing guard and weight transfer as a readable R6 performance](01%20Boxing%20guard%20and%20weight%20transfer%20as%20a%20readable%20R6%20performance.md)
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Rotation continuity through turns and spins](../../Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md)
- [Retiming an action without moving its meaning](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
