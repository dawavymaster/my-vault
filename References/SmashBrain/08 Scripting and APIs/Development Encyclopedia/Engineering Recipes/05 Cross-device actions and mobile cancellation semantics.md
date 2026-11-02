---
title: "05 Cross-device actions and mobile cancellation semantics"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 05 Cross-device actions and mobile cancellation semantics

## Preserve intent across devices

The action is primary attack, dodge, camera orbit or ultimate; a key is one possible way to express that action. Build the gameplay-facing contract around intent so that keyboard, gamepad and touch do not each invent a separate ability implementation. For SMASH, this does not authorize replacing the approved movement controller or Theme089/Inked Steel UI. It establishes a migration and testing method for a future scoped change.

The common failure is subtle: one device sends a press and release, another sends repeated activation while held, and a mobile button sends only activation. A charged effect then behaves differently even though all three controls look correct. Write the state transition first. Define began, updated, ended and cancelled, including what happens when a menu opens, a finger leaves a button, focus is lost or the character respawns. Cancellation must be a genuine transition that terminates charging and removes temporary visuals.

## What the current forum evidence changes

Missmandypanda's June 2026 IAS announcement describes full release and a staged migration of default player scripts. The rendered post currently lists later migration phases as 2027 estimates and warns about code relying on internal legacy PlayerModule methods. The earlier client-beta topic records changes to binding exclusivity and input sinking. These are migration warnings, not evidence that the current place has adopted IAS. Inspect the actual project settings before generating an adapter.

The August 2026 InputActionLabel topic separately marks the label instance as a non-publishable Studio beta in the viewed post, while distinguishing live preferred-binding APIs. Do not turn a beta-only UI convenience into a production dependency simply because search results call IAS fully released. The status belongs to the particular class or feature. Confirm the current API and release state again when implementation begins.

## Original adapter design

Put a narrow action adapter between input instances and gameplay services. It normalizes intent into a versioned local record containing action ID, phase, local sequence and only the value shape the action expects. The server still validates consequential requests. An input adapter should not own damage, cooldown authority or the right to anchor another player. The same action identifier can map to several devices without granting extra activations when two bindings fire in the same frame.

Maintain a single owner for each held action. If a gamepad is unplugged while charging, cancellation releases its ownership. If touch input takes over, decide whether the held action ends or transfers; do not silently continue a stale hardware state. A hero switch, cutscene entry or UI context change should explicitly invalidate the old action generation. This is the same lifetime principle used for effects and camera tracks.

## Mobile is a spatial design problem too

A touch layout must allow movement, camera control and the important attack actions simultaneously. Evaluate actual thumb reach and occlusion using the approved UI art. A button can pass a desktop click test and still cover the target or force the player to stop aiming. Treat the size, safe-area placement and stacking of controls as a designed configuration, not values generated from an arbitrary percentage of the screen.

Keep hints synchronized with the available action and preferred binding, but avoid rebuilding the entire HUD on every input change. A change from controller to keyboard should update the relevant glyph or text while preserving cooldown and focus state. Confirm what happens when a connected device is idle and the player uses another. The display should describe the input currently useful to the player, not merely the first device detected at startup.

## Conflicts and priority

Inventory, chat, character selection and cinematics create different contexts. Write a priority table before binding shortcuts. Opening a text field should not also fire an attack because the same key is being typed. Exiting a cinematic should restore the previous authorized context, not enable every control indiscriminately. The G-only control-denial rule concerns game mechanics; it does not justify disabling unrelated UI indefinitely when a cinematic is cancelled.

When inspecting legacy code, list every control binding and its owner. A duplicated binding can create a twitchy apparent animation defect because two requests or state changes arrive from one physical press. Diagnose that before smoothing animation curves. Record local input sequence, accepted server action and animation start so the reviewer can distinguish a doubled input from a doubled playback callback.

## Acceptance fixture

Test press, hold, release and cancel for each action on keyboard, controller and touch. Include simultaneous movement and aiming, switching devices while held, opening a menu, focusing chat, changing hero, respawning and cancelling G. Observe one accepted action for one intended activation and zero lingering charge, web or beam after cancellation. Check the existing locomotion and UI visually as regression targets.

This research did not run those engine tests or alter workspace flags. The associated generation and logging helpers can support a test harness, but they do not reproduce operating-system input, touch arbitration or Roblox context priority. A production adoption report should name the device, client build, input API, tested context and observed result. If a platform remains untested, preserve that gap rather than treating a successful mouse click as cross-platform acceptance.

## Sources evaluated

- [IAS full release](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416)
- [IAS migration updates](https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979)
- [InputActionLabel beta boundary](https://devforum.roblox.com/t/studio-beta-no-code-hotkey-hints-with-inputactionlabel/4779420/1)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Pinned local API retrieval: [InputAction](../Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) · [InputBinding](../Official%20Roblox%20Reference/Documents/reference/engine/classes/InputBinding.md) · [InputContext](../Official%20Roblox%20Reference/Documents/reference/engine/classes/InputContext.md). Imported source status does not imply runtime verification.

Related: [Engineering index](INDEX.md) · [Secure ability requests and a measurable rejection budget](01%20Secure%20ability%20requests%20and%20a%20measurable%20rejection%20budget.md) · [Camera leases and recovery when cinematics overlap](06%20Camera%20leases%20and%20recovery%20when%20cinematics%20overlap.md) · [Multiplayer fixtures separate simulation from platform behavior](08%20Multiplayer%20fixtures%20separate%20simulation%20from%20platform%20behavior.md) · [Timeline intervals keep R6 contact and VFX on one clock](11%20Timeline%20intervals%20keep%20R6%20contact%20and%20VFX%20on%20one%20clock.md) · [Input glyphs that follow actual context](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Input%20glyphs%20that%20follow%20actual%20context.md) · [UI direction - Inked Steel](../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)
