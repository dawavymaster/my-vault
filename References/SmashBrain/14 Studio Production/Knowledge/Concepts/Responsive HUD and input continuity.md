---
title: "Responsive HUD and input continuity"
tags: [knowledge, concept, ui]
date: 2026-10-15
status: production-synthesis
implementation: false
---

# Responsive HUD and input continuity

Related: [UI and interaction design](../Topics/UI%20and%20interaction%20design.md) · [Knowledge home](../INDEX.md)

## Does the same action stay understandable when the device changes?

Design around actions and information before arranging keyboard labels. Touch users need gesture space, controller users need a predictable focus route, and keyboard users need accurate binding prompts. A display can change input mode without changing resolution, so a scaled desktop screenshot is not a complete responsive design.

Create a compact matrix: narrow and wide screens, touch and controller, short and long labels. Preserve relationships within ability groups, between health and status, and between controls and subtitles. When space becomes tight, choose a deliberate reflow or bounded compression. Independent scaling can preserve each element's proportions while destroying the hierarchy of the whole screen.

Treat input changes during combat as normal cases. Prompts should update without resetting cooldowns or rebuilding unrelated state. Focus should remain on a valid item when a roster changes or a menu closes. A removed or decorative item must not trap navigation. Important controls must respect the current device's usable screen region.

**Review experiment:** repeat a fight and menu route across the matrix, then switch devices during an active cooldown and while a menu has focus. Record missed taps, clipped labels and contradictory prompts. Preserve approved art and control behavior while proposing specific layout corrections. No mobile or controller pass is claimed until those interactions are actually exercised.

## Read together

- [Interface state before motion polish](Interface%20state%20before%20motion%20polish.md)
- [Camera ownership and safe return](Camera%20ownership%20and%20safe%20return.md)
- [Project constraints and evidence freshness](Project%20constraints%20and%20evidence%20freshness.md)
- [Controlled comparisons and useful conclusions](Controlled%20comparisons%20and%20useful%20conclusions.md)

## Basis and scope

Original production synthesis of existing vault research; no new footage viewing or runtime testing is claimed in this note. Use the linked study for its exact evidence scope.

- [AN07 Responsive combat HUD across input and screen changes](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/AN07%20Responsive%20combat%20HUD%20across%20input%20and%20screen%20changes.md)

<!-- knowledge:reference-evidence -->
## Reference connections

Existing reference studies addressing this specific question. Read each card for its source and review scope.

- [R076 Daily rewards hierarchy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R076%20Daily%20rewards%20hierarchy.md)
- [R077 Hexagon navigation language](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R077%20Hexagon%20navigation%20language.md)
- [R080 Slanted health meter geometry](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R080%20Slanted%20health%20meter%20geometry.md)
- [R082 Hero selection density](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R082%20Hero%20selection%20density.md)
- [R085 Settings interaction clarity](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R085%20Settings%20interaction%20clarity.md)
- [R086 SCP interface discipline](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R086%20SCP%20interface%20discipline.md)
- [R087 Anime unit inventory](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R087%20Anime%20unit%20inventory.md)
- [R088 Brewing recipe layout](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R088%20Brewing%20recipe%20layout.md)
- [R090 Daily shop merchandise](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R090%20Daily%20shop%20merchandise.md)
- [R094 Emote wheel](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R094%20Emote%20wheel.md)
- [R095 Bloxburg desktop concept](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R095%20Bloxburg%20desktop%20concept.md)
- [R096 Bloxburg mobile concept](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R096%20Bloxburg%20mobile%20concept.md)
- [R098 Emergency Response interface](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R098%20Emergency%20Response%20interface.md)
- [R099 Mad City interface](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R099%20Mad%20City%20interface.md)
- [R100 RoVille interface](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R100%20RoVille%20interface.md)

Comparative production analysis:

- [Input labels state meaning and mobile space](../Comparisons/Input%20labels%20state%20meaning%20and%20mobile%20space.md) — Can players understand the action and its state after the layout changes?
<!-- /knowledge:reference-evidence -->
