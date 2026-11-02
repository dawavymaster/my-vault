---
title: "Separating body motion from travel distance"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Separating body motion from travel distance

AnimationTrack exposes playback speed and time position as distinct controls. [Roblox API surface](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).

The SMASH question is which system owns travel while the animation owns the pose. A forward step can be authored as root displacement, as a body action around a stationary root, or through a combination defined by the pipeline. Mixing those interpretations produces double travel or apparent skating. Make a travel sheet that pairs action time with expected root position and support-foot position before connecting an effect or camera.

For a future dash study, preserve the approved hero-specific look and compare the travel curve with the foot or body push-off. Moving the root immediately while the pose still anticipates makes the character slide before exerting force. Delaying travel until after the body fully extends makes the action look stuck. Neither discrepancy should be repaired by changing damage or granting a new movement ability.

Validate in a marked lane with fixed camera scale. Track total displacement, the moment movement begins and the moment the visual body catches up to the root. Repeat at the intended playback speeds rather than assuming a faster clip implies the same spatial result. Review the handoff back to approved locomotion separately: a correct total distance can still finish with a sideways root or a planted foot that abruptly moves when the locomotion track resumes. Document whether each error belongs to travel, pose, or blending.

Related: [Discipline index](INDEX.md) · [A contact ledger for changing support](A%20contact%20ledger%20for%20changing%20support.md) · [Blend windows that preserve contact poses](Blend%20windows%20that%20preserve%20contact%20poses.md) · [Retiming an action without moving its meaning](Retiming%20an%20action%20without%20moving%20its%20meaning.md)

## Sources and evidence scope

- [Roblox - AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)
