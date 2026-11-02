> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rig Builder and Dummy Rigs

The Rig Builder (Avatar tab > Rig Builder) inserts ready-made character models ("dummies") with a Humanoid, used for NPCs, animation work and testing.

- **Rig types**: R15 (15 parts, modern, supports layered clothing and better animation) or R6 (6 parts, classic look and simpler animation).
- **Body styles**: Block Rig, Mesh Rig, Man/Woman rigs, and "My Avatar" (copies your own avatar).
- **Uses**:
  - Base for the [[Animation Editor]]: select the rig and animate.
  - NPCs and shopkeepers: anchor the HumanoidRootPart, play an idle animation.
  - Testing hitboxes, seats, doors.
- **Gotchas**:
  - Animations made for R15 won't play on R6 and vice versa.
  - Unanchored dummies fall over or get pushed; anchor the root for static NPCs.
  - Many Humanoids are expensive; for crowds, consider AnimationControllers or no Humanoid.
- Custom characters from a mesh go through [[Avatar Setup Tool]] instead.

```lua
local anim = Instance.new("Animation")
anim.AnimationId = "rbxassetid://123"
dummy.Humanoid.Animator:LoadAnimation(anim):Play()
```

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Avatar Setup Tool]] | [[Animation Editor]] | [[Moon Animator Workflow]] | [[Players Service]] | [[Roblox Physics]]
