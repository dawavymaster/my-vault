---
title: "Preferred text size without hidden clipping"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Preferred text size without hidden clipping

Larger preferred text can expose layout assumptions that ordinary screenshots miss. Roblox documents that TextScaled text does not scale through PreferredTextSize, while automatic sizing and wrapping have their own effects. These details matter when investigating whether an existing UI actually responds to a player's preference.

For SMASH, preserve approved canvas text values as the baseline and prepare a separate accessibility adaptation proposal. Identify labels whose containers can grow, descriptions that can wrap, and compact combat information that needs another accessible presentation. Do not claim that enabling one property makes the whole interface accessible.

Failure cases include a label enlarging behind a fixed-height mask, a button's text becoming larger while its hit target remains awkward, or a price losing its currency unit. Aggressively shrinking text back into the original box can silently undo the user's chosen preference.

Validate with the longest real strings and all supported preference settings in a future test. Inspect complete meaning, focus order and adjacent control separation. Include ability names, purchase confirmations, policy-unavailable messages and results. Capture the baseline and adaptation side by side for Figma review. When exact art requirements and readable text conflict, document the specific component and proposed accommodation rather than globally replacing typography or claiming an untested setting solves the problem.

Research basis: [Roblox — Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility) — non-color cues and player accessibility preferences matter; [Roblox — Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers) — UI supports automatic sizing and size constraints. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Responsive layout with an approved baseline](Responsive%20layout%20with%20an%20approved%20baseline.md), [Localization expansion in fixed chrome](Localization%20expansion%20in%20fixed%20chrome.md), [Contrast over metal and moving worlds](Contrast%20over%20metal%20and%20moving%20worlds.md)
