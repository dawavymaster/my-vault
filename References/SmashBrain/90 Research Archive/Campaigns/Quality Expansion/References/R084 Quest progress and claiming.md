---
title: Quest progress and claiming
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R084
---
# Quest progress and claiming

Reference image: **505 × 726 pixels**. [Original image](../Media/R084/reference.png) · [Coordinate review grid](../Media/R084/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Quest progress and claiming](../Media/R084/reference.png)

## Drawer composition

The 505 by 726 source shows a narrow quest drawer with a gold outer frame, dark surfaces, a compact title, daily and weekly tabs, a reset timer and three vertically stacked objectives. Two objectives are complete and show green claim actions; the third is partly complete and shows a waiting state. A separate daily-rewards information block occupies the bottom. A small side tab extends beyond the right edge, suggesting that the drawer can collapse. The crop also contains an unrelated social or voice overlay crossing the first objective. That overlap is visible evidence of a layering conflict, not a reason to reproduce the overlay or its personal details.

The narrow format makes the hierarchy unusually important. Each quest has a short action title, a numeric progress fraction, a horizontal bar and a reward label. Those four pieces work together: the title defines the task, the fraction provides precision, the bar gives a quick visual estimate, and the reward explains why the task matters. The complete rows use green outlines and full green bars, while the incomplete row uses gold progress and a dark action area. The visual distinction is effective because completion changes multiple related elements without rearranging the entire card. The player can compare states while preserving a stable reading pattern.

## Progress and state meaning

The completed objectives show exact fractions at the right, and the incomplete objective shows a smaller current amount. This reinforces the progress bar rather than asking it to carry all the information. For large quantities, however, formatting needs care. A damage objective may have much wider numbers than a parry objective. Reserve a numeric region or use alignment rules that keep the fraction from colliding with the title. Do not reduce the whole row's typography because one value is long. The component should be tested with the maximum plausible amount and with localized separators before it is considered robust.

The claim button makes completion actionable, but the bottom copy also describes automatic collection at reset. That combination may be valid, yet it raises a question about why manual claiming exists. The production design should make the distinction clear without overexplaining. A manual claim might provide immediate currency while auto-collection prevents loss; if so, the user should be able to understand that outcome. The screenshot itself cannot verify the underlying behavior. A quality review should compare UI wording with the actual quest system, especially around reset boundaries, disconnects and already-completed objectives. Visual state must follow authoritative progress, not a client-only animation.

## Tabs and recurring information

The daily tab has a gold filled surface while weekly remains dark with a gold outline. That is a clear selected-state relationship that fits the project's palette. The reset label and timer sit just below the tabs, close to the state they explain. The timer should be treated as supporting information rather than the headline. A constantly changing second count can attract disproportionate attention in a small panel. Depending on the task, minute-level precision may be sufficient until the reset is close. That is a proposed content choice; the screenshot does not establish whether the displayed seconds are necessary for the game's rules.

The bottom information block repeats the daily-reward theme and offers a route to a weekly goal. This can help players understand the longer progression, but it also competes for limited vertical space. The drawer should prioritize active objectives and make secondary education collapsible or concise. When the player has already learned the system, repeated explanatory copy can become visual noise. Conversely, removing all explanation may make the first encounter confusing. A well-designed state system can present onboarding once and preserve a clear route to the rules later, rather than forcing every player to read the same block on every visit.

## Layering and safe areas

The overlapping social overlay makes the first quest harder to read even though the quest itself has reasonable contrast. This demonstrates that component-level polish is insufficient. The full screen needs an explicit layering and safe-area plan that accounts for platform UI, chat, player lists and other overlays. Moving the drawer a few pixels may help one resolution and fail another. Instead, define the region it owns and the conditions under which it expands, shifts or yields space. Review the drawer at the same time as the platform interfaces that players commonly keep open. The error belongs to the layout system, not to the quest card alone.

The side tab should remain reachable when the drawer is closed, but it must not sit over an unrelated action. Its arrow direction should communicate the next action, not merely the drawer's current orientation. A small notification dot can indicate a claimable objective, but it should clear when no actionable reward remains. If the dot represents new quests instead, use a different state rule. The screenshot gives the visual form of the control but not its behavior. A future prototype should test opening, closing, switching tabs and returning to the same scroll position without losing the player's context.

## Figma and gameplay validation

Build the quest row as a component with objective text, current amount, target amount, reward and state. Use separate variants for in progress, complete-unclaimed, claimed and expired. Maintain a stable card height where possible, but allow text expansion without covering the progress fraction. Construct the drawer header, tabs, objective list and footer as independent layout groups. Apply the same approved chrome and shadow treatment used in the rest of the UI. The historical drawer has recognizable project colors, yet a consistent component library should remove small differences in borders, button surfaces and typography that accumulate across independently built screens.

Test progress arriving while the drawer is open, multiple objectives completing together, a claim failing, a reset occurring, and a player reconnecting after completion. Confirm that the reward appears only once and that the claim button cannot imply repeated availability. On a phone, ensure that the drawer leaves enough world context and does not cover movement controls. The reference is appealing because it makes progress concrete and rewards easy to identify. Its deeper lesson is that reliable state transitions, safe-area coordination and concise recurring information determine whether a useful quest panel feels polished during actual play.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
