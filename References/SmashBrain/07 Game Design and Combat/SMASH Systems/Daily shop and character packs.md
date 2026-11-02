---
title: Daily shop and character packs
tags: [economy, shop, packs, ui]
date: 2026-10-10
---
# Daily shop and character packs (192)

## For players
The SHOP page is a revolving **Daily Shop**: 3 skins that change every day (UTC midnight, "LEAVES IN" timer) and a **Character Pack** as the 4th tile. Buying a pack darkens the screen, the pack flies in, "CLICK TO OPEN", the tip tears off along a jagged foil line (5 frames), the strip flies away, light spills out and the hero card **jumps out** of the pack. Mythical pulls pause and shake harder first, with rays and sparks (anticipation), then play the reveal music.

![Pack](../../91%20Shared%20References/Reference%20Collections/pack192-final.png)
![Tear sequence](../../91%20Shared%20References/Reference%20Collections/pack192-tear-sequence.png)
![Credit coin](../../91%20Shared%20References/Reference%20Collections/coin192.png)

## Rules (owner)
- Price: **1,750 Credits** per pack. Duplicates refund 150.
- Odds (owner 2026-10-13, overrides 61/28/8/3): Common 50%, Uncommon 25%, Rare 14%, Legendary 8%, Mythical 3%. Common heroes are free, so a Common pull counts as a duplicate (150 refund).
- Heroes are now **locked unless owned**: Common (Spider-Man, Batman, Green Arrow) are free; everything else comes from packs. Staff own everything.
- Daily skins come only from the released skin list; a skin can only be bought on a day it is in the shop (staff exempt).
- Pack art uses our **real in-game hero renders** (Superman, Spider-Man, Goku, Batman, Iron Man), not AI art. All text uses the menu font (Oswald Bold, caps, black outline).

## Where
- `ReplicatedStorage.SpiderCombat.Shop192`: price, odds, rarity lists, daily rotation (`Today`), `Roll`.
- `ServerScriptService.UniverseRounds`: `Economy.OpenPack192` (server roll, `Owned["Hero:<id>"]`, refund), purchase rule for today's skins, `daily` in the State payload, `OwnedHeroes192` player attribute.
- `Release192.Owns/Playable`, `CampaignService162.CanUseHero` (hero locks), `UniverseMenu` lock text "Pull it from a Character Pack".
- `StarterPlayerScripts.DailyShop192`: shop page + opening animation (source `Blender/UI192/DailyShop192.client.luau`).
- Art: `Blender/UI192` (Figma file SmashUniverse Hero Cards 191: "Character Pack 192 v2", "Tear 192", "Daily Shop 192", "Credit Coin 192"). Hero renders: `Blender/UI192/heroes` (cut out from in-game captures with `matte192.py`). Export sheet matte: `sheet192.py`.
- Image ids: full 138251375593566, body 122912047285500, tear frames 120763655120792 / 95398244354712 / 80625993900420 / 124713641721954 / 125627407532659, edge 85219658819979, flap 135585986109818, coin 106925873443816.
- Reveal music: owner upload 122203213204144 was rejected by Roblox moderation (copyright). Now APM licensed "Symphony #9 - Finale Ode To Joy" 1836280076 (SpiderCombat attribute PackRevealSound192), preloaded at join, fades after 20 s. Star sparks and rays removed from the opening (owner); the revealed card floats with a shine sweep; Mythical music starts as the card jumps out.

## Inked Steel shop page (224, 2026-10-12)
The SHOP page is now the owner's canvas "Shop" (UIHandoff220 Shop.dc.html), built on the canvas's 1520 px grid (canvas x-40, y-82) with exact measured boxes and scaled to the menu page by one UIScale. 3 skin cards (metal, rarity-coloured 6 px top, rarity gradient art + halftone, live 3D preview, slanted rarity tag, name / "<hero> skin", gold price button or steel OWNED / EQUIPPED), the Character Pack card (cut corners, purple, rays, pack art, odds bar + coloured labels, purple OPEN PACK button) and GET CREDITS row (4 metal cards, coin, amount, bonus tag, green R$ button, gold border on BEST VALUE). Skin rarity = item.rarity, else price tier (2500+ Legendary, 1500+ Rare, 800+ Uncommon). Soft shadows (owner rule).
- Source block: `Blender/UI224/ShopPage224.lua` (spliced into DailyShop192 between the helpers and the pack-opening code; backup DailyShop192_pre224). Renders: `Blender/UI224` (headless Chrome of the canvas CSS): btn_gold/steel/purple/green + tag (9-slice, SliceCenter 32,0,208,2H, SliceScale .5), pack_card, halftone tile, shadow9.
- Image ids: gold 82463185210988, steel 97903498529786, purple 121721013314769, green 75497022555473, tag 128144012911703, pack card 75067434591349, halftone 98468911463020, shadow 107605426535013.
- Barlow Condensed is not a Roblox font: Roboto Condensed SemiBold stands in.

## Weekly Mega Pack (2026-10-11)

[Quests](Daily%20and%20weekly%20quests.md) award a saved Mega Pack for completing all five weekly objectives. Free reward only: fixed Rare 70%, Legendary 23%, Mythical 7%; never Common/Uncommon. Reuses the existing tear/reveal with a MEGA PACK label. Duplicates refund 150 Credits. Inventory consumption and unlock/refund save atomically.

Related: [Economy shop and skins](Economy%20shop%20and%20skins.md), [Public release](Public%20release.md), [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)

## Robux credit packs (2026-10-10)
- "GET CREDITS" row: 2,500 Credits = 99 R$ (3717855174), 7,000 = 249 R$ (3717855241, +10%), 15,000 = 499 R$ (3717855310, +20%), 32,000 = 999 R$ (3717855363, BEST VALUE). Created 2026-10-10 (Roblox left Managed Pricing on). Coin stacks grow with the pack; green Robux buttons use the Figma "Robux Icon 192" (115205108900726). Menu font throughout.
- Server: `MarketplaceService.ProcessReceipt` in UniverseRounds. Each PurchaseId is stored in `Receipts192` in the same atomic profile write as the Credits, so a receipt is never granted twice; it returns NotProcessedYet until the save succeeds (Roblox retries).
- Product ids live in `Shop192.RobuxPacks` (`productId=0` shows COMING SOON). Developer products not created yet: Creator Dashboard > Smash Universe (universe 10766419677) > Monetization > Developer Products.
![Robux icon](../../91%20Shared%20References/Reference%20Collections/robux192.png)
