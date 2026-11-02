> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=EAtKeffHRRI"
channel: "BONES (lead environment artist, Kwork Games)"
length: "13:50"
---
# Video - BONES Roblox Studio Building Basics

**Video:** Roblox Studio - Building Tutorial | Basics by BONES (lead environment artist, Kwork Games) (13:50)
**Source:** https://www.youtube.com/watch?v=EAtKeffHRRI
**Wishlist:** item under 'more building models tutorials'
**Coverage:** full

## Summary
In-Studio building with parts (no Blender): move/scale/rotate tools, stud increments, CSG, anchoring, unions and practical tricks with wedges.

## Steps with timestamps
- **0:00** Movement tools; 5 toggles the transform tool
- **1:54** Tools and stud increments: keep a clean grid (e.g. 1 or 0.5 stud) so parts line up
- **3:35** CSG parts: union / negate / separate
- **7:01** Anchoring and physics: anchor everything static
- **7:43** Unions and solid geometry
- **9:56** Practical building: wedges only snap on 90° faces; obtuse bends with wedges; blocky arches; union a cylinder for a gothic arch; wedges to soften corners

## Lessons
- Pick one stud increment per build and stick to it; messy offsets are hard to fix later.
- Anchor every static part, or the map can fall apart / lag from physics.
- Unions are convenient but heavier; check CollisionFidelity and RenderFidelity.

## Snippet (written for this vault)
```lua
for _, p in workspace.Map:GetDescendants() do
	if p:IsA("BasePart") then p.Anchored = true end
end
```

## Keyframes (ffmpeg scene detection)
![[yt_EAtKeffHRRI_1.jpg]]
*Move tool on a part*

![[yt_EAtKeffHRRI_2.jpg]]
*Clean cube on the stud grid*

![[yt_EAtKeffHRRI_3.jpg]]
*Wedge shaping*

![[yt_EAtKeffHRRI_4.jpg]]
*Union result*

## Skills
- Skill - Map Building
- Skill - Interior Design
- Skill - Studio Basics
- Skill - Performance

## In my existing vault
- Building and Lighting
- Building and Physics
- Map Design and Spawn Placement
- Worlds and Stages

Back to Second Brain Home
