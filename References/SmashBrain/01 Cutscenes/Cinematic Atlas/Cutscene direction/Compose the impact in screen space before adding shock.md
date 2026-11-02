---
title: "Compose the impact in screen space before adding shock"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Compose the impact in screen space before adding shock

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

An impact can be correctly aligned in world space yet unreadable in the finished frame. The striking hand may overlap the attacker's torso, the target may merge with a bright background, or camera movement may carry the contact out of view. Treat the contact as a screen-space composition with a lead-in and consequence. Its important elements are the approach vector, contact location, receiving mass and exit direction.

Block those elements as simple silhouettes. Reserve a clear interval in which the approaching extremity and receiving surface can be distinguished. The camera need not show a literal gap until the final instant, but the audience should understand what is about to connect. For a fast strike, earlier pose spacing and a readable path may carry more information than a long hold on the contact frame. Preserve the owner's preference for quick, forceful hits.

Add impact effects around the contact hierarchy. A bright burst can emphasize the event, but if it obscures both bodies before their relation is established, it replaces the action with a flash. Place debris, rings or streaks so they reinforce the outgoing force instead of competing with the fist or target. Keep decorative screen shake separate from the authored camera path so each can be evaluated independently.

The failure case is a contact that looks impressive paused but disappears entirely at normal speed. Another is a camera shake that makes the receiver's direction impossible to follow. Test three layers of review: silhouettes only, animation with the base camera, then complete effects and shake. Ask a viewer to identify where the hit landed and where the target moved. Record missed contacts rather than merely asking whether the scene felt cool. Deliver a contact framing sheet with before/contact/after views and protected silhouette areas. The result is a presentation proposal, not proof that gameplay hit detection or damage agrees; those require separate current-system verification.

## Production evidence and limits

Imageworks describes coordinating stepped poses, stylized movement marks and camera work for clear graphic action. [Spider-Man Into the Spider-Verse — Sony Pictures Imageworks](https://dev.imageworks.com/our-craft/feature-animation/movies/spider-man-spider-verse)

Retrieval scope: Primary production article text read through animation, rendering and FX sections. Trailers and breakdowns not played; gallery not visually inspected. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [A fast final punch that still reads as the culmination](A%20fast%20final%20punch%20that%20still%20reads%20as%20the%20culmination.md) — maintains clarity at the final punch speed.
- [Diagnose cue offsets by finding the first disagreement](Diagnose%20cue%20offsets%20by%20finding%20the%20first%20disagreement.md) — diagnoses cue offsets without moving accepted outcomes.
- [Matching action across cuts without hiding the hit](../../Development%20Studies/Cinematography/Matching%20action%20across%20cuts%20without%20hiding%20the%20hit.md) — verifies that the actual contact remains visible after the impact cut.

<!-- atlas:visual -->
## Sampled finished reference

[The Call - turning a small ignition into directional flight](../Visual%20studies/The%20Call%20-%20turning%20a%20small%20ignition%20into%20directional%20flight.md) provides observed frames and an original test plan. It does not claim continuous or audio review.
<!-- /atlas:visual -->
