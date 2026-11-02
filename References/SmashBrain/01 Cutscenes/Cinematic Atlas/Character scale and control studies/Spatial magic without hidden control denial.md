---
title: "Spatial magic without hidden control denial"
tags: [research, cinematic-atlas, production-prompt, combat-readability, cinematography]
date: 2026-10-16
status: original-proposal-from-sampled-evidence
implementation: false
---

# Spatial magic without hidden control denial

Related: [Study index](INDEX.md) · [Doctor Strange visual study](Doctor%20Strange%20from%20finger%20gesture%20to%20room-scale%20spectacle.md) · [Magik visual study](Magik%20portals%20sword%20direction%20and%20transformation%20contrast.md)

## The production problem

An arena-fighter effect can appear to change space without its gameplay specification being clear about what it does to a player. A portal may imply forced relocation; a large magical sphere may imply an enclosing prison; a dramatic camera may make an ordinary cast feel like a confirmed capture. The Doctor Strange and Magik references make this problem visible because both change the relationship between performer, effect, and environment. Their finished presentations are useful, but their tactical-game control rules are not transferable by default.

This note proposes a comparison exercise for future authorized production. It does not create a new move, alter a roster, implement a camera, or certify an animation. The current project rule is explicit: ordinary moves do not gain stun, knockdown, dragging, anchoring, forced carry, input suppression, or equivalent control denial. Any permitted target control belongs to G. A visual design must communicate the rule it actually follows, rather than making an unimplemented capture look inevitable.

## Define the spatial promise before the effect

Before drawing a portal or a large magical form, write a short statement of what space the effect occupies and what happens to each actor. A decorative opening behind the caster makes a different promise from a traversable opening. A sphere that marks an impact region differs from a barrier that prevents escape. A symbolic background in a local cinematic differs from an actual arena location. These distinctions should be visible in the storyboard so a later implementation does not accidentally turn decoration into collision or control.

For a regular attack, a useful promise might be that the caster releases a clearly aimed projectile through a small decorative aperture while every opponent retains ordinary movement. The effect should then emphasize the projectile's destination and avoid closing a ring around the target like a confirmed restraint. For an authorized G capture, the promise can include controlled target staging after the game accepts that state. The visual transition must not begin by silently relocating a target before acceptance.

This is not a request to redesign current abilities. It is a way to review any future proposal against existing constraints. Historical Doctor Strange notes describe rooting and a knockback pulse outside G, but those written fields were not compared with live scripts in this pass. Their presence in an old document is not evidence that they are currently approved, correctly implemented, or safe to reproduce. A future implementation task must inspect current behavior instead of treating research prose as code truth.

## Prompt for a scale animatic

Create an original low-detail animatic in which one controlled hand gesture leads to a much larger magical form. Use the Doctor Strange study as an example of information order, not a shot-for-shot template. Establish the caster, the intended destination, and a recognizable piece of environment before the form expands. Keep at least one of those anchors visible during the scale change. The viewer should be able to explain what became larger without being told that the camera merely moved closer to a small object.

Specify the hand pose, the first small form, the expansion direction, the destination, and the return image. Give the arms a readable asymmetry and preserve the face or torso as the center of intent. Do not add a dense glyph layer until the large shapes and their relationship to the hands work. At the largest moment, let a wall edge, rail, platform, or familiar silhouette provide comparison. Avoid an entirely abstract backdrop unless an earlier shot already established the necessary spatial relationship.

The failure to look for is scale without consequence: many enormous forms fill the screen, but the viewer cannot locate the caster or tell where the attack resolves. Another failure is a scale trick that looks good only at one aspect ratio because the reference architecture sits outside narrower viewports. The acceptance check is a silent review of the proxy animation at ordinary speed, followed by still comparisons at the transition. Ask the reviewer to identify source, destination, and relative size before showing any intended explanation.

## Prompt for a portal animatic

Create a second original animatic that explains one entry and one exit, or explicitly declares that the portal is decorative. Use Magik's distinction between weapon direction and spatial resolution as inspiration. The camera should give enough information to connect the two locations without repeatedly orbiting the entire arena. The body and weapon must agree about crossing: a sword tip cannot remain at the old location while the torso has completed a supposedly continuous movement at the new one unless that split is an intentional visual device.

Write down the state of the blade, hand, torso, and trail at each boundary. For a caster-only displacement, keep opponent movement unaffected. For a permitted G sequence, make target acceptance a prerequisite for controlled staging and provide a clear escape or cancellation result when acceptance fails. The production brief should distinguish success, miss, interruption, and target loss. A beautiful success animation is incomplete if the other outcomes leave a second sword, an abandoned portal, or a stuck camera behind.

Review the sequence from the intended gameplay view and from a plain side view that exposes intersections. The side view is a diagnostic tool, not necessarily the presentation camera. Then test the threshold near a wall or on uneven ground. The portal's boundary should not appear to slice through architecture accidentally, and the actor should not cross a decorative surface as if it were the real transport plane. These checks establish visual consistency; no engine-specific rendering solution is assumed in this research.

## Prompt for a transformation that keeps identity

The Magik samples show a change in posture, luminous contour, and camera emphasis across a red transformation event. They also show that some conspicuous head shapes are already present beforehand. A future exercise should therefore state which identity features persist and which actually change. Do not describe a newly grown horn, enlarged body, or different weapon unless the authored sequence contains that change. A strong transformation can come from a change of stance and energy organization without inventing new anatomy.

Block a restrained preparation, a compressed transition, and an expanded final pose. Preserve one useful landmark through the brightest frame, such as the weapon direction or the body axis. Give debris and secondary motion a defined settling point so the final combat stance is visible. The test is whether the transformed character remains recognizable with color removed and bloom reduced. If identity depends entirely on the red overlay, the design needs a stronger silhouette or performance distinction.

## Camera, effects, and multiplayer review

The three exercises share a camera requirement: the presentation must return useful control and orientation to the player. A close shot should clarify a meaningful action rather than conceal an unresolved pose or collision. A bright frame should increase intensity, not repair missing geography. Preserve screen direction across cuts, provide a fallback if the intended shot is obstructed, and ensure temporary post-processing ends with the sequence. These are handoff requirements, not verified properties of the source videos or the current SMASH runtime.

Effect layers also need separate responsibilities. A portal rim establishes a boundary; a sword trail indicates travel; a concentrated light identifies the moment of resolution; small particles provide texture. Remove optional texture before removing the boundary or the active direction when creating quality tiers. Multiple nearby effects should not combine into a false enclosing wall. A magical field that visually traps a player can mislead them even if its collision is disabled, so readability and control semantics must be reviewed together.

The final handoff should include a pose strip, spatial-state diagram, actor-ownership notes, proposed camera states, effect-layer roles, and cleanup behavior. Proposed durations remain targets until measured in an actual build. The reference review used half-second samples and cannot certify fine timing or sound synchronization. Future verification should capture normal play, interruption, reduced effects, multiple simultaneous users, and return to the approved camera. This provides a concrete route from impressive references to coherent production without pretending the research itself is an implemented feature.

## Sources and working connections

- [Official Doctor Strange showcase](https://www.youtube.com/watch?v=P8bI78_C24w) · [Official Magik showcase](https://www.youtube.com/watch?v=c7b9q9bRDjo).
- [Selling large scale with stable spatial anchors](../../Development%20Studies/Cinematography/Selling%20large%20scale%20with%20stable%20spatial%20anchors.md).
- [Matching action across cuts without hiding the hit](../../Development%20Studies/Cinematography/Matching%20action%20across%20cuts%20without%20hiding%20the%20hit.md).
- [Camera ownership as a temporary lease](../../Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md).
- [Clearing trail history at discontinuous movement](../../../03%20VFX/Development%20Studies/VFX%20production/Clearing%20trail%20history%20at%20discontinuous%20movement.md).
- [Quality tiers that preserve phase and threat meaning](../../../03%20VFX/Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md).
