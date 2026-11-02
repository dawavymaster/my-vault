---
title: 27 Janxt fight - twelve principles for rigid R6 contact
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 27 Janxt fight - twelve principles for rigid R6 contact

## Narrow evidence

Janxt's [another fight animation](https://www.youtube.com/watch?v=1JEQCHBOfXo) was reused from the existing library. Twelve overview images and sixteen samples across 14–18 seconds show a purple, cone-hatted fighter against a gray receiver in a plain city. A close exchange gives way to receiver lean, raised limbs, separation and an airborne body. A white ring appears near 16.933333; wider views around 17.2–17.733333 expose travel before another close interaction. The plain background makes silhouettes easy to compare. The samples do not prove exact contact timing, foot locking, continuous smoothness or the rig hierarchy. [Focus evidence](../Records/focus017.json) is the source of these observations.

## An original twelve-principle worksheet

Use the following as a design worksheet, not a claim that every principle has been independently measured in this source.

1. Squash and stretch: preserve rigid block dimensions. Express compression through root height, torso pitch and the arrangement of whole limbs. Express expansion through an opened silhouette and extended spacing. Do not add joints or deform the body to satisfy the name of the principle.
2. Anticipation: give the action a visible preparation with a direction. A backward torso load should inform the forward commitment, rather than becoming an unrelated idle twitch.
3. Staging: choose a camera where attacking arm, receiving torso and supporting feet can be distinguished. The intended gameplay camera is an additional review view, not an afterthought.
4. Straight ahead and pose to pose: establish the decisive silhouettes first, then explore secondary motion between them. Preserve the event order while experimenting with the travel.
5. Follow-through and overlapping action: let recovery continue after the contact accent. Offset head, torso and whole-arm settling according to their roles; do not delay every part by the same amount.
6. Slow in and slow out: place changes in spacing where the body prepares or settles. Do not ease every segment symmetrically, because the middle of an impact action often needs a sharper commitment.
7. Arcs: inspect the arm end, head and root paths separately. A clean arm arc cannot rescue a root that changes direction without an intended pivot or airborne transition.
8. Secondary action: a glance or guard adjustment can reinforce intention. Keep it smaller than the current main action and remove it if it obscures the attack line.
9. Timing: specify preparation, commitment, contact response and recovery as distinct intervals. Test their relationship at normal speed. Source sample spacing is not a recommendation for the reconstruction's key spacing.
10. Exaggeration: enlarge the contrast between intentions. Widen the difference between grounded guard and airborne recoil while preserving the cause of the motion. More random movement is not stronger exaggeration.
11. Solid drawing, translated to solid posing: test volume, balance and body relationships from more than one camera. A silhouette that only works from one angle may conceal penetration or unsupported weight.
12. Appeal: use a clear rhythm and an identifiable attitude. The fighter can be confident, precise or heavy without copying every surface detail from the reference.

## Footwork and receiver ownership

Author a two-actor contact ledger. For each beat, name the initiator, the receiver's intention, the supporting foot, the direction of root travel and the reason for any loss of support. Do not treat the receiver as a delayed duplicate of the attacker. A guarded retreat, an interrupted counter and an airborne recoil need different preparations and recoveries.

Keep a plain diagnostic floor grid visible while blocking. Mark the intended planted footprint, then compare it across the supported interval. If the root travels while the foot should remain still, solve the body arrangement deliberately rather than adding tiny corrective keys on every frame. Repeated corrections can create high-frequency jitter while hiding the underlying ownership conflict. Also inspect whether default locomotion or another track is affecting the same joints during the scene; this is a diagnostic question, not a confirmed cause in the source.

## Effects and review contract

The source's white ring is a visible graphic accent, but its implementation is unknown. A proposed Forge accent should clarify direction and timing only after the body-only preview succeeds. Do not assume every ring requires a mesh or that every visible streak is a world-space object. Test the same effect from another camera to verify whether the intended spatial reading survives.

Claude should return an original rigid R6 exchange, the twelve completed worksheet entries, a support ledger and a normal-speed export. Add frame inspection around every declared contact, with errors reported rather than hidden by shake. Compare against [training spectators](24%20Last%20Guest%20-%20training%20spectators%20and%20readable%20contact.md) and [receiver/support](18%20Screamer%20exchange%20-%20rigid%20R6%20receiver%20and%20support.md). These are proposed acceptance requirements; no reconstruction was implemented or tested in this research session.
