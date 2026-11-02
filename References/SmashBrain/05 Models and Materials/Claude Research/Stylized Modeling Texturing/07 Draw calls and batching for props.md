---
title: Draw calls and batching for props
tags: [research, claude-campaign, track-o, roblox, performance, draw-calls]
date: 2026-10-25
---
# Draw calls and batching for props

## Purpose
Decide when to split a model into several MeshParts and when to merge, based on how Roblox batches rendering.

## Mechanism
A draw call is one request from the CPU to the GPU to draw a batch. On Roblox, instances that share the same mesh ID and the same material/texture can be batched even when their colour, rotation or scale differ. Unique mesh IDs and unique textures each break batching.

Practical consequences, from Roblox's curriculum and a community optimisation guide:
- Reuse one mesh many times (rotate, scale, recolour). A four-mesh tree reused across a map cost about two draw calls in the guide's example.
- Merge a fixed group of meshes into one mesh late in production when you no longer need to edit the parts separately. Roblox's laser-tag towers went from 8 draw calls to 1. The trade-off is losing per-part colour, material and position control.
- Every unique TextureID or Decal counts as another material.
- Semi-transparent parts with textures may not batch.
- Each ParticleEmitter and Beam costs roughly one draw call regardless of particle count.
- A community budget for mid-2024 phones: about 500,000 triangles and 500 draw calls in view, with UI under about 150.

Splitting by material is still required, because a MeshPart holds one material. So the rule is: split where the material really changes, merge where it doesn't.

## Application to Smash Universe
- **Skin pieces and weapons.** The Skins327 OG Cap heater shield is built as separate meshes for steel body, red stripes, white stripes, chief and stars ([build.py](../../../../Blender/Skins327/OGCaptainAmerica/src/build.py)). That is five or more draw calls per player wearing it. An alternative is one mesh with a small palette texture ([Palette atlas texturing](37%20Palette%20atlas%20texturing.md)), giving one draw call and the same look. The split approach is easier to recolour per piece. Choose deliberately and record why.
- **Arena clutter.** The owner wants visible coins, rags and jewellery on Kahndaq floors. Build three or four coin meshes and reuse them hundreds of times rather than importing one mesh per coin pile.
- **Cutscene props** exist briefly, so their draw-call cost matters less than their memory and load time. Gameplay arenas run for the whole match; budget them strictly.
- Effects are non-mesh VFX in SMASH (owner, 2026-10-17). Remember they also cost draw calls, so a heavy prop budget leaves less room for effects in the same frame.

## Failure checklist
- [ ] Each copy of a repeated prop imported separately (unique IDs).
- [ ] A single-colour prop split into five meshes.
- [ ] Merged a building into one mesh before its layout was final.
- [ ] Counted triangles but not draw calls.
- [ ] Checked performance only on a desktop GPU.

## Sources
- [official] Roblox, Optimize your game, https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience. Read in full: draw call explanation, 8-to-1 tower example, trade-offs.
- [official] Roblox, Design for performance, https://create.roblox.com/docs/performance-optimization/design. Read: reuse meshes and textures; example draw call and triangle limits on a baseline device (1,000 / 1,000,000, given as an illustration).
- [lead] DevForum, Real World Building and Scripting Optimization, https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146. Read via fetch summary: batching by shared mesh ID, budgets, transparency and decal costs, emitters as draw calls.

## Evidence limits
The batching behaviour is reported by a community guide and consistent with Roblox docs, but it was not measured in SMASH. Budgets are device-dependent and dated.

## Next exercise
With the owner's go-ahead, open the Render stats (Shift+F2) in a playtest of one arena, note draw calls and triangles at spawn, and record them in the arena's map note as a baseline.

Related: [Track O index](INDEX.md) · [Texture streaming memory and duplicate IDs](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md) · [Recipe - heater shield](47%20Recipe%20-%20heater%20shield.md) · [Recipe - arena props and debris](55%20Recipe%20-%20arena%20props%20and%20debris.md)
