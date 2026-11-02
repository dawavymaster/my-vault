> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg UI Check 2026-10-10 (polish)

**0 high, 7 medium, 61 low** (same problem on several devices = one row).

## What to fix first (UI polish agent)
- Done this pass: every button with a press/hover UIScale is now AnchorPoint 0.5,0.5 from creation (0 left on HUD + all windows); window titles re-centred (2 px); toasts / window messages / trade pop-up / party invite / "+coins" now use U.pop.
- MED, not mine: Shop/Incubator Coins vs Gems gacha card labels overlap on 1080 (EggShop); Online "5 min" labels cut off + 17 px reward text (EggShop/EggMoney?); Eggs KO badge "3" cut off (EggCosmetics koBadge, 10 px wide on phones).
- MED: Quests rows + Trade tab text 14 px on iPhone 14 (HUD quests UIScale) - next pass.
- False positives: "Pop not centre-anchored" on HUD holders (Left/Money/Play/Quests) = HUD-size UIScales, never animated. Trade window "opened empty" needs a live trade.

## Devices

- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:106 Codes:11 Daily:45 Eggs:39 Gift:13 GiftBundle:11 Help:14 Incubator:76 Mails:17 Odds:43 Offer:11 Online:60 PickAny:32 Profile:40 SelectMode:41 Settings:21 Shop:88 Trade:7 TradeSign:35 Updates:16 / thumbstick zone [49,315 152x80] / jump button [655,242 70x70]
- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / HUD:93 Codes:9 Daily:53 Eggs:58 Gift:11 GiftBundle:10 Help:21 Incubator:130 Mails:15 Odds:42 Offer:16 Online:53 PickAny:47 Profile:76 SelectMode:39 Settings:20 Shop:150 Trade:6 TradeSign:54 Updates:22

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | MED | Text cut off | `EggWindows.Eggs.Body.List.Frame.TextButton.KO.N` | iphone_14 | Eggs | "3" doesn't fit 10x17 |
| 2 | MED | Text cut off | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Online | "5 min" doesn't fit 98x20 (x6) |
| 3 | MED | Text overlaps text | `EggWindows.Incubator.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080 | Incubator | over EggWindows.Incubator.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 4 | MED | Text overlaps text | `EggWindows.Shop.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080 | Shop | over EggWindows.Shop.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 5 | MED | Text too small to read | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | 14.0 px "Duel with a friend" (x9) |
| 6 | MED | Text too small to read | `EggHUD.Frame.Quests.TradeTab.TextLabel` | iphone_14 | HUD | 14.0 px "Trade" |
| 7 | MED | Text too small to read | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Online | 17.0 px "60 Coins + x2 EXP 15 min" |
| 8 | LOW | Almost centred (x) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | hd_1080, iphone_14 | Updates | 3.2 px off (x5) |
| 9 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.EggOffer.Frame` | hd_1080, iphone_14 | HUD | -2.8 px off |
| 10 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.ImageLabel` | hd_1080, iphone_14 | HUD | -2.2 px off |
| 11 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | hd_1080, iphone_14 | HUD | -2.8 px off (x2) |
| 12 | LOW | Almost centred (y) | `EggWindows.Codes.Header.Title` | hd_1080, iphone_14 | Codes | 1.6 px off |
| 13 | LOW | Button without outline | `HUD` | hd_1080, iphone_14 | HUD | 6 of 20 painted buttons have no border stroke |
| 14 | LOW | Outline thickness differs | `Eggs` | hd_1080, iphone_14 | Eggs | usual 1.5 px; 1 buttons differ: Eggs=3 |
| 15 | LOW | Window opened empty | `EggWindows.Trade` | hd_1080, iphone_14 | Trade | no rows after 0.7 s (may need game state) |
| 16 | LOW | Almost centred (x) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -5.6 px off |
| 17 | LOW | Almost centred (x) | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | -3.1 px off (x3) |
| 18 | LOW | Almost centred (y) | `EggWindows.Daily.Body.List.Frame.TextButton` | iphone_14 | Daily | -4.5 px off |
| 19 | LOW | Almost centred (y) | `EggWindows.Eggs.Header.Title` | iphone_14 | Eggs | 1.6 px off |
| 20 | LOW | Almost centred (y) | `EggWindows.Gift.Header.Title` | iphone_14 | Gift | 1.6 px off |
| 21 | LOW | Almost centred (y) | `EggWindows.GiftBundle.Header.Title` | iphone_14 | GiftBundle | 1.6 px off |
| 22 | LOW | Almost centred (y) | `EggWindows.Help.Body.List.Frame.OK` | hd_1080 | Help | -2.2 px off |
| 23 | LOW | Almost centred (y) | `EggWindows.Help.Header.Title` | iphone_14 | Help | 1.6 px off |
| 24 | LOW | Almost centred (y) | `EggWindows.Mails.Header.Title` | iphone_14 | Mails | 1.6 px off |
| 25 | LOW | Almost centred (y) | `EggWindows.Odds.Header.Title` | iphone_14 | Odds | 1.6 px off |
| 26 | LOW | Almost centred (y) | `EggWindows.Offer.Header.Title` | iphone_14 | Offer | 1.6 px off |
| 27 | LOW | Almost centred (y) | `EggWindows.PickAny.Header.Title` | iphone_14 | PickAny | 1.6 px off |
| 28 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.ImageLabel` | hd_1080 | Profile | -5.5 px off (x2) |
| 29 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | -4.7 px off |
| 30 | LOW | Almost centred (y) | `EggWindows.Settings.Header.Title` | iphone_14 | Settings | 1.6 px off |
| 31 | LOW | Almost centred (y) | `EggWindows.TradeSign.Header.Title` | iphone_14 | TradeSign | 1.6 px off |
| 32 | LOW | Almost centred (y) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | hd_1080 | Updates | 5.5 px off |
| 33 | LOW | Almost centred (y) | `EggWindows.Updates.Header.Title` | iphone_14 | Updates | 1.6 px off |
| 34 | LOW | Buttons overlap | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | overlaps PlayButton (-3 px) (x3) |
| 35 | LOW | Buttons overlap | `EggHUD.Frame.Quests.TextButton` | hd_1080 | HUD | overlaps TradeTab (-0 px) |
| 36 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayButton` | iphone_14 | HUD | touches PlayHead (2 px) |
| 37 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayHead` | iphone_14 | HUD | touches PlayPlus (1 px) |
| 38 | LOW | Buttons touching | `EggHUD.Frame.Quests.Frame.Frame.TextButton` | iphone_14 | HUD | touches TextButton (1 px) (x2) |
| 39 | LOW | Buttons touching | `EggHUD.Frame.Quests.TextButton` | iphone_14 | HUD | touches TradeTab (0 px) |
| 40 | LOW | Buttons touching | `EggWindows.Incubator.Header.GemsPlus` | iphone_14 | Incubator | touches Close (1 px) |
| 41 | LOW | Buttons touching | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | touches Close (1 px) |
| 42 | LOW | Outline thickness differs | `Daily` | hd_1080 | Daily | usual 2.0 px; 2 buttons differ: TextButton=3.5, TextButton=3.5 |
| 43 | LOW | Outline thickness differs | `HUD` | hd_1080 | HUD | usual 2.0 px; 4 buttons differ: Emotes=3.5, Store=3.5, Eggs=3.5, Invite=3.5 |
| 44 | LOW | Outline thickness differs | `Profile` | hd_1080 | Profile | usual 2.0 px; 1 buttons differ: TextButton=3.5 |
| 45 | LOW | Outline thickness differs | `SelectMode` | hd_1080 | SelectMode | usual 2.0 px; 2 buttons differ: Mode1v1=3.5, Mode2v2=3.5 |
| 46 | LOW | Outline thickness differs | `Shop` | hd_1080 | Shop | usual 2.0 px; 1 buttons differ: Eggs=3.5 |
| 47 | LOW | Pop not centre-anchored | `HUD` | iphone_14 | HUD | holders only after fix (Left, Money, Play, Quests: HUD-scale UIScales, never animated); 0 buttons left (re-check after U.press/popFx eager centring) |
| 48 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Emotes.TextLabel` | iphone_14 | HUD | 20.0 px "Emotes" |
| 49 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Invite.TextLabel` | iphone_14 | HUD | 20.1 px "✉️" (x3) |
| 50 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_14 | HUD | 20.1 px "8:21" (x2) |
| 51 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.Frame.TextLabel` | iphone_14 | HUD | 20.1 px "ODDS" |
| 52 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | 20.1 px "9" (x2) |
| 53 | LOW | Text under 22 px on touch | `EggHUD.Frame.Play.TextButton.TextLabel` | iphone_14 | HUD | 20.0 px "Lv 2 Reward" |
| 54 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Undone" (x3) |
| 55 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Quests" |
| 56 | LOW | Text under 22 px on touch | `EggTopbar.Frame.Gift.Badge.N` | iphone_14 | HUD | 18.0 px "4" |
| 57 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14 | Daily | 21.8 px "Receive" |
| 58 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Daily | 21.0 px "400 Coins" (x3) |
| 59 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.KO.N` | iphone_14 | Eggs | 21.8 px "3" |
| 60 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Eggs | 21.8 px "x3" (x2) |

Not shown: Text under 22 px on touch +8
