> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Build a Nest

> **Updated 2026-10-03: Mega Nest is cut. Personal nest only.** Do not build a server-wide Mega Nest.


> **Claude: read [[Build a Nest - Claude Playbook]] first** - everything learned so far (rules, install, testing, publishing, Creator Hub, Studio tricks, systems map).

> **2026-10-03 shop update:** `C.LimitedPack` (change Ends/Rings for the next pack), `C.Exclusive` pack-only rings (no tier), `C.AllPieces`, `C.Gifts`, `C.ServerLuckMinutes`, `C.GroupId`, `C.ChestReward`. Gift store `BuildANest_Gifts_v1` (Studio: `BuildANest_Gifts_Studio_v1`) - ADD AN RTBF TEMPLATE for it. Server luck = RS attribute ServerLuckUntil, `luckOf(d)`. Selftest 59.

> **2026-10-03:** plots PLOT_D 100 x PLOT_W 92 (PLOT_X 108), island 336 wide. RollStation at hx-18, z +32, lever on the inner side; CollectPad z -32. RTBF templates live for all 3 stores. Owner user id 3744109040.

> **2026-10-03:** RollStation at center + inward*28 + z 28 (mirrors CollectPad at z -26). Max Players 6.

> **2026-10-03 later:** tutorial = NestClient `tutorial()` + `rollStep()`; extra steps use profile `Tut` (0 collect from nest, 1 roll again + buy, 2 done; old saves = 2), server fires `TutorialDone`. Lever = LeverBase/LeverSide/LeverCap/LeverSlot (pivot)/Lever/Knob; client `leverTo(s, angle, time, style)`. No OddsSpot / ROLL ODDS board. TitleAnchor above the lever.

> **2026-10-03:** Claude publishes (Alt+P) after every finished change. Boost product `Boost2x` (6 R$, 15 min, `d.BoostUntil`, attribute BoostUntil, `C.BoostMinutes`). No Robux signs in the world any more (robuxSign removed). CollectPad = flat cylinder (height is Size.X); NestClient spins `CollectDash` parts. Mailbox per plot (`mailbox()` in NestWorldBuilder). Selftest 52.

> **2026-10-03: no Mega Nest any more** (owner disliked it): no World.MegaNest, no boost / egg rain, `C.Multiplier(rebirths, friends, owns2x)`. Podium shapes: `ringLook()` in NestClient (extra parts per ring, `s.extras`), box = separate part `PodiumBox`.

> **Analytics (2026-10-03):** NestServer `track(p, funnel, step, item)` (recurring funnels in `FUNNELS`, a GUID per session in `sessions[p]`), `economy(p, d, source, amount, kind, sku)` (currency "Cash"), `progress()` (Rebirth, Best Ring), custom event "Rolled" (CustomField01 = rarity). The client fires `Action "Opened" <window>` for step 1. Keep at most 10 funnels (the dashboard limit). Selftest 50.

> **2026-10-03 later:** `C.StartPending` = 300 (any first roll is affordable). Onboarding funnel in NestServer `funnel(p, d, step)` (AnalyticsService:LogOnboardingFunnelStepEvent), profile field `Funnel` (99 = save from before the funnel, never counted). Selftest 48.

> **2026-10-03: roll animation + offline popup + reference HUD.** The server only picks the ring and bumps the `Rolls` attribute; NestClient draws the mystery box / shuffle / reveal for every plot (`workspace.MyPodiums`, client-only). Roll = `C.RollSeconds` 4 s (Faster Roll 2 s); BuyOffer is refused until the reveal and clears `Offer`. Offer is cleared on join. Offline cash goes to `OfflinePending` -> popup (CLAIM / CLAIM X3 product `OfflineX3`). RollStation adds Border, LeverRod, LeverSlot (the lever's pivot); Pedestal is now a glowing neon disc. Keys B (build) / Q (pickup). Test hook: `NestTest:Invoke("offline", amount)` opens the popup. Selftest 45.

> **Update 1 (2026-10-02 late night): rolling + Build and Kill Zombies look.** References: [[Reference Images]] (Build and Kill Zombies section).
> - Loop: collect cash -> NEST PARTS roll station on your plot: pull the lever (free, 1.2 s; Faster Roll pass 0.6 s) -> a random ring shows on the pedestal with "1 in N / rarity / price" -> Buy with cash -> BUILD MODE panel -> tap a glowing spot. The ROLL ODDS board shows exact odds. Pool = best ring tier +-2 (`C.RollOdds`), weights 100/45/20/9/4/1.8/0.8/0.35. No restock shop any more.
> - Look: lime 4x4-stud checker grass, lavender plates, MaterialVariants "Studs" (1 stud/tile) + "StudsChecker" (8 studs/tile) on every part, brighter lighting + ColorCorrection. Textures made by `.tools/BuildANest/img/make_textures.py`.
> - Loading screen `ReplicatedFirst.NestLoading` (~1.5 s). What's New popup (`C.NewsVersion`, bump it every update). Nest Index on the Nests button.
> - World contract: PlotN.RollStation{Pad, Pedestal, Lever, Knob, TitleAnchor, OddsSpot} replaces UpgradeSpot. Lever + odds board sit on the +Z (outer) side so they never block Home -> nest.
> - Tests: selftest = **41 checks**. Passes 2x Luck / 4x Luck / Faster Roll / 2x Cash + Starter Pack + 5 cash packs + the Welcome badge are live (ids in NestConfig, list in [[Asset IDs]]). Studio uses DataStore `BuildANest_Studio_v2`; live uses `BuildANest_Profiles_v2`.
> - Map decor = the owner's tree + grass clump models (data inside NestWorldBuilder.luau, originals in ServerStorage.DecorTemplates). Icons = Free Icon Pack 256px "1st Outline" only. Music 1840684529 "Cool Vibes" (was 9039523277 until 2026-10-04). Loading screen ~2.9 s + SKIP.

> **v2 (2026-10-02) replaces the v1 climb loop below.** Spec: Build a Nest - Racetrack-Style Spec · Plan: 2026-10-02-build-a-nest-v2 · Progress/rulings: 2026-10-02-build-a-nest-v2 - progress
> - Racetrack-style: collect cash at your pad -> buy the one next piece at the UPGRADES sign -> Build mode, tap a glowing spot -> each ring adds height + $/s. 8 pieces from Twig ($2/s) to Rainbow ($250K/s).
> - Nest Shop restocks every 5 min (same stock on every server). Offline cash (8 h cap) waits at the Collect pad. Rebirth: plot 3x3 -> 6x6, taller stacks, +50% cash, keeps nest + bird look. Codes NEST1 / EGGRAIN. +10% cash per friend. Mega Nest filled from everyone's income in this 2026-10-02 v2 note; it was cut 2026-10-02 night. Do not build it.
> - HUD per spec: Nests / Home / Leaderboards, Store / Rebirth / Codes, cash + friend boost, Build / Pickup. Tutorial spotlight dims everything but the next button. Robux signs: 2x Cash (49 R$) at every plot + hub; Restock Now (19 R$) in Store. Product ids are 0 until created on the dashboard (free in Studio, "Coming soon" live).
> - Tests: `ServerStorage.NestTest:Invoke("selftest")` (26 checks in v2; 33 since Update 1). Store `BuildANest_Profiles_v2` (new RTBF template needed before publishing).
> - Set Max Players to 6 (6 plots).

Second game. Idea and brief from the Grok Bot team: [[Ideas/Build a Nest]], Build a Nest - Claude Prototype Brief, [[Graph/Build a Nest]], Mega Nest. Studio seat specs: Seats.

- Studio place "Build A Nest [🐦]": placeId `119938059621807`, universe `10768992924`, owned by user 3744109040.
- Fantasy: personal nest only (Mega Nest cut 2026-10-02). Build pieces, hatch birds, cash per second.
- Store line accepted (no Mega Nest): Welcome to Build a Nest; build nest, hatch birds, cash every second; build nest, hatch birds, collect cash, make plot bigger, rebirth and grow taller, earn cash offline; like/favorite/invite friends. Older draft: build nests, hatch birds, and climb higher to grow your bird empire.

## Version 1 (vertical slice), built and play-tested 2026-10-02
- **World:** a grass island with the giant Mega Nest tree (102 studs) in the middle and 8 player trees in a ring. Each tree has 3 branches with nest spots at 14 / 36 / 62 studs. Builder: `.tools/NestWorldBuilder.luau` (rebuildable).
- **Code:** in `.tools/BuildANest/`, installed into Studio:
  - `NestConfig` (ReplicatedStorage ModuleScript): every number.
  - `NestServer` (ServerScriptService Script): saves, plots, nests, eggs, income, climbing, Mega Nest, egg rain, Studio-only test hook `ServerStorage.NestTest`.
  - `NestClient` (StarterPlayerScripts LocalScript): HUD, tutorial arrow, birds flapping, egg timer, Mega Nest world bar + gold fill, sounds, celebrations.
- **Loop (the first reward comes in under 30 s):**
  1. Spawn at the foot of your tree, with an arrow showing the way.
  2. Press E to build your nest (free). You're lifted into it.
  3. The first egg hatches in 8 s, and the bird earns 2 coins every 2 s.
  4. Climb to 36 studs (60 coins, 2x income) and then 62 studs (400 coins, 4x income). You're lifted into the new nest each time.
  5. Extra eggs cost 30 / 60 / 120 / 240 / 480 coins, up to 6 birds.
  6. Donate 10 coins at a time (HUD button anywhere, or the pad at the Mega Nest). When the bar fills, everyone gets golden egg rain (15 coins x your height multiplier per egg) and 2x coins for 60 s. The goal then grows 25%.
- **You live in your nest:** after building, climbing or respawning you stand in it, facing the island, so you can see the height (World Lead / Camera Lead). Jump down any time; there's no fall damage.
- **Mega Nest is always visible:** a bar at the top of the HUD, a bar floating above the tree, and gold rising inside the nest.
- **Save:** DataStore `BuildANest_Profiles_v1`, key = UserId, session lock, UpdateAsync only, autosave every 60 s, on leave and on shutdown. If loading fails the player is kicked, never given an empty save. Verified: rejoin restores coins, nest, height and birds.
- **Tutorial words** (grade-3, one action per line): "Go to your tree. Build a nest!" → "Your egg is hatching!" → "Your bird gets coins. Save 60 coins!" → "Tap Climb. Go higher!" → "Give coins to the Mega Nest!"
- **Out of scope for v1** (brief): raids, Robux shop, VIP, migrations, cosmetics polish, badges.

## Tested 2026-10-02 (Studio play)
Build with E, first hatch, income, climb x2 (camera + lift), buy egg + hatch, donate fill → egg rain + 2x, golden egg pickup (+30), rejoin restore. Console clean.

## Code review 2026-10-02 (roblox-reviewer), fixed and retested
- **High:** an autosave could re-lock a save after a player left, so their next join was kicked for up to 3 min. Fix: the profile is taken out of the table before the leave-save runs, and a fast rejoin on the same server waits for that save.
- **Medium:** the bird animation now skips nests more than 160 studs from the camera and has named wings (no per-frame math). The egg timer updates in a slow loop. Streaming-safe lookups in the tutorial. The camera always goes back to normal after a climb.
- **Low:** golden eggs only pay a player within 12 studs. Removed an unused per-2 s network message. Small safety checks.
- Left for later: `--!strict` types, and removing the unused "Build" remote action (harmless).

## Owner reference: Build a Racetrack (2026-10-02) - see [[Reference Images]]
- Layout: 3 plots left, 3 right, hub in the middle (Grow a Garden style), server size 6.
- Tutorial: dark screen with only the next button lit up, one big sentence at the bottom.
- Robux signs in the world next to what they sell.
- Thumbnail idea for us: before/after split ("1 twig nest, 2/s" vs a giant treetop bird empire). Only show what the game really has.
- Store page: one emoji line per feature, codes, group bonus.

## Next (ideas, not built)
- Polish the map with the world-builder skill: bushes, rocks, flowers, a sign at each tree with the owner's name.
- Bird roles from the brief (gather / guard / scout) and rarity (with odds shown if eggs ever cost Robux).
- Badges for real firsts (first hatch, first climb). No Mega Nest donation badge. Mega Nest is cut.
- Daily reward, codes and Saturday drops (LiveOps plan: Nest Drop → Egg Rain → Migration → Rare Flock).
- Thumbnail and icon (Thumbnail Coach: one hero bird + nest canopy).
- Before publishing: RTBF template for `BuildANest_Profiles_v1 / global / {UserId}`, maturity questionnaire, server size (8 plots = 8 players).

## Two podiums (v53, 2026-10-03)
- Each plot (96 x 80) has NEST PARTS (rings, make cash) and BIRDS (best bird boosts all cash +10% .. +2000%) side by side at the back, levers in front. See [[Changelog]].

## Notes for Claude
- In this place, Studio sometimes allows script creation and sometimes doesn't (capability-limited thread after a restart). Fallback: the owner adds empty scripts.
- Fast install: serve `.tools/BuildANest` with `python -m http.server 8766`, then in Edit mode turn `HttpService.HttpEnabled` on, `GetAsync` each file into `.Source`, and turn HTTP off again.

- Roblox reference used by this game: Roblox Wiki - e.g. DataStoreService, ProcessReceipt, Simulator Genre, Rebirth Systems, Mobile UI Design, Retention Metrics.

- See also: Build a Nest Hub (diagrams, timeline, gallery) · [[Swoozy HQ]]
