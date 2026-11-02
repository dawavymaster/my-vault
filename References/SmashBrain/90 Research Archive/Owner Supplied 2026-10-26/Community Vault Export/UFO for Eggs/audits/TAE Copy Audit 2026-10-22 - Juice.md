> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: juice (sound, pops, count-ups, particles, shake, camera, fly-to-counter, idle)
updated: 2026-10-22
tags: [ufo-for-eggs, audit, tae-copy, juice]
---
# TAE Copy Audit 2026-10-22 - Juice

READ-ONLY. Sources: `references/Throw-an-Egg-Look.md`, `Sound Kit.md`, earlier `Juice Spec 2026-10-16`, `Juice Sound R1 2026-10-18`, code in `.tools/UFOForEggs` (grep + graphify-out). TAE has no audio footage (Sound Kit / Juice Spec: "Sounds = UNKNOWN"); TAE reference frames are stills in `Reference Images/UFO for Eggs/video` (PROG_*, SAEV_*), so sound rows are "own kit", not a TAE copy. Confidence: code facts HIGH (read today); TAE behaviour MED/unknown; nothing was run in Studio.

## What is already good (do not redo)
- Sound: `U.sfx` pool + priority + ducking, SoundGroups, loops, `U.cue` keys (UfoUISound).
- Pops/tweens: button hover 1.07 / press 0.9 (`UfoUI.luau:379-382`, `UfoHud.luau:158-162`, `:461-466`), window open Back 0.85 -> 1 + fade and close anim (`UfoUIWindow.luau:325-333`), `U.pop` / `U.numPop` / `U.claimFx` (`UfoUISound.luau:527-551`).
- Count-up: Money / Gems ease (`UfoHud.luau:741-754`), slow ease on collect (`UfoUI.luau:1507`), run size count-up (`UfoRun.luau:1487`).
- Particles: pooled `U.burst` kinds; launch, extraction, caught, hatch crack / reveal ladder (UfoHatch), pen upgrade.
- Shake / punch: `U.shake` + `R.camBase` (no lerp feedback), launch 0.35 / 0.6, land, extract, caught 0.8, rebirth 0.6, FOV kick on PERFECT / GREAT and touchdown. Touch capped 0.5.
- Fly-to-counter: coins on COLLECT + offline claim only (`UfoUI.luau:1507-1540`).
- Idle: Shop twitch, gift glimmer, offer bob, event chip pulse, rebirth-ready pulse, hatch egg wobble.

## Ranked gaps
Rank = how much a kid notices. Effort S < 30 min, M < 2 h, L > 2 h.

| # | Moment | TAE does | We do | Fix | file:line | Effort |
|---|---|---|---|---|---|---|
| 1 | Robux purchase succeeds (pack, pass, boost) | Shop "pop" + reward feel (SAE/TAE shop windows show ray burst cards; purchase feedback itself UNKNOWN) | Sound only: `purchaseRobux` cue. No confetti, no card pop, no number pop | On `bought` also `U.confetti(30)` + `U.pop` on the pressed button (track last tapped button in `U.buy`/`U.buyPass`); skip when ReducedMotion | `UfoUISound.luau:635-641`, `UfoUI.luau:724-735` | S | **DONE 2026-10-22**
| 2 | Daily / Gift / Quest / Level claim pays coins | Cash goes to HUD; PROG frames show claim chests | Text pop (`U.claimFx`) only. Coins never fly to the Money label; `U.collectFx` is called only by UfoPlot | Call `U.collectFx(button, cash)` in each claim when the reward has Coins (needs cash amount from `U.rewardText` data); Gems variant of fly (see #4) | `UfoHud.luau:923, 1118, 1209`, `UfoSocial.luau:426`, `UfoUI.luau:1507` | M | **DONE (Hud claims + UfoSocial daily)**
| 3 | Level becomes ready (auto level-up) | Level reward pill is a "claim me" beat (TAE exact: UNKNOWN) | Nothing fires when `LevelReady` turns true: no sound, no pill pulse, no burst. Juice only on the later claim tap | In `onState` detect false -> true: `U.cue("levelReady")` (or LevelUp), `H.twitch`/pulse pill, gold shine loop while ready, `U.numPop(pill, "LEVEL UP!")` | `UfoHud.luau:926-940` (state handler), pill `:916-923` | S | **DONE**
| 4 | Gems gained (wheel, quest, codes, shop) | Gem counter pops | Number eases up, no fly, no pop on the Gems row | Generalise `collectFx` to a `kind` arg (Coin / Gem icon, `U.targets.Gems`); pop the row via `U.pop` on change | `UfoUI.luau:1507-1540`, `UfoHud.luau:741-754` | M | **DONE**
| 5 | Spend coins (buy upgrade, shop) | Cash drops, buy pop | Counter just eases down; no flash, no coin-out. Cannot-afford = toast + `Error` sound only (no shake) | On Coins decrease: brief red text flash on Money label. On "Need $X more": `U.uiShake(moneyLabel)` + `U.uiShake(button)` (uiShake is used only by UfoHatch) | `UfoHud.luau:741-754`, `UfoStands.luau:111`, `UfoShop.luau:35` | S | **DONE (Stands + Shop run-refuse shake)**
| 6 | Stand upgrade bought (Speed / Thrust) | SAE "+N" pops at the board (our thruster pad) | `P.upgradeFx` pops sparkles + sign only for `PenCapacity`; Speed / Thrust get Purchase sound + confetti 20 + stat-row pulse. No sparkle burst at the stand, no "+N" pop | In `upgradeFx` add a `U.burst("Sparkle")` at the stand part and `U.numPop` "+1 Speed" over the HUD stat row for all ids | `UfoPlot.luau:1285-1303`, `UfoStands.luau:105-118`, `UfoHud.luau:1237-1259` | M | **DONE**
| 7 | HUD Thrust / Speed number | Late HUD frames show big x-numbers (PROG_22) | `thrustL.Text` / `flightL.Text` jump to the new value; only the row pulses | Small count-up (0.3 s lerp like Money) for Thrust and Speed rows | `UfoHud.luau:1249, 1257` | S | **DONE**
| 8 | Index claim / Offline claim button | Claim chest feel | Index claim = sound only (`U.cue`), no `claimFx`, no confetti even for CLAIM ALL | `U.claimFx(card)` per card; confetti 20 for CLAIM ALL | `UfoIndex.luau:100-108` | S | **DONE**
| 9 | Inconsistent claim sounds | n/a | Level uses `U.sfx("LevelUp")` (`:923`), daily/gift/quest use `U.cue(...)` keys, Limited claim uses raw `Ding` (`:1890`), Trade uses raw `Pop` / `Chime` | Route all through cue keys (sfx_lint already lists 24 keys "pending other seats") so Sound settings and ducking behave the same | `UfoHud.luau:923, 1890`, `UfoTrade.luau:104, 135, 173, 181`, `UfoFuse.luau:239, 374` | S | **DONE 2026-10-22 (Trade/Fuse; V97: UfoHud LevelUp x3 + Limited claim now U.cue levelUp / limitedClaim)**
| 10 | Main (Throw) button idle | TAE rainbow Throw button (Look.md) pulses to call the player | No idle pulse on `MainButton` found by grep (only Shop twitch, gift, offers) | Add a slow 1.04 scale / shine loop on `H.mainButton` while Idle in lobby, off in Reduced Motion | `UfoHud.luau:862-872` | S | **DONE V97 2026-10-22 (C.FX.MAIN_PULSE 0.05 @ 1.2 Hz on the Launch! label, lobby only, off in Reduced Motion; VERIFIED scale 1.00-1.05 in Play)**
| 11 | Launch FOV punch on WEAK / GOOD | TAE PERFECT only noted | WEAK / GOOD get shake 0.35 but 0 FOV punch (PERFECT 8, GREAT 4) | Optional: GOOD +2. Low value, matches TAE if TAE has no punch on weak | `UfoRun.luau:1126-1128` | S | **DONE V97 2026-10-22 (C.FX.FOV_PUNCH.GOOD = 2, WEAK 0; UNVERIFIED by eye)**
| 12 | Window tab switch | Tabs slide / pop (UNKNOWN) | Window to window = `tabSwitch` cue only, no content slide or pop | `U.pop` the incoming body (0.95 -> 1) when `wasOpen ~= name` | `UfoUIWindow.luau:325-335` | S | **DONE 2026-10-22**
| 13 | Toast / feed lines | Feed lines pop in (UNKNOWN) | `TS.push` layout only; check slide-in (not found in this read) | Add a 0.15 s Back pop-in on new toast | `UfoUI.luau:1095-1101` | S | **DONE 2026-10-22**
| 14 | Trade, Fuse small actions | Click feedback | Trade uses plain `Pop`; no confetti/burst on a completed trade | Cue + `claimFx` on trade complete | `UfoTrade.luau:170-181` | S | **DONE 2026-10-22**
Rows 11-14 are low-confidence polish (TAE behaviour unknown, need footage).

## Needs footage to settle (unknown)
- TAE sound on every action: any audio capture of buy, hatch, launch.
- TAE purchase and level-up visuals (rows 1, 3).
- Whether TAE punches the camera on WEAK throws (row 11).

## Fixes grouped by file
- **UfoHud.luau**: #2 claim fly (`:923`, `:1118`, `:1209`), #3 level-ready beat (`:926-940`), #4 gem pop (`:741-754`), #5 red spend flash (`:741-754`), #7 stat count-up (`:1249`, `:1257`), #9 route level + limited claim through cues (`:923`, `:1890`), #10 main button idle (`:862-872`).
- **UfoUI.luau**: #2 / #4 `collectFx(kind)` generalisation (`:1507`), #1 remember last tapped buy button (`:724-735`), #13 toast pop-in (`:1095`).
- **UfoUISound.luau**: #1 purchase-success confetti + pop (`:635-641`).
- **UfoUIWindow.luau**: #12 tab-switch pop (`:325-335`).
- **UfoStands.luau**: #5 cannot-afford shake (`:111`).
- **UfoShop.luau**: #5 cannot-afford shake (`:35`, buy button).
- **UfoPlot.luau**: #6 stand upgrade burst + number pop for all ids (`:1285-1303`).
- **UfoIndex.luau**: #8 claimFx + confetti (`:100-108`).
- **UfoSocial.luau**: #2 coin fly on daily claim (`:426`).
- **UfoTrade.luau / UfoFuse.luau**: #9 / #14 cue routing and completion fx.
- **UfoRun.luau**: #11 optional GOOD FOV punch (`:1126-1128`).
- Not needed: UfoEventFx (weather / sky only, no gameplay beats), UfoHatch, UfoRunPhases, UfoEscape (already covered).

Suggested order: #3, #1, #5, #7, #8 (all S), then #2 + #4 together (one `collectFx` change), then #6.
