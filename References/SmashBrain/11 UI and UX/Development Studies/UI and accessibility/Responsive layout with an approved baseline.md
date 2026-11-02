---
title: "Responsive layout with an approved baseline"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Responsive layout with an approved baseline

Exact approved canvas values and responsive behavior are compatible only when their relationship is specified. Preserve the reference composition at its intended size, then define how groups adapt when usable space changes. Shrinking the entire screen indefinitely can preserve proportions while making labels and controls unusable.

For SMASH, identify structural groups such as hero grid, detail panel, navigation and combat ability row. Decide which group may scroll, which may wrap and which must remain immediately accessible. Any altered composition needs a future Figma review using existing Theme089/Inked Steel assets. Do not silently replace exact approved typography with guessed sizes.

Failure cases include a detail panel becoming narrower until important words disappear, a bottom row being clipped by navigation, or a large display spreading related controls so far apart that scanning becomes difficult. An aspect-ratio constraint on decorative art should not accidentally determine the usable size of a button.

Validate a proposed layout matrix across narrow, wide and short usable regions, including larger preferred text. Test the longest real hero name and an unavailable-state explanation. Record the first dimension at which the reference composition fails and the intended adaptation at that boundary. This produces a reviewable responsive specification rather than an arbitrary collection of device-specific offsets.

Research basis: [Roblox — Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers) — UI supports automatic sizing and size constraints; [Roblox — Position and size UI objects](https://create.roblox.com/docs/ui/position-and-size) — cross-platform layouts must account for reserved control zones. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Responsive HUD and input continuity](../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md) — extends continuity into a viewport adaptation specification.

Related: [UI and accessibility index](INDEX.md), [Safe areas and combat control reservations](Safe%20areas%20and%20combat%20control%20reservations.md), [Preferred text size without hidden clipping](Preferred%20text%20size%20without%20hidden%20clipping.md), [Localization expansion in fixed chrome](Localization%20expansion%20in%20fixed%20chrome.md)
