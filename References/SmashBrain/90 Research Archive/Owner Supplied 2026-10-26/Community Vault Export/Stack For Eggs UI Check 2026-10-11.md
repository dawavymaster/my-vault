> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Stack For Eggs UI Check 2026-10-11

## What to fix first (UI agent, after the HUD+Windows copy fix)
- 0 HIGH left after the run (the iPad "InvitePlus in thumbstick zone" was fixed right after the scan: the thumbstick fit now starts right of the Friend Boost "+").
- MED "text too small" on phones = 14-17 px labels (offer, tile labels, wheel "%"): the ref is just as small; bump only if kids can't read them in a real-phone test.
- Wheel "text overlaps text" / Index list-vs-footer overlap = false positives (rotated labels' bounding boxes; list content clipped by its ScrollingFrame).
- LOW rows (not listed per device) were mostly "pop not centre-anchored" on buttons inside layouts and 2-6 px "almost centred" icons.
- Screens checked against `Reference Images/Throw an Egg/hd/` + `owner/shop_window.webp`: HUD, Shop, Wheel, Rebirth, Index, Pets, Weights match the ref layouts.

**1 high, 17 medium, 0 low** (same problem on several devices = one row).

## Devices

- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:72 Shop:53 Weights:46 Speed:23 Trails:38 Rebirth:40 Wheel:204 Index:56 Gifts:52 Eggs:14 Pets:19 Reward:14 Settings:23 Daily:41 Updates:14 / thumbstick zone [54,205 225x203] / jump button [655,242 70x70]
- **iphone_16_pro_max**: iphone_16_pro_max | viewport 832x440 | touch true | full [-62,-58 956x440] | safe [0,-58 832x440] | core [0,0 832x382] | topbar free x 208-832 | zones 2 / HUD:72 Shop:52 Weights:46 Speed:23 Trails:38 Rebirth:40 Wheel:204 Index:59 Gifts:52 Eggs:14 Pets:19 Reward:14 Settings:23 Daily:41 Updates:14 / thumbstick zone [73,224 236x234] / jump button [737,292 70x70]
- **ipad_9th_generation**: ipad_9th_generation | viewport 1080x810 | touch true | full [0,-58 1080x810] | safe [0,-58 1080x810] | core [0,0 1080x752] | topbar free x 208-1080 | zones 2 / HUD:72 Shop:89 Weights:42 Speed:23 Trails:35 Rebirth:52 Wheel:228 Index:68 Gifts:48 Eggs:14 Pets:19 Reward:21 Settings:23 Daily:48 Updates:14 / thumbstick zone [31,413 387x471] / jump button [910,542 120x120]
- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / HUD:66 Shop:97 Weights:41 Speed:22 Trails:34 Rebirth:51 Wheel:227 Index:60 Gifts:46 Eggs:12 Pets:16 Reward:20 Settings:22 Daily:47 Updates:13

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | HIGH | In thumbstick zone | `StackHUD.Frame.Money.Frame.InvitePlus` | ipad_9th_generation | HUD | [15,718 21x21] overlaps 142 px^2 (FIXED after this scan: thumbstick fit now starts right of InvitePlus) |
| 2 | MED | Text overlaps text | `StackWindows.Wheel.Body.List.Frame.CanvasGroup.Frame.TextLabel` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | Wheel | over StackWindows.Wheel.Body.List.Frame.CanvasGroup.Frame.TextLabel (x2) |
| 3 | MED | Outside safe area (notch) | `StackTopbar.Frame.Daily.Badge` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | [304,-60 20x20] |
| 4 | MED | Outside safe area (notch) | `StackWindows.Gifts.Below` | iphone_14, iphone_16_pro_max | Gifts | [43,323 663x25] |
| 5 | MED | Outside safe area (notch) | `StackWindows.Index.TextButton` | iphone_14, iphone_16_pro_max | Index | [302,324 272x47] |
| 6 | MED | Text too small to read | `StackHUD.Frame.Right.StarterPack.Frame.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 14.2 px "99" |
| 7 | MED | Text too small to read | `StackHUD.Frame.Right.StarterPack.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 16.0 px "PRO PACK" (x2) |
| 8 | MED | Text too small to read | `StackHUD.Frame.Right.Wheel.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 14.2 px "Spin (1)" |
| 9 | MED | Text too small to read | `StackWindows.Eggs.Body.List.Frame.TextLabel` | iphone_14, iphone_16_pro_max | Eggs | 16.7 px "No eggs yet - go Stack!" |
| 10 | MED | Text too small to read | `StackWindows.Pets.Body.List.Frame.TextLabel` | iphone_14, iphone_16_pro_max | Pets | 16.7 px "Hatch eggs to get pets!" |
| 11 | MED | Outside safe area (notch) | `StackWindows.Pets.TextButton` | iphone_16_pro_max | Pets | [601,348 157x38] |
| 12 | MED | Text overlaps text | `StackWindows.Index.Body.List.Frame.Frame.TextLabel` | iphone_16_pro_max | Index | over StackWindows.Index.Body.Frame.TextLabel (x3) |
| 13 | MED | Text too small to read | `StackHUD.Frame.Left.Tiles.Rebirth.Label` | iphone_14 | HUD | 16.0 px "Rebirth" |
| 14 | MED | Text too small to read | `StackHUD.Frame.Money.Frame.InvitePlus.TextLabel` | iphone_14 | HUD | 16.7 px "+" |
| 15 | MED | Text too small to read | `StackHUD.Frame.Money.Frame.TextLabel` | iphone_14 | HUD | 16.0 px "Friend Boost +0%" |
| 16 | MED | Text too small to read | `StackWindows.Daily.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Daily | 16.0 px "$500 + 5 min of cash" |
| 17 | MED | Text too small to read | `StackWindows.Shop.Body.List.ServerLuck.TextLabel` | iphone_14 | Shop | 17.0 px "INCREASED CHANCE OF RARER EGGS" |
| 18 | MED | Text too small to read | `StackWindows.Wheel.Body.List.Frame.CanvasGroup.Frame.TextLabel` | iphone_14 | Wheel | 17.8 px "(19%)" (x4) |
