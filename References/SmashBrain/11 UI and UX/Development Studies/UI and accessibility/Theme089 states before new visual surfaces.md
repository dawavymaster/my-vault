---
title: "Theme089 states before new visual surfaces"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Theme089 states before new visual surfaces

A polished screen can still fail because its states are undefined. Start a SMASH interface proposal with the existing Theme089 chrome and Inked Steel surfaces, then enumerate what the component must communicate. A hero card may be selectable, selected, owned, equipped, locked or temporarily unavailable; those meanings should not all share one gold button.

Use Figma variants to represent the approved state vocabulary in a later authorized design task. Keep geometry, typography, gradients, slants and soft shadows tied to the approved canvas values. Expose only deliberate differences, such as a status label or enabled action, rather than letting every instance invent a new treatment.

Failure cases include a disabled control that looks like a premium upgrade, a selected hero that is not actually equipped, or a hover treatment being used as the only visible selection cue. Touch users may never see hover, and controller users need a distinct focus state.

Validate the component as a state sheet before judging complete pages. Give each state an input condition, visible label, allowed action and transition outcome. Walk through ownership changes, delayed loading and round admission. Ask a reviewer to infer the next action from the screen alone. If they cannot, revise the state meaning before adding texture or animation. No new Figma file or live UI is created by this research.

Research basis: [Figma — Create and use variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants) — variants organize different component states; [Figma — Explore component properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties) — component properties expose controlled text, visibility and instance choices. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Interface state before motion polish](../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md) — uses the established state-first foundation for component variants.

Related: [UI and accessibility index](INDEX.md), [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md), [Gamepad focus across nested panels](Gamepad%20focus%20across%20nested%20panels.md), [Handoff records for exact visual values](Handoff%20records%20for%20exact%20visual%20values.md)
