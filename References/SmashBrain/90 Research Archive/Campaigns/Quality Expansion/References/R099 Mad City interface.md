---
title: Mad City interface
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R099
---
# Mad City interface

Reference image: **2402 × 1348 pixels**. [Original image](../Media/R099/reference.jpeg) · [Coordinate review grid](../Media/R099/coordinate_grid.jpg). Creator/source: chenami. [Source context](https://devforum.roblox.com/t/chenami-user-interface-portfolio-uiux/455344). Source page/screenshot date: 2025-08-08T03:22:16.080Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Mad City interface](../Media/R099/reference.jpeg)

## Visible loadout arrangement
The Mad City portfolio screen is divided into three vertical areas. A narrow dark panel on the left contains the loadout name, equipment slots, costs, and editing controls. The center is dominated by a large gray circular device over a blurred outdoor scene. The device has a raised rim, a hinge-like side piece, and four small numbered windows beneath red, yellow, green, and blue strips. The right panel is headed Primary and contains a vertical list of weapon choices. The top weapon row is selected with a green gradient.

On the left, the heading Loadouts sits beside a large cash amount. A text field reads Type Loadout Name. A large Primary slot says Empty. Below it, smaller slots show Secondary with Shotgun and Pistol with M1. A third row contains Lethal, Melee, and Armor, all marked Empty. A cost summary lists several equipment prices and a Total Cost. Lower controls read Edit Loadouts and Create New Loadouts, each beside a large outlined square icon. BACK and SAVE buttons sit along the bottom. On the right, an MP7 row includes a damage statement, and several AK-47 rows show placeholder descriptions, prices, or large gold access badges.

## Strengths of the layout
The three-area structure separates current configuration, visual inspection, and available choices. That is a useful pattern for any loadout editor because the player can see what is equipped while browsing replacements. The selected weapon row is easy to locate through its bright green fill. Equipment categories remain visible even when empty, so the user can understand the shape of the loadout. The total cost is separated from individual prices and positioned near the configuration, where it can influence the final save decision.

The central device is visually large but does not clearly correspond to the selected primary weapon in this still. It may belong to another part of the interface or be placeholder presentation content. Do not invent a relationship between the numbered device and the weapon list. This is a useful caution: the largest render on a screen should support the current task. If it does not, it can consume valuable space while leaving the player uncertain about what is being edited. The source is a portfolio arrangement, not sufficient evidence of a complete live interaction.

## State consistency
The cost summary lists equipment that does not obviously match every visible slot label. The weapon descriptions include placeholder text, and several choices repeat the same AK-47 name. These are visible mockup limitations. A production loadout editor must derive slot labels, item details, and totals from the same authoritative state. A player should not see an empty armor slot while being charged for armor without an explanation. If a preview changes a total temporarily, distinguish the unsaved preview from the committed configuration.

For SMASH Universe, the pattern could support ability loadouts, cosmetic selections, or training presets if those systems are actually part of the design. Do not add a loadout system merely because the reference looks useful. Where configuration exists, show the current choice, the proposed replacement, and the resulting effect on relevant statistics. A save action should communicate whether changes are local, match-specific, or persistent. Returning with BACK should either preserve a draft clearly or explain that unsaved changes will be discarded.

## Equipment presentation
The source's weapon silhouettes are small and consistent, which helps list scanning. A larger central preview could show the selected item from a useful inspection angle. For a character ability, that center could instead show a short controlled demonstration with a visible start and end. The preview should answer a concrete question: what is this item, what does it change, or how does it look? A decorative object unrelated to the selected row is less valuable than a simple clear preview.

Use a stable camera and lighting setup for comparable items. If one weapon is rendered from the left and another from a dramatic low angle, their size and shape become harder to compare. Let the user rotate a model only when inspection benefits from it, and provide a reset view. Test long weapons, wide effects, and transparent parts against the preview background. The central viewport should not become an uncontrolled source of camera motion while the user is reading prices and descriptions.

## Access and purchase semantics
The gold VIP and weapon badges draw attention strongly, but the still does not explain whether they mean ownership, a requirement, or a purchase option. A badge should be accompanied by a clear state label. Distinguish a weapon that is equipped, owned but not equipped, purchasable, locked by progression, or restricted to an access tier. Do not use the same green highlight for both selection and successful purchase. The player needs to know whether browsing has changed anything consequential.

Price formatting should be consistent and should remain readable at large values. The shown repeated 999,999 amounts are useful for testing width, but they are not verified economy values. A cost summary needs to explain whether it charges for all selected items or only newly acquired ones. If the player removes an item, update the total immediately and visibly. Failed saves or purchases should preserve the configuration so the user can correct the problem without rebuilding the entire loadout.

## Responsive construction and validation
In Figma, build slot cards, available-item rows, cost rows, and primary actions as reusable components. Keep the selected item identity shared between the list and preview. On a small screen, a stepwise flow may work better than three narrow columns: choose a slot, inspect options, then review the configuration. Maintain the same terminology across both versions. Test focus order with controller navigation and ensure BACK and SAVE cannot be confused through color alone.

Validate by changing one slot, comparing two options, removing an item, saving, reopening, and checking persistence. Include insufficient funds, unavailable inventory data, and a failed save. Ask the player to explain the total before committing. The reference is useful for showing configuration beside an option list, and for preserving empty slots as part of the information structure. Its uncertain central preview, repeated placeholders, and ambiguous access badges demonstrate the need for consistent state and task-relevant visuals before a loadout editor can be considered polished.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
