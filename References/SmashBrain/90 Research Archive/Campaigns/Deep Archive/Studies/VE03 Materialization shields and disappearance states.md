---
title: Materialization shields and disappearance states
date: 2026-10-14
tags: [smash, research, vfx, materials, lantern]
review_scope: Creator descriptions and Roblox PBR documentation inspected. No tutorial project or live game material was modified.
---

Related: [VFX modeling and map curriculum](VFX%20modeling%20and%20map%20curriculum%20INDEX.md)

Materialization is most convincing when it explains how a shape becomes present. A Lantern construct can begin as a readable outline, gain a limited surface pattern and settle into a solid visual form. A disappearance can reverse some of that logic, but it does not need to be an exact time reversal. The important point is that the audience recognizes a coherent state change rather than a model abruptly toggling visibility under a cloud of particles.

Gabriel Aguiar’s [materialization tutorial](https://www.youtube.com/watch?v=S6CDLfXQZ78) and [shield tutorial](https://www.youtube.com/watch?v=IZAzckJaSO8) are public long-form study candidates. The creator’s descriptions identify Unity VFX Graph and Shader Graph as their implementation context. Their visual goals can inform SMASH; their material graphs are not Roblox scripts. [Official tutorial hub](https://www.gabrielaguiarprod.com/tutorials)

## Define the state before choosing the effect

For an original shield proposal, define inactive, forming, stable, struck and collapsing states. Each should have a distinct visual responsibility. Forming announces a boundary. Stable maintains that boundary at low distraction. Struck briefly emphasizes the contact region. Collapsing makes the loss of protection unambiguous. Avoid a stable state whose brightness is already so high that a hit has nowhere to go visually.

The shield’s apparent surface must agree with its game behavior. If the actual defense is directional, a spherical visual suggests protection that may not exist. If the defense ends, lingering bright walls can mislead players. A short residual sparkle can be harmless if it clearly reads as debris rather than an intact barrier. Separate those meanings in both naming and timing.

A large Lantern battery reveal should preserve the recognizable silhouette before adding internal energy. Begin with the broad body, handle and aperture relationships. Let supporting rings establish scale. Only then add small surface traces. A noisy initial cloud followed by an unexplained finished model hides construction rather than dramatizing it. The construct may be fantastical, but its progression should still be legible.

## Choose a supported representation

Roblox PBR textures affect surface appearance rather than changing mesh geometry. The current documentation describes color, normal, roughness, metalness and emissive texture categories, and cautions that many SurfaceAppearance properties require preprocessing and cannot simply be changed by normal gameplay scripts. Treat dynamic material access as a property-specific implementation question. Do not promise arbitrary runtime shader masks because a tutorial demonstrates them in another engine. [PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance), [SurfaceAppearance API](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance)

A practical prototype might combine an existing solid mesh, a brief outline treatment and a separate particle fringe. Another might use a few authored geometric stages. These approaches have different costs and failure modes. Several transparent shells can create sorting problems and overdraw. Too many replacement models can create popping. A single shell with no changing silhouette may fail to communicate assembly. Compare the options in the intended camera before committing to a pipeline.

For dissolving, distinguish the disappearing surface from the departing matter. The surface may become fragmented while particles travel outward, but those particles should not begin from unrelated positions. Their direction should reinforce the cause: upward vapor, outward blast or inward collapse. A death-related effect and a harmless teleport should have different timing and residual cues so the same visual does not communicate contradictory states.

## Keep cancellation visible and complete

A cinematic can be interrupted by target loss, a reset, a respawn or a camera change. Design a short exit for every temporary state. A forming shield should not remain half visible because the later stable-state event never ran. An interrupted materialization should either finish under a deliberate rule or dissolve cleanly. In the eventual implementation, each instance, sound, light, camera effect and scheduled callback needs a clear owner and cleanup path.

This is a design requirement for future work, not a claim that the current game lacks cleanup. Research notes should never silently replace the existing effect lifecycle. First inspect the live module and adapt the visual stages to its established ownership model.

## Study exercise

Sketch five stills of the same construct, one per state, using the same camera. Remove color and ask whether each state is still distinguishable. Next, reduce every decorative particle by half and check whether the state change survives. Finally, place a moving opponent behind the shield. If the stable state makes the opponent unreadable, reduce the interior treatment and keep the important edge. The best version communicates protection, impact and failure without becoming a full-screen green obstruction.
