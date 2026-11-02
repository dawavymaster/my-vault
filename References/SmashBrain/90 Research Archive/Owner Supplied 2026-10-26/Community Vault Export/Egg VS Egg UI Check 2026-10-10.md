> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg UI Check 2026-10-10

First run of the `roblox-ui-checker` skill (read-only playtest; no game script or setting was changed). Back to [[Egg VS Egg]].

**Status: iPhone 14 done; iPhone 16 Pro Max, iPad and 1080p PC still to run.** Halfway through the sweep, Studio's renderer froze (panels paint white, `screen_capture` times out, the play camera reports a 1x1 screen, tweens and the loading screen stop). Measurements in that state would all be wrong, so the scan now refuses to run until Studio renders again. **Restart Studio**, then ask Claude to "re-run the Egg VS Egg UI check" for the other 3 devices. The device emulator was reset to hd_1080.

Caveat on text sizes: this iPhone 14 run used the first scanner version, which could halve the size of *wrapped, auto-scaled* labels (spot-checked: "Store" is really 16 px, "Invite" 14 px - both are corrected below). Plain TextSize labels are exact. The re-run will give exact numbers for all.

## Fix first
1. **Daily Quests panel on the HUD (phones):** the Undone / Claimed buttons are 37x20 px and the quest text is 6-13 px - unreadable and hard to hit. It is the busiest spot on the iPhone 14 HUD (right side, under the top bar). Give the buttons the shared tap pad (see Lessons: `tapConnect` pads only grow buttons drawn under 44 px when they use `U.tapConnect`) and scale this panel like the windows, not with the HUD.
2. **List rows in Odds / TradeSign (97-113 x 25 px) and the Settings slider bar (211x14) are under the 44 px thumb size.** Make the rows >= 44 px tall or route them through `U.tapConnect` so they get pads.
3. **Small HUD labels on the left column:** "Free Egg +1" 8 px, egg-offer timer 7 px, "R$ 45" 9 px, "Trade" tab 6 px, "2V2" 12.5 px, "Emotes" 11 px. The left column is scaled to 0.41 on iPhone 14; design these at >= 30 px or scale the column less.
4. **Shop / gacha cards (Shop + Incubator):** card titles 10 px, odds 16 px, tab names 8-12 px ("Featured", "Events", "Cracks", "Passes"). Same cause: window Fit ~0.75 x small TextSize.
5. **Emotes overlaps Eggs (5 px) and Invite (15 px)** in the left column; the Shop / Incubator gem "+" overlaps the Close X by 9 px.
6. **Gift window has a 519x5 px painted button** (a separator made of a TextButton?) - looks like a stray element.
7. Good news: nothing sits under Roblox's top-bar buttons, nothing is off screen, and no HUD button is in the thumbstick zone or on the jump button on iPhone 14.

By design / ignore: "Pop not centre-anchored" - `U.tile` re-anchors buttons to 0.5 on first touch (popFx). Window titles 1.6 px off centre (y) - 1.6 px is within rounding of the 1.5 px rule. PickAny / Trade open empty outside a match / trade.

**21 high, 22 medium, 14 low** (same problem on several devices = one row).

## Devices

- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:104 Codes:11 Daily:45 Eggs:49 Gift:19 Gifts:10 Incubator:82 Mails:18 Odds:44 Offer:12 Online:61 PickAny:33 Profile:41 Settings:20 Shop:98 Trade:8 TradeSign:36 Updates:16 / thumbstick zone [49,239 152x169] / jump button [655,242 70x70]

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | HIGH | Tap target too small | `EggHUD.Frame.Quests.Frame.Frame.TextButton` | iphone_14 | HUD | 37x20 px (need 44) - Undone/Claimed buttons in the Daily Quests panel (x4) |
| 2 | HIGH | Tap target too small | `EggWindows.Gift.Body.List.TextButton` | iphone_14 | Gift | 519x5 px (need 44) - a 5 px tall painted button |
| 3 | HIGH | Tap target too small | `EggWindows.Odds.Body.List.Frame.TextButton` | iphone_14 | Odds | 97x25 px (need 44) (x5) |
| 4 | HIGH | Tap target too small | `EggWindows.Settings.Body.List.TextButton.TextButton` | iphone_14 | Settings | 211x14 px (need 44) - slider/toggle bar |
| 5 | HIGH | Tap target too small | `EggWindows.TradeSign.Body.List.Frame.TextButton` | iphone_14 | TradeSign | 113x25 px (need 44) (x5) |
| 6 | HIGH | Text too small to read | `EggHUD.Frame.Left.Emotes.TextLabel` | iphone_14 | HUD | 11.0 px "Emotes" |
| 7 | HIGH | Text too small to read | `EggHUD.Frame.Left.Invite.TextLabel` | iphone_14 | HUD | 8.2 px "Free Egg +1" |
| 8 | HIGH | Text too small to read | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_14 | HUD | 7.4 px "1:37:49", 9.0 px "R$ 45" |
| 9 | HIGH | Text too small to read | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | 6.0 px "Random Epic Egg" (x3) |
| 10 | HIGH | Text too small to read | `EggHUD.Frame.Play.TwoVTwo.TextLabel` | iphone_14 | HUD | 12.5 px "2V2" |
| 11 | HIGH | Text too small to read | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | iphone_14 | HUD | 5.5-13 px quest rows "Win 3 matches" / "x250" / "0/3" (x12) |
| 12 | HIGH | Text too small to read | `EggHUD.Frame.Quests.Frame.Timer` | iphone_14 | HUD | 6.5 px "Daily Quests (1:37:50)" |
| 13 | HIGH | Text too small to read | `EggHUD.Frame.Quests.TradeTab.TextLabel` | iphone_14 | HUD | 6.0 px "Trade" |
| 14 | HIGH | Text too small to read | `EggWindows.Daily.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Daily | 10.5 px "Night Owl Egg" |
| 15 | HIGH | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Coins.TextLabel` | iphone_14 | Incubator | same gacha cards as Shop: 10 px titles, 16 px odds (x13) |
| 16 | HIGH | Text too small to read | `EggWindows.Odds.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Odds | 11.0 px egg names "Robot Egg" (x5) |
| 17 | HIGH | Text too small to read | `EggWindows.PickAny.Body.List.Frame.TextButton.TextLabel` | iphone_14 | PickAny | 10.5-11 px egg names (x3) |
| 18 | HIGH | Text too small to read | `EggWindows.Profile.Body.List.Frame.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | 10.5 px "Online Win Rate" |
| 19 | HIGH | Text too small to read | `EggWindows.Shop.Body.List.Frame.Coins.TextLabel` | iphone_14 | Shop | 10 px "Coins Egg Gacha", 13.7 px "Luck x2"; 16 px odds rows (x13) |
| 20 | HIGH | Text too small to read | `EggWindows.Shop.Body.Tabs.Featured.TextLabel` | iphone_14 | Shop | 8.0-12 px tab names "Featured" "Events" "Cracks" "Passes" "Daily Store" (x5) |
| 21 | HIGH | Text too small to read | `EggWindows.Updates.Body.List.TextButton.TextLabel` | iphone_14 | Updates | 11.5 px update notes |
| 22 | MED | Buttons overlap | `EggHUD.Frame.Left.Emotes` | iphone_14 | HUD | overlaps Eggs (-5 px) and Invite (-15 px) |
| 23 | MED | Buttons overlap | `EggWindows.Incubator.Header.GemsPlus` | iphone_14 | Incubator | overlaps Close (-9 px) |
| 24 | MED | Buttons overlap | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | overlaps Close (-9 px) |
| 25 | MED | Tap target too small | `EggHUD.Frame.Left.Emotes` | iphone_14 | HUD | 67x43 px (need 44) |
| 26 | MED | Tap target too small | `EggHUD.Frame.Left.Invite` | iphone_14 | HUD | 67x43 px (need 44) |
| 27 | MED | Tap target too small | `EggHUD.Frame.Money.Frame.ImageButton` | iphone_14 | HUD | 43x43 px (need 44) |
| 28 | MED | Tap target too small | `EggHUD.Frame.Play.PlayButton` | iphone_14 | HUD | 153x43 px (need 44) |
| 29 | MED | Tap target too small | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | 139x43 px (need 44) |
| 30 | MED | Tap target too small | `EggHUD.Frame.Play.TwoVTwo` | iphone_14 | HUD | 69x43 px (need 44) |
| 31 | MED | Tap target too small | `EggHUD.Frame.Quests.TextButton` | iphone_14 | HUD | 88x43 px (need 44) |
| 32 | MED | Tap target too small | `EggHUD.Frame.Quests.TradeTab` | iphone_14 | HUD | 56x43 px (need 44) |
| 33 | MED | Tap target too small | `EggWindows.Daily.Body.List.Frame.TextButton` | iphone_14 | Daily | 147x36 px (need 44) (x3); Claimed 129x31 |
| 34 | MED | Tap target too small | `EggWindows.Mails.Body.List.TextButton.TextButton` | iphone_14 | Mails | 153x43 px (need 44) |
| 35 | MED | Tap target too small | `EggWindows.Online.Body.List.Frame.TextButton.TextButton` | iphone_14 | Online | 89x43 px (need 44) |
| 36 | MED | Tap target too small | `EggWindows.PickAny.Body.List.Frame.TextButton` | iphone_14 | PickAny | 129x42 px (need 44) (x4) |
| 37 | MED | Tap target too small | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | 43x43 px (need 44) (also GiftButton, Close; Incubator + Trade Close) |
| 38 | MED | Text too small to read | `EggHUD.Frame.Left.Store.Label` | iphone_14 | HUD | 16 px "Store" (also "Eggs") |
| 39 | MED | Text too small to read | `EggHUD.Frame.Money.Frame.TextLabel` | iphone_14 | HUD | 15.5 px "10.1K" |
| 40 | MED | Text too small to read | `EggHUD.Frame.Play.TextButton.TextLabel` | iphone_14 | HUD | 15.0 px "Lv 2 Reward" |
| 41 | MED | Text too small to read | `EggTopbar.Frame.Gift.Badge.N` | iphone_14 | HUD | 14.0 px "4" |
| 42 | MED | Text too small to read | `EggWindows.Eggs.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Eggs | 17.8 px copy counts "x3" (x6) |
| 43 | MED | Text too small to read | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Online | 14.9-17 px times and Claim! buttons (x14) |
| 44 | LOW | Almost centred (x) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -4.1 px off (y -5.3) |
| 45 | LOW | Almost centred (x) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | iphone_14 | Updates | 3.2 px off (x5) |
| 46 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.EggOffer.Frame` | iphone_14 | HUD | -2.0 px off |
| 47 | LOW | Almost centred (y) | `EggWindows.Codes.Header.Title` | iphone_14 | Codes | 1.6 px off - every window title (x15 windows) |
| 48 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.TextLabel` | iphone_14 | Profile | -4.7 px off |
| 49 | LOW | Button without outline | `HUD` | iphone_14 | HUD | 6 of 19 painted buttons have no border stroke |
| 50 | LOW | Button without outline | `Settings` | iphone_14 | Settings | 3 of 6 painted buttons have no border stroke |
| 51 | LOW | Buttons overlap | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | overlaps PlayButton (-1 px) |
| 52 | LOW | Buttons touching | `EggHUD.Frame.Quests.TextButton` | iphone_14 | HUD | touches TradeTab (0 px) |
| 53 | LOW | Pop not centre-anchored | `HUD` | iphone_14 | HUD | 13 objects with a UIScale and AnchorPoint ~= 0.5,0.5 (Left, Odds, EggOffer, Money, Play) |
| 54 | LOW | Pop not centre-anchored | `Online` | iphone_14 | Online | 6 Claim buttons with a UIScale and AnchorPoint ~= 0.5,0.5 |
| 55 | LOW | Text under 22 px on touch | `EggWindows.TradeSign.Body.List.Frame.TextButton.TextLabel` | iphone_14 | TradeSign | 20 px egg names (x5) |
| 56 | LOW | Window opened empty | `EggWindows.PickAny` | iphone_14 | PickAny | needs a match (pick screen) |
| 57 | LOW | Window opened empty | `EggWindows.Trade` | iphone_14 | Trade | needs a trade partner |

## Re-check after fixes (2026-10-10, later) - all 4 devices
Studio restarted, so the sweep ran on iPhone 14, iPhone 16 Pro Max, iPad 9th gen and 1080p PC with the fixed scanner.
Rows below are HIGH/MED only (LOW = 4 kept here, 42-62 per device not listed: almost-centred, pops, "under 22 px").

Fixed: Daily Quests buttons (now 44+ px, tappable, rows 46 px apart), quest text 15-17 px; Odds / TradeSign / Gift rows
measure 97x137 / 113x129 / 519x67 now (the 25 px / 5 px rows were the pop-in tween mid-way); Settings slider has a 52 px hit
strip; left column 2-wide on phones at the full HUD scale (labels 14-17 px, Emotes no longer overlaps Eggs / Invite);
shop/gacha tabs 16-17 px; gem "+" no longer overlaps Close (1 px apart, LOW); iPad move area no longer covers the gem "+".
Min text on phones is the kit rule `U.MINPX = 14` (EggUI). Still open: "Undone" 12 px on iPhone 14 (TextScaled in an 80 px
button - at the 11-12 px target, under the scanner's 14 px HIGH line), and the Daily window "Claimed" 129x31 (status, MED).
By design: PC gem "+" over the gem-row button (both open Gems); "Text overlaps text" in the gacha strips = scrolled-out cards.
Note: the row's detail text comes from the first device listed (the HIGH "Undone" row is 12 px on iPhone 14, 17 px on iPad).


**1 high, 38 medium, 4 low** (same problem on several devices = one row).

#### Devices

- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / HUD:95 Codes:9 Daily:53 Eggs:72 Gift:23 Gifts:8 Incubator:133 Mails:15 Odds:42 Offer:16 Online:53 PickAny:47 Profile:76 Settings:20 Shop:156 Trade:6 TradeSign:54 Updates:22
- **ipad_9th_generation**: ipad_9th_generation | viewport 1080x810 | touch true | full [0,-58 1080x810] | safe [0,-58 1080x810] | core [0,0 1080x752] | topbar free x 208-1080 | zones 2 / HUD:102 Codes:10 Daily:53 Eggs:73 Gift:24 Gifts:9 Incubator:138 Mails:16 Odds:43 Offer:17 Online:60 PickAny:48 Profile:77 Settings:21 Shop:168 Trade:6 TradeSign:55 Updates:23 / thumbstick zone [24,413 295x295] / jump button [910,542 120x120]
- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:106 Codes:11 Daily:44 Eggs:48 Gift:18 Gifts:9 Incubator:79 Mails:17 Odds:43 Offer:11 Online:60 PickAny:32 Profile:40 Settings:21 Shop:95 Trade:7 TradeSign:35 Updates:16 / thumbstick zone [49,315 152x93] / jump button [655,242 70x70]
- **iphone_16_pro_max**: iphone_16_pro_max | viewport 832x440 | touch true | full [-62,-58 956x440] | safe [0,-58 832x440] | core [0,0 832x382] | topbar free x 208-832 | zones 2 / HUD:106 Codes:10 Daily:45 Eggs:48 Gift:18 Gifts:9 Incubator:79 Mails:17 Odds:43 Offer:11 Online:60 PickAny:32 Profile:52 Settings:21 Shop:115 Trade:7 TradeSign:35 Updates:16 / thumbstick zone [67,352 154x106] / jump button [737,292 70x70]

#### Findings (worst first)

| ### | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | HIGH | Text too small to read | `EggHUD.Frame.Quests.Frame.Frame.TextButton.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 17.0 px "Undone" (x4) |
| 2 | MED | Text too small to read | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 17.0 px "Epic Egg" |
| 3 | MED | Text too small to read | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 17.0 px "0/3" (x7) |
| 4 | MED | Text too small to read | `EggTopbar.Frame.Gift.Badge.N` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 14.0 px "6" |
| 5 | MED | Tap target too small | `EggWindows.Daily.Body.List.Frame.TextButton.TextButton` | iphone_14, iphone_16_pro_max | Daily | 129x31 px (need 44) |
| 6 | MED | Text overlaps text | `EggWindows.Incubator.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080, ipad_9th_generation | Incubator | over Gems strip label (scrolled-out cards, clipped on screen) |
| 7 | MED | Text overlaps text | `EggWindows.Shop.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080, ipad_9th_generation | Shop | over Gems strip label (scrolled-out cards, clipped on screen) |
| 8 | MED | Text too small to read | `EggHUD.Frame.Left.Invite.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 16.7 px "Free Egg +1" (x3) |
| 9 | MED | Text too small to read | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 15.6 px "39:27" (x2) |
| 10 | MED | Text too small to read | `EggHUD.Frame.Left.Offers.Odds.Frame.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 15.6 px "ODDS" |
| 11 | MED | Text too small to read | `EggHUD.Frame.Play.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 16.0 px "Lv 2 Reward" |
| 12 | MED | Text too small to read | `EggHUD.Frame.Quests.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 15.0 px "Daily Quests" |
| 13 | MED | Text too small to read | `EggHUD.Frame.Quests.TradeTab.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 14.0 px "Trade" |
| 14 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Coins.TextLabel` | iphone_14, iphone_16_pro_max | Incubator | 16.6 px "Rare:" (x10) |
| 15 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14, iphone_16_pro_max | Incubator | 16.6 px "View All >" |
| 16 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Gems.TextLabel` | iphone_14, iphone_16_pro_max | Incubator | 16.6 px "Rare:" (x13) |
| 17 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14, iphone_16_pro_max | Incubator | 16.6 px "View All >" |
| 18 | MED | Text too small to read | `EggWindows.Online.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Online | 16.9 px "Claimed" (x6) |
| 19 | MED | Text too small to read | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Online | 16.9 px "5 min" (x7) |
| 20 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Coins.TextLabel` | iphone_14, iphone_16_pro_max | Shop | 16.6 px "Rare:" (x10) |
| 21 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Coins.ViewAll.TextLabel` | iphone_14, iphone_16_pro_max | Shop | 16.6 px "View All >" |
| 22 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Gems.TextLabel` | iphone_14, iphone_16_pro_max | Shop | 16.6 px "Rare:" (x13) |
| 23 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Gems.ViewAll.TextLabel` | iphone_14, iphone_16_pro_max | Shop | 16.6 px "View All >" |
| 24 | MED | Buttons overlap | `EggHUD.Frame.Money.Frame.ImageButton` | hd_1080 | HUD | overlaps gem row TextButton (-37 px) - by design, both open the Gems tab |
| 25 | MED | Text cut off | `EggHUD.Frame.Left.Offers.EggOffer.TextLabel` | iphone_16_pro_max | HUD | "R$ 45" doesn't fit 74x16 |
| 26 | MED | Text too small to read | `EggHUD.Frame.Left.Emotes.TextLabel` | iphone_14 | HUD | 16.0 px "Emotes" |
| 27 | MED | Text too small to read | `EggHUD.Frame.Quests.Frame.Timer` | iphone_14 | HUD | 16.0 px "Daily Quests (39:27)" |
| 28 | MED | Text too small to read | `EggWindows.Eggs.Body.List.Frame.TextButton.KO.N` | iphone_14 | Eggs | 17.8 px "1" (x2) |
| 29 | MED | Text too small to read | `EggWindows.Eggs.Body.List.Frame.TextButton.TextLabel` | iphone_14 | Eggs | 17.8 px "x3" (x4) |
| 30 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Coins.Open10.Frame.TextLabel` | ipad_9th_generation | Incubator | 16.5 px "10% OFF" |
| 31 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Gems.Open10.Frame.TextLabel` | ipad_9th_generation | Incubator | 16.5 px "10% OFF" |
| 32 | MED | Text too small to read | `EggWindows.Incubator.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel` | ipad_9th_generation | Incubator | 15.0 px "Celestial Dragon" (x2) |
| 33 | MED | Text too small to read | `EggWindows.PickAny.Body.List.Frame.TextButton.TextLabel` | iphone_14 | PickAny | 17.0 px "x1" (x4) |
| 34 | MED | Text too small to read | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.TextLabel` | iphone_16_pro_max | Profile | 17.0 px "Spider Egg" (x4) |
| 35 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Coins.Open10.Frame.TextLabel` | ipad_9th_generation | Shop | 16.5 px "10% OFF" |
| 36 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Gems.Open10.Frame.TextLabel` | ipad_9th_generation | Shop | 16.5 px "10% OFF" |
| 37 | MED | Text too small to read | `EggWindows.Shop.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel` | ipad_9th_generation | Shop | 15.0 px "Celestial Dragon" (x2) |
| 38 | MED | Text too small to read | `EggWindows.Shop.Body.Tabs.Featured.TextLabel` | iphone_14 | Shop | 16-17 px tab names "Events" "Eggs" "Cracks" "Flyers" "Featured" "Daily Store" "Passes" "Gems" (x8) |
| 39 | MED | Text too small to read | `EggWindows.Shop.Body.Tabs.Store.TextLabel` | iphone_16_pro_max | Shop | 17.0 px "Daily Store" |
| 40 | LOW | Buttons overlap | `EggHUD.Frame.Play.TextButton` | iphone_14 | HUD | overlaps PlayButton (-3 px) |
| 41 | LOW | Buttons touching | `EggHUD.Frame.Quests.Frame.Frame.TextButton` | iphone_14 | HUD | touches TextButton (1 px) (x3) |
| 42 | LOW | Buttons touching | `EggWindows.Shop.Header.GemsPlus` | iphone_14 | Shop | touches Close (1 px) (also Incubator) |
| 43 | LOW | Window opened empty | `EggWindows.Trade` | iphone_14 | Trade | no rows after 0.7 s (may need game state) |
