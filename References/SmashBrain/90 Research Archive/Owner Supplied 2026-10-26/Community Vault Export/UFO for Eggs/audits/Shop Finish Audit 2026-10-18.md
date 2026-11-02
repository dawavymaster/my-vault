> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: SHOP FINISH AUDIT (STEP 1, read-only)
updated: 2026-10-18
tags: [ufo-for-eggs, audit, shop, tae-compare]
---
# Shop Finish Audit 2026-10-18 (UFO for Eggs vs Throw an Egg shop)

Read-only. No code edits, no game-file edits. Studio NOT touched: `studio.lock` was held by "monetization QA" (16:10) and then "urgent-anim" (16:16) when checked, so no re-shots were taken. Every "re-shoot" item below is NOT DONE and stays UNVERIFIED until a seat with the lock takes it.

Sources read: STATUS.md tail, DECISIONS.md (shop / Robux / gift lines), Product IDs.md, references\Throw-an-Egg-UI.md, TAE Compare R10 2026-10-18.md (Menus row, items 4/78), CONTRACT.md (shop, Robux, gift sections), UfoShop.luau, UfoShopServer.luau, UfoServer.luau (receipt / gift / pass code), UfoConfig.luau (C.Passes, C.Products, C.Offers), UfoUI.luau (U.ICON, U.owns), UfoStands / UfoRebirth / UfoHud / UfoPetsPanel / UfoPlot / UfoPlotServer (buy surfaces).

Tags: **VERIFIED** = read in code or in a shot viewed today (named). **UNVERIFIED** = needs a Studio run or a shot that does not exist yet. "Shot" paths are under `UFO for Eggs\Screenshots\`.

## 0. TAE reference frames (TAEUI_23-28, `Reference Images\UFO for Eggs\video\`)
- TAEUI_23: shop window at about 49 % W x 58 % H (measured 415/854 px wide, 277/480 px tall). One vertical scroll. Section headers: "Exclusives", "Gamepasses", "Booster Packs" (cash packs below). Title bar: yellow studded "SHOP", purple "Gift(soon)", red X.
- TAEUI_24: Exclusives = Server Luck card (green, "1x > 2x", 99 R$ green button) and a limited egg card with odds chips.
- TAEUI_25: Gamepasses = VIP RANK card (gold, big crown left, text, 199 green button); earlier card "Hacker Weight" (329).
- TAEUI_26: Booster Packs = Starter Pack (19) and PRO Pack (99) cards, cyan / magenta, two reward boxes each.
- TAEUI_27: Cash packs = 2 x 2 grid (Tiny / Medium / Small / Large) plus a tall MEGA card; gold price buttons.
- TAEUI_28: green top feed line "Limited Qilin purchased! Only 664 left!" plus a Roblox "Purchase completed" modal.

**Answer to "tabs or one scroll":** TAE uses ONE vertical scroll with section headers (Exclusives / Gamepasses / Booster Packs / cash packs). We use four tabs.

## 1. Gap table: our Shop vs TAEUI_23-28 (row by row)

| # | Row | TAE | Ours (code + shot) | Rank | Tag |
|---|---|---|---|---|---|
| 1 | Window size | 49 % W x 58 % H | `ws = clamp(vp.Y/1080, 0.6, 1.2)`, width 720 x ws, height 780 x ws (CONTRACT: `opts.Frac` ignored). At 1080p = 37.5 % W x 72 % H. Shot V43_06 (1600x900 Studio) about 39 % W x 85 % H of the viewport. Too tall, too narrow. | H | VERIFIED (code + V43_06 approx.) |
| 2 | Title bar | yellow studded "SHOP", caps | yellow studded bar, shop icon, red X; title "Shop" (title case) | L | VERIFIED (code, V43_06) |
| 3 | Gift button | purple "Gift(soon)" always | purple "Gift" only when a `Gift<Pass>` product has an id. Four exist now (GiftVIP, GiftFastHatch, GiftAutoHatch, GiftBiggerPen), so it should show. V43_06 predates them (no Gift button). | M | VERIFIED (code); live UNVERIFIED |
| 4 | Gift coverage | n/a | Gift list only offers 4 of 7 passes. Coins2x, Luck2x and ActivePlus2 have no gift product ("Gifting is coming soon!" for them). | M | VERIFIED (config + code) |
| 5 | Section order / headers | one scroll: Exclusives, Gamepasses, Booster Packs, cash | four tabs: Exclusives / Bundles / Boosters / Cash. Header style "* Name *" matches TAE. | H | VERIFIED (code, V39_06, V43_06) |
| 6 | Card size / art / colour | full-width cards, gold VIP, green Server Luck, 2 x 2 cash grid | full-width banners with rays and stud bar (good match). Cash packs are a 3-across grid, not 2 x 2 + MEGA. Booster rewards: 2 columns. | M | VERIFIED (V39_06 vs TAEUI_27) |
| 7 | Ribbons | none visible in TAE 23-27 | red "BEST VALUE" and "5X VALUE!!!" ribbons. BEST VALUE covers the 4th cash card title ("Cash Vault") in V39_06. | M (overlap) | VERIFIED (V39_06, V43_06) |
| 8 | Price buttons | solid green (Starter 19, VIP 199, Server Luck 99); gold for cash packs | rainbow R$ on every button (owner item 13 asked for rainbow; DECISIONS says live Roblox price is correct). Shot shows Cash Bag 27 / Cash Crate 81 where Product IDs says 29 / 89. | L (colour, owner ruling) / M (price mismatch) | VERIFIED (V39_06, V43_06); price mismatch UNVERIFIED |
| 9 | Purchase feedback | green top line "<item> purchased!" + modal | no green top line. Own purchase = Fx "Thanks" -> "THANK YOU!" card (UfoClient thanksGui). `U.feed(text, "good")` exists but the shop purchase path does not call it. Server-wide "Shout" feed on passes. | M | VERIFIED (code) |
| 10 | Scroll | one list scroll | list scroll per tab (resets on tab change). Bundles reward row is its own inner ScrollingFrame and clips on phone (V20_ui_phone_shop_after: "x2 Cash" cut at the right edge). | M | VERIFIED (V20 phone shot) |
| 11 | Empty states | none seen | "More coming soon!" when a tab shows nothing; Exclusives tab hides when empty; Gift "Gifting is coming soon!" | L | VERIFIED (code) |

## 2. Known rows a-g

**a. Cash tab (Cash1-4 wired in 65a9797): FILLED.** Four `CashPack` products with live ids (Product IDs batch 3: 3719631927 / 3719632091 / 3719632223 / 3719632357). Shot V39_06_shop_cash.jpg shows Cash Pack, Cash Bag, Cash Crate and the 4th card (Cash Vault, BEST VALUE) cut at the bottom. Defect: the picture overlaps the "+$X" value on each card (M). Re-shoot NOT DONE (lock held). Rank M. Tag VERIFIED (code + shot), re-shoot UNVERIFIED.

**b. Bundles: empty band under a single card.** Code: `drawBundles` stretches a lone card (`task.defer`, lines 473-487, 217d6d1). The reward grid inside the card keeps its fixed height, so the band moves inside the card instead of disappearing. Shot `V43_06_shop_studs.jpg` (PRO Pack alone) still shows about 120 px of empty olive body under the card. The Daily Deal card is not in that shot either. Rank M. Tag UNVERIFIED (no post-217d6d1 shot; re-shoot NOT DONE).

**c. Owner item 13: icon per product / pass (U.productIcon).** Every product and pass in the shop resolves to a real icon (all names exist in U.ICON or the icon files; none falls through to the Star default). No card shows a wrong picture. Duplicates where the picture does not say which SKU it is:
- Clover on three SKUs: Luck2x (pass), BoostLuck15 (x2 Luck 15 min), ServerLuck. (M)
- GoldCash on two: Coins2x (permanent 2x Cash pass) and BoostCash15 (x2 Cash 15 min). (M)
- HatchBoost on two: FastHatch (pass) and BoostHatch15 (15 min). (L)
- Gift on two: Starter (Starter Pack) and ClaimGifts (HUD only, not shop). PurpleGift on ProPack. (L)
- Wheel on Spins3 and Spins9. (L)
- Rocket on BoostThrust15 and Thrust on ThrustMult (same art). (L)
Tag VERIFIED (code).

**d. Body stud contrast.** Judged on V43_06 and V39_06: the stud texture on the olive / brown body is visible and does not fight the cards. The odds chips (20-22 px) read at 1080p. The lower empty body in V43_06 is dark on dark. Rank L. Tag UNVERIFIED (shots are older than the latest UI polish).

**e. Phone sizes.** Device emulation IS reachable: V20_ui_phone_shop_after.jpg shows the "Current device" dropdown with a phone-sized viewport (about 656 x 1000). On that shot the window fills almost the full width and the Bundles reward row clips on the right (M). 390x844, 844x390, iPad and 1080p were NOT run in this pass (lock held). Rank H (no phone shot is clean). Tag UNVERIFIED for 390x844 / 844x390 / iPad; clipping VERIFIED (V20).

**f. Batch 4 passes and products.** All in the right section (code). Owned / effect checked in code:

| Item | Section | Effect true? (code) | Owned after buy? (code) | Rank | Tag |
|---|---|---|---|---|---|
| VIP | Exclusives > Gamepasses | PARTLY FALSE. "x1.5 Cash" yes (coinMult). "2x daily rewards" yes (Rewards `F.has(p,"VIP") and 2`). "gold name tag" NO CODE ANYWHERE. "VIP UFO trail" NOT GRANTED: `Trail = "VipTrail"` on the pass is never read; only rewards grant C.TRAILS. | yes (grey OWNED via F.view Passes) | H | VERIFIED (grep) |
| 2x Cash (Coins2x) | Gamepasses | yes (coinMult x2) | yes | - | VERIFIED |
| 2x Luck (Luck2x) | Gamepasses, hidden under NoRandom | yes (F.luck x2) | yes | - | VERIFIED |
| Fast Hatch | Gamepasses | yes (HatchMult 0.5, UfoPlotServer 987-991) | yes | - | VERIFIED |
| Auto Hatch | Gamepasses | yes (UfoPlotServer 829) | yes | - | VERIFIED |
| Bigger Pen | Gamepasses | yes (+3 PenCells past max; markers Slot13-15 need the world built) | yes | L | VERIFIED (code); pen markers UNVERIFIED |
| +2 Active Pets | Gamepasses | yes (ActiveSlots +2) | yes | - | VERIFIED |
| Deal | Bundles > Daily Deal | yes (rotating reward via C.DealOf) | "Bought!" once DealBought | - | VERIFIED; card not in V43 shot |
| x2 Luck 15 min | Boosters (wide card, hidden under NoRandom) | yes (boostMult Luck) | consumable (no OWNED, correct) | - | VERIFIED |
| Server Luck | Exclusives (top card, hidden under NoRandom) | yes (F.luck x2 for everyone via ServerLuckUntil) | consumable | - | VERIFIED |

Owned path: the Robux prompt is refused if `F.has` (H.Robux); the purchase signal re-checks `UserOwnsGamePassAsync` 3 times before granting; the join re-syncs Roblox ownership for every pass. Live "OWNED" after a real buy: UNVERIFIED (needs a real purchase).

**g. Contextual buys stay out of the shop.**
- Skip Hatch on eggs: NOT in the shop (correct). BUT no client buy button exists for SkipHatch1-5 (grep: only UfoPlot comment; no "SkipHatch" in any client file). The products have ids and a server kind, so they are unreachable. Rank H.
- Thrust / Speed steps: reachable on the stands (UfoStands `robuxStep` via C.stepProduct, lines 101-140, 357-360). Not in the shop (correct).
- Thrust x1.5 (ThrustMult1-4): WRONG. The Shop Boosters tab draws the next ThrustMult as a card (UfoShop.luau 515-518). The Thrust stand never offers it (no ThrustMult in UfoStands / UfoTrain). It is sold in the shop only. Rank H.
- Skip Rebirth: reachable in the Rebirth window (UfoRebirth.luau 119-120, band key). Not in the shop (correct).
- Bigger Pens (SkipPen1-8) and +2 Active (SkipActive1-5): server kinds + ids, NO client buy button (same grep). Unreachable. Rank H.
- Grow All: sold in the shop (Boosters) AND on the Pets panel (UfoPetsPanel 338). Allowed, but not in the brief's list. Rank L.
- Welcome-back x3 Offline (OfflineX3): reachable on the welcome-back card (UfoPlot 795). Not in the shop (correct).
- Claim All Gifts (ClaimGifts): reachable on the HUD (UfoHud 939). Not in the shop (correct).

## 3. Server security

- **ProcessReceipt grants once per PurchaseId, saved before PurchaseGranted: PASS (VERIFIED, UfoServer 1087-1124).** Dedupe runs first (`d.Receipts[PurchaseId]`). Grant, then the receipt is recorded, then `F.save`. Only a successful save returns PurchaseGranted; a failed save returns NotProcessedYet and Roblox retries. Minor: the receipt memory keeps only the last 50 PurchaseIds (L).
- **Passes checked with UserOwnsGamePassAsync: PASS (VERIFIED).** Purchase signal re-checks 3 times (UfoServer ~1220); join re-syncs every pass (UfoServer ~1214-1222). Note: if all 3 checks fail on a real purchase, the pass is not granted and only a warn is logged (L).
- **Gifting, one lock per gifter: PARTLY.** Code is one pending gift slot per gifter (`pendingGift[p]`, cleared by `releaseGift`) plus one lock per receiver+pass (`giftLock[toId:key]`, 60 s). Not literally "one lock per gifter", but a gifter can only hold one open gift. Rank L.
- **Target held server-side: PASS (VERIFIED).** Target is resolved by `GetPlayerByUserId` and must have a profile; the pending gift stores `To` on the server.
- **Cannot gift an owned pass: PARTLY (M).** Refused before the prompt (`F.has(target,key)`). If the target gets the pass during the prompt, `giftRefund` only logs and toasts: the buyer's Robux is spent and nothing is given (Gems refund is off). Rank M (fairness / money); rare race.

## 4. Ranked fix list (for step 2; nothing applied)

| Rank | Row | Fix (not applied) |
|---|---|---|
| H | VIP desc: "gold name tag" has no code; "VIP UFO trail" not granted | Either build the name tag and grant `VipTrail` on VIP ownership, or cut the claim from `C.Passes.VIP.Desc`. Owner decides which. |
| H | Thrust x1.5 (ThrustMult1-4) sold in Shop Boosters, not on the Thrust stand | Remove the ThrustMult card from the shop; offer it on the Thrust stand row. |
| H | SkipHatch1-5, SkipPen1-8, SkipActive1-5 have no client buy button | Add the Hatch Now button on the egg, the pen-level button and the active-slot button (contextual, not in shop). |
| H | Window 37.5 % W x 72 % H (1080p) vs TAE 49 % x 58 % | Change the window scale rule for the Shop only (owner call on width). |
| H | Tabs vs TAE one vertical scroll with headers | Owner call. Copying TAE = one scroll with the four headers. |
| H | Phone sizes not clean; Bundles reward row clips | Run roblox-ui-checker at 390x844 / 844x390 / iPad / 1080p; fix the inner row clip. |
| M | Gift button and gift coverage (3 passes not giftable) | Confirm the Gift button shows in Studio; ask owner about gift products for Coins2x / Luck2x / ActivePlus2. |
| M | Purchase feedback: no green top "<item> purchased!" line | Call `U.feed(name .. " purchased!", "good")` from the shop buy path. |
| M | Cash card: picture overlaps "+$X"; BEST VALUE covers card title | Move the picture right / shrink; move the ribbon above the title. |
| M | Cash layout 3-across, TAE is 2 x 2 + MEGA | Owner call (layout). |
| M | Bundles empty band under a lone card | Let the reward grid grow with the card (or fill it), then shoot. |
| M | Price mismatch in shot (27 / 81 vs 29 / 89) | Check Creator Hub vs the live Roblox price in Studio. |
| M | Clover x3, GoldCash x2 icons | Give the timed boosts their own art. |
| M | Gift refund race: buyer's R$ spent, nothing given | Refund in a form the game supports (owner decides; Gems are off). |
| L | Title case "Shop", ribbons, rainbow buttons, empty states, Grow All in shop | Keep (owner ruling on rainbow); optional polish. |

## 5. Re-shoots NOT DONE (need the Studio lock)
- Shop at 1600x900 vs TAEUI_23 (window size, title bar, Gift button).
- Cash tab, all four cards (row a).
- Bundles with a lone card (row b).
- Phone 390x844, 844x390, iPad, 1080p (row e).
- Batch 4 purchase / OWNED after a real buy (row f).
- Contextual buys reachable: none can be walked in Studio until the SkipHatch / SkipPen / SkipActive buttons exist.

The harness command for the shop shot is `open:Shop` (V18 harness). Shots to use: `Screenshots\V5x_shop_*` (none exist yet; the newest shop shots are V43_06_shop_studs.jpg, V39_06_shop_cash.jpg, V25c_menu_shop_bundles.jpg, V26_menu_shop_boosters.jpg, V20_ui_phone_shop_after.jpg).
