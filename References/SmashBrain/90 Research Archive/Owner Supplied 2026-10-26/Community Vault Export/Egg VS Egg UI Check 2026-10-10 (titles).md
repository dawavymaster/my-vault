> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg UI Check 2026-10-10 (titles)

**0 high, 2 medium, 70 low** (same problem on several devices = one row).

Back to [[Egg VS Egg]]. Follows [[Egg VS Egg UI Check 2026-10-10 (polish)]] and [[UI Check 2026-10-10 (economy)]].

## What changed / what's left
- Fixed (MED -> gone): Eggs KO number (fixed width, 30 px badge on phones), quest names (2 lines, 18.4 px), quest "0/1" and "x200" (unscaled so the phone text floor lifts them), Trade tab (plain font, 21 px), Online "5 min" + reward text (taller cards). iPhone 14: **0 high, 0 medium**.
- The 2 MED left (hd_1080 Shop/Incubator "Coins card text over Gems card text") are false positives: a card sliver inside the Coins ScrollingFrame, which clips it on screen; the checker measures the unclipped text box.
- Not checked: Trade window (needs a live trade), overhead title billboard (BillboardGuis aren't measured; checked by hand: "Veteran" shows over the head in the lobby).

## Devices

- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:106 Codes:11 Daily:45 Eggs:39 Gift:13 GiftBundle:11 Help:14 Incubator:76 Mails:17 Odds:45 Offer:11 Online:52 PickAny:32 Profile:43 SelectMode:41 Settings:21 Shop:88 Trade:7 TradeSign:35 Updates:16 / thumbstick zone [49,315 152x80] / jump button [655,242 70x70]
- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / HUD:147 Codes:9 Daily:53 Eggs:63 Gift:11 GiftBundle:10 Help:21 Incubator:130 Mails:15 Odds:44 Offer:16 Online:53 PickAny:47 Profile:80 SelectMode:39 Settings:20 Shop:150 Trade:6 TradeSign:54 Updates:22

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | MED | Text overlaps text | `EggWindows.Incubator.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080 | Incubator | over EggWindows.Incubator.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 2 | MED | Text overlaps text | `EggWindows.Shop.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080 | Shop | over EggWindows.Shop.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 3 | LOW | Almost centred (x) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | hd_1080, iphone_14 | Updates | 3.2 px off (x5) |
| 4 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.EggOffer.Frame` | hd_1080, iphone_14 | HUD | -2.8 px off |
| 5 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.ImageLabel` | hd_1080, iphone_14 | HUD | -2.2 px off |
| 6 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | hd_1080, iphone_14 | HUD | -2.8 px off (x2) |
| 7 | LOW | Almost centred (y) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | hd_1080, iphone_14 | Updates | 4.0 px off |
| 8 | LOW | Button without outline | `HUD` | hd_1080, iphone_14 | HUD | 6 of 20 painted buttons have no border stroke |
| 9 | LOW | Outline thickness differs | `Eggs` | hd_1080, iphone_14 | Eggs | usual 1.5 px; 1 buttons differ: Eggs=3 |
| 10 | LOW | Pop not centre-anchored | `HUD` | hd_1080, iphone_14 | HUD | 5 objects with a UIScale and AnchorPoint ~= 0.5,0.5 (Left, Money, Play, Quests, Boosts) |
| 11 | LOW | Window opened empty | `EggWindows.Trade` | hd_1080, iphone_14 | Trade | no rows after 0.7 s (may need game state) |
| 12 | LOW | Almost centred (x) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -5.6 px off |
| 13 | LOW | Almost centred (x) | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | -3.1 px off (x3) |
| 14 | LOW | Almost centred (y) | `EggWindows.Daily.Body.List.Frame.TextButton` | iphone_14 | Daily | -4.5 px off |
| 15 | LOW | Almost centred (y) | `EggWindows.Help.Body.List.Frame.OK` | hd_1080 | Help | -2.2 px off |
| 16 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.ImageLabel` | hd_1080 | Profile | -5.5 px off (x2) |
| 17 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | -4.7 px off |
| 18 | LOW | Buttons overlap | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | overlaps PlayButton (-3 px) (x3) |
| 19 | LOW | Buttons overlap | `EggHUD.Frame.Quests.TextButton` | hd_1080 | HUD | overlaps TradeTab (-0 px) |
| 20 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayButton` | iphone_14 | HUD | touches PlayHead (2 px) |
| 21 | LOW | Buttons touching | `EggHUD.Frame.Play.PlayHead` | iphone_14 | HUD | touches PlayPlus (1 px) |
| 22 | LOW | Buttons touching | `EggHUD.Frame.Quests.TextButton` | iphone_14 | HUD | touches TradeTab (0 px) |
| 23 | LOW | Buttons touching | `EggWindows.Incubator.Header.GemsPlus` | iphone_14 | Incubator | touches Close (1 px) |
| 24 | LOW | Buttons touching | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.TextButton` | hd_1080 | Profile | touches TextButton (0 px) |
| 25 | LOW | Buttons touching | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | touches Close (1 px) |
| 26 | LOW | Outline thickness differs | `Daily` | hd_1080 | Daily | usual 2.0 px; 2 buttons differ: TextButton=3.5, TextButton=3.5 |
| 27 | LOW | Outline thickness differs | `HUD` | hd_1080 | HUD | usual 2.0 px; 6 buttons differ: Emotes=3.5, Store=3.5, Eggs=3.5, Invite=3.5, TextButton=3.5, TextButton=3.5 |
| 28 | LOW | Outline thickness differs | `Profile` | hd_1080 | Profile | usual 2.0 px; 1 buttons differ: TextButton=3.5 |
| 29 | LOW | Outline thickness differs | `SelectMode` | hd_1080 | SelectMode | usual 2.0 px; 2 buttons differ: Mode1v1=3.5, Mode2v2=3.5 |
| 30 | LOW | Outline thickness differs | `Shop` | hd_1080 | Shop | usual 2.0 px; 1 buttons differ: Eggs=3.5 |
| 31 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Emotes.TextLabel` | iphone_14 | HUD | 20.0 px "Emotes" |
| 32 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Invite.TextLabel` | iphone_14 | HUD | 20.1 px "✉️" (x3) |
| 33 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_14 | HUD | 20.1 px "7:13" (x2) |
| 34 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.Frame.TextLabel` | iphone_14 | HUD | 20.1 px "ODDS" |
| 35 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | 20.1 px "9" (x2) |
| 36 | LOW | Text under 22 px on touch | `EggHUD.Frame.Play.TextButton.TextLabel` | iphone_14 | HUD | 20.0 px "Lv 2 Reward" |
| 37 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Undone" (x2) |
| 38 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | 18.4 px "Duel with a friend" (x9) |
| 39 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TextButton.TextLabel` | iphone_14 | HUD | 21.0 px "Quests" |
| 40 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.TradeTab.TextLabel` | iphone_14 | HUD | 21.0 px "Trade" |
| 41 | LOW | Text under 22 px on touch | `EggTopbar.Frame.Gift.Badge.N` | iphone_14 | HUD | 18.0 px "7" |
| 42 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14 | Daily | 21.8 px "Receive" |
| 43 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Daily | 21.0 px "400 Coins" (x3) |
| 44 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.KO.N` | iphone_14 | Eggs | 21.8 px "3" |
| 45 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Eggs | 21.8 px "x4" (x2) |
| 46 | LOW | Text under 22 px on touch | `EggWindows.Help.Body.List.TextButton.TextLabel` | iphone_14 | Help | 22.0 px "Rarer eggs are just harder to " (x2) |
| 47 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.TextLabel` | iphone_14 | Incubator | 20.0 px "Coins Egg Gacha" (x9) |
| 48 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14 | Incubator | 21.7 px "View All >" |
| 49 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.TextLabel` | iphone_14 | Incubator | 20.0 px "Gems Egg Gacha" (x10) |
| 50 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14 | Incubator | 21.7 px "View All >" |
| 51 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Header.CoinsBar.TextLabel` | iphone_14 | Incubator | 21.7 px "11.1K" |
| 52 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Header.GemsBar.TextLabel` | iphone_14 | Incubator | 21.7 px "1.5K" |
| 53 | LOW | Text under 22 px on touch | `EggWindows.Mails.Body.List.TextButton.TextButton.TextLabel` | iphone_14 | Mails | 21.8 px "Send" |
| 54 | LOW | Text under 22 px on touch | `EggWindows.Mails.Body.List.TextButton.TextLabel` | iphone_14 | Mails | 21.8 px "Admin: mail everyone" |
| 55 | LOW | Text under 22 px on touch | `EggWindows.Odds.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Odds | 21.8 px "8.33%" (x7) |
| 56 | LOW | Text under 22 px on touch | `EggWindows.Odds.Body.List.TextLabel` | iphone_14 | Odds | 21.8 px "You get 1 of these Epic eggs. " |
| 57 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14 | Online | 21.6 px "Claim!" (x6) |
| 58 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Online | 21.6 px "5 min" (x6) |
| 59 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.TextLabel` | iphone_14 | Online | 21.6 px "Played today: 58:49 / 1:00:00" |
| 60 | LOW | Text under 22 px on touch | `EggWindows.PickAny.Body.List.Frame.TextButton.TextLabel` | iphone_14 | PickAny | 21.8 px "x2" (x4) |

Not shown: Text under 22 px on touch +12
