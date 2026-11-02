---
title: Roblox UI scaling and constraints
tags: [ui, roblox, scaling, technical]
date: 2026-10-25
---
# Roblox UI scaling and constraints

## Purpose
Make Inked Steel panels and HUD keep their shape on every screen size without stretching cut corners, strokes or art.

## Mechanism (official docs)
- **UIAspectRatioConstraint**: `AspectRatio` = width/height (default 1); prevents stretching; applies even when size is in Scale; overrides layouts like UIListLayout for the constrained object. Must be a child of the GuiObject.
- **UISizeConstraint**: `MinSize`/`MaxSize` in pixels; keeps objects from becoming too small/large; overrides layouts.
- **UITextSizeConstraint**: `MinTextSize`/`MaxTextSize`; used with `TextScaled`; do not go below 9.
- **UIScale**: `Scale` multiplies the object and children, including UIStroke and UICorner; good for zoom/hover effects.
(Not covered by the page read: `DominantAxis` and `AspectType` properties of UIAspectRatioConstraint; check the API reference.)

## Application to SMASH
Recipe per panel:
1. Size in **Scale** relative to the safe-area ScreenGui; position with AnchorPoint (0.5,0.5 for centred panels, 0,1 for bottom-left HUD).
2. Add UIAspectRatioConstraint matching the Figma frame (e.g., shop panel 1400/780 = 1.795).
3. Add UISizeConstraint with a min size that keeps 44+ px touch targets on phones and a max size for ultrawide.
4. Text: `TextScaled` + UITextSizeConstraint (Min 12 for body on phone, Max per role table).
5. Strokes: UIStroke thickness is in pixels; on large screens 3 px ink looks thin. Either scale it via UIScale, or set thickness from a small script based on `AbsoluteSize` (one place, shared).
6. Ability cards and hex medallions: aspect-locked squares/hexes.

## Failure checklist
- [ ] Panels sized in Offset only (tiny on 4K, overflow on phone).
- [ ] Scale-only panels without aspect lock (stretched corner cuts).
- [ ] TextScaled without limits.
- [ ] Constraint not parented to the right object.
- [ ] Constraint fighting a UIListLayout (unexpected sizes).

## Sources
- Roblox, "Size modifiers and constraints", https://create.roblox.com/docs/ui/size-modifiers (read). Official.
- Inked Steel recipe (UIStroke 3 px ink), vault.

## Evidence limits
The UIStroke scaling approach is a suggestion, not tested here. Touch-target 44 px is a common mobile guideline, not stated in the Roblox pages read.

## Next exercise
Capture the shop panel at 1920x1080, 1280x720 and 844x390 emulation and check corners and strokes.

Related: [INDEX](INDEX.md) · [9-slice from Figma to Roblox](41%209-slice%20from%20Figma%20to%20Roblox.md) · [Mobile and safe areas](42%20Mobile%20and%20safe%20areas%20in%20Roblox%20UI.md)
