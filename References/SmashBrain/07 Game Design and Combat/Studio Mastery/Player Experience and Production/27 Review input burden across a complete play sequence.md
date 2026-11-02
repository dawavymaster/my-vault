---
title: "Review input burden across a complete play sequence"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Review input burden across a complete play sequence

## Primary anchor

Microsoft's XAG 107 distinguishes input speed, complexity and duration from button remapping alone. Its guidance includes alternatives for sustained, repeated and simultaneous inputs, with context-specific exceptions. Relevant overview, foundational and implementation sections were read. This is accessibility guidance, not a claim that any particular Roblox device or alternative has been tested. [Official guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107).

## Original production problem

An action may be individually reachable yet uncomfortable or impractical in sequence. A player might move, steer the camera, hold an action and select a target at the same time. Reviewing each button in isolation misses the combined burden. Start with what the player must accomplish across an ordinary encounter and menu transition, not with a screenshot of the control layout.

Build a sequence map for a hypothetical mobile combat task: approach, adjust view, prepare an action, aim, release, evade and reopen the relevant information. Mark which inputs overlap, which require continuous contact, and which require the player to leave another control. Also mark where fingers obscure important information. Do not infer actual reach or comfort from a desktop-scaled mockup.

Create equivalent maps for the supported controller and keyboard contexts. Equivalent goals do not imply identical physical actions. An interface may preserve the same options while needing a different navigation path. Inspect switching between gameplay and menus, because an otherwise usable control scheme can fail when focus remains on a hidden panel or when a held action survives an interruption.

## A proposed sequence review

Begin with a clear statement of the default contract and the intended alternatives. Ask relevant participants to perform the actual sequence using the delivered configuration and their ordinary setup. Record missed intentions, unwanted activation, repeated correction and requests to pause. These observations describe a tested interaction; they are not medical diagnoses or universal judgments about a device.

Review repetition over a representative session rather than approving one successful attempt. A sustained input that is manageable once may become burdensome when it occurs throughout a match. Conversely, reducing the number of presses may create an unclear persistent state. Test how an alternative starts, ends, interrupts and communicates its current condition.

Include recovery from an accidental activation. The appropriate solution depends on the action. A settings selection may allow cancellation before commitment, while a fast attack may require immediate response. Do not apply a generic release-to-activate rule to every gameplay input without examining the purpose. The important obligation is to identify the consequence and the available recovery.

## Preserve owner rules while identifying gaps

SMASH's current Batman glide remains hold Space, release to end. This study does not authorize silently replacing it with a toggle. If a future access option is proposed, document it as a separately scoped choice, explain how it preserves the default contract and request the relevant implementation decision through the main workflow. The same applies to approved locomotion, attack timings and scoped grab rules.

Theme089 and protected ability-card typography also remain constraints. Touch-target or navigation problems should be recorded concretely instead of used as a pretext for a generic rounded-card redesign. Investigate supported hit areas, placement, focus and labeling in the actual environment. An apparently larger button is not evidence that every supported input path works.

## Failure signatures and acceptance

- **Isolated-button approval:** every control is reachable alone, but required overlap is impractical. Review the full sequence.
- **Remapping is treated as complete access:** speed, duration or complexity remains the barrier. Examine the actual demand.
- **Persistent-state surprise:** an alternative continues after the player thinks it ended. Test state cues and interruption.
- **Desktop mockup certainty:** mobile reach and occlusion are inferred from a resized image. Inspect real device conditions.
- **Accessibility overrides approved behavior silently:** an existing control changes without a scoped decision. Preserve the default and surface the proposal.

Pass a design review when burdens and alternatives are explicitly specified and testable. A release claim needs actual relevant-player and device evidence, with limits stated. No accessibility session or control implementation was performed here.

## Claude prompt

“Map simultaneous, sustained and repeated demands across the complete play sequence. Include camera, targeting, menus, interruption and recovery. Preserve approved defaults; propose alternatives explicitly. Do not claim accessibility from button remapping, a screenshot or one successful attempt.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md), [Make assistance boundaries understandable in racing and simulation](18%20Make%20assistance%20boundaries%20understandable%20in%20racing%20and%20simulation.md), [Test localized interfaces as behavior as well as text](21%20Test%20localized%20interfaces%20as%20behavior%20as%20well%20as%20text.md), [Separate challenge dimensions before changing the difficulty ramp](23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md)
