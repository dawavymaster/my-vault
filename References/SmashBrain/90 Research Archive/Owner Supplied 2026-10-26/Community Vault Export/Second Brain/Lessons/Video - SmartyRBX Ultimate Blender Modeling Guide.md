> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=W337AL7n3dc"
channel: "SmartyRBX"
length: "34:20"
---
# Video - SmartyRBX Ultimate Blender Modeling Guide

**Video:** The ULTIMATE Blender Modeling Guide for Noobs! by SmartyRBX (34:20)
**Source:** https://www.youtube.com/watch?v=W337AL7n3dc
**Wishlist:** item 5 (blender tutorial for roblox)
**Coverage:** full (auto captions + chapters + keyframes)

## Summary
Beginner Blender modeling aimed at Roblox: learn the interface, model a stylized low-poly tree (trunk, branches, leaves), shade it, texture it with a color palette and export it to Studio.

## Steps with timestamps
- **0:00** Intro
- **1:23** Interface tour: viewport, outliner, properties
- **3:59** Essential controls: middle-mouse orbit, Shift+MMB pan, scroll zoom; G / S / R to grab, scale, rotate, then X / Y / Z to lock an axis
- **7:10** Object mode vs edit mode (Tab); vertex / edge / face select (1 / 2 / 3)
- **9:34** Tree trunk from a low-segment cylinder; extrude the top and scale down
- **12:33** Branches: Shift+D to duplicate edge loops/faces and extrude outward; Ctrl+R loop cuts for bends
- **14:56** Leaves from icospheres, scaled and squashed
- **17:26** Leaf tricks: displace / randomize for a lumpy canopy; voxel remesh works but is heavy on the GPU and poly count
- **20:28** Modifiers and shading: Shade Auto Smooth to keep hard edges crisp
- **24:38** Texturing with a color-palette image: UV unwrap, then in the UV editor drop each face group onto a palette color
- **29:56** Export to Roblox: check normals (Viewport Overlays > Face Orientation, red means flipped; tip: Shift+N in Edit Mode recalculates them), export FBX, import with the 3D Importer

## Lessons
- Low-poly + palette texture = one tiny texture for a whole model, great for Roblox performance.
- Always check face orientation before export; flipped normals show as see-through faces in Studio.
- Avoid voxel remesh on anything you'll ship unless you decimate afterwards (tri count matters on mobile).
- Apply scale (Ctrl+A) before export so the model imports at the right size.

## Keyframes (ffmpeg scene detection)
![[yt_W337AL7n3dc_1.jpg]]
*Finished stylized tree in Studio*

![[yt_W337AL7n3dc_2.jpg]]
*Blender viewport while modeling*

## Skills
- Skill - Blender and Model Making
- Skill - Map Building
- Skill - Performance

## In my existing vault
- Importing 3D Models from Blender
- MeshParts
- Building and Lighting

Back to Second Brain Home
