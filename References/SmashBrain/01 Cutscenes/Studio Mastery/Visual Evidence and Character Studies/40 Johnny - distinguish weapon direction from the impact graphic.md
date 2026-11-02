---
title: Johnny - distinguish weapon direction from the impact graphic
tags: [vfx, nonmesh, cinematics, weapons, animation]
date: 2026-10-26
---
# Johnny - distinguish weapon direction from the impact graphic

## Primary sample observations

The official Arc System Works trailer was inspected in overview and detail sheets. Around 38.2 seconds, a broad blue-white horizontal accent crosses the gap between fighters. At 38.8–39.0, much brighter red-orange graphics overlap the exchange. At 39.2 the background changes, so the next samples belong to a different shot. Circular graphics and an airborne opponent appear in that later segment. The images reveal composition and overlap, not damage volumes, exact hitstop or effect components. [Trailer](https://www.youtube.com/watch?v=EGgkwLAutgs), [overview](Media/Session010/EGgkwLAutgs-overview010.jpg), [detail](Media/Session010/EGgkwLAutgs-detail010.jpg).

## Original effect-design distinction

Give weapon motion, contact confirmation and aftermath different responsibilities. A directional trail can describe where an object travelled. A localized accent can emphasize a collision or change. Residual fragments can describe dispersal. Combining all three into one long bright blob makes it hard to tell which part is still active and which part is historical residue.

Before authoring the effect, inspect a plain weapon-and-body pass. The attack should have a readable source, direction and stopping or recovery intention. If it is unclear which character acted, solve that first. Effects can amplify a gesture; they cannot reliably repair a missing relationship between the actor and the target.

For an approved physical weapon, a mesh prop is distinct from the energy surrounding it. The user's nonmesh energy preference does not forbid the physical weapon. Conversely, a physical sword does not justify a large mesh energy slash. Consider a short spatial trail, sparse Beam arrangement or particle accent according to the intended view and available Forge capabilities. This is a design proposal, not a tested Forge recipe or proof that a particular source used those components.

## Define three coordinate relationships

Record what follows the weapon, what remains near the contact, and what moves independently after emission. A trail that stays attached too long can sweep through the receiver after the intended action. A contact accent that follows the attacker can appear to drag damage across the stage. A detached residue should have a deliberate lifespan and direction rather than continuing as accidental clutter.

Do not use the largest visible graphic as the hitbox specification. An impact accent may be exaggerated for legibility, and this trailer does not expose the underlying gameplay data. Gameplay reach must come from the current implementation and approved design. Keep visual reach, camera framing and authoritative collision distinct in the handoff.

## Review against failure cases

Make three future composites from the same plain action: a minimal directional layer, the full layered effect, and the full effect at the return gameplay camera. Compare the actor's pose, receiver response and weapon direction at the same event. Ask what each added layer contributes. If a layer obscures the hands or hides the receiver's change, shorten or relocate it before increasing brightness.

Review actual playback for persistence and timing. The sampled source does not justify a frame-by-frame exposure chart, and a set of attractive stills can conceal a strobing or delayed effect. Test reduced graphics and device cost when an implementation exists. A useful acceptance record states the camera, quality setting, overlap scenario and remaining defect instead of announcing universally perfect VFX.

Related: [Spatial contract](26%20A%20nonmesh%20effect%20still%20needs%20a%20spatial%20contract.md), [Compact effect brief](31%20A%20compact%20AI%20effect%20brief%20with%20visible%20failure%20cases.md), [Prop-body review](41%20A%20prop-body-camera%20review%20packet%20for%20Claude.md).
