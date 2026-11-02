> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/TK-DZ/Roblox-IK-R15"
---
# Repo - Roblox-IK-R15 (Blender rig)

**Source:** https://github.com/TK-DZ/Roblox-IK-R15

## What it is
A Blender R15 rig with IK controls to make animating Roblox characters easier, plus a written guide. Uses the community **RbxAnimations** Blender add-on (by Den_S) to export animations to Roblox.

## Key concepts and lessons
- Setup: Blender > Edit > Preferences > Add-ons > Install the RbxAnimations add-on, restart, then open the R15IK .blend.
- Controls: IcoSphere = pole target (position only, rotates upper arm/leg); Cube = IK end effector for hand/foot (position only); Diamond = whole-body root (pos + rot); Star = floor/ground (moves foot cubes); SemiSphere = rotation-only controls.
- Animate in Pose Mode on the Armature in the Animation workspace, then export with the add-on and import into the Studio Animation Editor.
- Safety: the add-on is a .py file. Only install add-ons you've read or that come from a trusted source.

## APIs and patterns
- IK constraints (Blender)
- Pose Mode keyframes (I key)
- Animation Editor import

## Skills
- Skill - Animation
- Skill - Blender and Model Making

## Related
- [[Repo - roblox-motion-tools]]
- Skill - Animation

## In my existing vault
- R6 and R15 Rigs
- Animation Editor
- IK Joint Constraints
- Importing 3D Models from Blender

Back to Second Brain Home
