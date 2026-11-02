---
title: Mobile and safe areas in Roblox UI
tags: [ui, mobile, safe-area, roblox, accessibility]
date: 2026-10-25
---
# Mobile and safe areas in Roblox UI

## Purpose
Keep SMASH UI usable on phones (where many young Roblox players are) and clear of notches and Roblox core UI.

## Mechanism (official)
- `ScreenGui.ScreenInsets`: `None` (only for non-interactive backgrounds; may be hidden by notches), `DeviceSafeInsets` (avoids notches but not Roblox top bar), `CoreUISafeInsets` (avoids both; recommended for buttons and status; the default), `TopbarSafeInsets` (dynamic top-bar space, read via `GuiService.TopbarInset`).
- `ClipToDeviceSafeArea` default true. `IgnoreGuiInset` is legacy; `true` switches to DeviceSafeInsets.
- Roblox UI guidance: younger players often use mobile/tablet; keep mobile screens minimal; swap buttons by context; use Configs/Experiments to test platform layouts.

## Application to SMASH
- Interactive ScreenGuis: `CoreUISafeInsets`. Full-screen art/vignettes/loading background: `None` in a separate ScreenGui.
- Bottom hex nav and the countdown plate must not overlap; nothing under the Roblox player list or top-left buttons (Inked Steel layout rule; audit found quests under the player list).
- Combat on mobile: ability buttons in the right thumb arc, joystick left; HP/ult top so thumbs don't cover them; minimum ~44-48 px touch targets (common guideline).
- Design a phone landscape frame (844 x 390) in Figma for every screen.

## Failure checklist
- [ ] Buttons in a ScreenGui with `None` insets.
- [ ] UI under the notch or top bar.
- [ ] Touch targets under ~44 px.
- [ ] Info covered by thumbs.
- [ ] Phone layout never captured.

## Sources
- Roblox ScreenInsets enum, https://create.roblox.com/docs/reference/engine/enums/ScreenInsets and ScreenGui reference, https://create.roblox.com/docs/reference/engine/classes/ScreenGui (search summaries of the official pages). Official.
- DevForum "Notched screen support - full release", https://devforum.roblox.com/t/notched-screen-support-full-release/2074324 (title only). Official announcement, not opened.
- Roblox UI/UX design, https://create.roblox.com/docs/production/game-design/ui-ux-design (read). Official.

## Evidence limits
Touch target size and thumb zones are general mobile guidelines, not from the Roblox pages read. No device test.

## Next exercise
Capture the lobby and combat HUD at phone emulation and mark overlaps with core UI.

Related: [INDEX](INDEX.md) · [Roblox UI scaling](40%20Roblox%20UI%20scaling%20and%20constraints.md) · [Diegetic and spatial UI](37%20Diegetic%20spatial%20and%20meta%20UI%20for%20SMASH.md)
