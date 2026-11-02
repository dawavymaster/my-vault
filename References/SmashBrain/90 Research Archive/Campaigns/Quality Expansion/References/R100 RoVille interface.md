---
title: RoVille interface
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R100
---
# RoVille interface

Reference image: **2470 × 1400 pixels**. [Original image](../Media/R100/reference.jpeg) · [Coordinate review grid](../Media/R100/coordinate_grid.jpg). Creator/source: chenami. [Source context](https://devforum.roblox.com/t/chenami-user-interface-portfolio-uiux/455344). Source page/screenshot date: 2025-08-08T03:22:16.080Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![RoVille interface](../Media/R100/reference.jpeg)

## Visible multi-panel composition
The RoVille portfolio image combines several interface examples over a dark blue blurred world. A large white Customization panel sits left of center. To its right are separate Brew Coffee? and Donate dialogs. A smaller Jobster offer appears at the bottom right. A compact day-and-time card is centered at the top. The left edge contains several status icons with small colored meters, while the right edge contains Inventory and Store buttons plus a smaller item notification. Along the lower left is a profile and navigation strip, with a pet indicator just above it.

The Customization panel contains a left column of pale material slots, a Copy from Furniture button, a dense circular color palette, a material sample strip, and a large preview of a dark shelving unit. Apply is blue and Cancel is red. The coffee dialog explains that the drink provides a boost and costs money, with a blue payment button and a red refusal button. The donation dialog identifies a recipient, offers an amount field, and pairs a green Donate action with a red Nevermind action. The Jobster offer also pairs a money button with No, thanks.

## Composition versus live state
Because multiple dialogs are presented together, this image should be treated as a portfolio overview unless separate evidence establishes that all panels can appear simultaneously in the game. It does not prove the application's modal policy. That distinction matters: a polished collection of dialog designs can look informative in a portfolio while being overwhelming if all compete for input during play. The analysis therefore studies the components and their visual language, rather than claiming that this is a recommended simultaneous gameplay arrangement.

The white cards and blue headings create a friendly, readable contrast with the dark world. Rounded corners, clean spacing, and simple colored buttons make the controls approachable. The repeated use of red for cancellation creates consistency, but the positive action color changes between blue and green. That may reflect different action types, yet the distinction is not explained in the still. A finished design system should document whether blue means neutral confirmation, green means transfer, or whether the difference is simply decorative.

## Customization workflow
The largest panel follows a useful choose-and-preview pattern. Material options, a color palette, and a model preview are visible together. A user can potentially judge the result before applying it. The Copy from Furniture action suggests reuse of an existing object's appearance, which can reduce repetitive work. The source does not show selection outlines on the color dots or material slots clearly enough to establish the active choice. A production editor should make the selected material and color unmistakable, including a non-color cue.

For SMASH customization, retain the preview-before-commit relationship. If players can change cosmetic colors, show the actual game model and preserve readable team or gameplay signals. A color option should not erase the distinction between enemy and ally or obscure a character's essential silhouette. If customization is development-only, the same principle applies to material authoring: preview the asset under representative game lighting rather than only in a neutral studio scene. The result should be evaluated where it will actually appear.

## Palette usability
The dense circle palette is visually satisfying because hues progress in a structured grid, followed by darker and neutral values. However, a small color dot is difficult to identify by touch and cannot communicate its value to someone who cannot distinguish similar hues. Add a selected outline and a text label or numeric value where precision matters. Preserve a recent-color row if users repeatedly reuse a small set. A project palette should expose approved colors first instead of making every arbitrary hue equally prominent.

In Figma, represent palette options as reusable components with selected, focused, unavailable, and hover states. Do not bake the entire palette into a flat image if each dot needs interaction. For Roblox implementation, the visual preview and the stored value must remain synchronized. Cancel should restore the previous committed appearance, while Apply should commit the shown appearance. Test switching between objects with different material capabilities so an unsupported setting does not silently produce a different result.

## Dialog language and action hierarchy
The coffee dialog gives a benefit and a price before the action, which is a useful structure. The donation dialog names the recipient, an important detail for a transfer. The smaller offer uses a character identity and a short sales message. These patterns can inform quest rewards, purchases, and confirmations in SMASH, but their copy should be rewritten for the actual action. A generic YES button is weaker than an action label that states what will happen. Likewise, cancellation wording should remain consistent enough that players do not need to reinterpret it each time.

Avoid presenting every optional offer as an urgent interruption. A gameplay HUD needs a priority system: combat information first, actionable match events next, and optional commerce or social prompts at suitable moments. If several messages arrive, queue or consolidate them. The source's simultaneous panel arrangement illustrates why this matters even if it is only a portfolio board. A player should never have to close several unrelated dialogs to regain control during a fight.

## Motion and focus proposals
Dialog entrance motion can guide attention through a short scale or opacity change, but it should settle quickly for reading. A focused field needs a clear editing state and an appropriate input method. The amount field should validate the entered value and show an understandable error near the field. A pending action should disable repeated submission while preserving the visible recipient and amount. Closing a dialog should restore focus to the control that opened it or another sensible location.

For reduced motion, use a simple fade or immediate state change. Do not move the model preview while the user tries to compare colors unless the motion is explicitly controlled. A small idle animation may be appealing, but a rotating object can make material differences harder to judge. The reference does not show motion, so these are design proposals to test rather than properties of the original interface.

## Acceptance criteria
Test selecting a material, applying a color, canceling a later change, copying another object's appearance, and reopening the editor. Test the dialogs with long recipient names, unavailable currency, invalid amounts, and repeated clicks. Verify that only the intended panel receives input. The reference is valuable for friendly component styling, preview-based customization, and explicit action copy. Its unresolved selected states, mixed positive-action colors, and portfolio-level panel stacking show where a production design system must become more precise than a collection of attractive screenshots.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)
- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
