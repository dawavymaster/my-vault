---
title: "Choosing a dolly move or a field-of-view change"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Choosing a dolly move or a field-of-view change

Roblox separates camera transform from field of view. [Camera API](https://create.roblox.com/docs/reference/engine/classes/Camera).

A SMASH push-in can move the camera, change the viewing angle, or combine both, but these choices tell different spatial stories. A moving camera changes the relationship between foreground and background. A field-of-view change from a fixed position changes framing without introducing the same positional parallax. Choose based on the intended beat: approaching a hero physically, emphasizing a face, or creating a deliberate spatial distortion.

Before adding both controls, make a comparison with one variable changed at a time. Match the hero's final screen size in each candidate, then inspect the background and nearby limbs. The difference is especially strong when a fist is close to the lens. A wide close camera can exaggerate the fist while shrinking the head; a more distant narrow view can flatten that relationship. Neither is inherently more cinematic.

The failure case is a dramatic push that unintentionally makes the hero's body proportions look wrong or carries the camera through a foreground prop. Another is a zoom that feels detached from a supposed rush toward the opponent. For future validation, review the move without shake, blur or VFX, using visible near and far markers. Ask whether the apparent camera movement supports the action's force and scale. Then restore presentation layers. Record position and field-of-view curves separately so later revisions can preserve one while repairing the other.

Related: [Discipline index](INDEX.md) · [Matching Blender lenses to Roblox field of view](Matching%20Blender%20lenses%20to%20Roblox%20field%20of%20view.md) · [Camera clearance as a swept volume problem](Camera%20clearance%20as%20a%20swept%20volume%20problem.md) · [Selling large scale with stable spatial anchors](Selling%20large%20scale%20with%20stable%20spatial%20anchors.md)

## Sources and evidence scope

- [Roblox - Camera](https://create.roblox.com/docs/reference/engine/classes/Camera)
