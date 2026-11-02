---
title: "Manon paired throws require one shared spatial plan"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, source-study]
---

# Manon paired throws require one shared spatial plan

## What the selected frames establish

In Capcom's Manon guide, the 19.4–20.2 second samples show the two fighters closely paired, with a tighter camera at 19.8. At 20.6 the recipient is inverted; by 21.4 he is low at the edge of the frame while Manon is upright. Separate later samples introduce a more theatrical presentation. The selected stills do not establish grip forces, exact contact timing or a complete uninterrupted throw.

The authoring problem is that two independently attractive animations can fail when they must share a contact. A hand can appear correct in each actor's local preview and miss the partner once the characters are positioned together. The pair needs one spatial plan and explicit transition states.

## Define the relationship before animating details

For an original paired cinematic, record the two starting roots, facing directions and intended interaction location. Choose the controlling relationship for each phase. Initially both actors may stand independently. During a planned contact, one actor's motion may be staged relative to the other. After release, their motion separates again. Write these phases down before refining poses.

Identify a small number of important contact points. A rigid R6 arm does not contain a fully articulated hand, so do not design a close finger-lock shot that the model cannot support. Choose a readable grip region and camera scale appropriate to the actual geometry. Physical props may provide clearer handles when the character's approved fiction supports them.

Use a shared scene to review the pair. Playing two clips separately and assuming their durations match is insufficient. The relevant question is whether their spatial and temporal relationships match at each important event. A single synchronized start does not prevent drift later in the action.

## A minimal pair ledger for the exercise

| Phase | Shared authoring fact | Evidence to export |
|---|---|---|
| Approach | Both roots have independent routes toward one agreed interaction region. | Wide view that shows the final gap before contact. |
| Establish contact | The chosen arm surface and recipient region coincide without intersecting unrelated geometry. | Contact marker view and intended camera at the same exported instant. |
| Redirect | The planned relation moves as a pair while the recipient still has a readable attitude. | Both roots and the contact region visible from a second angle. |
| Release | A named event ends the paired relation and starts independent travel. | Frames on both sides of release with no discontinuous root jump. |
| Settle or interrupt | Each actor has a defined return state and camera ownership. | Ordinary completion and cancellation captured separately. |

Use phase labels until an actual authored timeline supplies times. This ledger is a proposed R6 exercise, not a reconstruction of Manon's engine or permission to extend a gameplay lock.

## Treat a cinematic camera cut as an additional constraint

List what must remain continuous at a cut: which side each actor occupies, who faces the camera, where the interaction sits, and what surface supports the pair. If the shot changes scale, preserve the relationship rather than merely making both characters fill the new frame.

An insert can clarify a grip or reaction, but it can also conceal a mismatch. Review the uncropped scene at the same time. If the animation only works when the partner's root is offscreen, the setup needs repair. Do not solve the problem by independently teleporting both actors at every cut unless a deliberately designed transition makes that discontinuity meaningful and safe.

For a gameplay adaptation, camera ownership and player control are separate design decisions. A dramatic pairing does not grant an unlimited opponent lock. Retain the current hold, recovery and launch rules and their named exceptions. A launch is not automatically a knockdown, and a cinematic pose does not define the actual gameplay state.

## A practical failed-pair diagnosis

Review three exports: a fixed wide diagnostic view, the intended camera, and a version with contact markers visible only for production review. If the grip slips in the wide view, inspect the relative actor path. If it is stable wide but appears detached in the intended camera, inspect perspective and occlusion. If the body relation holds but the release looks abrupt, inspect the transition from paired to independent motion.

Keep the visual markers out of the shipped scene. Their purpose is to make a defect measurable during authoring, not to expose implementation details to players. Record which relation failed and at what exported frame; avoid saying only that the throw looks weird.

Acceptance requires the pair to remain readable through entry, contact, release and recovery. Review interruption paths separately so cancellation cannot leave a participant attached, hidden or under the wrong camera. This note is an original production method supported by sampled presentation evidence. It does not claim that a paired R6 animation, runtime attachment system or safe interruption mechanism was implemented or tested.

## Sources and local evidence

- [Capcom Street Fighter — Manon character guide](https://www.youtube.com/watch?v=On9nmbUvCTw) — Official guide video sampled, including paired action and cinematic presentation; no active-frame or balance verification.
- [Inspected contact sheet](Media/On9nmbUvCTw-s005-paired-throw-sheet.jpg)
- [Inspected contact sheet](Media/On9nmbUvCTw-s005-overview-sheet.jpg)
- [Exact sample and image records](Records/session005-video-samples.json)

Related:

- [Two actor causality before impact spectacle](06%20Two%20actor%20causality%20before%20impact%20spectacle.md)
- [Shot exits and interruption need explicit state outcomes](15%20Shot%20exits%20and%20interruption%20need%20explicit%20state%20outcomes.md)
- [Spatial continuity across cuts and changing combat axes](16%20Spatial%20continuity%20across%20cuts%20and%20changing%20combat%20axes.md)
- [Diagnose foot sliding in the correct reference frame](34%20Diagnose%20foot%20sliding%20in%20the%20correct%20reference%20frame.md)
- [Lane index](INDEX.md)

- [Existing Battle Beast paired-contact chapter — historical specification, verify current implementation](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Battle%20Beast%20Ultimate%20324/chapters/C3%20Opponent%20and%20two-actor%20contact.md)
