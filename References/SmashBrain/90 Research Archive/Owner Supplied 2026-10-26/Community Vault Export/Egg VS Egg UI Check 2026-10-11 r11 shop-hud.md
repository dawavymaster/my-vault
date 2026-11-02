> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg UI Check 2026-10-11 (r11 shop + HUD)

**0 high, 2 medium, 48 low**

What to fix first (scope: HUD + Shop + Incubator after the r11 shop/HUD rows; iPhone 14 + 1080p only):
- Nothing HIGH. The 2 MED "Text overlaps text" (Coins vs Gems prize preview rows, 1080p) are clipped scroll rows measured past their ScrollingFrame edge - false positive, existed before.
- "Buttons touching" on the left column tiles is on purpose (owner r11: tiles with no gaps). "Inventory" label = 18 px on iPhone 14 (was 16 px before the touch-only widen).
- Rest = the usual LOW 18-21 px labels on phones, unchanged by this pass. (same problem on several devices = one row).

## Devices

- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:106 Shop:88 Incubator:76 / thumbstick zone [49,257 152x95] / jump button [655,242 70x70]
- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / HUD:94 Shop:150 Incubator:130

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | MED | Text overlaps text | `EggWindows.Incubator.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080 | Incubator | over EggWindows.Incubator.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 2 | MED | Text overlaps text | `EggWindows.Shop.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080 | Shop | over EggWindows.Shop.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 3 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.EggOffer.Frame` | hd_1080, iphone_14 | HUD | -2.8 px off |
| 4 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.ImageLabel` | hd_1080, iphone_14 | HUD | -2.2 px off |
| 5 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | hd_1080, iphone_14 | HUD | -2.8 px off (x2) |
| 6 | LOW | Button without outline | `HUD` | hd_1080, iphone_14 | HUD | 6 of 20 painted buttons have no border stroke |
| 7 | LOW | Buttons overlap | `EggHUD.Frame.Left.Emotes` | hd_1080, iphone_14 | HUD | overlaps Store (-1 px) |
| 8 | LOW | Buttons touching | `EggHUD.Frame.Left.Emotes` | hd_1080, iphone_14 | HUD | touches Eggs (0 px) (x2) |
| 9 | LOW | Buttons touching | `EggHUD.Frame.Left.Store` | hd_1080, iphone_14 | HUD | touches Eggs (0 px) (x2) |
| 10 | LOW | Pop not centre-anchored | `HUD` | hd_1080, iphone_14 | HUD | 5 objects with a UIScale and AnchorPoint ~= 0.5,0.5 (Left, Money, Play, Quests, Boosts) |
| 11 | LOW | Almost centred (x) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -5.6 px off |
| 12 | LOW | Almost centred (x) | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | -3.1 px off (x3) |
| 13 | LOW | Buttons overlap | `EggHUD.Frame.Left.Eggs` | iphone_14 | HUD | overlaps EggOffer (-0 px) (x2) |
| 14 | LOW | Buttons overlap | `EggHUD.Frame.Left.Store` | iphone_14 | HUD | overlaps Odds (-0 px) |
| 15 | LOW | Buttons overlap | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | overlaps PlayButton (-3 px) (x3) |
| 16 | LOW | Buttons overlap | `EggHUD.Frame.Quests.TextButton` | hd_1080 | HUD | overlaps TradeTab (-0 px) |
| 17 | LOW | Buttons touching | `EggHUD.Frame.Left.Eggs` | iphone_14 | HUD | touches Odds (0 px) |
| 18 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayButton` | iphone_14 | HUD | touches PlayHead (2 px) |
| 19 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayHead` | iphone_14 | HUD | touches PlayPlus (1 px) |
| 20 | LOW | Buttons touching | `EggHUD.Frame.Quests.TextButton` | iphone_14 | HUD | touches TradeTab (0 px) |
| 21 | LOW | Buttons touching | `EggWindows.Incubator.Header.GemsPlus` | iphone_14 | Incubator | touches Close (1 px) |
| 22 | LOW | Buttons touching | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | touches Close (1 px) |
| 23 | LOW | Outline thickness differs | `HUD` | hd_1080 | HUD | usual 2.0 px; 4 buttons differ: Emotes=3.5, Store=3.5, Eggs=3.5, Invite=3.5 |
| 24 | LOW | Outline thickness differs | `Shop` | hd_1080 | Shop | usual 2.0 px; 1 buttons differ: Eggs=3.5 |
| 25 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Eggs.Label` | iphone_14 | HUD | 18.0 px "Inventory" (re-measured after the touch label widen) |
| 26 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Emotes.TextLabel` | iphone_14 | HUD | 20.0 px "Emotes" |
| 27 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Invite.TextLabel` | iphone_14 | HUD | 20.1 px "Invite" (x3) |
| 28 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_14 | HUD | 20.1 px "4:38" (x2) |
| 29 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.Frame.TextLabel` | iphone_14 | HUD | 20.1 px "ODDS" |
| 30 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | 20.1 px "9" (x2) |
| 31 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Store.Label` | iphone_14 | HUD | 21.0 px "Store" |
| 32 | LOW | Text under 22 px on touch | `EggHUD.Frame.Play.TextButton.TextLabel` | iphone_14 | HUD | 20.0 px "Lv 2 Reward" |
| 33 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Undone" (x2) |
| 34 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | 18.4 px "Duel with a friend" (x9) |
| 35 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Quests" |
| 36 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TradeTab.TextLabel` | iphone_14 | HUD | 21.0 px "Trade" |
| 37 | LOW | Text under 22 px on touch | `EggTopbar.Frame.Gift.Badge.N` | iphone_14 | HUD | 18.0 px "8" |
| 38 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.TextLabel` | iphone_14 | Incubator | 20.0 px "Coins Egg Gacha" (x9) |
| 39 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14 | Incubator | 21.7 px "View All >" |
| 40 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.TextLabel` | iphone_14 | Incubator | 20.0 px "Gems Egg Gacha" (x10) |
| 41 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14 | Incubator | 21.7 px "View All >" |
| 42 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Header.CoinsBar.TextLabel` | iphone_14 | Incubator | 21.7 px "11.2K" |
| 43 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Header.GemsBar.TextLabel` | iphone_14 | Incubator | 21.7 px "21.6K" |
| 44 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Coins.TextLabel` | iphone_14 | Shop | 20.0 px "Coins Egg Gacha" (x9) |
| 45 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14 | Shop | 21.7 px "View All >" |
| 46 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Gems.TextLabel` | iphone_14 | Shop | 20.0 px "Gems Egg Gacha" (x10) |
| 47 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14 | Shop | 21.7 px "View All >" |
| 48 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.Tabs.Store.TextLabel` | iphone_14 | Shop | 19.0 px "Daily Store" |
| 49 | LOW | Text under 22 px on touch | `EggWindows.Shop.Header.CoinsBar.TextLabel` | iphone_14 | Shop | 21.7 px "11.2K" |
| 50 | LOW | Text under 22 px on touch | `EggWindows.Shop.Header.GemsBar.TextLabel` | iphone_14 | Shop | 21.7 px "21.6K" |
