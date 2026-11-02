---
title: "Accessibility as an input contract"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Accessibility as an input contract

## Evidence and scope

Microsoft's **Xbox Accessibility Guideline 107: Input** discusses action remapping, alternatives to prolonged or repeated inputs, digital navigation, and keeping prompts consistent with remapped controls. It distinguishes essential immediate gameplay input from ordinary interface activation. [Primary guideline](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107).

Review mode: goal, background, implementation, and mobile-input sections read. Embedded examples were not played. This study applies the principles to SMASH without claiming a formal accessibility audit or changing competitive rules.

## Original SMASH adaptation: bind meaning before physical buttons

Separate semantic actions from device inputs. The action is primary attack, ability slot, confirm, cancel, or open settings; the keyboard key or controller button is one binding. The same semantic identity should drive input handling, UI prompts, tutorial text, and test scenarios. Otherwise a remap may change gameplay while leaving the instructions wrong, or update a label while the old key still activates the action.

Keep input contexts explicit. A confirmation in the character menu should not also trigger an attack behind the menu. A cutscene cancellation or settings interaction must not leak through to a newly restored combat context in the same input event. Define what happens when focus changes while a button is held, when the device disconnects, and when the actor respawns. Release stale held state deliberately.

Preserve the approved Theme089/Inked Steel visual direction. Accessibility improvements can live within that style: clearer focus indication, readable state labels, consistent selected states, and alternatives to information conveyed only by animation or color. This note does not authorize a broad UI redesign or a change to the current controls without the appropriate implementation task.

## Concrete scenario: one held input crosses three states

A player holds a control during combat, opens a menu, and returns after a respawn. A poorly scoped system may continue the old action, queue a surprise ability, or require another press to clear an invisible held state. The proposed contract associates the held state with the input context and actor generation. Context transition explicitly cancels or transfers only the states that the design permits.

Offer accessible alternatives where they do not secretly alter competitive semantics. A hold-to-toggle option needs a clear state indicator and a reliable cancel path. It should not bypass cooldowns, automate targeting, or grant an unapproved combo. If a proposed option affects competitive timing, document that design tradeoff for review rather than hiding it as an implementation detail. Menu navigation and settings access can often be improved independently of combat balance.

For touch controls, test simultaneous movement and an ability without assuming a large hand or a particular device shape. Check whether the important camera and threat area remain visible. Scale and placement options need bounds that keep controls reachable and provide an easy reset. A screenshot of a comfortable desktop layout is not evidence that a phone layout is usable.

## Cutscene and animation implications

Optional camera shake, flashes, and decorative motion should not be the sole channel for essential gameplay information. When a reduced-motion presentation is offered, preserve contact timing, danger boundaries, and recovery information through other readable cues. Do not simply remove the entire cinematic layer and leave an unexplained period of lost control. If the action remains interactive, its input and cancellation prompts must remain understandable.

Review animation quality from a fixed camera as well as the directed shot. This helps distinguish genuine body readability from camera motion doing all the explanatory work. The accessibility review and the animation critique support one another, but neither replaces the other: a readable pose can still be mechanically inaccessible, and an operable control can still trigger poor motion.

## Acceptance checks and Claude handoff

Test the complete journey with each supported input family: launch into the experience, navigate settings, choose a character, act, recover, and exit the menu. Include remapping, focus loss, held-input transitions, and device switching. Verify every displayed prompt after rebinding. Record which platforms were actually exercised; unsupported or unavailable devices remain gaps.

Ask Claude for a semantic action map, a context-transition table, and one end-to-end input journey before editing controls. Require that it explain how an alternative preserves the intended game rule. This produces a useful engineering artifact and avoids assuming that a generic statement such as accessible UI proves actual playability.

Related: [Test gates](09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md) · [Streaming readiness](11%20Streaming%20absence%20and%20cinematic%20readiness.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
