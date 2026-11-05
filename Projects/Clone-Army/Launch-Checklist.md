---
title: "Clone Army Launch Checklist"
created: 2026-11-05
type: design
status: active
tags:
  - clone-army
  - deployment
  - checklist
up: "[[Projects/Clone-Army/README]]"
related:
  - "[[Deployment/CI-CD-Pipelines]]"
---

# Clone Army Launch Checklist

## TL;DR
- **Build from Rojo, never from the Studio test place.** The test place holds hand-trimmed copies (a slim Logger, a spec shim, `RunSpecs`). Use `rojo build Projects/Clone-Army/default.project.json -o Projects/Clone-Army/build/CloneArmy.rbxlx` (prod: 25 modules, no tests). Tests use `test.project.json`.
- **Blockers (§1):**
  - Dashboard pass and product IDs
  - Publishing the place and turning on DataStore access
  - A 2-player raid test
  - A save and rejoin test
  - The experience questionnaire
- **Armies and pets are visible to everyone** (built 2026-11-05, §2). Test it in the 2-player session (§1 #6).
- **Verified 2026-11-05:** both builds succeed, selene and luau-lsp are clean, specs pass 47/47, no secrets in the code, and every Studio-only path is gated by `RunService:IsStudio()`.

## 1. Blockers (before anyone outside can play)
| # | Task | Who | How to verify |
|---|---|---|---|
| ~~1~~ ✅ | Build `build/CloneArmy.rbxlx`, open it in Studio, play solo once | You | HUD, lane, egg stands and shop all appear; no red errors in Output |
| ~~2~~ ✅ | Publish to a **private** place, then Game Settings → Security → **Enable Studio Access to API Services** | You | Output no longer shows `DATA_201 … publish this place` |
| ~~3~~ ✅ | Save test: earn clones and coins, hatch a pet, leave, rejoin | You | Clones (plus offline gain), coins, pets, vault, rebirths and zone all restored |
| 4 | Create 5 gamepasses and 3 developer products (Creator Dashboard → Monetization), paste the IDs into `src/shared/ShopConfig.luau`, rebuild | You | Shop buttons open the real Roblox purchase prompt instead of "Coming soon" |
| 5 | Test purchase of a product, then rejoin | You | Coins or the pet arrive once; rejoining doesn't grant again (receipt id stored) |
| 6 | 2-player test (Test → Clients and Servers, 2 players). Temporarily raise the starting clones in the Studio copy so both can raid | You | Each player sees the other's army (6 units) and pets. Defender sees the banner, loses coins or a vault egg, gets 🛡 3:00; attacker's cooldown shows |
| 7 | Experience Questionnaire (content maturity) and **Paid random items** declaration | You | Lucky Eggs changes egg odds; both odds tables are shown on every egg sign |
| 8 | Set a server size (suggest 8–12: raids need targets, the lane is per player) | You | Settings → Places |

**Live place (2026-11-05):** "+1 clone army", place `134954365186989`, game `10774788545`, published from the clean Rojo build with API access on.
- **Save test passed:** clones, coins, walls, pet and daily state all restored after a restart; offline gain was granted.
- **Leaderboard:** online ("No rebirths yet").
- **Analytics:** onboarding and economy events confirmed firing.
- **Old test-place game** (`10774786088` / place `130424504719605`): make it private or archive it.

## 2. Product gaps found during the build (should fix before marketing)
| Gap | Why it matters | Suggested fix |
|---|---|---|
| ~~Armies and pets only visible to their owner~~ ✅ 2026-11-05 | — | Built from replicated attributes (`Clones`, `Rebirths`, `PetRarities`). Others: 6 units, nearest 8 armies within 250 studs |
| ~~Raids have no visuals~~ ✅ 2026-11-05 | — | Charge cinematic plus a VICTORY/DEFENDED burst, shown to everyone nearby (README §14) |
| ~~No onboarding~~ ✅ 2026-11-05 | — | 5-step tutorial with a banner, button pulse and guide beam (README §11) |
| ~~No audio~~ ✅ 2026-11-05 | — | 7 sound effects in `SoundConfig` (README §12). **Before launch:** listen to the 4 community-sourced ones (tap, merge, coin, raid) and swap any you don't like |
| ~~Mobile layout unchecked~~ ✅ 2026-11-05 | — | Responsive UIScale plus `tools/layout-check.js` (README §15). **You:** take a quick look in Studio's Device Emulator (iPhone SE landscape) |
| ~~No retention hooks~~ ✅ 2026-11-05 | — | Daily streak, codes (`src/server/CodeList.luau`), Top Rebirths board (README §13). **Before launch:** pick launch codes, and check the board fills in on the published place |

## 3. Operations
- **Analytics:** add AnalyticsService funnel events (first wall, first egg, first rebirth, first raid, purchase) to check the balance curve ([[Projects/Clone-Army/README#9. Balance Pass (2026-11-05)]]) against real players.
- **Versioning:** tag `clone-army-v0.1.0` at the first public publish and start a `CHANGELOG` entry ([[Deployment/CI-CD-Pipelines#4. Release]]).
- **Rollback:** Creator Hub → Place → Version History. The DataStore schema is `DATA_VERSION` 5. Never roll back past a schema change without a down-migration.
- **Moderation:** names on the raid board and leaderboard come from Roblox (DisplayName, GetNameFromUserIdAsync), which are already filtered. The only typed text is the code box, which goes to the server and is never shown to other players, so no TextService filtering is needed.

## 4. Done (verified 2026-11-05)
- [x] Prod and test Rojo builds succeed (prod: 25 modules, 1 Script, 1 LocalScript, 204 KB, no specs)
- [x] selene 0/0, luau-lsp strict 0 errors (sourcemap from `test.project.json`)
- [x] Specs 47/47 in Studio (Clone, Lane, Pet, Raid, Shop)
- [x] Secret scan: none
- [x] Studio-only code (Training Dummy, DevGrant) is gated by `IsStudio()` and never created live
- [x] Purchases are idempotent (receipt ids, `SaveNow` before `PurchaseGranted`)
- [x] Raids can't be bought (`ShopConfig` spec)

## Related
- [[Projects/Clone-Army/README]]
