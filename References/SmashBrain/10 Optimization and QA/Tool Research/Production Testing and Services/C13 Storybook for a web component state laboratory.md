---
title: "Storybook for a web component state laboratory"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Storybook for a web component state laboratory

## Evidence and fit

[Storybook’s testing guide](https://storybook.js.org/docs/writing-tests) treats stories as component states and describes browser-based component testing, interaction simulation and test integration. The inspected body covers the overview, component tests and initial CI discussion. This is a useful option for a real web component system, not a native Roblox UI renderer. No Storybook project was created or tested.

## Proposed adoption trial

Choose a web component with meaningful state variation: a reference card with a thumbnail, evidence label and playback action. Create examples for downloaded but unreviewed media, sampled frames, continuously viewed media, missing files and a long multilingual title. Those states express the research system’s actual truth distinctions. A single attractive default example hides the cases most likely to mislead an agent or reviewer.

Keep data fixtures intentionally small. The goal is to expose a design contract, not reproduce the entire vault. Show how the component behaves when evidence is unknown and whether the action label makes sense. If the component claims “reviewed” whenever a file exists, that is a product defect even if every color and margin matches the design.

## Acceptance and limits

Pass the trial if a reviewer can inspect all important states without rebuilding a whole page and a deliberately broken interaction is detected. Fail if test fixtures diverge from production props, snapshots are approved blindly or the story is mistaken for end-to-end validation. Authentication, navigation and real media delivery still belong to broader application tests.

For SMASH, use this only where a web surface actually exists. Reimplementing the entire native HUD in a browser solely to test it would create a second product and could produce false confidence. A shared design language can be documented in Figma while the native runtime remains independently reviewed. This dossier does not propose hosted visual-testing accounts or paid services.

**Pilot prompt:** Identify one actual web component and enumerate its decision-relevant states. Build the smallest review set, including missing and ambiguous data. Explain what the component tests cover and what still requires application or native Roblox testing.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Figma MCP for bounded design handoff](C12%20Figma%20MCP%20for%20bounded%20design%20handoff.md), [Vitest for JavaScript support-tool logic](C14%20Vitest%20for%20JavaScript%20support-tool%20logic.md), [Web design handoff with behavior and accessibility gates](W02%20Web%20design%20handoff%20with%20behavior%20and%20accessibility%20gates.md)
