> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Completeness Check 2026-10-10

Read-only static check of `.tools/EggVsEgg/*.luau` (no Studio, no Lune run). Owner ask: "make sure everything is there".
Paths are relative to `C:\Users\<user>\Notes\Roblox\.tools\EggVsEgg\`.

## Gaps, ranked

| # | Sev | Gap | Where |
|---|---|---|---|
| 1 | HIGH | **12 eggs nobody can get.** Mythic / Secret, non-exclusive, in no gacha, no Daily Store slot (Common / Rare / Epic / Legendary only), no level reward, no Daily, no online reward, no code, no bundle: **Goose, Hydra, Fried, Rotten, Kitsune, Cerberus, Leviathan, FrostWyrm, ChickTrain, Rainbow, Celestial, ShadowPhoenix**. They have eggs, critters, meshes, abilities and tests, but zero source. The comment at EggConfig:285 says Mythic / Secret "come from limited bundles, level rewards and events", but only Galaxy has a source (level band 3, Lv 21-30, plus Lv 50). The Mega Egg Bundle is retired. Fusion only upgrades a copy you already own. Trade only moves eggs someone already has. | EggConfig.luau:284-291 (Incubators.Chances = Rare/Epic/Legendary only), :356 (LevelEggs), :1421-1428 / :1520 (level bands), :377 (Daily), :1465 (Bundle, Retired at :1688), :1371 (Codes). Eggs at :204-232. |
| 2 | MED | **Gift Nova Seraph Bundle is "Soon"** (Id = 0). This is the documented placeholder. Server refuses with "Coming soon!". It needs a Creator Hub product plus a line in product_ids.json. | EggConfig.luau:1769; EggMoney.luau:73; EggMoneyServer.luau:155, :325 |
| 3 | LOW | **Dead server handler `H.ClaimGift`** (playtime gifts). No client sends it, `C.Gifts = {}`. Only a selftest calls it. | EggServer.luau:1480; EggConfig.luau:1388; selftest at EggServer.luau:2627 |
| 4 | LOW | **Dead server handler `H.Equip`** (old win-effect equip). No client sender; the cosmetics UI uses `EquipCosmetic`. | EggServer.luau:1555; EggCosmeticsServer.luau:140 |
| 5 | LOW | **Dead `C.LevelEggs` entries.** Levels 2-30 use the bands, so [3] Bunny, [10] Penguin, [20] Lava and [30] Dragon never fire. Only [50] Galaxy is live. Harmless, but it reads like Bunny / Lava have a level source. | EggConfig.luau:356-359 |
| 6 | LOW | **Quest stat hooks with no quest.** `questAdd` is called for Crack / Steal / Hatch, but C.Quests only has Play, Win and Friend. The Quest-bonus handler and HUD row exist, but `C.QuestBonus = nil`. Intentional (BvB copy), no player impact. | EggServer.luau:1003, :1227, :1411, :2595; EggConfig.luau:367 |
| 7 | LOW | **"New offers soon!" text** in the shop when the Daily list is empty. It is an empty-state, not a dead button, and can only show if the Daily Store has 0 rows. | EggShop.luau:222 |
| 8 | INFO | Match Flow note #1 is marked DONE, but it was an "owner call". Pads still auto-join with no [E] prompt, and the note says leave it as is. No code was expected. | Match Flow audit row 1; EggServer padTick |
| 9 | INFO | Retired products are enforced server-side (EggServer.luau:1794, :1820). On the client, hiding relies on the shop lists being config-driven (`C.GemPacks`, `C.GemDeals`, `C.DailyStore`) instead of an explicit `Retired` filter. It works today. Adding a new product to a list by hand would skip the filter. | EggShop.luau:289-296 |

## Verified OK

**(a) Remotes and Acts**
- All 40 client Act kinds have a server handler: Admin, ClaimDaily, ClaimGroup, ClaimInvite, ClaimLevel, ClaimMail, ClaimOnline, ClaimQuest, ClaimQuestBonus, CosBuy, Crate, EquipCosmetic, Fuse, Gift, GiftLimited, Hatch, Launch, Leave, Opened, PartyInvite, PartyKick, PartyLeave, PartyRespond, Pick, Play, QuickJoin, Redeem, Reroll, Robux, Setting, Steal, StoreBuy, TradeCancel, TradeConfirm, TradeOffer, TradeReady, TradeRequest, TradeRespond, TradeWant, Tut.
- PickAny and PickAll are reached through `act(pickMode, id)` in EggMatch.luau:767.
- Remotes Act / State / Match / Fx / Snap are all defined (EggServer.luau:54-64), and `Act.OnServerEvent` dispatches through `H[kind]` (EggServer.luau:2009).

**(b) Eggs**
- All 58 eggs in C.Eggs have a Name, Rarity, Critter, Power and HatchPower.
- All 58 have both an Egg and a Critter mesh in C.EggMesh (60 entries, including Mood#1 and Mood#2).
- All 68 abilities have a Desc. Every Power and HatchPower used exists in C.Abilities, every ability is used by some egg, and every one is referenced in EggSim (Sizzle through its `Puddle` zone at EggSim.luau:1332).
- Obtainable:
  - Rare / Epic / Legendary non-exclusive: Coins gacha, Gems gacha and the Daily Store. Robot, Storm and Kraken are Gems-only.
  - Commons: Daily Store coin slot, level bands, Daily Kitty, starter.
  - Panda: Daily day 7. Owl: Daily day 3.
  - NovaSeraph: Limited and LimitedBundle. RobuxEgg: weekly top-50 reward (EggMoneyServer.luau:208-217).
  - Galaxy: level reward.

**(c) Products and passes**
- All ids in `product_ids.json` (7 passes, 41 products) match EggConfig, including the Gift* ids and GiftTradeSign.
- Only GiftLimitedBundle (Id 0) is missing, as documented.
- Retired and hidden, but they still grant:
  - Retired: Reroll, PickAnyToken, ExtraHeart, ServerLuck, WinConfetti / WinFireworks / WinRainbow, Gems1, Gems7, and the 6 old passes with their Gift products (EggConfig:437). The old Bundle is retired via `C.Bundle.Retired`.
  - Server refuses new purchases and gifts of retired items. Receipts are still processed (`MPS.ProcessReceipt`, EggServer.luau:1911).
  - Pass ownership still works. The Extra Heart offer is gated on `Retired` (EggServer.luau:1117).
- Every live product has a shop entry:
  - Gems2-6 and 8 (via `GemPacks`), Starter, Deal, Store2 / Store4 (Daily Store), GemDeal1 / GemDeal2, KeepStreak, Limited, LimitedBundle.
  - RandomEpic and EggOffer (EggSocial), the Daily Crack / Flyer ids (via the `CosBuy` slots), TradeSign and GiftTradeSign.
  - Store1 and Store3 are intentionally receipt-only.

**(d) UI**
- All 19 windows (Codes, Daily, Eggs, Gift, GiftBundle, Help, Incubator, Mails, Odds, Offer, Online, PickAny, Profile, SelectMode, Settings, Shop, Trade, TradeSign, Updates) have a `U.window` and a `U.refresh`, and each is opened by a real button.
- The Gift dropdown opens Codes / Daily / Online / Updates / Mails.
- Hooks `U.openShop`, `openProfile`, `openSelectMode`, `promptInvite` and `onPlay` are all defined.
- Only "Soon" in the UI is `U.robuxButton`'s Id = 0 state, used only by the Gift bundle.
- No TODO or placeholder strings anywhere in the Egg*.luau files.

**(e) Reward types**
- F.give grants Coins, Gems, Tickets, Xp, Egg and Eggs.
- XpBoost and CoinBoost are granted by EggSocialServer.luau:43-57. Crate is granted by EggProfileServer.luau:13 (and EggCosmeticsServer H.Crate).
- Daily (Coins / Egg / XpBoost / Tickets), level bands (Egg / Coins / Tickets / Crate / XpBoost) and Online track (Coins / XpBoost / CoinBoost) are all handled.
- Quest stats Play, Win and Friend are all fed (EggServer.luau:1168, :1180; EggSocialServer.luau:752).

**(f) BvB Copy Audit DONE rows**
All spot-checked in code.
- **Economy:** Price10 6000 / 600, Price100 6000 (EggConfig:1733 and selftest); Gems machine 58 / 33 / 9 and Coins 79 / 19 / 2; GemsOnly Robot / Storm / Kraken; 6-pack gem ladder; Starter 49 with Robot; Limited bundle has no BundleGems or BundleCoins; quests Play 10 / Win 3 / Friend at 200 coins; tickets in level bands; Daily day 5 x2 EXP.
- **Fight:**
  - All rarity Mult and Pow are 1; every egg Radius is 11/6 (EggConfig:269).
  - Tick interval 0.5, PoisonSlow 0.85, Bombs 1.25 s / 15 damage, Electric stun 3 s on 8 s, Cell split 3, FightMax 60, ImpactMin and ImpactMax set to 1.
  - Shrink, WallDmg, Yolk, cheer and anti-stall are removed (grep finds only the comment).
  - Aim titles exist (EggMatch.luau:787-914); only the KO shake remains.
- **Lobby / HUD:** Michroma loading font; 66 px touch quest buttons with the 26 px cap; head and "+" next to Play; quest-row fade; coin and gem icons both 80 px; no standalone Daily topButton (only Settings and Profile).
- **Map:** path half-width 10; glass colour (40,95,185); PanelLine strips; NeckGlow bars; shop slabs with neon edge; spotlight beam parents first.
- **Rolling:** 10 px dividers, one orange centre line, one outline.
- **Progression:** profile "Wins" / "Win Rate".
- C.Codes has UPD1-3, matching the Updates log.

**Not checkable here (needs Studio):** that builder items actually exist in the live place, such as the shop slabs and neck bars.
