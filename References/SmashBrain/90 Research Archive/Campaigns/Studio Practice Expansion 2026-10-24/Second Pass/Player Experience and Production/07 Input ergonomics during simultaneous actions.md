---
title: Input ergonomics during simultaneous actions
date: 2026-10-24
tags: [smash, studio-methods, input, mobile, controller, accessibility]
type: applied-study
source_mode: primary-guideline-text
implementation: false
---

# Input ergonomics during simultaneous actions

The primary source is [Microsoft's Xbox Accessibility Guideline 107: Input](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107). The bounded source summary is in [Sources](SOURCES.md). This study proposes an ergonomic audit for SMASH, not a claim of accessibility certification. Current Roblox capabilities and the actual game's input code must be inspected before implementing any option.

Test combinations of actions, not isolated buttons. A player may be able to move, rotate the camera, and activate an ability separately but struggle to do all three during an approach. A layout screenshot cannot demonstrate that interaction. Build an action-concurrency table: what must remain held, what must be pressed, what needs pointing, and what must remain visible. Include common transitions such as aiming while retreating, turning toward a new threat, cancelling a menu, and recovering after touch focus changes.

For touch input, record where the user's fingers cover the scene as well as where controls sit. A button can be easy to reach yet conceal the exact opponent cue needed to use it well. For controller input, inspect whether a required action forces a player to abandon camera control at a critical moment. For keyboard and mouse, check simultaneous bindings, accidental activations, and interface focus. Do not assume a layout works because the author is comfortable with it or because it resembles a popular game.

Use a hypothetical Iron Man aiming ability as a worksheet. The player approaches while tracking a moving target, then commits or cancels. Map every stage to an action rather than a physical key: move, aim, select, confirm, cancel. Only afterward map those actions to each supported device. This exposes semantic mismatches. If mobile commits on touch-down while another device waits for release, confirm that the difference is intentional and understandable. Not every action should use release activation; time-critical combat and ordinary menus have different requirements.

Preserve the approved UI as the baseline. An ergonomic problem does not authorize a wholesale Theme089 redesign or blanket enlargement of protected ability-card text. Investigate touch target boundaries, spacing, focus behavior, and optional layouts separately from typography. If a user-adjustable option is proposed, verify that its configuration screen can itself be operated by the intended input method. A setting hidden behind an inaccessible drag operation does not solve the access problem it claims to address.

Keep competitive semantics explicit. An alternative input method should state whether it performs the same action or introduces assistance that changes decision demands. A toggle, aim aid, automatic action, or simplified sequence can have different gameplay implications. Do not silently bundle them under accessibility. Review each option against fairness, player agency, and current controls. It may be appropriate to support an option only in practice while its multiplayer implications are unresolved. That is a scope decision requiring honest communication, not a reason to ignore the need.

Run tasks on representative physical devices where possible. Browser emulation or a desktop screenshot can inspect layout but cannot establish reach, fatigue, or touch precision. Record device, orientation, resolution, input method, layout choice, and task. Ask participants to describe discomfort or missed intent without coaching them toward the author's explanation. Observations should not be generalized to all players with a disability; different people and assistive setups can have different needs. Missing participant coverage belongs in the limitations section.

Failure signatures include an action that is technically bound but impractical during camera movement, accidental neighboring activations, focus trapped in a menu, unexplained cancellation differences, and a configuration screen that requires the input technique it is meant to replace. Pass when each critical concurrency case has a viable route and intentional differences are documented. Fail when the audit checks only whether every button appears. Mark untested device and accessibility combinations clearly instead of awarding a universal pass.

**Claude production prompt:** Map the encounter into simultaneous actions before proposing controls. Compare touch, controller, and keyboard/mouse demands, including visibility and cancellation. Preserve approved UI and action semantics. Distinguish layout inspection from physical-device evidence. Provide one minimal test per suspected barrier and identify any assistance proposal that needs a separate competitive review.

## Related

- [Ability state contract](08%20Ability%20UI%20as%20a%20state%20contract.md) explains what an activation request means.
- [Decision drills](05%20Practice%20drills%20that%20teach%20diagnosis.md) separates execution barriers from learning.
- [First-pass accessibility](../../../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/08%20Accessibility%20without%20changing%20competitive%20promises.md) records broader access principles.
- [Index](INDEX.md)
