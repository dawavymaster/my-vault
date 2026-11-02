---
title: "Cross-game animation and VFX transfer"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Cross-game animation and VFX transfer

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Comparison based on inspected samples

| Reference | Useful visible pattern | Transfer to a new SMASH prototype | Do not infer |
|---|---|---|---|
| Jujutsu Shenanigans, rapid-punch interval | Compact close action, scene disruption, then renewed spatial separation | Stable staging references and a deliberate camera return | Exact hit frames, server logic or the plugin used |
| Heroes Battlegrounds, Overkick interval | Large green-white peak followed by a much clearer scene | Separate contact core from fading residue | That whiteout automatically improves playability or that footwork is perfect |
| Historical Strongest Battlegrounds, flowing-water interval | Concentrated cyan accents and directional travel across a readable floor | A thin directional energy core anchored to the body action | Current move balance or a complete anime-to-game frame match |
| Forge creator property demos | Light, curve and color changes isolated in a test scene | Change one parameter family at a time | That the installed runtime reproduces the newer public demo |
| TikTok Eclipse/Forge tests | Strong contrast and early tool experimentation | Useful concept leads and targeted reproduction questions | A complete verified production pipeline |

The individual studies contain source URLs and exact sample times. None of the game captures establishes which animation or effects editor the developers used. Eclipse and Forge are SMASH's selected authoring tools, not a claimed common dependency of these games.

## Original integration approach

Start a new move with a one-sentence action identity: a driven straight strike, a coiling sweep, a compressed leap or a precise ranged release. Identify which reference supports that identity. Then write a tiny shot and cue plan that covers the body, the effects and the camera separately. A reference can justify a direction or visual contrast without dictating every gameplay behavior.

The first artifact should make the action readable with the camera fixed and effects off. Next evaluate a minimal contact effect. Only after both work should the camera and secondary effects be introduced. This order localizes failures: weak poses remain an animation problem; misplaced energy remains an anchoring problem; unclear spatial relationships remain a staging problem. It also avoids repeatedly regenerating an entire cinematic to fix one bad transition.

For R6, use a contact ledger and intentional root/torso contributions. Avoid substituting a rapid chain of tiny rotations for readable anticipation. For non-mesh VFX, evaluate depth and directional consistency rather than counting emitters. For cutscenes, protect the return to gameplay and the opponent's ability to understand what occurred.

Maintain separate assessments for aesthetics, contact, continuity, readability, lifecycle and performance. A strong score in color or spectacle cannot compensate for a sliding foot or a broken cleanup path. The final acceptance record should point to the saved candidate and the observed failure interval, with unrun tests left explicitly open.

Related: [JJS](Jujutsu%20Shenanigans%20punch%20and%20camera%20study.md) · [Heroes](Heroes%20Battlegrounds%20kick%20and%20effect%20decay.md) · [TSB](Strongest%20Battlegrounds%20and%20anime%20translation.md) · [Lab](Non-mesh%20depth%20and%20readability%20lab.md).
