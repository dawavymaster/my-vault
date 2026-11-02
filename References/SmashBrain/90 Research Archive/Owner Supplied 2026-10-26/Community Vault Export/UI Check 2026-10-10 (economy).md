> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Check 2026-10-10 (economy)

Second `roblox-ui-checker` run for Egg VS Egg, after the earlier [[Egg VS Egg UI Check 2026-10-10]]. Back to [[Egg VS Egg]].
Scope: HUD, Shop, Incubator (Gems machine, Open 1/10/100, roll rows, Prize Preview, View All), GiftBundle, Gift, Gifts, Offer, TradeSign, Daily on iphone_14, iphone_16_pro_max, ipad_9th_generation, hd_1080. Studio rendered fine (no black captures, no restart needed). Depth stack check on.

## Result
- **HIGH: none on any device.** No top-bar overlap, no thumbstick/jump overlap, no tap target under 44 px, nothing off screen or in the notch.
- **MED found (before):** 25 on iPhone 14, 19 on 16 Pro Max, 5 on iPad, 2 on 1080p - almost all "text under 18 px on a phone" (HUD tiles, Play pill, quest tab/timer, Shop tabs, "Rare:", "View All >", "Prize Preview", gift badge) plus cut-offs they exposed.
- **MED now:** 2 on iPhone 14, 2 on 16 Pro Max (same two), 0 real on iPad / 1080p.

## Fixed (small edits; all phone-only unless noted)
- EggUI: `U.MINPX` 14 -> 18 (the shared floor for plain labels).
- EggShop: rarity rows and "Luck xN" taller and wider (no more "Legendary:" / percent cut-off; phones show one decimal and no colon), "View All >" and "Prize Preview" boxes taller, shop tabs 40 design px high with a 40 max size, "Tradable" tag wider.
- EggHud: Emotes / Invite tile label 36 max, Play pill 300 wide with 34 max text, Quests tab "Quests" (was "Daily Quests"), reset timer "Resets HH:MM:SS" in the plain font, quest progress / reward amounts 24 (PC too).
- EggSocial: ODDS tag 100x36, price box wider, "Epic" label taller, Egg Offer timer shows HH:MM on phones and its price box is taller, "Free Egg +1" tag bigger and lower, gift badge 26 and moved inside the top bar.

## Still MED (not fixed, with reason)
- `Quests ... "Duel with a friend"` 14-16 px on phones: the name box ends at the Claim button; bigger text needs a second line and taller rows (HUD gets crowded). Needs an owner call.
- `Quests.TradeTab "Trade"` 14-16 px: made in EggTrade (not in this task's files; the same file also caps the Quests tab title at 21).

## False positives (dropped)
- iPad / 1080p "Text overlaps text" Coins vs Gems prize strips: a card sliver 2 px inside the Coins scroller overlaps the next panel only in the unclipped text box.

## Not checked
Pick screens, trade, Money windows that need live state; AlwaysOnTop billboards. Real phone top-bar overlap can still differ from the emulator.

## Install
Installed in Edit mode (EggUI, EggHud, EggShop, EggSocial, EggMoney only; EggSim/EggBoard/EggMatch/EggConfig left alone because another agent is editing them and its EggSimTest was failing mid-edit). HttpEnabled off, temp scan scripts removed, place saved (not published). Console clean of errors from these files.
