---
title: "08 User interface input and accessibility"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 08 User interface input and accessibility

Read for UI behavior, bindings, layouts, localization and device input. Screen-specific or beta examples need current context verification.

These are imported documentation fragments, not reviewed implementations. Review keyboard, gamepad and touch paths plus focus loss; preserve Theme089/Inked Steel and approved controls unless the task explicitly authorizes a change.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

81 unique files are reachable through 87 source occurrences in 23 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### input/gamepad.md

[Read the containing document](../../Documents/input/gamepad.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/0c/gamepad--0c79939984f147ed2cf0.luau) · [all provenance](../Snippets/0c/gamepad--0c79939984f147ed2cf0.provenance.json) — Haptic feedback

### input/micro-gamepad.md

[Read the containing document](../../Documents/input/micro-gamepad.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/e0/micro-gamepad--e0162f1bc301d847a561.luau) · [all provenance](../Snippets/e0/micro-gamepad--e0162f1bc301d847a561.provenance.json) — Input type detection
- [Fence 2 — 9 lines](../Snippets/2d/micro-gamepad--2d87c7db8e54ed98552c.luau) · [all provenance](../Snippets/2d/micro-gamepad--2d87c7db8e54ed98552c.provenance.json) — Input type detection
- [Fence 3 — 24 lines](../Snippets/7f/micro-gamepad--7f7225df4b40536a0fbd.luau) · [all provenance](../Snippets/7f/micro-gamepad--7f7225df4b40536a0fbd.provenance.json) — Option 1: Input Action System
- [Fence 4 — 22 lines](../Snippets/ad/micro-gamepad--ad7f994536fa21475fa1.luau) · [all provenance](../Snippets/ad/micro-gamepad--ad7f994536fa21475fa1.provenance.json) — Option 2: ContextActionService

### input/mobile.md

[Read the containing document](../../Documents/input/mobile.md) before combining or changing these fragments.

- [Fence 3 — 8 lines](../Snippets/0c/gamepad--0c79939984f147ed2cf0.luau) · [all provenance](../Snippets/0c/gamepad--0c79939984f147ed2cf0.provenance.json) — Haptic feedback

### production/localization/localize-with-scripting.md

[Read the containing document](../../Documents/production/localization/localize-with-scripting.md) before combining or changing these fragments.

- [Fence 1 — 20 lines](../Snippets/94/localize-with-scripting--94150a0a6dcaf40bde2c.luau) · [all provenance](../Snippets/94/localize-with-scripting--94150a0a6dcaf40bde2c.provenance.json) — Localize images and sounds
- [Fence 2 — 15 lines](../Snippets/b1/localize-with-scripting--b159e766386e85505b68.luau) · [all provenance](../Snippets/b1/localize-with-scripting--b159e766386e85505b68.provenance.json) — Translate individual strings
- [Fence 3 — 16 lines](../Snippets/10/localize-with-scripting--10e086a29e234712c051.luau) · [all provenance](../Snippets/10/localize-with-scripting--10e086a29e234712c051.provenance.json) — Use context overrides
- [Fence 4 — 19 lines](../Snippets/77/localize-with-scripting--776b824422c3e31bf48e.luau) · [all provenance](../Snippets/77/localize-with-scripting--776b824422c3e31bf48e.provenance.json) — Substitute parameters
- [Fence 5 — 32 lines](../Snippets/ed/localize-with-scripting--ed631df1339410e6e16b.luau) · [all provenance](../Snippets/ed/localize-with-scripting--ed631df1339410e6e16b.provenance.json) — Switch languages
- [Fence 6 — 23 lines](../Snippets/ac/localize-with-scripting--accbf5d3be7bab447f59.luau) · [all provenance](../Snippets/ac/localize-with-scripting--accbf5d3be7bab447f59.provenance.json) — React to users switching languages
- [Fence 7 — 74 lines](../Snippets/fe/localize-with-scripting--fe0a5242f6d72fe6dfe8.luau) · [all provenance](../Snippets/fe/localize-with-scripting--fe0a5242f6d72fe6dfe8.provenance.json) — Create a TranslationHelper module
- [Fence 8 — 9 lines](../Snippets/db/localize-with-scripting--db397b101abb08420e0c.luau) · [all provenance](../Snippets/db/localize-with-scripting--db397b101abb08420e0c.provenance.json) — Create a TranslationHelper module

### reference/engine/classes/ContextActionService.md

[Read the containing document](../../Documents/reference/engine/classes/ContextActionService.md) before combining or changing these fragments.

- [Fence 1 — 22 lines](../Snippets/34/contextactionservice--34d6d4404fb3979403c2.luau) · [all provenance](../Snippets/34/contextactionservice--34d6d4404fb3979403c2.provenance.json) — ContextActionService:BindAction

### reference/engine/classes/GuiObject.md

[Read the containing document](../../Documents/reference/engine/classes/GuiObject.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/47/guiobject--47cb71065523d31bb308.luau) · [all provenance](../Snippets/47/guiobject--47cb71065523d31bb308.provenance.json) — GuiObject.MouseMoved

### reference/engine/classes/GuiService.md

[Read the containing document](../../Documents/reference/engine/classes/GuiService.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/f5/guiservice--f521f3fd15bd0e9462ba.luau) · [all provenance](../Snippets/f5/guiservice--f521f3fd15bd0e9462ba.provenance.json) — GuiService:AddSelectionTuple

### reference/engine/classes/Mouse.md

[Read the containing document](../../Documents/reference/engine/classes/Mouse.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/23/mouse--23f8f832a47f172655f4.luau) · [all provenance](../Snippets/23/mouse--23f8f832a47f172655f4.provenance.json) — Mouse
- [Fence 4 — 4 lines](../Snippets/32/mouse--32b8ccfce97b3da0a079.luau) · [all provenance](../Snippets/32/mouse--32b8ccfce97b3da0a079.provenance.json) — Mouse.Origin
- [Fence 5 — 6 lines](../Snippets/85/mouse--85b5b1d4e1d960485855.luau) · [all provenance](../Snippets/85/mouse--85b5b1d4e1d960485855.provenance.json) — Mouse.TargetFilter
- [Fence 6 — 1 lines](../Snippets/98/mouse--98dc045e567be90186bf.luau) · [all provenance](../Snippets/98/mouse--98dc045e567be90186bf.provenance.json) — Mouse.X
- [Fence 7 — 1 lines](../Snippets/98/mouse--98dc045e567be90186bf.luau) · [all provenance](../Snippets/98/mouse--98dc045e567be90186bf.provenance.json) — Mouse.Y
- [Fence 8 — 7 lines](../Snippets/a3/mouse--a342f26f6ccf6a354696.luau) · [all provenance](../Snippets/a3/mouse--a342f26f6ccf6a354696.provenance.json) — Mouse.Button1Down
- [Fence 9 — 7 lines](../Snippets/71/mouse--711a21e487fde1a0557a.luau) · [all provenance](../Snippets/71/mouse--711a21e487fde1a0557a.provenance.json) — Mouse.Button1Up
- [Fence 10 — 7 lines](../Snippets/8d/mouse--8d2042c1e2a0db2371d3.luau) · [all provenance](../Snippets/8d/mouse--8d2042c1e2a0db2371d3.provenance.json) — Mouse.Button2Down
- [Fence 11 — 7 lines](../Snippets/e3/mouse--e3c05d665ee79c0643d9.luau) · [all provenance](../Snippets/e3/mouse--e3c05d665ee79c0643d9.provenance.json) — Mouse.Button2Up

### reference/engine/classes/StyleRule.md

[Read the containing document](../../Documents/reference/engine/classes/StyleRule.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/18/stylerule--18415806318a92f591d4.luau) · [all provenance](../Snippets/18/stylerule--18415806318a92f591d4.provenance.json) — StyleRule:SetProperties
- [Fence 2 — 17 lines](../Snippets/b7/stylerule--b737d4d47c5e2d8f7df6.luau) · [all provenance](../Snippets/b7/stylerule--b737d4d47c5e2d8f7df6.provenance.json) — StyleRule:SetProperties
- [Fence 3 — 9 lines](../Snippets/bb/stylerule--bb314dafe65bde1a4508.luau) · [all provenance](../Snippets/bb/stylerule--bb314dafe65bde1a4508.provenance.json) — StyleRule:SetProperty
- [Fence 4 — 12 lines](../Snippets/ed/stylerule--eda1bbb637fc3112b1c2.luau) · [all provenance](../Snippets/ed/stylerule--eda1bbb637fc3112b1c2.provenance.json) — StyleRule:SetProperty

### reference/engine/classes/StyleSheet.md

[Read the containing document](../../Documents/reference/engine/classes/StyleSheet.md) before combining or changing these fragments.

- [Fence 1 — 38 lines](../Snippets/b5/stylesheet--b568bce16252e3931585.luau) · [all provenance](../Snippets/b5/stylesheet--b568bce16252e3931585.provenance.json) — StyleSheet:SetDerives

### reference/engine/classes/UserGameSettings.md

[Read the containing document](../../Documents/reference/engine/classes/UserGameSettings.md) before combining or changing these fragments.

- [Fence 1 — 1 lines](../Snippets/8a/usergamesettings--8a0662fb62ddc35f348b.luau) · [all provenance](../Snippets/8a/usergamesettings--8a0662fb62ddc35f348b.provenance.json) — UserGameSettings

### reference/engine/classes/UserInputService.md

[Read the containing document](../../Documents/reference/engine/classes/UserInputService.md) before combining or changing these fragments.

- [Fence 2 — 4 lines](../Snippets/03/userinputservice--031138b8444a38e31635.luau) · [all provenance](../Snippets/03/userinputservice--031138b8444a38e31635.provenance.json) — UserInputService:GetUserCFrame

### reference/engine/classes/VRService.md

[Read the containing document](../../Documents/reference/engine/classes/VRService.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/c8/vrservice--c8838c65967d205c70d2.luau) · [all provenance](../Snippets/c8/vrservice--c8838c65967d205c70d2.provenance.json) — VRService.VREnabled

### reference/engine/datatypes/Rect.md

[Read the containing document](../../Documents/reference/engine/datatypes/Rect.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/be/rect--be7dc18da590eae513b9.luau) · [all provenance](../Snippets/be/rect--be7dc18da590eae513b9.provenance.json) — Rect

### reference/engine/datatypes/UDim.md

[Read the containing document](../../Documents/reference/engine/datatypes/UDim.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/f9/udim--f988f63c2f90e6d49ae9.luau) · [all provenance](../Snippets/f9/udim--f988f63c2f90e6d49ae9.provenance.json) — UDim
- [Fence 2 — 3 lines](../Snippets/ef/udim--efc4614019444e678810.luau) · [all provenance](../Snippets/ef/udim--efc4614019444e678810.provenance.json) — UDim.new

### reference/engine/datatypes/UDim2.md

[Read the containing document](../../Documents/reference/engine/datatypes/UDim2.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/48/udim2--48f8da563dff1f94726f.luau) · [all provenance](../Snippets/48/udim2--48f8da563dff1f94726f.provenance.json) — UDim2
- [Fence 2 — 2 lines](../Snippets/84/udim2--84610750b918d8b37ec6.luau) · [all provenance](../Snippets/84/udim2--84610750b918d8b37ec6.provenance.json) — UDim2.new
- [Fence 3 — 3 lines](../Snippets/0b/udim2--0bfb207dfdd34878e763.luau) · [all provenance](../Snippets/0b/udim2--0bfb207dfdd34878e763.provenance.json) — UDim2.new
- [Fence 4 — 2 lines](../Snippets/c8/udim2--c83a3058ea2a56c01aea.luau) · [all provenance](../Snippets/c8/udim2--c83a3058ea2a56c01aea.provenance.json) — UDim2.fromScale
- [Fence 5 — 2 lines](../Snippets/0b/udim2--0bf1c912c1ead2a6f654.luau) · [all provenance](../Snippets/0b/udim2--0bf1c912c1ead2a6f654.provenance.json) — UDim2.fromOffset
- [Fence 6 — 3 lines](../Snippets/9f/udim2--9fe508946db595bf7bee.luau) · [all provenance](../Snippets/9f/udim2--9fe508946db595bf7bee.provenance.json) — UDim2.X
- [Fence 7 — 3 lines](../Snippets/83/udim2--836a6ed959ab198a09c9.luau) · [all provenance](../Snippets/83/udim2--836a6ed959ab198a09c9.provenance.json) — UDim2.Y
- [Fence 8 — 3 lines](../Snippets/18/udim2--189ce1567908a181092e.luau) · [all provenance](../Snippets/18/udim2--189ce1567908a181092e.provenance.json) — +
- [Fence 9 — 3 lines](../Snippets/a2/udim2--a24c6f46d6cf352ea659.luau) · [all provenance](../Snippets/a2/udim2--a24c6f46d6cf352ea659.provenance.json) — -

### tutorials/curriculums/user-interface-design/implement-designs-in-studio.md

[Read the containing document](../../Documents/tutorials/curriculums/user-interface-design/implement-designs-in-studio.md) before combining or changing these fragments.

- [Fence 1 — 22 lines](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.luau) · [all provenance](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.provenance.json) — HUDGuiSetup
- [Fence 2 — 10 lines](../Snippets/f7/implement-designs-in-studio--f71f4f5bec4e6f629c9a.luau) · [all provenance](../Snippets/f7/implement-designs-in-studio--f71f4f5bec4e6f629c9a.provenance.json) — setObjective
- [Fence 3 — 38 lines](../Snippets/8d/implement-designs-in-studio--8dc42fe41d7028066665.luau) · [all provenance](../Snippets/8d/implement-designs-in-studio--8dc42fe41d7028066665.provenance.json) — startSyncingTeamPoints
- [Fence 4 — 22 lines](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.luau) · [all provenance](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.provenance.json) — HUDGuiSetup
- [Fence 5 — 26 lines](../Snippets/a1/implement-designs-in-studio--a147522826c9b9d9ed6f.luau) · [all provenance](../Snippets/a1/implement-designs-in-studio--a147522826c9b9d9ed6f.provenance.json) — setupHitmarker
- [Fence 6 — 13 lines](../Snippets/1b/implement-designs-in-studio--1b89781b0fd2de01b537.luau) · [all provenance](../Snippets/1b/implement-designs-in-studio--1b89781b0fd2de01b537.provenance.json) — PickABlasterGuiController
- [Fence 7 — 49 lines](../Snippets/77/implement-designs-in-studio--77bd0e17fa61f2ede960.luau) · [all provenance](../Snippets/77/implement-designs-in-studio--77bd0e17fa61f2ede960.provenance.json) — setupBlasterButtons
- [Fence 8 — 35 lines](../Snippets/6d/implement-designs-in-studio--6d48d5069574c36b641d.luau) · [all provenance](../Snippets/6d/implement-designs-in-studio--6d48d5069574c36b641d.provenance.json) — updateSelectedIndex
- [Fence 9 — 14 lines](../Snippets/79/implement-designs-in-studio--79f07534c7bd671e0965.luau) · [all provenance](../Snippets/79/implement-designs-in-studio--79f07534c7bd671e0965.provenance.json) — setupSelectButton
- [Fence 10 — 23 lines](../Snippets/dc/implement-designs-in-studio--dc0a495721a8e4cf0b30.luau) · [all provenance](../Snippets/dc/implement-designs-in-studio--dc0a495721a8e4cf0b30.provenance.json) — setupNavButtons
- [Fence 11 — 22 lines](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.luau) · [all provenance](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.provenance.json) — HUDGuiSetup
- [Fence 12 — 47 lines](../Snippets/87/implement-designs-in-studio--87b29b2d5e411c0880cc.luau) · [all provenance](../Snippets/87/implement-designs-in-studio--87b29b2d5e411c0880cc.provenance.json) — setupTouchButtonAsync
- [Fence 13 — 20 lines](../Snippets/e9/implement-designs-in-studio--e97faa3f771aff69f48c.luau) · [all provenance](../Snippets/e9/implement-designs-in-studio--e97faa3f771aff69f48c.provenance.json) — UserInputHandler
- [Fence 14 — 22 lines](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.luau) · [all provenance](../Snippets/71/implement-designs-in-studio--710b41481f515c8a0ca1.provenance.json) — HUDGuiSetup
- [Fence 15 — 23 lines](../Snippets/37/implement-designs-in-studio--37ad14c7c7907b771553.luau) · [all provenance](../Snippets/37/implement-designs-in-studio--37ad14c7c7907b771553.provenance.json) — startSyncingTeamColor
- [Fence 16 — 14 lines](../Snippets/e4/implement-designs-in-studio--e4f16db99e47e9dcb188.luau) · [all provenance](../Snippets/e4/implement-designs-in-studio--e4f16db99e47e9dcb188.provenance.json) — setPlayerPortrait
- [Fence 17 — 9 lines](../Snippets/cf/implement-designs-in-studio--cf307d7b06e2f6d020d3.luau) · [all provenance](../Snippets/cf/implement-designs-in-studio--cf307d7b06e2f6d020d3.provenance.json) — setPlayerName
- [Fence 18 — 22 lines](../Snippets/f5/implement-designs-in-studio--f5d7fe447b70838edab5.luau) · [all provenance](../Snippets/f5/implement-designs-in-studio--f5d7fe447b70838edab5.provenance.json) — ForceFieldClientVisuals
- [Fence 19 — 58 lines](../Snippets/36/implement-designs-in-studio--36e9358eb32c75fe9d86.luau) · [all provenance](../Snippets/36/implement-designs-in-studio--36e9358eb32c75fe9d86.provenance.json) — scheduleDestroyForceField
- [Fence 20 — 98 lines](../Snippets/e5/implement-designs-in-studio--e5561c9555a355afd189.luau) · [all provenance](../Snippets/e5/implement-designs-in-studio--e5561c9555a355afd189.provenance.json) — PlayerStateHandler
- [Fence 21 — 86 lines](../Snippets/56/implement-designs-in-studio--561cef51987ba9ff7d47.luau) · [all provenance](../Snippets/56/implement-designs-in-studio--561cef51987ba9ff7d47.provenance.json) — FirstPersonBlasterVisuals
- [Fence 22 — 22 lines](../Snippets/7a/implement-designs-in-studio--7ad6f01937626911a249.luau) · [all provenance](../Snippets/7a/implement-designs-in-studio--7ad6f01937626911a249.provenance.json) — addCooldownBar
- [Fence 23 — 26 lines](../Snippets/f7/implement-designs-in-studio--f7cdf33160505faad863.luau) · [all provenance](../Snippets/f7/implement-designs-in-studio--f7cdf33160505faad863.provenance.json) — runCooldownBarEffect
- [Fence 24 — 111 lines](../Snippets/7d/implement-designs-in-studio--7d709b1777bcaefd4fdc.luau) · [all provenance](../Snippets/7d/implement-designs-in-studio--7d709b1777bcaefd4fdc.provenance.json) — OtherPlayerIndicatorGuiSetup
- [Fence 25 — 26 lines](../Snippets/c6/implement-designs-in-studio--c6359768f507dfd5fb2c.luau) · [all provenance](../Snippets/c6/implement-designs-in-studio--c6359768f507dfd5fb2c.provenance.json) — SetupHumanoid
- [Fence 26 — 22 lines](../Snippets/14/implement-designs-in-studio--144bcc56618a8c2d4a74.luau) · [all provenance](../Snippets/14/implement-designs-in-studio--144bcc56618a8c2d4a74.provenance.json) — setupHumanoidAsync
- [Fence 27 — 28 lines](../Snippets/fb/implement-designs-in-studio--fbd1cf03405930221d8c.luau) · [all provenance](../Snippets/fb/implement-designs-in-studio--fbd1cf03405930221d8c.provenance.json) — onHumanoidDied

### tutorials/use-case-tutorials/input-and-camera/detect-user-input.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/input-and-camera/detect-user-input.md) before combining or changing these fragments.

- [Fence 1 — 15 lines](../Snippets/c4/detect-user-input--c4501dd5f019ac799810.luau) · [all provenance](../Snippets/c4/detect-user-input--c4501dd5f019ac799810.provenance.json) — Create an action handler
- [Fence 2 — 12 lines](../Snippets/a1/detect-user-input--a1c53ce1071a5a87f0e0.luau) · [all provenance](../Snippets/a1/detect-user-input--a1c53ce1071a5a87f0e0.provenance.json) — Create an action handler
- [Fence 3 — 6 lines](../Snippets/41/detect-user-input--41d09f01b6d63e2bbeb0.luau) · [all provenance](../Snippets/41/detect-user-input--41d09f01b6d63e2bbeb0.provenance.json) — Create an action handler
- [Fence 4 — 8 lines](../Snippets/06/detect-user-input--0665f311a23107198b15.luau) · [all provenance](../Snippets/06/detect-user-input--0665f311a23107198b15.provenance.json) — Create an action handler
- [Fence 5 — 6 lines](../Snippets/59/detect-user-input--599c77b54863d3bd10bb.luau) · [all provenance](../Snippets/59/detect-user-input--599c77b54863d3bd10bb.provenance.json) — Bind the action
- [Fence 6 — 15 lines](../Snippets/b4/detect-user-input--b4136a17e8d512333266.luau) · [all provenance](../Snippets/b4/detect-user-input--b4136a17e8d512333266.provenance.json) — Bind the action
- [Fence 7 — 16 lines](../Snippets/42/detect-user-input--424669325757c4640e67.luau) · [all provenance](../Snippets/42/detect-user-input--424669325757c4640e67.provenance.json) — Unbind the action
- [Fence 8 — 31 lines](../Snippets/24/detect-user-input--2404eedd6d29806888c2.luau) · [all provenance](../Snippets/24/detect-user-input--2404eedd6d29806888c2.provenance.json) — Unbind the action

### tutorials/use-case-tutorials/ui/proximity-prompts.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/ui/proximity-prompts.md) before combining or changing these fragments.

- [Fence 1 — 21 lines](../Snippets/dc/proximity-prompts--dc6c6081d99c455c897d.luau) · [all provenance](../Snippets/dc/proximity-prompts--dc6c6081d99c455c897d.provenance.json) — Implement an action
- [Fence 2 — 24 lines](../Snippets/29/proximity-prompts--291a3e91824f4cb967db.luau) · [all provenance](../Snippets/29/proximity-prompts--291a3e91824f4cb967db.provenance.json) — Implement an action

### ui/buttons.md

[Read the containing document](../../Documents/ui/buttons.md) before combining or changing these fragments.

- [Fence 1 — 9 lines](../Snippets/d3/buttons--d3b44410df3c19b8e2a7.luau) · [all provenance](../Snippets/d3/buttons--d3b44410df3c19b8e2a7.provenance.json) — Script buttons

### ui/page-layouts.md

[Read the containing document](../../Documents/ui/page-layouts.md) before combining or changing these fragments.

- [Fence 1 — 15 lines](../Snippets/01/page-layouts--0175eb398984212e70f6.luau) · [all provenance](../Snippets/01/page-layouts--0175eb398984212e70f6.provenance.json) — Page layouts

### ui/proximity-prompts.md

[Read the containing document](../../Documents/ui/proximity-prompts.md) before combining or changing these fragments.

- [Fence 1 — 21 lines](../Snippets/dc/proximity-prompts--dc6c6081d99c455c897d.luau) · [all provenance](../Snippets/dc/proximity-prompts--dc6c6081d99c455c897d.provenance.json) — Script proximity prompts

### ui/video-frames.md

[Read the containing document](../../Documents/ui/video-frames.md) before combining or changing these fragments.

- [Fence 1 — 24 lines](../Snippets/c2/video-frames--c2070cc1a48218ddecbb.luau) · [all provenance](../Snippets/c2/video-frames--c2070cc1a48218ddecbb.provenance.json) — Play videos

## Related responsibilities

[All subjects](../README.md) · [Camera viewports and cinematic framing](05%20Camera%20viewports%20and%20cinematic%20framing.md) · [Networking authority and security](09%20Networking%20authority%20and%20security.md) · [Players teams chat and travel](12%20Players%20teams%20chat%20and%20travel.md)

