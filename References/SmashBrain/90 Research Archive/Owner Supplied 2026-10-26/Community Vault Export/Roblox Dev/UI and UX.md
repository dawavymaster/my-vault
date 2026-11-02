> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI and UX

How to build Roblox interfaces that work on every device and feel good to kids. The owner's own look (house style) is in Game Dev Playbook - this note is the general "how". Checked 2026-10-02.

## Who you're designing for
- **Most players are on phones**, and many play on both phone and PC (44%). Design for a small landscape phone first, then check tablet, PC and console.
- Kids skim. Icons over words, big numbers, one clear action per screen.
- Every screen needs a way out (an X), and nothing should cover the joystick or jump button.

## Layout basics
- **Scale vs Offset**: `UDim2.fromScale` adapts to the screen; Offset is exact pixels. A good pattern (what we use): build in pixels inside a frame, then put a `UIScale` on it and set its `Scale` from the screen size. Everything stays in proportion and pixel-perfect.
- `UIAspectRatioConstraint` keeps squares square. `UISizeConstraint` / `UITextSizeConstraint` stop things getting huge on PC.
- `UIListLayout` / `UIGridLayout` + `UIPadding` for lists; `AutomaticCanvasSize` on ScrollingFrames.
- **Anchor points**: set `AnchorPoint` (0.5, 0.5) to centre things; (1, 0) for top-right corners.
- **Safe areas**: phones have notches and a home bar. `ScreenGui.ScreenInsets` (CoreUISafeInsets / DeviceSafeInsets) and `SafeAreaCompatibility` keep buttons tappable. `IgnoreGuiInset` = draw under the top bar (good for full-screen backgrounds only).
- **Roblox's own UI takes space**: top-left menu buttons, top-right player list/chat, bottom-left joystick, bottom-right jump. Don't put buttons there.
- `ZIndexBehavior = Sibling` (default) and plan `DisplayOrder` per ScreenGui: HUD < menus < popups < big announcements.

## Text
- One font family per game (ours: FredokaOne). Use `FontFace` (supports weights) instead of the old `Font` enum.
- Thick dark `UIStroke` outline on light text - readable on any background.
- `TextScaled` is handy but makes sizes jump around; fixed `TextSize` with a `UIScale` parent looks more consistent.
- `RichText = true` for coloured words (`<font color="#FF2040">SUKUNA</font>`).
- Leave room for translations (some languages are 30-40% longer) - see [[Localization]].
- **Any text a player wrote must be filtered** before others see it (pet names, signs, trade notes) - see [[Policies, Safety and Age Ratings]].

## Input on every device
- Use `GuiButton.Activated` (works for mouse, touch and gamepad) rather than `MouseButton1Click`.
- **Phones**: a tap that moves a little cancels in ScrollingFrames - use a tap helper (our `tapConnect`). Roblox's thumbstick can steal touches near the bottom-left; we turn `TouchGui` off while a full-screen menu is open.
- Buttons at least ~44 px on a phone.
- **Console/gamepad**: `GuiService.SelectedObject`, `NextSelection*` neighbours, `Selectable`. Test with a controller if the game allows consoles.
- `UserInputService.PreferredInput` (2025) tells you touch / keyboard-mouse / gamepad - use it to show the right hints instead of guessing from TouchEnabled.
- `ContextActionService` for keybinds that also make mobile buttons.

## Animation and juice
- `TweenService` for everything (open/close, pops, slides). Back easing for pop-in, Quad for slides. Cancel the old tween before starting a new one on the same thing.
- Pop on press (scale 0.94 -> 1), hover grow on PC (1.05), a click sound on every button.
- Count numbers up instead of jumping. Big rewards get a big centred announcement.
- `CanvasGroup.GroupTransparency` to fade a whole panel at once (costs memory - don't use everywhere).
- Keep running animations cheap: a slowly turning icon is fine; 50 tweens every frame are not.

## Menus that work
- One menu open at a time. Opening one closes the others.
- Join popups (daily rewards, offline earnings) first, one after another - never stacked.
- Red "!" only when there's something to do inside, and it clears when opened.
- Show prices with the Robux icon, and owned items as "Owned".
- Odds and rewards shown honestly (kids audience + paid random item rules).
- Hide the HUD while a big menu is open; bring it back when it closes.

## HUD layout pattern (simulators)
- Left: menu tiles (Store, Pets, Rebirth, Quests...). Bottom centre: main currency + level bar + boosts. Right: offers. Top centre: event/boss timer with timed features beside it (we pair Lucky Spin and Playtime Reward on either side).
- Top centre is crowded (boss bars, goal bars, level-ups): give each its own slot.
- Phone portrait and landscape need separate layouts - check both.

## Images and icons
- Icons from one pack for a consistent look (ours: Simulator Icon Pack in Workspace - check it first).
- Custom art: draw in PIL / an image editor, upload (we serve the file locally and use the Studio MCP `upload_image`).
- `ScaleType.Fit` for icons, `Tile` + `TileSize` for repeating textures (faint studs), `Slice` for 9-slice panels.
- `ImageRectOffset/Size` for spritesheets and flipbooks.
- Images are moderated - a new upload can show blank for a minute.
- `ViewportFrame` for 3D previews (pets, fighters): one camera, frame with the bounding box, don't spin 30 at once.

## Learned on Build a Nest (2026-10-03)
- Tap/click to world: `InputObject.Position` excludes the top bar - use `Camera:ScreenPointToRay`, not `ViewportPointToRay`, and raycast with an Include list of only tappable things.
- Messages (errors, "code doesn't work") show inside the open menu, not behind it.
- Bounces: run every frame with a soft sine (0.5 - 0.5*cos); abs(sin) on a slow loop looks choppy.
- Under strong Bloom, Neon becomes a white blob that hides nearby text - use plastic + a light near signs.
- Popups/info boxes match the house style and open inside the window they belong to.
- A random-roll shuffle must change something visible every swap (shape, outline colour, a turn), or it looks frozen.

## Performance
- Every visible GuiObject costs a little; thousands of stud frames are fine once, not rebuilt every frame.
- Hidden ScreenGuis (`Enabled = false`) cost almost nothing - prefer that to destroying and rebuilding.
- BillboardGuis in the world: set `MaxDistance`, limit how many exist (damage numbers capped at ~10 live).
- See [[Performance and Optimization]].

## Checklist
- [ ] Looks right on a small phone (landscape + portrait), tablet, 1080p PC, ultrawide.
- [ ] Nothing under Roblox's buttons, joystick or notch.
- [ ] Every menu has an X, opens with a pop, closes cleanly, restores the HUD.
- [ ] Every button: press pop + sound + `Activated`.
- [ ] Matches the game's house style (copy the closest existing menu - Game Dev Playbook).
- [ ] Player-written text filtered.
- [ ] Odds shown for anything random that costs Robux.
- [ ] No overlap at the top centre.

## Mistakes we've made / common mistakes
- New menu with a different look (rounded purple Lucky Spin) - the owner had to ask for the house style. Always copy an existing menu.
- Taps not registering on phones inside scrolling lists and near the joystick.
- Red "!" badges showing when there was nothing to do.
- Popups stacking on join.
- Level-up messages overlapping the Next Goal bar.
- Using `MouseButton1Click` (no gamepad support).

## Sources
- [Roblox docs: UI](https://create.roblox.com/docs/ui)
- [Roblox docs: Positioning and sizing](https://create.roblox.com/docs/ui/position-and-size)
- [Roblox docs: Screen insets / safe areas](https://create.roblox.com/docs/reference/engine/classes/ScreenGui#ScreenInsets)
- [Roblox docs: Cross-platform input](https://create.roblox.com/docs/input)
- [Roblox docs: Tweens](https://create.roblox.com/docs/ui/animation)

## Phone checklist (learned 2026-10-03, Build a Nest)
- Every button through a tap helper (Activated OR quick Down+Up) - ScrollingFrames on touch can swallow Activated.
- Any pixel offset from an edge or centre must be multiplied by the HUD scale.
- Full-screen overlays: ignore the safe area; buttons: stay inside it.
- Big texts: TextScaled + UITextSizeConstraint, width as a % of the screen.
- Don't stack popups at one moment (tutorial end + daily + event message).
