> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, guide]
created: 2026-10-23
---
# Art - Rigging and Animation for Roblox

**Use this for:** making a mesh poseable (bones and skinning) and getting animations into a game.

Back to [[Art and Assets Home]] · Related: Skill - Animation · Video - Nisky Roblox Animation in Blender (Advanced 2026) · Repo - Roblox-IK-R15 (Blender rig)

## Rig types
- **R1:** one rigged mesh (a tree, a prop, even a simple NPC).
- **R15:** a 15-mesh humanoid. All Roblox avatars use it, and it has strict avatar specs.
- The "R + number" name is just the count of meshes, so R5, R20 and so on are possible.

## Blender: rig a simple mesh
1. **Add → Armature.** The first bone becomes the root.
2. **Add → Single Bone** for each extra bone. Move it with `G` and name it clearly in the Outliner.
3. Parent the mesh to the armature, then assign vertices to bones (vertex groups or weight painting).
4. Test by posing bones before you export.

**Hard rules:** bones scale `1,1,1` / rotation `0,0,0`, root at `0,0,0`, **max 4 influences per vertex**, no weights on Root. In the export, **Add Leaf Bones off**, and **Bake Animation on only when exporting keyframes** (see [[Art - Blender to Roblox Export Workflow]]).

## In Studio
- Imported rigs appear as `Bone` instances. Turn on **Show Constraint Details** (View menu) or open the Animation Editor to see them.
- Bones move how the mesh **looks**, not its collision shape.

## Animation Editor (Avatar tab)
- Timeline is **seconds:frames at 30 fps** (so `0:15` = half a second).
- Easing per keyframe: style (Linear, Constant, Cubic and others) and direction.
- **Looping:** a loop doesn't blend the last keyframe back into the first. Copy the first keyframes to the end so it loops smoothly.
- **Priority (highest → lowest):** Action4, Action3, Action2, Action, Movement, Idle, Core.
- **Save** keeps a `KeyframeSequence` in ServerStorage (work in progress). **Publish to Roblox** gives you an asset ID you can use in a game.
- If it replaces a default animation (run, jump), rename the final keyframe to `End` (case-sensitive) first.
- For a **group-owned** game, set Creator to the group when you publish.

## Playing it (display-only example)
```lua
-- LocalScript: play a published animation on the local character
local player = game:GetService("Players").LocalPlayer
local character = player.Character or player.CharacterAdded:Wait()
local animator = character:WaitForChild("Humanoid"):WaitForChild("Animator")

local anim = Instance.new("Animation")
anim.AnimationId = "rbxassetid://0" -- replace 0 with your published animation ID
local track = animator:LoadAnimation(anim)
track:Play()
```
Rigs without a Humanoid need an `AnimationController` with a child `Animator`.

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/art/modeling/rigging
- https://create.roblox.com/docs/art/modeling/rig-a-simple-mesh
- https://create.roblox.com/docs/art/modeling/specifications
- https://create.roblox.com/docs/animation/editor
- https://create.roblox.com/docs/animation/using
