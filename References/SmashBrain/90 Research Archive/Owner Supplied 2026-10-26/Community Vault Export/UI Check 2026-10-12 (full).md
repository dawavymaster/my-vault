> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg UI Check 2026-10-12 (full)

**2 high, 11 medium, 89 low** (same problem on several devices = one row).


Scope: HUD + all 19 windows (Codes, Daily/Online tracks, Inventory with Fusion tab, Trade, Trade Sign, Profile, Shop, Incubator...) on 4 devices, plus the new overlays driven in play through the server test hooks: reward toast + centre toast, welcome gift card, Open 3 reels + result cards, Open 10 reel grid, the match pick screen ("CHOOSE YOUR EGG"). Rows show the scan BEFORE the fixes (hd_1080 was scanned after them).

## Status after the fixes (all HIGH / MED done, re-scanned on every device)
| # | Finding | Fix (file) | Re-scan |
|---|---|---|---|
| 1 | Pick card lines 13 px on phones | Phones: pick panel without the empty bands (712 tall, not 820), fills the space under the top bar (max 62% wide), card line box 160 px / max 42 (EggMatch). PC layout unchanged (BvB) | 19 px iPhone 14, clean on 16 Pro Max / iPad / 1080p |
| 2 | Profile Level-Up names 13-17 px ("x2 EXP 15 mins") | Nodes 120 wide, name box 50 tall (two full lines), icon 40 (EggProfile) | 18 px everywhere (LOW) |
| 3, 4, 8 | "CHOOSE YOUR EGG" cut off; bot name over it; names 16-17 px | Title TextScaled (max 46); corner name box 300 wide, "Ready" max 44 on touch, corners 10% bigger on touch (EggMatch) | gone |
| 5, 13 | "Free" tag touching "All Eggs"; "Reroll" 17 px | "All Eggs" label 4 px lower; bigger panel scale (EggMatch) | gone, "Reroll" 19 px |
| 9, 10, 12 | A lobby reward card (Lv Reward / gift) stayed over the match pick screen | Card hidden while not in the lobby, comes back after (EggHud) | card off during match on all devices |
| 11 | Gift card 364 px tall on a 390 px phone (title under top bar, Claim on the edge) | BvB short wide panel (600x400, smaller fanned machines, Claim inside), every card capped at 82% of the screen height and centred below the top bar (EggHud) | 420x280 on iPhone 14, clean |
| 6, 7 | Shop / Incubator prize-preview text "overlaps" | none - false positive (clipped scroll rows measured past the ScrollingFrame edge; same as r11) | - |

Not testable alone: Trade window with a live trade ("opened empty" needs a second player); first-battle card uses the same card code as the gift card. LOWs (18-21 px labels on phones, intentional touching HUD tiles, outline 3.5 on the big tiles) left as they were.

## Devices

- **hd_1080**: hd_1080 | viewport 1920x1080 | touch false | full [0,-58 1920x1080] | safe [0,-58 1920x1080] | core [0,0 1920x1022] | topbar free x 208-1920 | zones 0 / Toast:6 GiftCard:16 Reels3:63 Reels10:93 MatchPick:75 HUD:94 Codes:10 Daily:61 Eggs:51 Gift:11 GiftBundle:10 Help:18 Incubator:125 Mails:15 Odds:44 Offer:16 Online:48 PickAny:47 Profile:73 SelectMode:39 Settings:20 Shop:145 Trade:6 TradeSign:14 Updates:21 (scanned after the fixes)
- **ipad_9th_generation**: ipad_9th_generation | viewport 1080x810 | touch true | full [0,-58 1080x810] | safe [0,-58 1080x810] | core [0,0 1080x752] | topbar free x 208-1080 | zones 2 / HUD:104 Codes:11 Daily:61 Eggs:66 Gift:12 GiftBundle:11 Help:19 Incubator:134 Mails:16 Odds:45 Offer:17 Online:54 PickAny:48 Profile:82 SelectMode:40 Settings:21 Shop:160 Trade:6 TradeSign:55 Updates:22 / thumbstick zone [24,413 295x295] / jump button [910,542 120x120]
- **iphone_14**: iphone_14 | viewport 750x390 | touch true | full [-47,-58 844x390] | safe [0,-58 750x390] | core [0,0 750x332] | topbar free x 208-750 | zones 2 / HUD:105 Codes:12 Daily:51 Eggs:40 Gift:13 GiftBundle:11 Help:13 Incubator:76 Mails:17 Odds:45 Offer:11 Online:47 PickAny:32 Profile:43 SelectMode:41 Settings:21 Shop:88 Trade:7 TradeSign:35 Updates:16  |  Toast:6 GiftCard:17 Reels3:55 Reels10:95 MatchPick:61 / thumbstick zone [49,315 152x80] / jump button [655,242 70x70]
- **iphone_16_pro_max**: iphone_16_pro_max | viewport 832x440 | touch true | full [-62,-58 956x440] | safe [0,-58 832x440] | core [0,0 832x382] | topbar free x 208-832 | zones 2 / Toast:6 Reels10:100 MatchPick:77 HUD:107 Codes:11 Daily:51 Eggs:40 Gift:12 GiftBundle:11 Help:13 Incubator:76 Mails:17 Odds:45 Offer:11 Online:47 PickAny:32 Profile:57 SelectMode:41 Settings:21 Shop:108 Trade:7 TradeSign:35 Updates:16 / thumbstick zone [67,352 154x106] / jump button [737,292 70x70]

## Findings (worst first)

| # | Sev | Check | Where | Devices | Pages | Detail |
|---|---|---|---|---|---|---|
| 1 | HIGH | Text too small to read | `EggHUD.Frame.M_Pick.Frame.Slot.TextButton.Desc` | iphone_14, iphone_16_pro_max | MatchPick | 13.0 px "Charges, then fires burning la" (x3) |
| 2 | HIGH | Text too small to read | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.TextLabel` | ipad_9th_generation, iphone_16_pro_max | Profile | 17.0 px "x2 EXP 15 mins" |
| 3 | MED | Text cut off | `EggHUD.Frame.M_Pick.TextLabel` | iphone_14, iphone_16_pro_max | MatchPick | "CHOOSE YOUR EGG - 14" doesn't fit 400x24 |
| 4 | MED | Text overlaps text | `EggHUD.Frame.M_CornerB.Frame.TextLabel` | iphone_14, iphone_16_pro_max | MatchPick | over EggHUD.Frame.M_Pick.TextLabel |
| 5 | MED | Text overlaps text | `EggHUD.Frame.M_Pick.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | MatchPick | over EggHUD.Frame.M_Pick.Frame.TextButton.TextLabel |
| 6 | MED | Text overlaps text | `EggWindows.Incubator.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080, ipad_9th_generation | Incubator | over EggWindows.Incubator.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 7 | MED | Text overlaps text | `EggWindows.Shop.Body.List.Frame.Coins.ScrollingFrame.TextButton.Frame.TextLabel` | hd_1080, ipad_9th_generation | Shop | over EggWindows.Shop.Body.List.Frame.Gems.ScrollingFrame.TextButton.Frame.TextLabel |
| 8 | MED | Text too small to read | `EggHUD.Frame.M_CornerB.Frame.TextLabel` | iphone_14, iphone_16_pro_max | MatchPick | 17.0 px "Practice Bot" (x2) |
| 9 | MED | Buttons overlap | `EggHUD.Frame.M_Pick.Frame.TextButton` | iphone_16_pro_max | MatchPick | overlaps Receive (-26 px) of the Lv Reward card left open over the match (x2) |
| 10 | MED | Card stays over a match (judged) | `EggRewardCard` | iphone_14 | MatchPick | reward card stays on screen when a match starts (lobby-only card not hidden outside the lobby) |
| 11 | MED | Card too tall for a phone (judged) | `EggRewardCard.Card` | iphone_14 | GiftCard | dark gift card 392x364 on a 390 px screen: title under the top bar, Claim on the bottom edge (BvB card is a short wide panel) |
| 12 | MED | Text overlaps text | `EggHUD.Frame.M_Pick.TextLabel` | iphone_16_pro_max | MatchPick | over EggRewardCard.Card.TextLabel (Lv Reward card left open over the match) |
| 13 | MED | Text too small to read | `EggHUD.Frame.M_Pick.Frame.TextButton.TextLabel` | iphone_14 | MatchPick | 17.0 px "Reroll" |
| 14 | LOW | Almost centred (x) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | Updates | 4.4 px off (x10) |
| 15 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.EggOffer.Frame` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | -5.5 px off |
| 16 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.ImageLabel` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | -4.4 px off |
| 17 | LOW | Almost centred (y) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | -4.4 px off |
| 18 | LOW | Almost centred (y) | `EggWindows.Updates.Body.List.TextButton.TextLabel` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | Updates | 5.5 px off (x2) |
| 19 | LOW | Button without outline | `HUD` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 6 of 20 painted buttons have no border stroke |
| 20 | LOW | Pop not centre-anchored | `HUD` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 5 objects with a UIScale and AnchorPoint ~= 0.5,0.5 (Left, Money, Play, Quests, Boosts) |
| 21 | LOW | Window opened empty | `EggWindows.Trade` | hd_1080, ipad_9th_generation, iphone_14, iphone_16_pro_max | Trade | no rows after 0.7 s (may need game state) |
| 22 | LOW | Almost centred (x) | `EggHUD.Frame.M_Pick.Frame.TextButton.Frame.Frame` | hd_1080, iphone_14, iphone_16_pro_max | MatchPick | 5.3 px off |
| 23 | LOW | Almost centred (x) | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | -4.0 px off (x3) |
| 24 | LOW | Buttons overlap | `EggHUD.Frame.Quests.TextButton` | hd_1080, ipad_9th_generation, iphone_16_pro_max | HUD | overlaps TradeTab (-0 px) |
| 25 | LOW | Outline thickness differs | `Eggs` | hd_1080, ipad_9th_generation, iphone_16_pro_max | Eggs | usual 2.0 px; 4 buttons differ: Eggs=4.5, Cracks=3.5, Flyers=3.5, Fusion=3.5 |
| 26 | LOW | Pop not centre-anchored | `MatchPick` | hd_1080, iphone_14, iphone_16_pro_max | MatchPick | 3 objects with a UIScale and AnchorPoint ~= 0.5,0.5 (M_CornerA, M_CornerB, Boosts) |
| 27 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 20.2 px "Duel with a friend" (x9) |
| 28 | LOW | Text under 22 px on touch | `EggTopbar.Frame.Gift.Badge.N` | ipad_9th_generation, iphone_14, iphone_16_pro_max | HUD | 18.0 px "2" |
| 29 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Incubator | 21.4 px "Luck x2" |
| 30 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Coins.ViewAll.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Incubator | 21.4 px "View All >" |
| 31 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Incubator | 21.4 px "Luck x2" |
| 32 | LOW | Text under 22 px on touch | `EggWindows.Incubator.Body.List.Frame.Gems.ViewAll.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Incubator | 21.4 px "View All >" |
| 33 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.Frame.TextButton.TextButton.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Online | 21.4 px "2:53" (x5) |
| 34 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Coins.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Shop | 21.4 px "Luck x2" |
| 35 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Coins.ViewAll.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Shop | 21.4 px "View All >" |
| 36 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Gems.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Shop | 21.4 px "Luck x2" |
| 37 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.List.Frame.Gems.ViewAll.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | Shop | 21.4 px "View All >" |
| 38 | LOW | Text under 22 px on touch | `EggWindows.TradeSign.Body.List.Frame.TextButton.TextLabel` | ipad_9th_generation, iphone_14, iphone_16_pro_max | TradeSign | 20.0 px "Penguin Egg" (x15) |
| 39 | LOW | Almost centred (y) | `EggHUD.Frame.M_Pick.Frame.Slot.TextButton.Frame.VP.Sparkle` | hd_1080, iphone_16_pro_max | MatchPick | -4.7 px off (x2) |
| 40 | LOW | Almost centred (y) | `EggHUD.Frame.M_Pick.Frame.TextButton.Frame` | iphone_14, iphone_16_pro_max | MatchPick | -4.5 px off |
| 41 | LOW | Almost centred (y) | `EggWindows.Daily.Body.List.Frame.TextButton` | iphone_14, iphone_16_pro_max | Daily | -4.5 px off |
| 42 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.TextLabel` | iphone_14, iphone_16_pro_max | Profile | -4.7 px off |
| 43 | LOW | Buttons touching | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.TextButton` | ipad_9th_generation, iphone_16_pro_max | Profile | touches TextButton (0 px) (x2) |
| 44 | LOW | Text under 22 px on touch | `EggHUD.Frame.Left.Eggs.Label` | iphone_14, iphone_16_pro_max | HUD | 18.0 px "Inventory" |
| 45 | LOW | Text under 22 px on touch | `EggHUD.Frame.M_CornerA.Frame.Frame.H1` | iphone_14, iphone_16_pro_max | MatchPick | 18.2 px "heart" |
| 46 | LOW | Text under 22 px on touch | `EggHUD.Frame.Quests.Frame.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | HUD | 21.0 px "Undone" (x3) |
| 47 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.DayBar.TextLabel` | iphone_14, iphone_16_pro_max | Daily | 21.8 px "0/7" |
| 48 | LOW | Text under 22 px on touch | `EggWindows.Daily.Body.List.Frame.TextButton.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Daily | 21.8 px "Receive" |
| 49 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.KO.N` | iphone_14, iphone_16_pro_max | Eggs | 21.8 px "3" |
| 50 | LOW | Text under 22 px on touch | `EggWindows.Eggs.Body.List.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Eggs | 21.8 px "x7" (x2) |
| 51 | LOW | Text under 22 px on touch | `EggWindows.Odds.Body.List.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Odds | 21.8 px "8.33%" (x7) |
| 52 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Online | 21.6 px "10 min" (x5) |
| 53 | LOW | Text under 22 px on touch | `EggWindows.Online.Body.List.TextLabel` | iphone_14, iphone_16_pro_max | Online | 21.6 px "Played today: 0:21 / 1:00:00" |
| 54 | LOW | Text under 22 px on touch | `EggWindows.PickAny.Body.List.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | PickAny | 21.8 px "x8" (x4) |
| 55 | LOW | Text under 22 px on touch | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.TextLabel` | ipad_9th_generation, iphone_16_pro_max | Profile | 21.4 px "Lv.2" (x15) |
| 56 | LOW | Text under 22 px on touch | `EggWindows.Profile.Body.List.Frame.Frame.TextButton.TextLabel` | iphone_14, iphone_16_pro_max | Profile | 21.6 px "Profile" (x3) |
| 57 | LOW | Text under 22 px on touch | `EggWindows.Shop.Body.Tabs.Store.TextLabel` | iphone_14, iphone_16_pro_max | Shop | 19.0 px "Daily Store" |
| 58 | LOW | Almost centred (x) | `EggHUD.Frame.Left.Offers.Odds.TextLabel` | iphone_14 | HUD | -5.6 px off |
| 59 | LOW | Almost centred (y) | `EggWindows.Profile.Body.List.Frame.Frame.Frame.ScrollingFrame.ImageLabel` | ipad_9th_generation | Profile | -4.9 px off (x3) |
| 60 | LOW | Almost centred (y) | `EggWindows.TradeSign.Body.List.TextButton.ImageLabel` | hd_1080 | TradeSign | -5.5 px off |

Not shown: Buttons overlap +2, Buttons touching +5, Outline thickness differs +5, Text under 22 px on touch +30
