---
title: "Samus Aran — cinematic candidate and production dossier"
tags: [research, cinematic-atlas, character-candidate]
date: 2026-10-16
status: candidate-not-found-in-documented-roster
implementation: false
visual-review: not-performed-in-this-pass
---

# Samus Aran

Related: [Character candidate index](INDEX.md) · [Documented roster](../../SMASH%20Roster/INDEX.md) · [Cinematography Specialist](../../../14%20Studio%20Production/Agents/Cinematography%20Specialist.md)

**Selected reference scope:** Metroid Dread Samus; movement and equipment descriptions from Nintendo.

## Version and proposed roster place
Samus and Samus Aran were absent from the checked hero and dossier indexes. Nintendo's Metroid Dread pages describe the Arm Cannon, Morph Ball and several movement/equipment upgrades. Its developer report emphasizes preserving speed and momentum across actions. The official overview trailer has verified channel and publication metadata, but was not watched here. The reference version is Metroid Dread, not a merged inventory from every Metroid game.

The candidate's distinctive problem is action continuity across body forms. Samus can offer an armored silhouette that changes how it traverses space, unlike simply adding another hovering gun platform beside Iron Man. The SMASH proposal should choose a small coherent equipment set and preserve the approved locomotion framework rather than import an entire exploration game's upgrade system.


Evidence for the identity/version boundary: [Nintendo — Metroid Dread Samus gameplay](https://metroid.nintendo.com/dread/ca/samus/) · [Nintendo — The powers of Samus](https://metroid.nintendo.com/dread/news/metroid-dread-report-vol-5/). These links support the bounded facts above; the choreography below is an original proposal.

## Motion vocabulary and transitions
Use aim, slide, fold, unfold and brace. The cannon arm supplies an obvious facing cue. A slide should maintain a believable center-of-mass path into the folded form; unfolding should recover a stable firing posture rather than pop into a standing pose. The torso and free arm must support the cannon's direction during turns. Armor movement can remain crisp without making every joint rigid.

A body-form transition changes visibility and potentially collision expectations. Therefore begin with a presentation-only prototype and explicitly mark what remains unimplemented. Do not assume shrinking the visible model automatically provides a fair or valid smaller hurtbox. Any future movement advantage needs a defined collision, camera and networking contract.

## Ordinary attacks and counterplay
A prospective ordinary kit could include a narrow cannon shot, a visibly charged release and a short self-traversal action. Each should announce its direction through the arm and body before the projectile effect dominates. A charged shot needs an understandable commitment and a distinct accepted-hit cue. A miss should preserve the projectile's destination instead of producing a misleading burst on the opponent.

Nintendo describes stun in Dread's Melee Counter, but that cannot be copied into a regular SMASH move. Only G may stun or knock down. Regular counter presentation could be studied as animation without granting an opponent lock; any actual defensive rule needs separate approval. Counters for the proposed kit arise from avoiding the cannon line, closing during a readable charge and punishing an exposed recovery.

## G: movement opens the firing solution
The original accepted-G begins with the target in a staged corridor-like arrangement. Samus fires while crossing the frame, then folds through a low opening that was shown beforehand. A following shot reveals her emerging at a new angle, making traversal solve a spatial problem rather than serving as a random costume transformation.

The middle beat uses a controlled swing or lateral traversal to place the cannon along a final line. Keep the target visible in the wider setup, then use a closer view for the charged release. The finishing attack travels through the previously established route and ends in a compact impact. Forced target movement is reserved for G. After the blast, return to the normal body form and a clear arena-facing posture before restoring the player's camera.

## Workload and proof
The expensive assets are the form transition, armor rig and staged traversal geometry. Start with one folded form and one clear unfolding animation. Use a simplified collision representation appropriate to the future approved mechanic, not the detailed render mesh by default. Cannon effects should communicate charge, launch and impact as separate phases.

Validate transitions on uneven ground, near walls, at camera limits and during interruption. Check that a delayed cleanup cannot force the body back into an old form after a new action begins. A future official-trailer study should measure how aiming survives movement and how the camera frames each transition. This research does not establish timing, collision correctness, device performance or a working Samus kit.

## Source record and evidence level

- [Nintendo — Metroid Dread Samus gameplay](https://metroid.nintendo.com/dread/ca/samus/) — Arm Cannon, Morph Ball, Grapple Beam, missiles and movement upgrades; official text read.
- [Nintendo — The powers of Samus](https://metroid.nintendo.com/dread/news/metroid-dread-report-vol-5/) — Developer explanation of maintaining speed and momentum across actions; official text read.
- [Nintendo UK — Metroid Dread overview trailer](https://www.youtube.com/watch?v=FmSctyvQwNY) — Official video metadata discovered, 2021-09-10; not viewed.

## Useful comparisons and production routes

- [Omni-Man](Omni-Man.md) — Compare momentum through travel with readable controlled stopping.
- [Dante](Dante.md) — Weapon changes should preserve a coherent action rather than interrupt it.
- [Iron Man](../../SMASH%20Roster/Iron%20Man.md) — Separate armored traversal and cannon staging from another armored roster hero.
- [Camera ownership and safe return](../../../14%20Studio%20Production/Knowledge/Concepts/Camera%20ownership%20and%20safe%20return.md) — Traversal spectacle cannot strand the player camera.

*Research and original proposals only. No new direct viewing, live roster change, asset import or tested implementation is established by this dossier. Roster status refers to the checked documentation, not a verified live catalog.*
