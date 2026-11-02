---
title: "axe for automated web accessibility checks"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# axe for automated web accessibility checks

## Evidence and fit

[axe-core](https://github.com/dequelabs/axe-core) is an accessibility engine for HTML interfaces. Its README distinguishes definite violations from incomplete results requiring review. [Playwright’s accessibility guide](https://playwright.dev/docs/accessibility-testing) demonstrates scanning relevant interface states and explains that automated checks cannot find every issue. Neither source establishes accessibility of a native Roblox interface.

## Proposed adoption trial

Use the reference-library web interface as a bounded exercise. Scan the initial results page, an opened filter menu, a modal clip viewer and an error message after a missing file. State coverage matters: a perfect initial page scan can miss an inaccessible dialog that appears only after an action. Pair each machine scan with a keyboard journey through the same state, checking focus visibility, focus return and whether the next action is understandable without a mouse.

Record the rule, affected element, visible state and user consequence. For example, an unlabeled icon might prevent a screen-reader user from distinguishing “download evidence” from “delete draft.” That consequence is more useful than reporting only a rule identifier. Do not suppress an entire toolbar to make the score green. If an exception is temporarily needed, keep its narrow target, reason, responsible person and reconsideration condition with the issue.

## Acceptance and limits

The trial passes when it detects a deliberately removed accessible name and a reviewer can complete the same task using keyboard navigation. It fails when the automated report is presented as a universal compliance certificate or when exclusions swallow newly added controls. Incomplete findings require a decision, not silent conversion to a pass. Human testing remains necessary for reading order, understandable instructions and task burden.

For native Roblox, translate the testing questions rather than the HTML machinery: can the player see focus, recover from a menu, distinguish ability state and use supported input modes? Inspect those questions in the actual client. Preserve approved ability-card text size; accessibility work is not blanket permission to redesign the interface. No package, scan or assistive-technology session was run during this research.

**Pilot prompt:** List the web states the scan reaches, findings it can support and manual checks it cannot replace. Produce a repair plan tied to user tasks, with no broad exclusions or unsupported native-game claims.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Playwright for browser acceptance and trace evidence](C01%20Playwright%20for%20browser%20acceptance%20and%20trace%20evidence.md), [Figma MCP for bounded design handoff](C12%20Figma%20MCP%20for%20bounded%20design%20handoff.md), [Web design handoff with behavior and accessibility gates](W02%20Web%20design%20handoff%20with%20behavior%20and%20accessibility%20gates.md)
