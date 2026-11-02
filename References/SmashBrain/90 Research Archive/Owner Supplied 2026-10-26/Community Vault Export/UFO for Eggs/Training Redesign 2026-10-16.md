> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: spec
status: ready-to-build
updated: 2026-10-16
source: "[[MASTER_PROMPT_FULL]] Part 9 (lines 1173-1233), Throw an Egg Research, Steal An Egg Research, Full-Game-Progression"
tags: [spec, training, ufo-for-eggs]
---
# Training redesign - Engine Test Cradle (Thrust) + Fin Garage (Flight Speed)

Owner: "getting thrust and speed must make sense - it shouldn't both be treadmills." (DECISIONS 2026-10-16.)
Ruling: [[DECISIONS]] 2026-10-16 "Training redesign (Claude, copy Throw an Egg + master prompt Part 9)".
Labels: every number below is ASSUMED until `economy_sim` + `zone_guardian_sim` pass; layout and flow are design decisions.

## 0. The problem (VERIFIED by reading code + V7_1_spawn_pen.jpg)
The plot shows two identical treadmills (dark belt, white chevrons, side rails) at the pen gate, THRUST on the left and SPEED on the right, each with its own level ladder (`C.UPGRADES.ThrustTraining` / `FlightTraining`). Same machine, same action, only the colour differs, so kids can't tell why there are two. Neither one looks like a UFO thing.

## 1. The model we copy (Throw an Egg; Steal An Egg only fills gaps)
| Throw an Egg | Ours |
|---|---|
| **Power** (how far you throw) comes from standing at your plot lifting a weight: idle, auto "+N" ticks. Better weights (bought with cash) = more power per tick. | **Thrust** (how far you launch) comes from sitting in a mini UFO on the **Engine Test Cradle** at your plot: idle, auto "+N THRUST" ticks. Better **engines** (cash ladder) = more Thrust per tick. **UFO tier** multiplies it (like SAE trails multiply the treadmill). |
| **Speed** (run home before the wave) is NOT trained: you buy "+1 Speed" steps with cash (cheap, many small steps), trails add a bit. | **Flight Speed** (fly home before the guardian) is NOT trained: you buy **Fins** for your UFO at the **Fin Garage** with cash (many small steps). The fins show on your real UFO. |

Why this makes sense to a 9-year-old:
- "Engines push you **far**. Practise your engine to blast farther." Sitting in a roaring rocket test = you are making it stronger.
- "Fins make you fly **fast**. Buy bigger fins, your UFO zooms." You see the fins grow on the saucer you actually fly.
- Two different places, two different actions (sit vs buy), two different colours (orange fire vs blue fins). One stat = one place.
- Master prompt Part 9.1 "it is **not** a treadmill, it is UFO-themed" - now true for both.
- Part 9.3 guardrail kept: Farm is beatable at Flight Speed 0; Forest needs only 2 cheap fins.

## 2. THRUST - Engine Test Cradle (active/idle station)
**Player does:** walk onto the orange ring at the left of the pen gate -> big prompt "TRAIN THRUST" -> the character hops into the cradle pod and sits. Engines roar; +THRUST pops every 0.5 s while they wait (idle, no skill). Leave = Jump button, STOP button, X / ButtonB, or walk off.

**Player sees:**
- Always on the plot (World build, real parts, owner stud textures): round dark base disc 8 studs (top 1.0) with orange skirt rim; 3 clamp arms (orange) holding an **empty open-dome pod** (half saucer, light grey, glass dome tilted open back); 1-4 exhaust **nozzles** behind the pod pointing back-and-down toward the pen (count = engine band); a small blast-shield plate on the ground behind the nozzles (dark, scorched decal-free: just darker grey). Navy board "ENGINE" on its pad to the left (existing upgrade-pad spot).
- When I train (client-only, my screen): pod dome closes; nozzles shoot **flames** (orange->yellow ParticleEmitter + PointLight, burst on every tick), heat shimmer smoke puffs; cradle shakes (0.04 studs, existing jitter); small camera shake 0.05 (off with LowFx); from Gold band, blue **electric arcs** (2 flickering Beams between clamp arms). Floating `+N THRUST` in #FF9A1F, thick outline, rises + fades 0.9 s (existing pops). HUD Thrust counter pulses and shows "(Range N m)" (exists).
- Other players: only the existing small thruster-glow ring at the feet + "THRUST" badge (character attribute `Training = "Thrust"`), never the machine effects.

**Sounds (C.SFX keys, new):** `CradleIgnite` one-shot on start (reuse IgnitionBoom id, Vol 0.35); `CradleRumble` loop (reuse UfoEngineLoop id 15675021174, Vol 0.10, Pitch 0.8, fade in 0.3 / out 0.4, Owner); per-tick blip `TrainTick` with pitch +0.03 per consecutive tick, cap 1.6x (Part 9.2).

**Upgrade path = engines (the old ThrustTraining ladder, renamed; numbers unchanged - sim-tuned).** Shown to players as engine names, not "Level":
| L (data) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Engine | Pop Rocket | Twin Jets | Turbo Fan | Gold Booster | Comet Burner | Ion Drive | Plasma Core | Star Furnace | Nova Reactor | Galaxy Engine | Black Hole Drive | Big Bang Engine | Infinity Engine |
| +Thrust / tick | 1 | 2 | 5 | 10 | 20 | 48 | 110 | 250 | 560 | 1,250 | 2,800 | 6,200 | 13,500 |
| Nozzles | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 3 | 4 | 4 | 4 | 4 |
Gains + Costs = current `C.UPGRADES.ThrustTraining` (TUNING 7.9c + 7.20 wave-1 rows). Look band = existing `C.TRAINER_LOOKS` From 0/3/6/9 (Basic white / Gold / Neon cyan / Cosmic purple) now colours the clamp arms, nozzles and flame tint. Sign over the cradle: "Twin Jets > Turbo Fan", "+2 > +5 Thrust", red "$X" button (existing sign, new text).

**UFO tier** (`C.UFO_TIERS` Mult x1 ... x6) now multiplies **Thrust training only** (was Thrust AND Flight). Tier window text: "x2 Thrust". Thrust products (`ThrustMult*`, Thrust boosts) unchanged.

## 3. FLIGHT SPEED - Fin Garage (bought, not trained)
**Player does:** walk to the blue lift on the right of the pen gate. Their own UFO sits there on display. Tap the board's red "$X" button (or the pad prompt "BUY FINS") -> the fins snap on bigger, UFO does a little hop + spin, "+5 Flight Speed! Top speed 166" toast. No standing still, no ticks.

**Player sees:**
- Always on the plot (World build): round blue lift platform 8 studs (top 1.0) with a white rim and 4 small yellow corner lamps; a short white pole + navy board "FINS" on the pad to the right (the old FlightTraining pad spot).
- Client-only on MY plot: a clone of my equipped UFO (tier model or skin, `UfoAssets.UFO_Tier<n>` / `UFO_<SkinId>`), `ScaleTo(0.55)`, hovering 1.5 studs over the lift, bobbing 0.3 studs, turning 0.3 rad/s, with my current **fin set** attached. Other players' garages show nothing extra (cheap).
- The same fin set is attached to my **real UFO** for the launch and the escape (owner + replicas), so I see the fins every flight.
- Buy feedback: fins pop (scale 0 -> 1.15 -> 1, 0.25 s), blue sparkle burst, sound `UpgradeBuy` (exists) + `FinClick` (reuse Click id). Blue `+5 SPEED` pop #2DA8FF over the garage.
- Escape HUD (exists) keeps showing top speed; the fail hint changes to "Buy bigger Fins to fly faster!".

**Fin ladder (new `C.UPGRADES.Fins`; Flight Speed = `M.finsSpeed(level)`; MaxFlightSpeed formula + cap unchanged).** Step L -> L+1 costs Costs[L+1]; FS[L+1] = Flight Speed at that level. Cheap, many small steps (Throw an Egg "+1 Speed" shape), price ~x2 per step.
| Level | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flight Speed | 0 | 5 | **10** (Forest) | 15 | 22 | 30 | 40 | **50** (Desert) | 62 | 75 | 90 | **110** (Frozen) | 130 | 150 | 175 | **200** (Dino) |
| Price to reach | - | $40 | $150 | $500 | $1.5K | $4K | $10K | $22K | $50K | $110K | $240K | $500K | $1M | $2M | $4M | $8M |

| Level | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flight Speed | 260 | 340 | 450 | 600 | **800** (Lagoon) | 1,100 | 1,500 | 2,000 | 2,500 | **3,200** (Jungle) | 4,500 | 6,500 | 9,000 | **13,000** (Candy) | 18,000 |
| Price to reach | $16M | $35M | $75M | $150M | $300M | $650M | $1.4B | $3B | $6B | $12B | $25B | $50B | $100B | $200B | $400B |
Fin sets (look band every 5 levels; `C.FIN_LOOKS`): 1-5 Tin Fins (2 grey fins), 6-10 Gold Fins (3 gold), 11-15 Neon Fins (3 cyan Neon edge), 16-20 Cosmic Fins (4 purple + small orb tips), 21-25 Rainbow Fins (4, hue-cycle like Rainbow eggs, LowFx = static), 26-30 Star Fins (4 white Neon + sparkles). Fins grow 6 % per level inside a band. Level 0 = no fins.
Rules: Cash only, never Robux, no skip product (TUNING "Never sold or rewarded": Flight Speed). No boosts touch it. Bought in order one step at a time.

## 4. Where it sits on the plot (same footprint as now, nothing new to walk to)
Pen gate faces the strip (-Z). Left of the gate x -10 = Engine Test Cradle (part `ThrustStation`, 8x8, top 1.0) with pad `ThrustTraining` + board "ENGINE" at x -22. Right of the gate x +10 = Fin Garage (part `FinGarage`, 8x8 lift, top 1.0) with pad `Fins` + board "FINS" at x +22. Both at z = -hd - 12, ~6 s from spawn, both seen in the spawn view (V7_1). Orange left, blue right = kids learn "fire = far, fins = fast". Floor chevrons to the pad unchanged.

## 5. Pacing vs current TUNING (targets kept: first Thrust <= 10 s, first launch 60-90 s, Forest ~5 min (4-6.5), Desert 15-20, Frozen ~1 h, Dino ~2 h (95-150), Lagoon ~2.8 h, Jungle ~3.9 h, Candy ~5.4 h)
- Thrust side unchanged (same ladder, same tick, tier still multiplies) -> first Thrust at ~3 s, Forest gate 500 Thrust unchanged.
- Flight side: time no longer split between two stations, so the bot trains Thrust 100 % of its training time -> zones may come **earlier**. Fins cost cash instead of time -> pens/engines come **later**. Net effect: sim decides. Fin prices are set so each zone's RecFlight costs ~10-20 % of the cash the old sim bot had at that zone's time; Forest's 10 FS = $190 total (affordable from first hatch income before minute 5).
- Retune order if the sim fails: (1) Fin `Costs` (scale all x0.5 / x2), (2) engine Costs L3+, (3) NeedThrust gates last. `zone_guardian_sim` is unaffected (still uses RecFlight -> MaxFlightSpeed).

## 6. Server validation (time-based, no client trust)
- **Thrust:** keep UfoTrainServer's single 0.5 s loop and every Part 9.2 check (state Training, owns plot, alive, `SeatPart == nil`, HRP within `C.TRAINING.MAX_DISTANCE` 14 of `ThrustStation`, 2 bad ticks = stop). Gain = `M.trainTick("Thrust", engineLevel, tierOn) x F.thrustMult`. The client sit pose must NOT use a Seat (it would fail `SeatPart == nil`): pose is client-only (see 7). Spam TrainStart = no extra ticks (unchanged). Remove the `Flight` STATS row: `TrainStart("Flight")` is ignored silently (kind stays valid - never ban).
- **Fins:** bought through the existing `Upgrade` Act (UfoPlotServer `H.Upgrade`, cooldown, `F.spend`, plot owner check, level < Max, price from `M.upgradeCost("Fins", L)`). After a buy the server sets `d.FlightSpeed = M.finsSpeed(d.Upgrades.Fins)`. On every load / `fill`, `d.FlightSpeed` is **recomputed** from the Fins level (stored value never trusted). Escape validation keeps reading `M.maxFlightSpeed(d.FlightSpeed)` - no change in UfoRunServer.
- Player attribute `FinsBand` (int 0-6, server-set on load + buy) tells every client which fin set to put on that player's UFO replica (cosmetic only).
- **Migration (pre-release, ASSUMED ok):** profile with `Upgrades.FlightTraining` -> drop it; `Upgrades.Fins` = the smallest Fins level whose FS >= old `d.FlightSpeed` (capped at Max) so nobody gets slower; no cash refund. Log once per profile.

## 7. Build tasks by file ownership (each agent: "Follow AGENT_BRIEF.md; task: section X of Training Redesign 2026-10-16.md")
**A. Config - `UfoConfig.luau` (+ vault `TUNING.md` first)**
1. Add `C.UPGRADES.Fins = {Max = 30, Speeds = {0, 5, 10, ... 18000}, Costs = {40, 150, ... 4e11}}` (tables in section 3; Speeds[L+1] = FS at level L).
2. Add `C.ENGINES` = 13 names (section 2) + `Nozzles` per level; add `C.FIN_LOOKS` (6 bands: From, Name, Color, Count, Neon, Sparkle, Rainbow).
3. Delete `C.UPGRADES.FlightTraining`, `C.TRAINING.FLIGHT`; `C.UPGRADE_ORDER = {"ThrustTraining", "Fins", "PenCapacity"}`.
4. `C.UFO_TIERS` comment + tier text: Mult = Thrust training only.
5. `C.TRAINER_RECOLOUR = {"ClampArm", "Nozzle"}`; new SFX keys `CradleIgnite`, `CradleRumble`, `TrainTick`, `FinClick` (reused ids, section 2/3).
6. TUNING.md: new 7.9d "Fins" table, 7.9c note "engine names", 7.9b "Thrust only"; remove Flight ladder rows.

**B. Pure math + tests - `UfoMath.luau`, `local/run_tests.luau`**
1. `M.finsSpeed(level)` (clamped table read), `M.finsBand(level)`; `M.upgradeCost("Fins", L)` works via Costs; `M.trainTick` Thrust only (Flight returns 0); remove `FlightTraining` from TRAIN_ID.
2. Tests: Fins table monotonic, every zone RecFlight reachable at some Fins level, prices print with suffixes, no Robux product touches Fins (`no_pay_to_escape`), finsSpeed(0) = 0.
3. `economy_sim`: replace "train Flight" with "buy next Fins when RecFlight of the next zone > FS and cash >= price"; bot trains Thrust only. Must still pass Forest 4-6.5 min, Dino 95-150 min, wave 1 windows (+-30 %). Retune per section 5, record results in TUNING Measurements.

**C. World + models - `UfoWorldBuilder.luau` (map, edit-mode only), `UfoModelBuilder.luau` (UfoAssets)**
1. WorldBuilder plot: remove both treadmills (Belt, Chev, RailPost, SideRail, Console). Left: `ThrustStation` cradle base (disc, orange skirt, 3 `ClampArm`, empty open pod, 1 `Nozzle` placeholder slots x4 - extra nozzles hidden until band, blast plate). Right: `FinGarage` lift (blue disc, white rim, 4 lamps). Pads: `ThrustTraining` board "ENGINE", `Fins` board "FINS" (rename the FlightTraining pad). Owner stud MaterialVariants on every part; parts tagged as today.
2. UfoAssets: rebuild `ThrustCradle` as the **active overlay** only (closed dome lid, flame emitters + PointLights at the 4 nozzle attachments, 2 arc Beams), delete `HoverRing`. New `Fins_<band>` models (1-6): fin parts + one `FinMount` attachment, mountable on any UFO_Tier / skin at its `FinMount` attachment (add `FinMount` to every UFO model, rear-bottom of the saucer rim).
3. Run `roblox-map-checker` on the plot after the build; screenshot from the spawn view vs V7_1.

**D. Server - `UfoTrainServer.luau` (training) + `UfoPlotServer.luau` (upgrades, prompts, profile)**
1. UfoTrainServer: STATS = Thrust only; tier Mult applies to Thrust only; toast text "x2 Thrust!"; selftests: Flight station test -> "TrainStart Flight ignored", keep all Thrust tests.
2. UfoPlotServer: `UPG_ORDER / UPG / UPG_NAME` = ThrustTraining ("Engine"), Fins ("Fins"), PenCapacity; buying Fins sets `d.FlightSpeed`; `fill` recomputes FlightSpeed + runs the migration (section 6); set player attr `FinsBand`; prompt on `FinGarage` "BUY FINS" (Kind "Upgrade") instead of the FlightStation TRAIN prompt; selftest stub plot: `FinGarage` instead of `FlightStation`. Selftests: buy Fins -> FS = finsSpeed(1) and cash down; cannot buy without cash; fill rewrites a tampered FlightSpeed; migration rounds up.

**E. Client - `UfoTrain.luau` (training + garage), `UfoPlot.luau` (signs), `UfoRun.luau` / `UfoEscape.luau` (fins on the flying UFO), `UfoClient.luau` (objective text)**
1. UfoTrain: cradle overlay at `ThrustStation` on start; **sit pose**: anchor my HRP locally at the pod seat CFrame (station top + 2.2), play the character's own `Animate.sit` animation; on stop/jump: unanchor, stop anim, send `TrainStop`. Jump (mobile jump button) = leave. Flames burst + blip on each Fx "Train". Drop all Hover Ring / Flight code and blue +SPEED training pops.
2. UfoTrain: Fin Garage display UFO (my equipped tier/skin clone, ScaleTo 0.55, bob + spin, fins from `M.finsBand`), rebuilt on State change of Fins / tier / skin; buy pop + sparkles + "+N SPEED" on Fins level up. LowFx: no bob, no sparkles.
3. UfoPlot signs: ENGINE sign "Twin Jets > Turbo Fan / +2 > +5 Thrust / $X"; FINS sign "Fins 2 > 3 / Speed 144 > 166 / $X" (MaxFlightSpeed numbers, kid-readable).
4. UfoRun / UfoEscape: attach `Fins_<FinsBand>` at `FinMount` to my UFO and to replicas (read the pilot's `FinsBand` attribute); fail hint "Buy bigger Fins to fly faster!".
5. UfoClient `UP_GOAL`: `Fins = "Buy Fins to fly faster!"`, `ThrustTraining = "Get a bigger Engine!"`.
6. `roblox-ui-checker` for the two signs + STOP button on iPhone 14 / 16 Pro Max / iPad / 1080p.

**F. Docs (lead):** CONTRACT.md (Upgrade ids, FinGarage, FinsBand, FinMount, removed HoverRing/FlightStation), TEST_CHECKLIST rows (T-0xx train still ~0.5 s ticks; Fins buy; tamper FlightSpeed), Changelog line, Studio selftest PASS, save.

## 8. Mobile controls
Cradle: the existing big ProximityPrompt (HoldDuration 0, distance 10) to start; STOP main button (>= 44 px) + the normal Jump button to leave; no other input needed. Garage: tap the sign's red "$X" button or the pad prompt "BUY FINS"; both >= 44 px. Nothing needs a keyboard.

## 9. Removed
Second treadmill (FlightStation + Belt/Chevrons/Rails/Console on both stations), `HoverRing` asset, `FlightTraining` upgrade + its ladder + sign, `C.TRAINING.FLIGHT`, Flight branch of `M.trainTick`, blue +SPEED training pops, UFO tier x Flight. Part 9.3 "Hover Ring" is superseded by this spec (owner's later chat > master prompt, Part 0.3).

## 10. Backlog (not now -> IDEAS_BACKLOG)
Speed Trails (cash, +5 % ... +30 % Flight Speed, Throw an Egg trails) once the Fins sim passes; training combo +10 % after 30 s (Part 9.4); cradle "rev" tap for extra flame (cosmetic only).
