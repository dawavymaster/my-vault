---
title: Perspective-specific VFX dialects
date: 2026-10-24
tags: [smash, vfx, camera, readability]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Perspective-specific VFX dialects

## Primary and visual evidence

Sean Marino's [VALORANT arsenal article](https://playvalorant.com/en-us/news/dev/how-the-valorant-arsenal-was-built/) describes differentiated first- and third-person muzzle-flash language. I inspected its [concept sheet](Sources/VALORANT_Muzzle_Concepts.jpg): side views emphasize narrow directional spokes, while player views show different apparent spreads around the muzzle. This is concept-image evidence, not playback or proof of final implementation. The SMASH perspective matrix below is original guidance.

## The same event has several viewers

An ability is seen by its owner, its target, nearby players and sometimes a cinematic camera. A shape that reads clearly from behind the attacker may hide the target from the defender. A cinematic close-up may require restraint because small world effects occupy large screen areas. Do not approve a cue only from the viewpoint that flatters it.

Define an invariant event identity. Its origin, direction, phase, character language and gameplay meaning must remain consistent. Perspective-specific presentation may emphasize different parts of that identity without inventing a different event. A defender should not see a harmless-looking cue for an attack that looks enormous to the attacker, nor should a spectator variant imply a different reach.

## Perspective matrix

List the relevant cameras and their responsibilities. The owner needs a clear action path and target. The defender needs actionable direction and timing. A spectator needs understandable relationships among actors. A cinematic view needs deliberate composition and continuity. For each, note where the effect can obscure hands, feet, face, contact or escape space.

Start with one coherent world-space effect and evaluate its limits. Only introduce view-specific treatment when there is a concrete need and a supported implementation path. Record which aspects differ and why. Avoid silently creating unrelated variants whose timing drifts apart. Source, target and lifecycle remain shared concepts even if some decorative layers are local.

Keep test cameras fixed during iteration. Review near and far distances, elevated views and reverse angles. Include bright and dark backgrounds. A change that helps one view may harm another; retain a comparison matrix instead of remembering only the latest attractive screenshot.

## Worked SMASH example

An Iron Man wrist discharge needs to show the outlet and direction to the owner while allowing the defender to see the incoming path. In a close owner shot, a large source flash may hide the hand entirely. A restrained local flash can preserve the physical origin while the world-space travel and contact remain clear. This is a proposal requiring actual implementation verification, not a claim that the installed effects system provides automatic per-view control.

For a Thor hammer impact, the defender view may be dominated by the ground burst. Reduce or reshape decorative expansion that blocks the relevant body relationship while keeping the core contact event intact. Do not shrink a gameplay warning in a way that misrepresents danger. If the warning and decoration share one layer, separate their roles before adjusting presentation.

A cinematic insert can emphasize a small mechanical detail that would be invisible in gameplay. That does not justify carrying the same enlarged flash into every view. Label the insert treatment as shot-specific, keep it under explicit lifecycle ownership and verify the transition back to the ordinary view.

## Failure modes and acceptance

Reject one-camera approval, view-specific timing drift, inconsistent color meaning and decorative effects that imply different reach. Watch for camera-facing strips that change apparent orientation unexpectedly and for effects that pass directly through the near camera. A static sheet cannot establish these motion behaviors.

Accept when each relevant viewer can understand the same event and no viewpoint loses essential information. Record which viewpoints were inspected and which remain untested. Review actual normal-speed playback when implemented; this research inspected only the cited concept image and article text.

## Claude direction

“Define the event identity shared by all viewers. Build an owner/defender/spectator/cinematic review matrix. Repair concrete view failures without changing gameplay meaning. Label shot-specific treatments and show the same event from every required camera before approval.”

Related: [Formation](12%20VFX%20formation%20as%20directed%20energy%20transport.md), [Cutscene scale](15%20Cutscene%20effects%20with%20visible%20cause%20and%20scale.md), [Audible distance](18%20Audible%20distance%20versus%20guaranteed%20warning.md), [Index](INDEX.md).
