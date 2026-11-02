---
title: "Gamepad focus across nested panels"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Gamepad focus across nested panels

Controller navigation is a visible path through decisions. Each panel needs an initial focus, predictable neighboring choices, a clear back action and a sensible focus destination after closing. Merely making buttons selectable does not establish a usable route through a hero grid and its detail panel.

For SMASH, design focus as a state layered onto approved Theme089/Inked Steel components. It should remain distinguishable from selected, owned and equipped. A user returning from an item preview should usually recover the item they were inspecting, rather than starting again at the first card. Exact behavior should be specified per flow.

Failure cases include focus moving behind a modal, disappearing after a list refresh, or reaching a hidden purchase control through navigation. A red close button can be visually obvious yet unreachable. Dynamic content makes these failures especially likely when ownership or shop availability changes while the panel is open.

Validate a navigation map with keyboard-free tasks, then propose tests with both a physical controller and Studio emulation. Include empty lists, the last item in a row, a long detail panel and a pending transaction. Confirm that cancel returns one meaningful level and that focus restoration never confirms a purchase. Record intentional wrap behavior instead of allowing geometric proximity alone to choose every neighbor.

Research basis: [Roblox — Gamepad input](https://create.roblox.com/docs/input/gamepad) — gamepad support includes input detection and controller emulation; [Figma — Create and use variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants) — variants organize different component states. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Theme089 states before new visual surfaces](Theme089%20states%20before%20new%20visual%20surfaces.md), [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md), [Input glyphs that follow actual context](Input%20glyphs%20that%20follow%20actual%20context.md)
