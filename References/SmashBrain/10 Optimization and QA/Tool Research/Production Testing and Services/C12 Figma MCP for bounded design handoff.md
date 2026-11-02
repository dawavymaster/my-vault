---
title: "Figma MCP for bounded design handoff"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Figma MCP for bounded design handoff

## Evidence and fit

[Figma’s MCP introduction](https://developers.figma.com/docs/figma-mcp-server/) describes retrieving variables, components and layout information, plus supported remote canvas writing. Capabilities and permissions differ by connection and seat. Figma tools are exposed in this environment, but this helper did not inspect a particular account or file. Provider documentation is not evidence that a generated design already matches Roblox runtime behavior.

## Proposed adoption trial

Use a single approved interface state as the handoff unit. Retrieve its component identity, typography, spacing, colors, intended input behavior and asset references. For SMASH, explicitly carry Theme089/Inked Steel and the protected ability-card text sizes into the packet. A generic design-to-code response should not replace those local constraints with its preferred framework or a new visual theme.

Translate design properties into a runtime specification rather than assuming web CSS maps directly to GuiObjects. Record anchor behavior, scale and offset choices, text wrapping, focus order and small-screen treatment. Select a few critical states: cooldown, unavailable ability, loading and error recovery. A beautiful idle frame is insufficient for a usable game interface.

## Acceptance and limits

The pilot passes when a reviewer can trace each important visual and behavior requirement from the selected design to the implementation and its actual runtime capture. It fails when the agent imports a screenshot as the interface, shrinks protected text to fit or calls generated React code a Roblox implementation. Figma inspection can establish intent; only the delivered UI establishes result.

Before any later canvas mutation, use the mandatory Figma skill for the specific operation and verify file access. Do not create a new file or change shared components merely to research a connection. Seat availability, rate limits and any future usage charges require a current check at adoption; no pricing promise is made here.

**Pilot prompt:** Extract one selected design state and produce a Roblox-oriented handoff with preserved project constraints. List unresolved behavior states and the exact runtime views needed for acceptance. Do not redesign, write the canvas or claim pixel fidelity without comparison.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [axe for automated web accessibility checks](C02%20axe%20for%20automated%20web%20accessibility%20checks.md), [Storybook for a web component state laboratory](C13%20Storybook%20for%20a%20web%20component%20state%20laboratory.md), [Web design handoff with behavior and accessibility gates](W02%20Web%20design%20handoff%20with%20behavior%20and%20accessibility%20gates.md)
