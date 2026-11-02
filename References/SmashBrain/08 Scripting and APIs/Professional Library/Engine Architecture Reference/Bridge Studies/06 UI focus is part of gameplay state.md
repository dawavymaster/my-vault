---
title: "06 UI focus is part of gameplay state"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 06 UI focus is part of gameplay state

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's keyboard/controller guide explains explicit focus neighbors, initial focus, and focus loss when controls become hidden. It warns against reusing UI navigation actions as gameplay actions. Roblox has different input and GUI APIs, but the product requirement transfers: a player should know what owns input, what is selected, and where focus returns after a modal closes.

## Original SMASH exercise

Take the existing character-selection or settings interface and draw its input states: gameplay, menu opening, menu active, confirmation dialog, menu closing, and return to gameplay. For each state, identify the selected control, permitted actions, cancellation route, and owner of combat input. Do not change Theme089/Inked Steel to solve a navigation bug; visual style and input correctness are different concerns.

Build a navigation fixture with a normal button, a disabled choice, a hidden section, and a modal confirmation. Test keyboard, controller, pointer, and device switching. When the modal closes, focus should return to a valid intended control. When a selected control disappears, the system should choose a declared fallback rather than leaving invisible focus on an object the user cannot see.

Separate “input was received” from “action was admitted.” Pressing a combat key while a menu owns input should not queue a surprise attack for the moment the menu closes. Likewise, a controller button used to confirm a choice should not also fire an ability because two listeners independently accept it. The policy must be visible in a small state table and tested at the transition boundaries.

## Quality beyond a technical pass

Focus styling needs to remain visible against the approved theme, readable at intended screen sizes, and distinct from unavailable or selected states. Use more than color alone when possible. A technically selected button with no visible indication is still a broken user experience. Review the entire navigation path, not just a screenshot of the default screen.

Accessibility is also a gameplay-likability issue. A player who cannot reliably dismiss a menu or find the selected hero cannot appreciate the animation quality behind it. Keep motion and decorative effects from hiding focus, and ensure a cinematic transition does not restore input to a destroyed menu object.

## Acceptance and Claude prompt

A pass includes a complete focus route, valid return focus, no hidden selected control, and no leaked combat input across the tested transitions. It states which devices were actually tested. If only a synthetic state model was exercised, controller behavior remains unverified and must not be claimed as complete.

“Inspect the existing UI theme and input owner. Build a focus-state table and test hidden, disabled, modal, and device-switch cases. Preserve Theme089/Inked Steel. Show a short navigation recording with visible focus and prove that closing a menu cannot release a queued combat action. Report device coverage honestly.”

Source: [Godot 4.7 reference](../Reference/tutorials/ui/gui_navigation.md). Review scope: Full source page read, including focus neighbors, hidden controls, and initial focus.

Related: [Bridge index](INDEX.md) · [05 Transport names do not define combat authority](05%20Transport%20names%20do%20not%20define%20combat%20authority.md) · [08 Blend graphs cannot repair unsupported poses](08%20Blend%20graphs%20cannot%20repair%20unsupported%20poses.md) · [Library index](../INDEX.md).
