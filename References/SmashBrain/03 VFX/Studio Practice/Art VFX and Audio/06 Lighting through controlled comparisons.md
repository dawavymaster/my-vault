---
title: "Lighting through controlled comparisons"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, lighting, cinematics]
status: research-and-original-guidance
implementation_tested: false
---

# Lighting through controlled comparisons

## Evidence and visual boundary

I inspected [Valve's presentation](https://steamcdn-a.akamaihd.net/apps/valve/2008/GameFest08_ArtInSource.pdf) pages 51–52. The first city view contains many bright window patches; the second groups the scene into quieter dark buildings against a lighter atmospheric field. Camera framing also differs, so these slides are not a controlled lighting-only experiment. The visible comparison supports asking how contrast is distributed, not assigning every improvement to one setting. Local images: [51](Sources/Valve-51.png), [52](Sources/Valve-52.png).

## Original production method

Lighting reviews should specify what the viewer must understand, from which camera, and at what moment. A dramatic frame can still fail if an attacking hand disappears against a bright sign or if a victim's direction becomes unreadable. A dark scene can remain clear when the relevant silhouettes and depth relationships survive. Brightness alone does not determine legibility.

Separate three approvals: asset readability under neutral lighting, shot composition under intended lighting, and gameplay readability under variable conditions. A model that looks correct in a studio-style render may merge with the arena. A cutscene with a perfect fixed angle may fail when control returns to a freely moving camera. Preserve evidence for all three rather than making one beauty render carry every claim.

## Controlled comparison procedure

Save the camera, frame, exposure and color settings. Render the current version. Change one meaningful group of lighting variables and render again. If composition also changes, label it as a new shot proposal; do not call it a lighting-only improvement. Put both images at equal size and crop. Review in color and reduced-value form to see whether color contrast is hiding a weak value hierarchy.

Mark the intended focal area, secondary action area and background. Examine the largest contrast edges, not just average brightness. A narrow white strip can pull attention more strongly than a broad low-contrast surface. Check the silhouette around face, hands, planted foot and contacted object at the frames where those relationships matter.

Then add the planned VFX at its largest meaningful expansion. Review overlap and direction again. The relevant question is not whether the effect looks impressive alone but whether the combined shot still tells the intended story. If the effect becomes the light source, inspect both its buildup and its disappearance; a readable peak can hide unreadable transitions.

## Worked SMASH example

A Hulk landing shot is staged beside a bright advertising panel. In the first render the panel competes with the raised arm and crater center. Three possible repairs exist: reduce the panel's local contrast, alter staging so the arm crosses a quiet area, or adjust the shot's viewing angle. Test those as separate alternatives. Do not alter all three and then claim the material change solved the problem.

The landing dust is non-mesh. Its initial plume briefly frames the body but the settling phase must reopen sightlines. At the return to gameplay, the player should see the opponent and available movement space. A cinematic that finishes on an attractive opaque dust cloud is not ready if that cloud hides a live threat. No gameplay stun or camera lock duration is changed by this art proposal.

For a darker Batman shot, do not solve every silhouette with a uniform neon outline. Test motivated separation from a background plane or restrained edge lighting. The desired effect is a readable body with believable scene placement, not a sticker pasted on black. Check the silhouette at several animation frames because pose changes alter overlap.

## Failures and acceptance

Reject before/after comparisons with unannounced camera or exposure changes. Reject global brightening that destroys mood to solve a local contrast issue. Reject dramatic grading used to hide material inconsistency, and huge glows that remove the intended contact point. A silhouette visible only in a still is insufficient for motion acceptance.

Accept when the major action and spatial relationship remain understandable through setup, contact, aftermath and handback. Keep an evidence strip at those moments, plus one short real-time preview when implementation exists. State which checks are visual judgments and which have measured evidence. This note contains static-slide study and proposed checks; no game lighting was edited or benchmarked.

## Claude prompt

“Freeze the comparison camera and exposure. Identify the strongest competing contrast region. Propose three local repairs, test one at a time, then check the chosen lighting with full effects and at camera handback. Preserve both the intended mood and readable action.”

Related: [Shared attention](07%20Shared%20attention%20budget.md), [Material classes](03%20Material%20proximity%20classes.md), [VFX quality tiers](09%20VFX%20degradation%20that%20preserves%20meaning.md), [Index](INDEX.md).
