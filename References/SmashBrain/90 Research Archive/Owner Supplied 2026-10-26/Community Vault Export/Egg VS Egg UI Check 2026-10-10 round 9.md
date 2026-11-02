> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg UI Check 2026-10-10 round 9

**0 high, 2 medium, 61 low** (same problem on several devices = one row).

## What to fix first
- Nothing HIGH. The 2 MED "Text overlaps text" rows (Shop / Incubator gacha rows) are false positives: the Coins row's names past x=940 are clipped by its ScrollingFrame (they only overlap the Gems row in raw rects).
- iPad / hd_1080 LOW lists were not kept in full (36 / 18 LOW, same kinds as iPhone 14: text 20-22 px on touch, almost-centred).
- Short window (round 9 #3): checked by resizing the play window to 1914x642 - left column 53-437, coins start at 460 (no overlap).

## Devices

- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:106 Codes:11 Daily:45 Eggs:39 Gift:13 GiftBundle:11 Help:14 Incubator:76 Mails:17 Odds:45 Offer:11 Online:52 PickAny:32 Profile:43 SelectMode:41 Settings:21 Shop:88 Trade:7 TradeSign:35 Updates:16 / thumbstick zone [49,315 152x80] / jump button [655,242 70x70]
- **ipad_9th_generation**: ipad_9th_generation | viewport 1080x810 | touch true | full [0,-58 1080x810] | safe [0,-58 1080x810] | core [0,0 1080x752] | topbar free x 208-1080 | zones 2 / HUD:103 Codes:10 Daily:53 Eggs:65 Gift:12 GiftBundle:11 Help:19 Incubator:136 Mails:16 Odds:45 Offer:17 Online:60 PickAny:48 Profile:81 SelectMode:40 Settings:21 Shop:162 Trade:6 TradeSign:55 Updates:23 / thumbstick zone [24,413 295x295] / jump button [910,542 120x120]
- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / HUD:147 Codes:9 Daily:53 Eggs:64 Gift:11 GiftBundle:10 Help:21 Incubator:130 Mails:15 Odds:44 Offer:16 Online:53 PickAny:47 Profile:80 SelectMode:39 Settings:20 Shop:150 Trade:6 TradeSign:54 Updates:22

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | MED | Text overlaps text | `EggWindows.Incubator.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080, ipad_9th_generation | Incubator | over EggWindows.Incubator.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 2 | MED | Text overlaps text | `EggWindows.Shop.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080, ipad_9th_generation | Shop | over EggWindows.Shop.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 3 | LOW | Almost centred (x) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -5.6 px off |
| 4 | LOW | Almost centred (x) | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | -3.1 px off (x3) |
| 5 | LOW | Almost centred (x) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | iphone_14 | Updates | 3.2 px off (x5) |
| 6 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.EggOffer.Frame` | iphone_14 | HUD | -2.8 px off |
| 7 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.ImageLabel` | iphone_14 | HUD | -2.2 px off |
| 8 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -2.8 px off (x2) |
| 9 | LOW | Almost centred (y) | `EggWindows.Daily.Body.List.Frame.TextButton` | iphone_14 | Daily | -4.5 px off |
| 10 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | -4.7 px off |
| 11 | LOW | Almost centred (y) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | iphone_14 | Updates | 4.0 px off |
| 12 | LOW | Button without outline | `HUD` | iphone_14 | HUD | 6 of 20 painted buttons have no border stroke |
| 13 | LOW | Buttons overlap | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | overlaps PlayButton (-3 px) (x3) |
| 14 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayButton` | iphone_14 | HUD | touches PlayHead (2 px) |
| 15 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayHead` | iphone_14 | HUD | touches PlayPlus (1 px) |
| 16 | LOW | Buttons touching | `EggHUD.Frame.Quests.TextButton` | iphone_14 | HUD | touches TradeTab (0 px) |
| 17 | LOW | Buttons touching | `EggWindows.Incubator.Header.GemsPlus` | iphone_14 | Incubator | touches Close (1 px) |
| 18 | LOW | Buttons touching | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | touches Close (1 px) |
| 19 | LOW | Outline thickness differs | `Eggs` | iphone_14 | Eggs | usual 1.5 px; 1 buttons differ: Eggs=3 |
| 20 | LOW | Pop not centre-anchored | `HUD` | iphone_14 | HUD | 5 objects with a UIScale and AnchorPoint ~= 0.5,0.5 (Left, Money, Play, Quests, Boosts) |
| 21 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Emotes.TextLabel` | iphone_14 | HUD | 20.0 px "Emotes" |
| 22 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Invite.TextLabel` | iphone_14 | HUD | 20.1 px "envelope" (x3) |
| 23 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_14 | HUD | 20.1 px "6:03" (x2) |
| 24 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.Frame.TextLabel` | iphone_14 | HUD | 20.1 px "ODDS" |
| 25 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | 20.1 px "9" (x2) |
| 26 | LOW | Text under 22 px on touch | `EggHUD.Frame.Play.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Lv 2 Reward" |
| 27 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Undone" (x2) |
| 28 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | 18.4 px "Duel with a friend" (x9) |
| 29 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Quests" |
| 30 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TradeTab.TextLabel` | iphone_14 | HUD | 21.0 px "Trade" |
| 31 | LOW | Text under 22 px on touch | `EggTopbar.Frame.Gift.Badge.N` | iphone_14 | HUD | 18.0 px "8" |
| 32 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14 | Daily | 21.8 px "Receive" |
| 33 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Daily | 21.0 px "400 Coins" (x3) |
| 34 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.KO.N` | iphone_14 | Eggs | 21.8 px "3" |
| 35 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Eggs | 21.8 px "x4" (x2) |
| 36 | LOW | Text under 22 px on touch | `EggWindows.Help.Body.List.TextButton.TextLabel` | iphone_14 | Help | 22.0 px "Rarer eggs are just harder to " (x2) |
| 37 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.TextLabel` | iphone_14 | Incubator | 20.0 px "Coins Egg Gacha" (x9) |
| 38 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14 | Incubator | 21.7 px "View All >" |
| 39 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.TextLabel` | iphone_14 | Incubator | 20.0 px "Gems Egg Gacha" (x10) |
| 40 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14 | Incubator | 21.7 px "View All >" |
| 41 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Header.CoinsBar.TextLabel` | iphone_14 | Incubator | 21.7 px "11.2K" |
| 42 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Header.GemsBar.TextLabel` | iphone_14 | Incubator | 21.7 px "21.6K" |
| 43 | LOW | Text under 22 px on touch | `EggWindows.Mails.Body.List.TextButton.TextButton.TextLabel` | iphone_14 | Mails | 21.8 px "Send" |
| 44 | LOW | Text under 22 px on touch | `EggWindows.Mails.Body.List.TextButton.TextLabel` | iphone_14 | Mails | 21.8 px "Admin: mail everyone" |
| 45 | LOW | Text under 22 px on touch | `EggWindows.Odds.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Odds | 21.8 px "8.33%" (x7) |
| 46 | LOW | Text under 22 px on touch | `EggWindows.Odds.Body.List.TextLabel` | iphone_14 | Odds | 21.8 px "You get 1 of these Epic eggs. " |
| 47 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14 | Online | 21.6 px "Claim!" (x6) |
| 48 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Online | 21.6 px "5 min" (x6) |
| 49 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.TextLabel` | iphone_14 | Online | 21.6 px "Played today: 1:00:00 / 1:00:0" |
| 50 | LOW | Text under 22 px on touch | `EggWindows.PickAny.Body.List.Frame.TextButton.TextLabel` | iphone_14 | PickAny | 21.8 px "x8" (x4) |
| 51 | LOW | Text under 22 px on touch | `EggWindows.Profile.Body.List.Frame.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | 21.0 px "Wins" (x3) |
| 52 | LOW | Text under 22 px on touch | `EggWindows.Profile.Body.List.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | 21.0 px "Level-Up Rewards" |
| 53 | LOW | Text under 22 px on touch | `EggWindows.Profile.Body.List.Frame.Frame.TextButton.TextLabel` | iphone_14 | Profile | 21.6 px "Profile" (x3) |
| 54 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Coins.TextLabel` | iphone_14 | Shop | 20.0 px "Coins Egg Gacha" (x9) |
| 55 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14 | Shop | 21.7 px "View All >" |
| 56 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Gems.TextLabel` | iphone_14 | Shop | 20.0 px "Gems Egg Gacha" (x10) |
| 57 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14 | Shop | 21.7 px "View All >" |
| 58 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.Tabs.Store.TextLabel` | iphone_14 | Shop | 19.0 px "Daily Store" |
| 59 | LOW | Text under 22 px on touch | `EggWindows.Shop.Header.CoinsBar.TextLabel` | iphone_14 | Shop | 21.7 px "11.2K" |
| 60 | LOW | Text under 22 px on touch | `EggWindows.Shop.Header.GemsBar.TextLabel` | iphone_14 | Shop | 21.7 px "21.6K" |

Not shown: Text under 22 px on touch +2, Window opened empty +1
