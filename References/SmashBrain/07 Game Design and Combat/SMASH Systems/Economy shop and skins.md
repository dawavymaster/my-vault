---
title: Economy shop and skins
tags: [economy, shop, skins]
---
# Economy shop and skins

## For players
Players earn Credits and spend them on hero skins in the SHOP tab. Equipped skins show in matches and in the COLLECTION tab. The game's owner owns every skin.

## Where
- Embedded inside `ServerScriptService.UniverseRounds`:
  - `SkinService`: the skin catalog and `Apply`, which builds the `SkinVisuals` model.
  - `Economy`: profiles, purchases and rewards.
- Remote: `ReplicatedStorage.UniverseRound.Economy`.
- Cosmetic builders: Skin089, Skin133, Skin134, Skin153, LanternSkinConstructs096, LanternCorpsSuit115, LanternCorpsConstructs115, YellowBatman099 (all in ServerScriptService).
- SkinAtelier: the shop name used by the owner. No script with that name exists in the export, so the instance path is unknown.

## How it works
- Client actions on `Economy`: `State`, `Purchase` (skinId) and `Equip` (skinId, hero). The server never trusts client balances, prices or ownership.
- Server-to-client messages: `State`, `Result` (ok, code, message) and `Reward`.
- `Economy.Reward(player, amount, reason)` is server-only, takes 1 to 5000, and also fires `ServerStorage.LeaderboardEvent187`.
- Player attributes: `ProfileReady`, `ProfileStatus`, `Credits`, `EquippedSkin_<Hero>`, `TotalCreditsEarned`, `LastProfileSave`.
- Admin grants go through `Economy.AdminGrant134`.

## Catalog (15 skins; price in Credits)
- Green Lantern:
  - Yellow 650, Orange 850, Blue 800, Red 900, Violet 950: Epic.
  - Indigo 1100, Black 1250: Legendary.
  - White 1500: Mythic.
- Spider-Man: Venom 1200 (Legendary), Venom Spider-Man 800 (Epic).
- Superman: White Lantern Superman 1100 (Legendary).
- Batman: Yellow Lantern Batman 1000, The Batman Who Laughs 1300 (both Legendary).
- Flash: Wally West 700 (Epic), Mobius Chair Flash 1450 (Mythic).

## Key tunables
STARTING_CREDITS 900, MAX_CREDITS 100,000,000, reward cap 5000 per call. Reward amounts are listed in [Match flow](Match%20flow.md).

## Known issues and history
- 2026-10-12: collection click = equip/unequip toggle (no longer opens the shop); daily shop tile UNEQUIP.
- 083: economy store.
- 179: the owner owns every skin.

- 2026-10-25 Skins327 (batch 2, staff-only until owner release): Kingdom Come Superman, Superman-Prime (golden), Green Lantern Batman, OG Captain America (striped heater shield replaces the held round shield), OG Thor. Module Skin327 and templates in ServerStorage.SkinTemplates327. References: [Skins batch 2 references](../../91%20Shared%20References/Reference%20Collections/Skins%20batch%202%20references.md).

Related: [Data and persistence](../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md), [Leaderboards](Leaderboards.md), [Hero looks and costumes](../../05%20Models%20and%20Materials/SMASH%20Production/Hero%20looks%20and%20costumes.md), [Match flow](Match%20flow.md), [Game overview](INDEX.md)

## Robux offers (332, 2026-10-26)
- Starter Pack: 10,000 Credits + Sukuna, 399 R$, offered 10 days from first join (Monetization310 `days=10`); existing players got one fresh 10-day window (UniverseRounds `StarterReset332`). VIP card in the lobby HUD shows no timer; the Mega Pack countdown is only inside the VIP window. Earned Credits are x2 for everyone (REWARD_MULT332), VIP doubles again.

Related: [Daily shop and character packs](Daily%20shop%20and%20character%20packs.md)
