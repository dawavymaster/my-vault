---
title: "Input switching and focus recovery"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Input switching and focus recovery

Related: [Discipline index](INDEX.md) · [Visual regression with matched conditions](Visual%20regression%20with%20matched%20conditions.md) · [Cancellation matrix for temporary features](Cancellation%20matrix%20for%20temporary%20features.md) · [Menus and UI](../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)

Players can change input devices while a menu, cutscene or combat action is active. Test the transition itself, not only each device from a fresh launch. Define which control owns focus, which action labels should update and how the player returns to gameplay without losing or duplicating an input.

Roblox's hardware testing guidance includes mid-session input switching. [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) The proposed SMASH matrix covers mouse and keyboard, touch and controller combinations that the game intends to support. Preserve Theme089/Inked Steel visuals while investigating behavior; a focus bug does not authorize redesigning the approved interface.

Open a panel, move focus to a control, switch input, activate it once and close the panel. Repeat while a notification appears and after respawn. Verify that hidden controls cannot still consume input and that a held button does not trigger an unintended action when gameplay resumes. Check the displayed labels against the current input method. Include a recovery path when a controller disconnects. Record device and actual hardware versus emulation. A pass means that the player can understand and complete the intended action with stable focus, not merely that each button can be clicked in isolation.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
