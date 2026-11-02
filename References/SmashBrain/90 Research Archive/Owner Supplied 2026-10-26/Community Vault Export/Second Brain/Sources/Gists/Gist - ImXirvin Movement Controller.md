> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/gist]
source: "https://gist.github.com/ImXirvin/142439248f677f86997c9e1f3286d49f"
---
# Gist - ImXirvin Movement Controller

**Source:** https://gist.github.com/ImXirvin/142439248f677f86997c9e1f3286d49f

## What it is
A client movement controller (one Lua file, about 6 KB) with sprint handling and head/body look-at-camera tilting.

## Key concepts and lessons
- Uses ContextActionService to bind sprint input and RenderStepped to update every frame.
- Head and torso follow the camera with separate factors (head turns more than body) for a natural look.
- Hook system (`RegisterHook` / `UnregisterHook` / `IsEventAllowed`) lets other systems block sprinting (e.g. stunned, out of stamina).
- Constants at the top (HEAD_HORIZONTAL_FACTOR etc.) for easy tuning.

## APIs and patterns
- ContextActionService:BindAction
- RunService.RenderStepped
- Motor6D C0 for neck/waist

## Snippet (written for this vault, not copied)
```lua
ContextActionService:BindAction("Sprint", function(_, state)
  hum.WalkSpeed = state == Enum.UserInputState.Begin and 24 or 16
end, true, Enum.KeyCode.LeftShift)
```

## Skills
- Skill - Player Movement and Character Controllers
- Skill - Animation

## Related
- [[Repo - griffin-lora rbx-character-controller]]
- [[Repo - cc humanoidless character controller]]

## In my existing vault
- Humanoid Basics
- Movement

Back to Second Brain Home
