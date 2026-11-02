> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=EM9u4gIHoRg"
channel: "Nisky"
length: "31:26"
---
# Video - Nisky Roblox Animation in Blender (Advanced 2026)

**Video:** Roblox Animation in Blender: Advanced Guide (2026) by Nisky (31:26)
**Source:** https://www.youtube.com/watch?v=EM9u4gIHoRg
**Wishlist:** item 6
**Coverage:** full (captions + chapters + keyframes)

## Summary
Advanced workflow for animating Roblox avatars in Blender: custom faces, importing your own avatar rig, FPS setup, pose libraries and cyclic loops, stop-motion style, multi-rig scenes, fixing the purple missing-texture rig, and exporting animations back to Roblox.

## Steps with timestamps
- **0:23** Important info before starting
- **0:57** Changing the rig's face: in the Shader Editor, click the folder icon on the face Image Texture node and pick another face from the faces folder (1:36), no renaming needed
- **2:25** Use your own avatar's look: in Studio insert your character (Moon Animator's inserter or any inserter plugin), right-click it > Save/Export > Export Selection as .obj (you only need its texture file, e.g. `Handle1_diff`)
- **3:30** Export accessories separately (select only the Accessory objects, export as .obj) so the baseplate etc. doesn't come along
- **4:02** Blender Shader Editor: select any body part, Open Image on the rig's texture nodes and pick the exported texture
- **5:11** File > Import > Wavefront (.obj) for the accessories; they import off-centre, so move them onto the head and parent them to the right bone
- **7:55** Set the frame rate to 24 fps in Output Properties so timing matches what you see in Roblox
- **9:24** Pose assets (a pose library speeds up blocking) and cyclic animations: in the Graph Editor select the curves, Shift+E > Make Cyclic so idles/walks loop seamlessly (12:53)
- **16:13** Stop-motion style: constant interpolation / stepped keys on 2s
- **19:45** Reset the rig to its default pose before starting the next animation
- **20:03** Two+ rigs: don't Shift+D the whole selection (it links/moves only parts). Right-click the rig's collection > Duplicate Collection, then unhide its hidden bones with the eye icon
- **22:36** Move a whole rig in Object Mode, not by keying it in Pose Mode (unless the travel is part of the animation). Watch out: with auto-keying on, even Object Mode moves create keyframes (24:12)
- **25:06** Purple rig = missing texture: keep the texture file in the same folder as the .blend, or File > External Data > Find Missing Files
- **26:23** Export the animation and bring it into Studio, then publish it from the Animation Editor to get an asset id

## Lessons
- Auto-keying saves time while posing but also keys accidental Object Mode moves; turn it off before rearranging the scene.
- Keep walk/run loops in place; the Humanoid supplies the forward movement in game.
- Set animation priority correctly in Roblox after import (Idle < Movement < Action).
- Note: the creator promotes a paid pose pack; not needed to follow the tutorial.

## Snippet (written for this vault)
```lua
local animator = humanoid:FindFirstChildOfClass("Animator")
local anim = Instance.new("Animation")
anim.AnimationId = "rbxassetid://0" -- your uploaded animation id
local track = animator:LoadAnimation(anim)
track.Priority = Enum.AnimationPriority.Action
track:Play()
```

## Keyframes (ffmpeg scene detection)
![[yt_EM9u4gIHoRg_1.jpg]]
*R15 rig loaded in Blender*

![[yt_EM9u4gIHoRg_2.jpg]]
*Posing the rig*

![[yt_EM9u4gIHoRg_3.jpg]]
*Custom avatar imported*

![[yt_EM9u4gIHoRg_4.jpg]]
*Keep textures in the same folder as the .blend*

![[yt_EM9u4gIHoRg_5.jpg]]
*Export settings*

## Skills
- Skill - Animation
- Skill - Blender and Model Making

## In my existing vault
- Animation Editor
- Animator and AnimationTrack
- Animation Priority
- R6 and R15 Rigs
- Animation, VFX and Audio

Back to Second Brain Home
