> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Plan - UFO for Eggs (2026-10-16, analytics agent)

Owner: "make sure funnels are set up for every part of the game." Funnels show WHERE players drop (MTH), custom events + fields say a bit of WHY, economy events show where Cash comes from and goes.
Single source of names in code: `UfoServer.luau` analytics section - `F.ONB`, `F.FUNNELS`, `F.EVENTS`. If you add a name, add it there AND here.
Checks: Lune suite `analytics` (local/check.ps1: every call site in every .luau uses a listed name, no `"Name" .. id` event names, <= 10 funnels) + Studio selftest `F.selftests.Analytics` (each funnel's steps once per session in order, typos caught, onboarding once, fields, economy). Status: check.ps1 PASS (VERIFIED locally); Studio selftest UNVERIFIED (not run - files only).

## Roblox limits (VERIFIED from create.roblox.com docs, event-types / funnel-events / custom-fields pages, 2026-10-16)
| limit | value | what we do |
|---|---|---|
| funnels | **10 incl. onboarding** | onboarding + 9 (table below) - full. A new funnel must replace one. |
| steps per funnel | 100 | max 8 |
| custom event names | 100 | 66 in F.EVENTS + 4 planned (BigEgg, GoldenGuardian, Fuse, FreeReward, 2026-10-17) = 70; FIXED names, detail goes in custom fields |
| custom fields | 3 per event, 8000 value combos | short values only (zone, rarity, band, window...) |
| currencies | 10 | `Coins` (shown as Cash) only (Gems off) |
| transaction types | 20, then "Other" | Gameplay, Upgrade, UfoTier, IAP, TimedReward, Shop |
| item SKUs | 100, then "Other" | ~60 product keys + ~25 gameplay SKUs: close. Per-number SKUs removed (Level / Code / ClaimGifts). |
| rate | 120 + 20 x CCU calls / min / server | no per-tick events; income batched (60 s) |
Funnel rules (docs): a skipped step counts the earlier steps as done; a repeated step in one session is ignored. So steps must happen in that order, and we never log a step that did not happen.

## Onboarding funnel (LogOnboardingFunnelStepEvent, once per profile, by name `F.onbName`)
Logged from gameplay, NOT from tutorial step numbers, so U1's new short tutorial can change freely (it still sends Act `Tut(i)` -> custom `TutStep`).
| # | step | fires when | file : function |
|---|---|---|---|
| 1 | Joined | profile loaded | UfoServer `F.onJoin` |
| 2 | FirstPadPrompt | first LAUNCH tap on the pad (Act Board, even if refused) | UfoRunServer `H.Board` |
| 3 | FirstLaunch | timing meter resolved, UFO launches | UfoRunPhases `R.resolve` (`R.onb`) |
| 4 | FirstExtract | arrived, egg pulled up (the "grab") | UfoRunPhases `R.startExtract` |
| 5 | FirstEscape | crossed the Safe Gate with the egg | UfoRunServer `R.succeed` |
| 6 | FirstEggPlaced | egg placed on a pen slot (manual or Auto Place) | UfoPlotServer `P.place` |
| 7 | FirstHatch | egg hatched (manual or auto) | UfoPlotServer `P.hatch` |
| 8 | FirstCash | Cash shown and checked against the tutorial amount ("collect") | UfoPlotServer tutorial check |
| 9 | FirstUpgrade | first stand upgrade bought (Thrust, Speed, or pen) | UfoPlotServer `P.upgrade` |
| 10 | FirstTrain | first Thrust / Speed stand gain (the stand paid out) | UfoPlotServer `P.upgrade` |
| 11 | TutorialDone | tutorial finished (the free egg) | UfoPlotServer tutorial end |
| 12 | FirstPenExpand | first PenCapacity upgrade (pen grows) - **added 2026-10-18** | UfoPlotServer `P.upgrade` (id = PenCapacity) |
| 13 | FirstRebirth | first rebirth - **added 2026-10-18** | UfoRebirthServer `R.doRebirth` |
Steps 1-11 = the tutorial (C.TutSteps = 11, unchanged). Steps 12-13 come after it. A step is logged only after the one before it (Roblox auto-completes skipped steps), so a player who never gets a step in order shows as a drop at that step.
"First escape or caught": a caught first run logs no FirstEscape (the funnel stalls at FirstExtract); the reason is in custom `Caught` (zone, guardian state).
Tutorial (U1): steps are only `TutStep` (value = step, field1 "Step N" / "Done"). Keep sending `Tut(i)`; nothing on the server needs the step names.

## The 9 other funnels (LogFunnelStepEvent)
| funnel | session | steps in order | where each fires |
|---|---|---|---|
| **Run** | one per run (runId) | 1 Board, 2 Launched, 3 Extracted, 4 Chased, 5 Safe, 6 Placed, 7 Hatched | Run `R.board`, `R.resolve`, `R.startExtract`, `F.guardianStart` (Chased, added 2026-10-18), `R.succeed`; Plot `P.place`, `P.hatch` (same runId via the egg's `Run`). Fields: Board {Quick/Normal}, Launched {band, zone}, Extracted {zone, rarity}, Safe {zone}. A caught run stops after Chased (reason = custom `RunFailed` / `Caught`) |
| **Zones** | lifetime | 1 Farm, 2 Forest, 3 Desert, 4 Frozen, 5 Dino, 6 Lagoon, 7 Jungle, 8 Candy, 9 ZorbMoon (zone 9, 2026-10-19) (= C.ZONE_ORDER; zone fields use the zone Id) | Run `R.zoneFunnel` (first egg secured in that zone) |
| **Runs** | lifetime | Run1, Run3, Run5, Run10, Run25, Run50, Run100 | Run `R.resolve` (d.Stats.Launches hits `F.RUNS_AT`) |
| **Session** | each join | Joined, Min1, Min2.5, Min5, Min10, Min20, Min30, Min60 (2026-10-24: Min1 + Min2.5 added, Min2 dropped; every step field1 New / Returning) | UfoServer `F.onJoin` + 15 s loop (`F.sessionTick`) |
| **Shop** | each open | 1 Opened, 2 Prompted, 3 Bought (field1 Product / Pass / Gift, field2 key) | UfoServer `H.Opened` (Shop/Store/Gems/Passes/Gift), `H.Robux`, `H.Gift`, `F.grantProduct`, pass finished, `F.giveGift` |
| **Upgrade** (added 2026-10-18) | each attempt | 1 Opened, 2 Bought (field1 item id: ThrustTraining:3 (item k, any order) / FlightTraining:2 / PenCapacity; field2 Cash / Robux) | `H.Upgrade` (Opened = the player asked to buy; the stand and the pen both use Act Upgrade), `P.upgrade` (Bought, Cash), `StatStep` Robux product (Bought, Robux) |
| **Rewards** (merged 2026-10-18) | LIFETIME (once ever) | 1 Opened, 2 Claimed, 3 Day7, 4 AllGifts (field1 Daily / Gift / Product) | Rewards `H.Opened` (Daily or Gifts window), `H.ClaimDaily` (Claimed; Day7 = i 7), `H.ClaimGift` (Claimed; AllGifts when none left), product `ClaimGifts` (Claimed + AllGifts) |
| **Rebirth** | from Ready | Ready, Opened, Rebirthed | UfoRebirthServer (U3) |
| **Wheel** | each open | Opened, Spun, Rewarded | UfoWheelServer (U3) |
Merged to fit 10: Gift purchase -> Shop (field Gift); Progress milestones -> Runs + Zones + custom `FirstBuy`; Quests / Offer -> custom events (Rewards + Shop are OFF anyway).
Note: Shop "Prompted" without "Opened" (HUD buy button, no window) auto-counts Opened (Roblox rule).

## Custom events (LogCustomEvent; fields = CustomField01..03)
| part | event | value | fields | file |
|---|---|---|---|---|
| join / quit | NewPlayer, ReturningPlayer | 1 | - | UfoServer `F.onJoin` |
| | SessionEnd | minutes | tut ("TutDone"/"Tut N"), run state, EggWaiting/NoEgg | UfoServer PlayerRemoving |
| | QuitState | 1 | run state, zone | Run `R.leave` (mid-run only) |
| tutorial | TutStep | step | "Step N"/"Done" | UfoServer `H.Tut` |
| windows | Opened | 1 | window (Shop, Index, Pets, SellPets, UfoTier, Rebirth, Wheel, Daily, Gifts, Settings, Gift, Offline, TutDone, Gacha ...) | UfoServer `H.Opened` (all names in core `F.OPENED`; unknown = dropped quietly) |
| settings | Setting | 1/0 | key, On/Off (booleans only) | UfoServer `H.Setting` |
| training | TrainSession | seconds | stat, why ended, Gained/NoGain | Train `F.stopTraining` |
| UFO tiers / skins | UfoTier | level | tier id | Train `T.buyTier` |
| | UfoEquip | level | - | Train `T.equipTier` |
| | SkinEquip | 1 | skin id | Train `T.equipSkin` |
| board | BoardRefused | 1 | reason text | Run `H.Board` |
| meter + launch | Launch | landing studs | band, zone, timing profile/Quick | Run `R.resolve` |
| | NewBest | dist | - | Run `R.resolve` |
| | StaleTimingId | count | - | Run `R.stopTiming` |
| escape result | EggSecured | escape seconds | zone, rarity, mutation | Run `R.succeed` |
| | RunFailed | 1 | why (Caught/Died/Timeout/Invalid), zone | Run `R.fail` |
| | RunAborted | 1 | why, state | Run `F.abortRun` |
| | EscapeRejected / EscapeTooFast | 1 | reason | Run `R.onEscape` |
| why caught | Caught | seconds into escape | zone, guardian state (Chasing/Lunging/Telegraph), "Shields n" | Guardian `Q.step` |
| | GuardianShield, GuardianGaveUp | 1 | - | Run `F.runEvent` |
| zones | ZoneFirstReach | minutes since first join | zone | Run `R.zoneFunnel` |
| carry / place / hatch | PlaceEgg | slot | zone, rarity, Room/NowFull | Plot `P.place` |
| | PenFull | 1 | "Place" | Plot `P.place` |
| | Hatch | income/s | rarity, zone, mutation | Plot `P.hatch` |
| | EggStoreFailed | 1 | - | Run `R.succeed` |
| pen upgrades | Upgrade | new level | item id (ThrustTraining:3 / FlightTraining:2 / PenCapacity) | Plot `P.upgrade` |
| | FirstBuy | 1 | id | Plot `P.upgrade` |
| active / equip / sell | ActiveSlot, Equip {On/Off}, EquipBest (count), SellAnimals (count) | | | Plot |
| index | IndexClaim | species count | - | Plot `P.claimIndex` |
| offline | OfflineCollect | cash | - | Plot |
| tutorial egg | TutorialEgg | 1 | - | Plot |
| rewards | DailyReward {Streak n}, PlaytimeGift {Free}, QuestClaimed {quest id}, QuestBonusClaimed, LevelReward | | | Rewards |
| codes / social | CodeRedeemed {code}, CodeFailed {Wrong/Over/Used}, OnlineReward, MailClaimed {id}, InviteClaimed, GroupClaimed | | | Social |
| shop | Roll {gacha}, StoreBuy {item, cur}, Bought {kind, key}, PassOwned {key, Gift/Bought}, ProductRefused {key, why}, GiftRefused {key} | | | Shop, UfoServer |
| rebirth / wheel (U3) | Rebirth, RebirthShown, RebirthReady, WheelSpin, WheelPrize, WheelShown | | | U3 files |
| safety | ExploitBan, AdminDenied, AdminAction, LevelUp, Trade, TradeRequest | | | UfoServer, Trade |

## Economy events (LogEconomyEvent, currency `Coins` = Cash; built into `F.add` / `F.spend`)
| flow | transaction type | SKU | where |
|---|---|---|---|
| Source | Gameplay | Income (60 s batches) | Plot income tick |
| Source | Gameplay | Offline, Index, Sell | Plot |
| Source | Gameplay / TimedReward | Daily1..7, Gift1..N, Online i, Quest, QuestBonus, Level, Code, Mail, Invite, Group | reward kinds through `F.give` (Rewards / Social) |
| Source | IAP | product key (Cash1..4, OfflineX3, ClaimGifts, Starter, Deal ...) | product kinds |
| Sink | Upgrade | ThrustTraining, FlightTraining, PenCapacity, ActiveSlot | Plot |
| Sink | UfoTier | tier id | Train `T.buyTier` |
| Sink | Gameplay | Rebirth | U3 |
| Sink | Shop | gacha / store | Shop (OFF) |

## How to read it (Creator Dashboard -> Analytics)
- **Funnels page**: add a tab per funnel (10 tabs max). Start with **Onboarding** - the biggest step-to-step drop is the first thing to fix; play that exact moment as a new player. Then **Run** (where runs die: Board->Launched = meter/boarding, Extracted->Safe = escape too hard, Safe->Placed = carry/place confusing, Placed->Hatched = hatch wait), **Session** (minute players leave), **Zones** + **Runs** (progression walls).
- **Explore page (custom events)**: break down by Custom Field 1/2/3 - e.g. `Caught` by guardian state (are lunges unfair?), `RunFailed` by why, `Launch` by band (Perfect rate plausible?), `Opened` by window (what kids tap), `SessionEnd` by run state / EggWaiting (rage-quit points), `FirstBuy` by id (first upgrade).
- **Economy page**: sources vs sinks of Coins per day; Upgrade vs UfoTier sinks; Income vs reward sources.
- Data appears up to 24 h later; Studio play sessions do not count. Don't invent results - read them after the first week (Part 27.4 questions).

## For other agents
- U1 (client): `Opened`(window) for every window - every client window name is in core `F.OPENED`; a new window name must be added there (else dropped quietly, never banned). Tutorial: keep `Tut(i)`; onboarding is gameplay-driven.
- U3 (Rebirth / Wheel): use fixed event names + fields: `F.custom(p, "WheelSpin", 1, {useFree and "Free" or "Paid"})`, `F.custom(p, "WheelPrize", 1, {pz.Id})` (today: `"WheelSpin" .. x`, `"WheelPrize_" .. id` - each prize burns one of 100 names). Funnel step names must match `F.FUNNELS.Rebirth / Wheel` (they do).
- Everyone: `F.custom(p, name, value?, {f1, f2, f3}?)`, `F.funnelStep(p, funnel, stepName, fields?, session?)`, `F.onbName(p, d, name)`; new names go in `F.EVENTS` / `F.FUNNELS` + this file, or the Lune `analytics` suite fails.


## 2026-10-17 planned names (config seat; UfoServer owner adds them to F.EVENTS, then the logging seats call them)
| name | fields | logged by |
|---|---|---|
| BigEgg | size tier, zone, mutation | UfoRunServer (egg size >= Giant secured) |
| GoldenGuardian | zone, result (Escaped/Caught) | UfoRunPhases / UfoGuardianServer |
| Fuse | result (Same/Better), size tier | UfoFuseServer |
| FreeReward | species, group (Yes/No) | UfoFreeRewardsServer |
Mood, scatter and luck stay as fields on existing events (Launch / EggSecured). Total 70 of 100.

## 2026-10-18 audit (analytics seat) - what exists, what is missing
**Funnel count: 10 of 10** (Onboarding + Run, Zones, Runs, Session, Shop, Rewards, Rebirth, Wheel, Upgrade). Merged 2026-10-18 by the coordinator ruling: Daily + Playtime became Rewards; the freed slot became Upgrade. A new funnel now needs a merge or drop.
Limits now: onboarding 13 steps (<= 100), Run 7 steps (<= 100), custom event names 75 of 100 (`F.EVENTS`), max 3 fields per event.

| part | how it is tracked now | gap |
|---|---|---|
| Run (board -> meter -> launch -> land -> grab -> chase -> escaped/caught -> egg home) | Run funnel 1-7 (Chased added 2026-10-18); caught reason = `RunFailed` / `Caught` (zone, guardian state) | none for the steps |
| Egg (gained -> placed -> hatched -> pet) | Run funnel Placed / Hatched; `PlaceEgg` (slot, zone, rarity, Room/NowFull), `Hatch` (income/s, rarity, zone, mutation) | auto vs manual place is not a field: PlaceEgg/Hatch do not say "auto" (Auto Place / Auto Hatch) |
| Shop: Store, Gems, Passes, Gift, Starter / Pro packs, every product | Shop funnel Opened -> Prompted -> Bought with field 1 = Product / Pass / Gift and field 2 = the product key (covers every key) | none |
| Wheel | Wheel funnel (Opened, Spun, Rewarded) + `WheelSpin`, `WheelPrize` | none |
| Upgrade stand (Speed, Thrust) | Upgrade funnel (Opened, Bought, field1 = item id ThrustTraining:3 / FlightTraining:2) + `Upgrade` (level, id) + `FirstBuy`; onboarding FirstUpgrade / FirstTrain | Opened = asked to buy (stand open itself is not sent: no new Act kind) |
| Pen expansion | Upgrade funnel (field1 = PenCapacity) + `Upgrade` with id PenCapacity; onboarding FirstPenExpand | none |
| Rebirth | Rebirth funnel (Ready, Opened, Rebirthed) + `Rebirth`; onboarding FirstRebirth (new) | none |
| Index | `Opened` (window = Index), `IndexClaim` (species count) | no category step (category is client-only) |
| Daily / gifts | Rewards funnel (Opened, Claimed, Day7, AllGifts), `DailyReward`, `PlaytimeGift` | none |
| Quests, codes, free rewards, online, mail, invite, group | `QuestClaimed`, `CodeRedeemed` / `CodeFailed`, `FreeReward`, `OnlineReward`, `MailClaimed`, `InviteClaimed`, `GroupClaimed` | custom events only (no funnel) |
| Events (live events / Lucky zones) | none in code (`UfoEventServer` logs no analytics names) | not tracked; add when an event feature ships |
| Tokens | no token currency in code | not applicable |
| Trade (if on) | `Trade`, `TradeRequest` | off by feature flag |
| Settings toggles | `Setting` (key, On/Off) | none |
| Walk speed / egg carry | not tracked | not balance numbers the owner asked about; not added (no new scope) |
| Guardian catch rate per zone | `Caught` by zone + state; `EggSecured` by zone + rarity | derive rate in Explore |

### Decided: the 10-funnel cap (coordinator ruling 2026-10-18)
Daily + Playtime merged into the lifetime **Rewards** funnel; the freed slot is the **Upgrade** funnel (Speed and Thrust stands, and the pen expansion, with the item as field 1). Index stays custom events. Logged in DECISIONS.md.
(Options were: merge Zones + Runs, or move Session to custom events. Not chosen.)

### Economy (LogEconomyEvent, Coins = Cash; unchanged today)
Sources: Plot income (60 s batches), offline, index, sell, rewards (Daily, Gift, Online, Quest, Level, Code, Mail, Invite, Group), IAP products. Sinks: Upgrade (ThrustTraining, FlightTraining, PenCapacity, ActiveSlot), UfoTier, Rebirth, Shop (store / gacha).

### Checks
- Lune `analytics` suite: PASS (133 checks, 75 events, 9 funnels + onboarding, 110 call sites). Checks onboarding order (13 steps, first 11 = tutorial), C.TutSteps = 11, funnel names at every call site, <= 10 funnels, custom names exist.
- Studio selftest `F.selftests.Analytics` + Play funnel check: see STATUS.md for the run (UNVERIFIED unless the STATUS line says VERIFIED).

## 2026-10-21 MTH first-5-minutes check (onboarding auditor seat; audit `audits/MTH Onboarding Audit 2026-10-21.md`)
- Onboarding steps for the first 5 minutes: all present (1-11 above). **No step added.** Post-tutorial moments (tutorial egg hatched, first Speed buy, run 2) can't be appended as 14+: `F.onb` logs a step only after the previous one, so they would wait for FirstRebirth (~9 min) = wrong data; renumbering breaks the dashboard. Read them from the Upgrade funnel (`Bought`, field1 `FlightTraining:1`), custom `FirstBuy` {FlightTraining}, and the Run funnel per runId.
- Limit re-VERIFIED 2026-10-21 (create.roblox.com funnel-events page): **10 funnels** incl. onboarding (dashboard tabs), not 10 steps. Studio sends no events.
- Jay's metric "% new players still playing at 5 min" (target 60 %+) = Session funnel step Min5 / Joined, broken down by field1 "New" (UfoServer `F.onJoin`). First Play Bounce (< 60 s) ~ Onboarding Joined -> FirstPadPrompt drop.
- Gap (not coded, other seat): `Caught` has no Speed level / launch number field, so "run 2 at Speed 0 is caught" (audit row 1) shows only indirectly (Run funnel Chased -> Safe for a user's 2nd runId).

## 2026-10-19 FRIENDBOOST seat (custom event, no funnel)
| name | fields | logged by |
|---|---|---|
| FriendBoost | value = friends in this server at join (logged only when > 0) | UfoServer (Friend Boost join hook) |
| HelperTrip | value = eggs the Helper UFO brought (field Zone + Lv, or Offline = 1 for the offline batch); added 2026-10-20 (RC console "not in Analytics Plan") | UfoHelper (`UfoHelperConfig.EVENT`) |

## 2026-10-24 First-session drop-off (owner-approved; server seat)
- Session funnel steps are now Joined, Min1, Min2.5, Min5, Min10, Min20, Min30, Min60. Every step has field1 `New` (d.Tut == 0 at join) or `Returning`.
- New custom event `FirstSession` (new players only, once per milestone per session): value = seconds since join, field1 = `FirstLaunch` | `FirstEgg` (first egg placed) | `FirstHatch` | `FirstSpeedBuy`, field2 = time band `0-1m` | `1-2.5m` | `2.5-5m` | `5-10m` | `10m+`. Hooks: `F.onb` (first ever, even out of order) + `F.custom("FirstBuy", {"FlightTraining"})`.
- Limits: funnels still 10/10 (no new funnel), custom names +1, 3 fields max. Selftest `F.selftests["first session"]`.
