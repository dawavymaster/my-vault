---
title: "Darth Vader Ultimate 324 — C7 Technical implementation and data"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, technical, luau, composer, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C7 Technical implementation and data

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · precedents [323 C7](../../Spider-Man%20Ultimate%20323/chapters/C7%20Technical%20implementation%20and%20data.md), [323 05 Build sheet](../../Spider-Man%20Ultimate%20323/05%20Build%20sheet.md), [323 06 Build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md), [Battle Beast 324 C7](../../Battle%20Beast%20Ultimate%20324/chapters/C7%20Technical%20implementation%20and%20data.md) · [Darth Vader](../../Darth%20Vader.md)

**Purpose.** This chapter turns brief §9 into module specifications that Phase C can type in without design decisions. It lists every place where the 324 copies differ from the 323 modules, and it reuses the Battle Beast 324 C7 ("BB C7") generalisations of the 323 engine verbatim wherever they apply: the rate map with holds, `clock = "real"` shots and static spaces. Only the changes that are ours are written out in full: seven actors, the blade, the bolts, the Force-catch stand-off, the corridor stage, the kill-switch path and the five shared-script insertions. Creative values (lens keys, poses, emitter counts, cue rows, light programme) belong to C1–C5 and carry the brief's nominal value marked `⟂Cn`. Every code fact below was read offline (§0). Nothing was run in Studio.

## 0. Basis and evidence status

**Sources read in full.**
- **Staged 323 sources** (`RobloxGames/Pending323/spider323/`): the composer `SpiderChoreography323` (2,427 lines), `SpiderStage323`, `SpiderFX323U`, `SpiderDirector323`, `SpiderUltPreview323`, `QA323`, `ActorsShim323`, the `data/` spec, `tools/gen_data.py`, `manifest_edits.json` and the four staged game scripts. These are the expected bytes of the live scripts before either 324 install.
- **BB C7**, in full. It is the template for §2.3, §2.6, §2.7, the validator layout, the flash latch and the install order.
- **Recovery save** `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl`, read with `su323anim/tools/rbxl.py` (`python -I`). It parsed 92,069 instances and 6,149 scripts in 23 s. The dumps and query scripts are in `%LOCALAPPDATA%\Temp\claude\vader324\c7\` (`dump.py`, `dumpall.py`, `q2.py`, `q3.py`, `report*.txt`, `all/`).
  - Scripts read: `UltimateService101`, `UltimateConfig101`, `UltimateClient101`, `AssetStreaming310` (+ server), `CinematicActors104`, `CinemaAudio264`, `CinemaCues264`, `VaderStage120` (from the existing dump `vader324\VaderStage120.lua`), `VaderDirector264`, `ServerScriptService.DarthVader` (the kit, read only for the saber and armour build), `RosterWardrobe` and `RosterMeshData`.
  - Instances read: `ServerStorage.OnDemand310.Vader264Assets` (whole tree), `RS.SpiderCombat.DarthVader189Assets`, `ServerStorage.BlenderAssetLibrary086.Vader_SaberHilt`, `StarterPlayer.StarterCharacter` and `ServerStorage.WardrobeTemplates089.Stormtrooper`.
- **Offline checks written for this chapter** (scratch, not shipped):
  - `ratemap.py` asserts the brief §8.2 τ table with BB C7's closed form and prints §6.4;
  - `edits/apply324y.py` applies our four text insertions, and BB's three, to the staged bases in both orders. It reproduces BB C7's published fingerprints exactly (38,689 / `e6bbf448`, 66,080 / `8422227a`, 6,224 / `44ec1ff5`), which validates the method, and gives ours in §8. Every edited file parses with `selene`.

**The save predates the 324 work** (2026-10-22 21:45). It does not contain `Cutscenes324`, the Vader kit upgrade in progress (his new saber throw, choke and G), Battle Beast 324's install, or voice attributes newer than batch 4. Phase C step 0 reads these live (§11.4).

### 0.1 Offline facts that change the plan

| # | Fact | Consequence |
|---|---|---|
| F1 | **The V132N list falls through only when `require` fails.** `v132(hero)` keeps the first module `need()` (`pcall(require)`) returns; `start()` then calls `s.director = director.new(payload)` once (staged lines 30, 86, 1026). A nil from `new()` means no cutscene at all; the next entry is never tried. | Brief §9.7's mechanism does not work. **`VaderDirector324.new` never returns nil**: when the profile's Duration is not 25.0 it returns `VaderDirector264.new(payload)` itself (323's `Fallback319` pattern, §5.2). The top level must never error (a failed require is the one real fall-through). |
| F2 | **The 310 filter hides the cape too.** `REPLACED310.DarthVader = {"saber", "cape", "@cape"}`; `start()` registers `SetCutscene310(caster, hero)` before `new` (line 1021) and clears it in `stop()` (line 980). The caster's double loses `VaderSaber` **and** the roster `Cape` (Motor6D `VaderCape`) and the kit's `CapePanel`s. | We keep the cape (brief §3.5, C2): the director builds the caster double with the registration cleared, restores it, and hides only "saber" parts (§5.4). `CinematicActors104` is not edited. |
| F3 | **Today's profile** is v120's entry retimed by the v255 loop: `retime("DarthVader", 40, 32.0)`, Name "DARK LORD", Range 60, AimDegrees 10, MaxAimOffset 5, Damage 100, Splash 35 / 14, Destruction 12 / 110, no Staging. Nothing writes DarthVader after the loop. | The 324y block goes before `function Config.ForHero` (§8.2), keeping the gameplay values. With the kill switch the profile is exactly today's. |
| F4 | **The v120 hall** is about **358 parts** (not 600) and **30 lights**: 19 panel SurfaceLights (z −32…40), 8 lamp PointLights, a vestibule PointLight, the shadowed spill SpotLight and a beacon SpotLight; frame `CF(-24000, 2400, 24000)`; greebles from `Random.new(seed or 120)`. | A straight copy breaks the ≤ 8 light budget: 5 bank lights, no vestibule/beacon light, ≤ 4 lit lamps (§3.3); a constant seed 324 (QA-LIF-04). |
| F5 | Vader is a base hero: scale 1 (no Catalog135 row; `ExpansionCombat089.ScaleTo` is catalog-only). | `consts.sV = 1.0`; G1 measures. |
| F6 | **His costume:** the kit's `V.Equip` builds armour, `VaderSaber` (hilt `Vader_SaberHilt`, 0.40 × 1.25 × 0.41 MeshPart + SurfaceAppearance; a Neon blade 5.5 long with a PointLight) on Motor6D `VaderGrip`; `RosterWardrobe.Apply` destroys every `HeroCostume` child except `VaderSaber` and adds `Helmet` and `Cape`. `AnakinVader133` tints the blade blue via `SkinVFXColor`. | Our hilt copies `Vader_SaberHilt` (continuity; `DV264_Hilt` is 2.4 long). The harness dresses with RosterWardrobe plus a data copy of the kit's saber lines read live (§9). Tint: Q4. |
| F7 | `StarterPlayer.StarterCharacter` carries `Animate` with 10 `Animation` children, an `Animator` and a `HumanoidDescription`; `WardrobeTemplates089.Stormtrooper` is white imperial clothing, a head decal and three CSG helmet unions. | Cloning either brings `Animation` instances (QA-CON-05) or the wrong side's look. **Troopers are built from Parts** to the standard R6 frames (§3.4). |
| F8 | `DarthVader189Assets` lives in `RS.SpiderCombat`; `WallDent` is 40.5 × 40.5 × 7.0 and `Scorch` 26.4 × 26.5 × 0.54 (prop scale ≈ 0.06). `DV264_Debris1–6` are 3 MeshParts each (largest 2.0 × 0.86 × 1.48). | Copied into `Vader324Assets` as props (§7). |
| F9 | `AssetStreaming310.M.has` needs **every** listed folder; `start()` waits ≤ 3 s for it. | Assets and data exist before the streaming edit (§11.4). |
| F10 | `UltimateService101`: `RETURN310 = 1` (bodies back at 24.00); Vader is not in `SPECTATED310`; `CityDestruction.Blast` at ImpactAt and `Combat.Hit` + splash at DamageAt, both at the **arena** `targetPosition`. | No server change; ImpactAt = DamageAt = 19.30. |
| F11 | BB's `buildRate` appends the holds after the **last** rate key, correct only if every hold lies after it. | Ours do (13.90 < 14.05); validator rule 5 enforces it. |
| F12 | **strokeStart 19.18** (frame 1150.8) and **oppCollapse 19.37** (1162.2) are off the 60 fps grid. | Defaults 19.1833 (frame 1151, the brief's "7 frames" before contact) and 19.3667 (frame 1162, first frame after the hold). Q3. |

## 1. Module map

### 1.1 Create and modify (brief §9.1, with byte intent)

| Instance | Kind | From | Intent | Expected size |
|---|---|---|---|---|
| `RS.SpiderCombat.VaderChoreography324` | ModuleScript | `SpiderChoreography323` | Diff list §2. BB C7 D05–D18 (rate map, static space, camera clock split, data-driven contacts, real-t events) applied as written, plus our D19–D30: the `vader` alias, five extras, the blade, the bolts, the self hand constraint, the stand-off gap and the validator. | ≈ 96 KB (train, C-09 search and dip deleted; extras, blade and bolts added) |
| `RS.SpiderCombat.VaderStage324` | ModuleScript | `SpiderStage323` + `VaderStage120._buildHall` | The hall at O (v120 code, H offsets), crates, props, light handles and programme, five trooper rigs, Lighting save/restore, readiness, stand-ins, hiding players (§3). | ≈ 22 KB |
| `RS.SpiderCombat.VaderFX324` | ModuleScript | `SpiderFX323U` | Webs removed; the blade, bolts, prop show windows and screen pulses added; `C.Train` becomes `C.Frame` (§4). | ≈ 30 KB |
| `RS.SpiderCombat.VaderDirector324` | ModuleScript | `SpiderDirector323` | Lease, the kill-switch delegate, the dress (cape kept, saber hidden, hilt), troopers, flashes, end cover 24.30/24.60/25.00, two fallbacks (§5). | ≈ 27 KB |
| `SS.OnDemand310.VaderData324` + children `poses`, `vader`, `target`, `extras`, `camera`, `fx` | ModuleScripts | `SpiderData323` layout | The spec (§6). | ≤ 180,000 characters per child |
| `SS.OnDemand310.Vader324Assets` | Folder | copies (§7) | `Hilt` 1, `Debris` 18, `WallDent` 1 and `Scorch` 1 = 21 MeshParts | — |
| `SS.VaderUltPreview324` + children `QA324V`, `ActorsShim324V` | ModuleScripts | `SpiderUltPreview323`, `QA323`, `ActorsShim323` | Edit harness (§9). | ≈ 23 / 14 / 3 KB |
| `CinemaCues264.Q.Vader324` | table | new (C5) | Audio. | +6 KB ⟂C5 |

**Modified** (backup `ServerStorage.UltimateBackups/<Name>_pre324y` first; exact-string insertions into the live source, §8): `UltimateConfig101`, `UltimateClient101`, `CinemaCues264`, `AssetStreaming310` and `Cutscenes324`.

**Never edited** (bytes and FNV must be equal before and after, QA-CON-05):
- Vader's kit (`ServerScriptService.DarthVader`, `Duel170H_DarthVader`, `BlenderClips177/178.DarthVader`, and whatever the kit agent adds), `RosterWardrobe`, `RosterMeshData`;
- `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`;
- every 323 module, every Battle Beast 324 module, and every v120/v264 Vader module (`VaderStage120`, `VaderDirector120`, `VaderChoreography120`, `VaderFX120`, `VaderStage264`, `VaderDirector264`, `VaderChoreography264`, `VaderFX264`, `Vader264Data`, `Vader264Assets`, `DarthVader189Assets`);
- `UltimateService101`, `CinematicActors104`, `CinemaAudio264`, `CinematicMath101`, `CinemaPost132`.

The composer reads the clip packs (`LocoPack322`, `MovePack323`, `HitPack323`, `TacPack323`) **as data** through its own decoders, exactly as 323 does. It never requires `Anim323`.

### 1.2 Data flow per rendered frame

```
UltimateClient101 render (BindToRenderStep "UltimateDirector101", Camera+20)
  t = clamp(GameClock150.Now() - startedAt, 0, 25.0)              -- RealToAuthored of the 324y profile
  director:Update(t, dt)                                           -- wrapped by CinemaAudio264 (step(t) after, real t)
    tau = C.Tau(t)                                                 -- rate map + holds, closed form (BB D06)
    stage:Update(t, tau)                                           -- panels, strobes, spill on real t; prop windows; late scan
    rv, pv = C.Vader(tau); sp:Pose(rv, pv); hilt.CFrame = C.HiltCF(tau)
    rt, pt = C.Target(tau); tg:Pose(rt, pt)
    stage:PoseExtras(tau)                                          -- C.Extra("t1".."t5", tau), one BulkMoveTo
    cf, fov, focus, shot, dof = C.Camera(tau, t, flags)            -- key clock per shot (BB D15)
    camera write (lease held)
    fx:Update(t, tau)                                              -- blade C.Blade(tau), bolts C.Bolt, bursts, streams, lights, TimeScale
    UI: grade(tau), flashes(t), vignette, DOF, letterbox, subtitles, fade(t)
```

### 1.3 Clocks

| Clock | Source | Used by |
|---|---|---|
| server elapsed | `GetServerTimeNow() − startedAt` | `UltimateService101`: HOLD310, ImpactAt = DamageAt 19.30, Duration 25.0, RETURN310 at 24.00 |
| **t** (real) | `GameClock150.Now() − startedAt`, clamped 0..25 | cuts, `clock = "real"` shot keys (S08), shake, drift, flashes, fade, letterbox, subtitles, audio, events, **strobes, panel deaths, door spill** (brief §8.1), watchdog |
| **τ** (body) | `C.Tau(t)` | roots, layers, constraints, the blade track, bolts, `clock = "tau"` shot keys, FOV punch, grade, FX rows, prop show windows |
| particle TimeScale | `clamp(C.Rate(t), 0.05, 1)` (BB D16) | every `timeScaled` emitter |

### 1.4 Ownership of everything created or changed

As 323 C7 §1.4, with these names:
- the set folder is `VaderStage324_<id>`: Hall about 360 parts, crates 2, props ≤ 30, troopers 5 × 13 parts, stand-ins;
- the actors folder is `VaderActors324_<id>`, and the FX folder `VaderFX324_<id>`;
- the Atmosphere is `VaderAir324` and the Sky `VaderVoid324`, both parked in our folder when not applied;
- the ScreenGui is `VaderCinematic324`, and the post effects `VaderGrade324`, `VaderBloom324`, `VaderFocus324` and `VaderBlur324`;
- the hilt is `VaderHilt324`, a part in the actors folder, written each frame and destroyed with the actors;
- the player attributes are `CameraLease324` and `Cinematic101Active`. `CameraLease324` is the same attribute name BB 324 uses. That is by design: a lease is a GUID value, and either director must see the other's lease as foreign (QA-LIF-05);
- the gates are `VaderQA324` and `VaderQA324FX` on `RS.SpiderCombat` (Studio only);
- the kill switch is the attribute `Vader324` on `UltimateConfig101`, and the backups are `_pre324y`.

## 2. The composer `VaderChoreography324` (diff list against `SpiderChoreography323`)

Line numbers are the staged 323 file. **BB C7 §2 is applied as written** wherever this list says "BB Dnn", with the substitutions in §2.1. Everything not listed is copied byte for byte: eases, quaternions, decoders, clip cache, layers, squad, `aimLimb` with the tuck, `rootShare`, `rootReach`, `slideOffset`, `applyCons`, caches, strike and guard corrections, foot-lock edge drops and the shift solver except the lines named.

### 2.1 Header, constants, the space (D01–D05)

- **D01 (lines 1–7):** a new header: "324: VaderChoreography324, composer of Darth Vader's T ultimate THE HALLWAY (25.0 s; ONE damage event at real 19.30 = τ 18.55). Spec: SmashBrain/04 Characters and Pop Culture/SMASH Roster/Darth Vader Ultimate 324 (05 Build sheet wins; C7 §2). Pure functions of (t, τ); DataModel access only in C.Load and C.Bind." Every `[SpiderChoreography323]` warn tag becomes `[VaderChoreography324]`.
- **D02 (lines 9, 12):** `local C = { Duration = 25.0, ImpactAt = 19.30, Version = 324 }` and `C.AudioView = { Events = C.EventsReal, Subtitles = C.Subtitles, Duration = 25.0 }`.
- **D03 (lines 13–14):** `local O = CFrame.new(-90000, 1600, -90000)`, `C.O = O`.
- **D04 (line 26):** ACTORS becomes data-driven (§2.8).
- **D05 = BB D05 with one space.** The train (lines 357–430) is deleted. `frameOf` becomes:

```lua
-- 324: one static space (brief 4.1): "hall" = H = O (unrotated); the stage's builder frame O * CF(0, 3, 0) never reaches the composer
local function frameOf(_space) return O end
C.FrameOf = frameOf
function C.Frame() return O end
```

Every `"train"` literal (lines 1022, 1071, 1073, 1076, 2090, 2161, 2185, 2284, 2285) and every `"city"` default becomes `"hall"` (BB D13 with our name).

### 2.2 The τ map (D06 = BB D06, unchanged)

BB C7 §2.3's `buildRate`, `C.Tau`, `C.Rate`, `C.TauToReal` and `C.HoldAt` are copied character for character. Only the data differs:

```lua
timeRate = { { 0, 1 }, { 12.85, 1 }, { 13.00, 0.2, "smooth" }, { 13.70, 0.2 }, { 13.90, 1, "smooth" } },
events.holds = { { 14.05, 3 }, { 19.30, 4 } },
```

The closed form reproduces brief §8.2 exactly (`ratemap.py` asserts these):

| Real t | 12.85 | 13.00 | 13.70 | 13.90 | 14.05 | 14.10 | 19.30 | 19.3667 | 25.00 |
|---|---|---|---|---|---|---|---|---|---|
| τ | 12.8500 | 12.9400 | 13.0800 | 13.2000 | 13.3500 | 13.3500 | 18.5500 | 18.5500 | 24.18333 |

From 14.10 to 19.30, **τ = t − 45/60**. After 19.3667, **τ = t − 49/60**. Both offsets are whole frames, so every real frame after the slow motion maps to a τ frame on the grid, and `snapT` never moves a converted τ (better than BB's quarter-frame offset). Only 12.85–13.90 produces off-grid τ values. Those are listed in §6.4.

### 2.3 Roots and scales (D07–D08 = BB D07–D08 with "hall")

- **D07:** `compileRoots` defaults `space = R.space or "hall"` and reads the optional `scalePivot = {x, y}`.
- **D08:** the `Ev.base` scale rule of BB D08, with the condition `g.space == "hall"`. Grounded segments give `scalePivot = {0, 0}`. The opponent's leap, catch hang and throw leave it nil (⟂C3: KC at the catch is authored for s = 1, and C3 decides whether to scale it). The 0.8 uppercut dip (lines 2092–2094) is deleted.
- **Caster scale:** `a.sNom = spec.consts.sV` (1.0) for Vader, 1 for everyone else. His grounded segments carry `scalePivot = {0, 0}`, so root height and pose translations scale with his double (brief §9.6) while the plants keep their H points; at the expected 1.0–1.25 his longer legs reach the same 0.75-s strides. `C.Bind` warns `caster_scale <s>` once beyond 2 % of `consts.sV`.

### 2.4 Contacts (D09–D12 = BB D09–D14, plus the stand-off gap)

- **D09:** `C.CONTACTS` is filled from `spec.contacts` (BB D09).
- **D10:** `SH` is built from `spec.contacts` (BB D10), with one more field:

```lua
SH[c.id] = { ALIAS[c.striker[1]] or c.striker[1], LIMBJ[c.striker[2]], c.striker[3], ALIAS[c.receiver[1]] or c.receiver[1],
	c.receiver[2], C.Tau(c.real), axes = c.axes or "z", gap = c.gap or 0 }
```

- **D11 (new, line 2173):** `local L = (str.parts[pj] * (off * ra.s) - pivot).Magnitude + (m.gap or 0) * ra.s`. For K-01 the "striker" is Vader's open left palm, and the opponent's chest must stop a declared distance beyond it. A gap simply lengthens the solved reach, so the same solver that puts a fist on a jaw at s = 0.8 or 2.0 puts the opponent's chest the stand-off away from his palm at every scale. For K-05 the gap is 0.
- **D12 = BB D11, D12 and D14:** `if own or m.axes == "zy"`, the C-09 search deleted, and `IMPULSE_OK` from `spec.impulses`.

### 2.5 Camera (D13 = BB D15) and events (D14–D16 = BB D16–D18)

Copied as written. S08 is the only real-clock shot: its orbit keys run on t while every actor sample, aim and DOF focus is taken at τ. That is exactly "the lens orbits on real t while the opponent's leap barely progresses". Events are stored in real t, and `C.EventsTau` is exposed. `snapAll` adds `timeRate` and `flashes`.

### 2.6 Particle TimeScale

BB D16, copied: `clamp(C.Rate(t), 0.05, 1)`, or C4's `timeScale` list if present.

### 2.7 Actor alias (D17 = BB D19 with our name)

`local ALIAS = { vader = "spider" }`. The data names the caster `vader`, and the 2,400 lines of maths keep the internal key `spider`. `alias(spec)` from BB D19 is copied, with `beast` replaced by `vader`. The public names are `C.Vader = C.Spider`, and `C.Witness`, `C.State`, `C.Velocity`, `C.AimPoint` and `C.PartCF` map through ALIAS at their first line.

### 2.8 Extras: seven actors with the same evaluator (D18–D21, new)

The composer evaluates the five troopers with **the same root, layer and plant code** as the two principals. Four changes do it. Nothing in the evaluator is duplicated.

- **D18 (line 26):** `local ACTORS = { "spider", "target" }` and `local EXTRAS = {}`. At the top of `compile`, `table.clear(EXTRAS)`, then for each `n` in `{"t1","t2","t3","t4","t5"}` with `spec.actors[n]`, insert `n` into EXTRAS. ACTORS becomes `{ "spider", "target", table.unpack(EXTRAS) }`, rebuilt each compile. The extras then flow through every `for _, n in ACTORS` loop (compileRoots, resolveAuto, foot-lock edge drops, plant takeover, validator coverage, `C.Residuals`) with no further edits. The strike and guard loops find no strike or guard rows on extras.
- **D19 (`compile`, lines 2046–2047):** after the two principals, `for _, n in EXTRAS do compileActor(n, spec.actors[n], errs, rigs and rigs[n]) end`. `rigs[n]` is nil, so an extra gets `rigFrom(nil, 1)`, the standard R6 frames at scale 1. The troopers are built to exactly those frames (§3.4).
- **D20 (`resetCaches`, line 1176):** each FULL entry gets one `newState()` per extra (`f[n]`), and `OUT[n] = {}`.
- **D21 (`Ev.full`, after line 1164):**

```lua
	-- 324 extras (C7 2.8): same base, foot lock and plants as the principals; no cross pass except looks
	for _, n in EXTRAS do
		local a, st = A[n], f[n]
		Ev.base(a, st, tau)
		rootReach(a, st, tau)
		applyCons(a, st, tau, false)
		applyCons(a, st, tau, true, nil)
	end
```

Then add the public function `function C.Extra(n, tau) local f = Ev.full(tau) return f[n].root, poseOut(n, f[n]) end`, and `C.Extras = EXTRAS`.

**What extras skip.** Validator rule 15 (§2.13) limits an extra to `keys`/`ballistic` roots, `keys`/`noise` layers, and `plant`/`look` constraints, no strike, hand, guard or `scaleShift`. The second `applyCons` call therefore only evaluates looks. A look at the opponent or Vader reads `Ev.light` (no constraints), which is fine for a head turn. No extra takes part in the principals' pass-2 reads, so adding troopers cannot change K-01 or K-05.

**Cost.** One extra costs one `Ev.base` (layers, 7 FK products), one `rootReach` and two to four plant aims. 323's two principals with heavy constraints cost 0.065–0.076 ms per frame. Five lighter extras are estimated at +0.08–0.12 ms, about 0.19 ms in all against the brief's 0.30 ms (measured in §10).

### 2.9 The blade (D22–D23, new)

The hilt is rigid with Vader's Right Arm, so the blade is evaluated from that part and needs no path of its own (brief §9.3.8). `compileActor("spider")` injects four witnesses on the Right Arm from `spec.blade.grip` (§6.6). Do not author them in data.

```lua
-- 324 blade witnesses (C7 2.9), Right Arm space at scale 1: grip CF G, blade axis = G's +Y
local B = Spec.blade
local G = CF(v3(B.grip.off)) * CFrame.fromEulerAnglesYXZ(rad(B.grip.rot[1]), rad(B.grip.rot[2]), rad(B.grip.rot[3]))
local up = G:VectorToWorldSpace(Vector3.yAxis)
local base = G * v3(B.grip.emitter)
a.witness.bladeBase = { 3, base }
a.witness.bladeMid = { 3, base + up * (B.len / 2) }
a.witness.bladeTip = { 3, base + up * B.len }
a.witness.hilt_L = { 3, G * V3(0, -(B.grip.leftHand or 0.42), 0) }
A.spider.grip = G
```

```lua
-- D23: public blade API (pure; placed after keyNum, line 1336). on(tau) in 0..1 from spec.blade.keys; the visible blade is base .. base + (tip - base) * on
function C.HiltCF(tau)
	local s = A.spider.rig.s
	local arm = C.PartCF("vader", "Right Arm", tau)
	local G = A.spider.grip
	return arm * (CF(G.Position * s) * G.Rotation)
end
function C.Blade(tau)
	local on = keyNum(Spec.blade.keys, tau, 2) or 0
	local b, tip = C.Witness("vader", "bladeBase", tau), C.Witness("vader", "bladeTip", tau)
	return b, b + (tip - b) * on, on
end
```

- The blade length scales with Vader (witness offsets × `rig.s`).
- K-05's strike row uses `limb = "Right"`, `witness = "bladeMid"`, and `aimLimb` turns the rigid arm so that witness reaches the receiver: the same code that lands a fist.
- The deflections are poses (C2), checked against the bolt table (§2.10).
- QA-ANI-12's blade-against-body probe samples the segment bladeBase + 0.6 → bladeTip (C8).

### 2.10 The bolts (D24, new)

Bolts are pure functions of τ, compiled once at Bind because they need the troopers' muzzle witnesses. Each `bolts` row (§6.7) compiles to `{ p0 = muzzle at fire, fire, pd = deflect, td = deflectT, p1 = to (or deflect + outDir · speed · (endT − deflectT)), t1 = endT, len }`:
- `from` is a witness ref `{actor, witness}`, resolved at `fire` with `Ev.full`, or a vec3 in H;
- `deflect` and `to` are vec3 in H.

```lua
-- C.Bolt(i, tau) -> head (Vector3), tail (Vector3), phase ("in" | "out") or nil when not alive. Straight lines in tau (brief 7.2).
function C.Bolt(i, tau)
	local b = BOLTS[i]
	if tau < b.fire or tau > b.t1 then return nil end
	local p0, p1, t0, t1, phase = b.p0, b.pd or b.p1, b.fire, b.td or b.t1, "in"
	if b.td and tau > b.td then p0, p1, t0, t1, phase = b.pd, b.p1, b.td, b.t1, "out" end
	local u = (tau - t0) / (t1 - t0)
	local head = p0:Lerp(p1, u)
	local back = (p1 - p0).Unit * b.len
	local tail = (head - p0).Magnitude > b.len and head - back or p0
	return head, tail, phase
end
C.BoltCount = function() return #BOLTS end
```

- The speed is implicit (distance over time). The validator checks it against the row's `speed` within 5 %.
- The tail never reaches behind the segment start, so a deflected bolt leaves the blade with its tail on the blade, as D1–D5's tolerance asks ("the outgoing bolt starts at that point").
- FX draws each bolt as a Beam between head and tail (C4).

### 2.11 Two hands on the hilt (D25, new)

The wind-up and stroke are two-handed (brief §7.4 V_WINDUP). A 323 `hand` constraint aimed at a witness of the same actor would read the **other** actor's state in the cross pass (`applyCons(A.spider, sp, tau, true, tgPass1)` passes the target as `other`), which is wrong. The smallest fix is a self reference resolved against the actor's own current state, in **pass 2**, so it runs after the K-05 strike correction has moved the right arm:

- in `compileActor` (line 1725): `k.cross = type(c.at) == "table" and (c.at.actor ~= nil or c.at.self ~= nil)`;
- in `applyCons` (the `else` branch, line 1088): `if c.at and c.at.self then local pj, off = witnessOf(a.name, c.at.self); X = st.parts[pj] * (off * a.rig.s) else X = pointOf(a, c.atOverride or c.at, tau, other) end`.

Data: `{ kind = "hand", hand = "Left", at = { self = "hilt_L" }, t0 = …, t1 = … }` (⟂C2), listed **after** the K-05 strike row, because `cons` rows run in list order (validator rule 10 checks the order). The left hand follows the hilt within the same frame, and its residual is reported by `C.Residuals` like any other.

### 2.12 Load and Bind (D26)

- `C.Load` (line 2375): `Folder:FindFirstChild("VaderData324")`; the error strings say `VaderData324`; `alias(spec)` runs after `table.clone` and `snapAll`.
- `C.Bind(spModel, tgModel)`:
  - the caster clamp stays `scaleOf(spModel, 0.5, 2)`, and `A.spider.sNom = consts.sV`;
  - the target clamp stays 0.8–2.65 (323 pass 3; brief §9.6 reports above 2.0);
  - the extras need no model;
  - after compile, `buildBolts()` resolves the muzzle witnesses (§2.10).
- Signature unchanged. The director passes the two doubles only.

### 2.13 The validator (`C.Validate`, D27, replaces lines 1837–2029)

BB C7 §2.11's rules 1–14 with our values, plus rules 15–17. Errors unless marked warning.

| Rule | 324 content |
|---|---|
| 1 Types | version 324; fps 60; duration 25.0; `contactReal` 19.30 and contact = `C.Tau(19.30)` = 18.55 ± 1e-4; origin {−90000, 1600, −90000}; `gCine` 60–120; `sV` 0.8–1.3; every root space `"hall"` |
| 2 Grid | real fields on the 1/60 grid ± 1e-6 (shot bounds, events, flashes, shakes, S08 keys, `timeRate`, holds, `lightProgram`); τ fields on the grid or `C.Tau(n/60)` ± 1e-4 (warning) |
| 3 Locked | `LOCKED` real: start 0, sting 0.05, ignite 4.30, pin 10.55, push 11.80, slowIn 12.85, slowFull 13.00, slowOut 13.70, realtime 13.90, catch 14.05, throw 14.65, strokeStart 19.1833, stroke 19.30, deactivate 22.80, returnCover 24.30, restore 24.60, end 25.00. `cuts` ⊇ {0.30, 3.30, 4.90, 6.40, 8.50, 10.20, 11.40, 12.60, 14.10, 15.60, 18.40, 20.20}. `timeRate` and holds equal §2.2. `WINDOWS` = brief §8.3's F± events, e.g. `D3 = {7.90, 0.05, 0.05}`, `fadeUp = {0.30, 0, 0.70}`. Points inside brief §4.3 |
| 4 Profile | `duration == profile.Duration`, `contactReal == profile.DamageAt == profile.ImpactAt` |
| 5 Rate | keys > 0, none inside a hold, holds disjoint and **all after the last rate key** (F11); self-check τ(13.00) 12.94, τ(13.90) 13.20, τ(19.30) 18.55, τ(25) 24.18333 |
| 6 Coverage | all seven actors' roots tile [0, 24.18333] τ |
| 7–11 | as 323/BB (continuity with `spec.impulses`, references, layers, constraints with strike `t` = `C.Tau(contact.real)` except `standoff` contacts and every `at.self` hand row after the strike rows it overlaps, double travel) |
| 12 Camera | shots tile [0, 25.0]; cuts = `events.cuts`; no cut inside a hold or in [19.10, 19.45]; only S08 may be `clock = "real"` (warning); `side` ∈ {west, neutral}, neutral only on S01, S02, S10a, S12 |
| 13 Props | `src` exists in `Vader324Assets` (Bind); ≤ 30; show windows increasing |
| 14 FX | presets exist; light peak ≤ 2; flashes exactly {14.05, 19.30}, transparency ≥ 0.75; **lights alive ≤ 8 and FX lights ≤ 3 at every real frame**, computed from `lightProgram` and the `fx` light rows; rows on the target or a contact avoid hue 340°–20° at saturation ≥ 0.35 (QA-VFX-07) |
| 15 Extras | roots ⊂ {keys, ballistic}; layers ⊂ {keys, noise}; cons ⊂ {plant, look}; no `scaleShift`; `muzzle` witness on every trooper that fires |
| 16 Blade | `len` 3.0–6.0; `on` ∈ [0, 1]; ignition ramp 0.15–0.25 s from `C.Tau(ignite)`; retraction 0.10–0.20 s from `C.Tau(deactivate)`; `on = 0` outside |
| 17 Bolts | ids unique; `fire < deflectT < endT`; implied speed within 5 % of `speed`; ids D1–D5 exist with `deflectT = C.Tau(events.Dn)`; after Bind (strict), each deflect point within **0.15** of the blade segment bladeBase + 0.6 → bladeTip at `deflectT`; D3 ends on C2's box ± 0.1 (K-02) |

**Self-test** (harness `validate`): the shipped spec passes; these controls fail: `contactReal = 19.31` (rule 3), a 1-frame gap in `t4`'s roots (6), `timeRate[3][2] = 0.25` (3), a cut at 19.20 (12), a `strike` row on `t3` (15), D2's deflect point 0.3 off the blade (17).

### 2.14 Purity (QA-CON-05 static check)

Unchanged from BB C7 §2.12, except that the Bind range now contains `buildBolts`. Zero hits for `workspace`, `game:`, `Instance.new`, `:Clone`, `:Destroy`, `.CFrame =`, `:SetAttribute` and `Connect`. `FindFirstChild|GetAttribute|require|GetScale` appear only inside `Clips.get`, `C.Load` and `C.Bind`. `C.HiltCF`, `C.Blade`, `C.Bolt` and `C.Extra` return values; the director, stage and FX write them.

## 3. The stage `VaderStage324` (copy of `SpiderStage323` + `VaderStage120._buildHall`)

### 3.1 API

| API | Behaviour (diff from 323) |
|---|---|
| `Stage.new(payload, C, opts)` | Folder `VaderStage324_<id>`. Saves Lighting (the 323 13 properties, plus `GlobalShadows` if `spec.lighting` sets it). Parks the map's Atmosphere, Sky and Clouds by reference and applies `VaderVoid324` (CelestialBodiesShown false, StarCount 0, stock textures; v120's void-sky pattern). Hides other players (323 code with the CharacterAdded/PlayerAdded hooks). Builds the hall (§3.2), the crates and props (§3.5), the troopers (§3.4). Calls `Apply()`. |
| `Stage:Frame(space)` | `C.FrameOf(space)` = O |
| `Stage:Handles()` | `{ panels = {{p, light?, bank, z}}, lamps = {{p, light, id = "E1"…, z, x}}, spill = {part, light}, door = {leaves}, beacon = part, vest = part }` for C4's programme and C8's census |
| `Stage:Prop(id)` / `Stage:Props()` | BB's prop handles (static only, §3.5) |
| `Stage:PoseExtras(tau)` | For each `n` in `C.Extras`, `C.Extra(n, tau)` → the trooper rig's part CFrames. All trooper parts are moved with one `workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)` on reused arrays. |
| `Stage:Update(t, τ)` | The light programme on **real t** (§3.3); prop show windows on τ; the 323 late scan every 0.5 s of t (for the asset props only; the hall is Parts and complete at build). No train. |
| `Stage:Ready()` | Hall built, plus every prop MeshId's `GetAssetFetchStatus` other than Loading/None (a failed fetch counts as done). The hall needs no fetch, so readiness waits only on the hilt and dressing meshes. |
| `Stage:LightsAlive()` | Count of our Light instances with `Enabled and Brightness > 0` (stage + FX), for QA-VFX-04 |
| `Stage:_restoreMap()`, `_unhide()`, `Destroy()` | 323 code. `VaderAir324` and `VaderVoid324` are destroyed with the folder. |

**Deleted from 323:** `_buildTrack`, `_buildTrain`, `Train`, `CarPart`, the city `ROLE` table and `_scanCity` (no city). The `Fallback316` slabs are replaced by the hall itself (Parts, so it has no streaming failure mode).

### 3.2 The hall (copied v120 code)

`Stage:_buildHall(rng)` is `VaderStage120` lines 34–171, copied with these changes only:

| # | Change | Why |
|---|---|---|
| H1 | `local S = O * CF(0, 3, 0)` (was `self.frames.hall = CF(-24000, 2400, 24000)`); every builder offset unchanged | Brief §4.1: H = Hall120 raised 3. Builder y −3 (floor top) → H y 0; ceiling underside 11 → 14; lamps 7.2 → 10.2; panels 10.63 → 13.63 |
| H2 | `rng = Random.new(324)` (constant) | Identical corridor every run (QA-LIF-04, harness stills) |
| H3 | Ceiling panels: all 19 `LightPanel` parts are kept (z −32…40 every 4). A `SurfaceLight` is created only on **one panel per bank**, so 5 lights instead of 19. Banks are C4's (nominal: bank k = the panels whose z lies in the k-th fifth from the far end, die times 1.10, 1.50, 1.90, 2.30, 2.70 ⟂C4). The bank light's `Range` grows to 24 and `Brightness` 1.4 to cover its neighbours ⟂C4 | Light budget F4 |
| H4 | Emergency lamps E1–E8: housings, Neon lamps and 8 `PointLight`s kept (z −18…38 every 8, alternating x ∓7.86, y 10.2). The programme enables at most 4 PointLights at once; the others pulse their Neon colour only | Light budget |
| H5 | `VestLight`'s PointLight is not created (the Neon vest panel and the spill read the vestibule); the beacon's SpotLight is not created (the beacon part stays, dark, animated by C4 if wanted) | Light budget |
| H6 | The door leaves are placed once at gap 0.30 (`_doors` with a constant): `base = S * CF(s * (2.35 + 0.30), 2.3, 44.4)`, a 0.6-stud crack as the brief says; `DoorSpill` `Size = (0.58, 10.4, 0.12)`, Transparency from the programme; the spill SpotLight keeps `Shadows = true` (the only shadowed light, brief §4.4) | Jammed door, no animation |
| H7 | `Console`, `ConsoleScreen`, `ConsoleCrack` and the door panel kept as dressing (screen colours static, C4 may key them); no `C.T` table is read (v120's `C.T.dieA`, `C.DoorGap`, `C.PanelLight` are gone) | No v120 composer |
| H8 | The two v120 haze emitters (`Haze`, `VaderFog`) are **not** built by the stage; haze is FX-AURA-HAZE and the corridor haze rows in `fx` (C4), so one owner counts particles | Budget, single owner |
| H9 | Every part also gets `CanQuery = true` (harness raycasts, QA-CAM-04, -ANI-13) and the attribute `Hall324 = <role>` (Shell, Rib, Panel, Lamp, Door, Vest, Dress) | 323 rule; census |

Measured offline: **334 fixed parts + about 24 greebles ≈ 358**, plus 5 SurfaceLights, 8 PointLights and 1 SpotLight. The camera-safe volume of brief §4.2 (x ±7.4, y 0.4–13.4, z −35…42.6) is unchanged by H1–H9.

### 3.3 The light programme (C4 owns the values; real t)

`Stage:Update(t, τ)` applies `spec.lightProgram` (§6.11) on **real t**:
- **Panels:** per bank, a `die` time and a flicker key list `{dt, level}`, starting at `die − 0.25`, with the level 0 at `die`. A level writes the bank's Neon colour (`LAMP_OFF:Lerp(LAMP_ON, level)`, material Neon above 0.05) and its SurfaceLight's Brightness. The light is `Enabled = level > 0.02`, written only when it changes.
- **Strobes:** per lamp, a pulse `{period, phase, rise, decay, peak, from, to, light = bool, fail = {{t0, t1}}}`. The Neon colour follows the pulse for every lamp; only lamps with `light = true` drive their PointLight. Rule 14 checks that at most 4 have `light = true` at any t.
- **Spill:** keys `{t, brightness, transparency}`.
- **Lighting and Atmosphere:** `spec.lighting` applied in `Apply()` (dark-hall look, ⟂C4: Ambient/OutdoorAmbient ≤ (20, 18, 22), Brightness 0, ClockTime 0, EnvironmentDiffuseScale 0, ExposureCompensation ≤ 0, `VaderAir324` density for depth). `spec.light` keys on τ use the 323 whitelist.
- **Never written:** `Lighting.Technology` (not scriptable at runtime). G1 records its value; under `Voxel` the spill's shadow is coarse, which is acceptable.

**The budget over time** (worst case, counted by rule 14 and by `Stage:LightsAlive()` at runtime):

| Window (real t) | Lights alive |
|---|---|
| 0.30–2.70 | ≤ 5 bank lights + spill = 6 (strobes may start at 2.50 while banks 4–5 still live: C4 keeps lamp lights off until the last bank dies, or the total ≤ 8) |
| 2.70–4.30 | ≤ 4 lamps + spill = 5 |
| 4.30–22.95 | ≤ 4 lamps + spill + blade + ≤ 2 more FX lights (rim in S02–S03, or one muzzle/bolt light, or one impact light) = 8 |
| 22.95–25.00 | ≤ 4 lamps + spill = 5 |

### 3.4 The five troopers (built from Parts)

The troopers are generic R6 bodies at scale 1, built to the composer's R6 table (`rigFrom(nil, 1)`), so `C.Extra`'s joint CFrames apply directly. Built in `Stage:_buildTroopers()`, one model per id in `C.Extras`:

| Part | Size | Material / colour (⟂C4 palette, "dark rebel trooper") |
|---|---|---|
| `HumanoidRootPart` | 2 × 2 × 1 | Transparency 1 |
| `Torso` | 2 × 2 × 1 | Fabric (40, 42, 46) |
| `Head` | 2 × 1 × 1 + `SpecialMesh` MeshType **Head**, Scale (1.25, 1.25, 1.25) (a built-in mesh type, no id) | SmoothPlastic (34, 30, 28); no face decal |
| arms, legs | 1 × 2 × 1 | arms Fabric (40, 42, 46); legs Fabric (28, 29, 32) |
| `Helmet` | Ball 1.35 × 1.0 × 1.35 at Head (0, 0.32, 0.02) + `HelmetBrim` 1.5 × 0.12 × 0.5 at Head (0, 0.05, −0.62) | Metal (34, 36, 40) |
| `Vest` | 2.06 × 1.3 × 1.08 at Torso (0, 0.3, 0) | Fabric (26, 27, 30) |
| `Blaster` | body 0.3 × 0.42 × 1.5 at Right Arm (0, −1.05, −0.55); barrel Cylinder 0.9 × 0.16 × 0.16 forward of it; grip 0.2 × 0.5 × 0.25 | Metal (22, 23, 26) |

That is 13 parts per trooper (65 in all): 7 body parts, 2 helmet, 1 vest, 3 blaster.

- **Posing:** `Rig:Pose(rootCF, pose)` is `ActorsShim323`'s maths over the six fixed R6 edges; helmet, vest and blaster are "loose" parts at fixed offsets from their body part; results go into the shared BulkMoveTo arrays.
- **Witnesses** (C3): `muzzle = {"Right Arm", {0, -1.05, -1.75}}` plus 323's required set.
- **Never present:** Humanoid, script, Animation, clothing, decal, Highlight, BillboardGui. Parts are anchored, non-colliding, CanQuery true, CastShadow true (silhouettes against the spill).
- **G1** compares the six R6 C0/C1 pairs with `StarterPlayer.StarterCharacter`'s Motor6Ds and records them. They are expected to be identical to the composer's R6 table.

### 3.5 Crates and props

- **Crates C1, C2** (Parts, brief §4.2): C1 at H (−5.3, 1.3, 31.0), size 2.4 × 2.6 × 2.0; C2 at (5.3, 1.2, 26.0), size 2.4 × 2.4 × 2.0; Metal (46, 47, 52); each with a 0.08-thick darker lid band (30, 31, 35); no text. C3 may move them ±0.5. The validator reads their boxes from `spec.set.crates`, which is the stage's input too.
- **Props** (`spec.props`, §6.9): static, cloned from `Vader324Assets`: for each part of the source group, `part.CFrame = base * CF(src.Position * s) * src.Rotation` and `Size × s`, with `base = O * CF(pos) * CFrame.fromEulerAnglesYXZ(pitch, yaw, roll)`. `show = {τ0, τ1}` toggles Transparency (the rest values are kept). Uses: floor debris, wall dents at K-04, scorch marks where bolts land, a ceiling dent at K-03 (⟂C4).

### 3.6 Stand-ins (each warned once with a reason code)

- `Vader324Assets` missing (`stage_assets_missing`): no props. The hilt stand-in is the kit's Part hilt shape: a Cylinder 1.15 × 0.35 × 0.35 (105, 109, 118) plus 4 grip bands (22, 23, 28), built by the director. The scene plays through (QA-LIF-06). The hall itself never needs a stand-in.
- A trooper fails to build (`extras_missing`): that trooper is skipped, and its bolts are still drawn from the data's muzzle points (resolved at Bind from the composer, not from the model).

### 3.7 Build cost and the park option

About 360 hall Parts (about 12 property writes each), 65 trooper parts, 2 crates and ≤ 30 props: estimated **8–15 ms**, unmeasured (G1 times it). If `timings.stage` exceeds 25 ms in Play, keep the built hall between scenes in a module-level `Stage.cache` (parented to nil after `Destroy`, re-parented and re-lit by `Apply()`), with the programme state reset. Not built unless measured.

## 4. The effects `VaderFX324` (copy of `SpiderFX323U`)

### 4.1 Diff list (BB X01–X11 with our names, plus X12–X15)

- **X01–X06** as BB: 324 header and gate `VaderQA324FX`; require `VaderChoreography324` and `VFXTextures181`, **delete** `SpiderWebs316` and its hash guard (lines 12, 87–106); `END = 25.0`; `LAYERS`/`PRESETS` are C4's tables (⟂C4), `cornerBeam` deleted; `LOW_DROP = {}` (rows carry `lowTier = "drop"`).
- **X07 (`FX.new`):** delete the web colour and `_buildWebs`; the accent (lines 303–304) becomes the constant blade red `RGB(255, 40, 34)`, never `SkinVFXColor` (Q4); rows touching a body name explicit colours (QA-VFX-07). Add `_buildBlade()` and `_buildBolts()`.
- **X08–X09:** delete the web functions (lines 456–736, 987–998) and their teardown steps; `C.Train(τ)` → `C.Frame()` (lines 537, 612, 741, 779, 790, 797, 857, 866, 922, 926, 967); spaces `"train"`/`"city"` → `"hall"`; the `rateFrom.actor == "train"` branch deleted.
- **X10 (`FX:Update`):** no web step; `_bladeUpdate(τ, t)` and `_boltsUpdate(τ)` run before the light; TimeScale from `C.TimeScale(t)`, written only on change (R-52).
- **X11 (`FX:Stats`):** `lines` removed; `bolts`, `blade` (on) and `lights` added.

### 4.2 The blade (X12; values ⟂C4)

`_buildBlade()` makes an invisible anchored `BladeRoot324` part with Attachments A0 (emitter) and A1 (tip), a **core Beam** and **two glow Beams** between them (C4: widths, transparency sequences, `LightEmission`, `LightInfluence = 0`, `FaceCamera = true`, `Segments = 1`; core ≤ (255, 200, 195), glow (255, 40, 34)), and one **PointLight** at the midpoint (C4: range, flicker ±12 % at an irregular 7–11 Hz on real t, brightness ≤ 2): the "blade" FX light. Each frame: `b, tip, on = C.Blade(τ)`; A0 and A1 go to b and tip; Beams enabled while `on > 0.001`, the light while `on > 0.05` with brightness × `on`. The ignition flare and the retraction are C4 burst rows at `ignite`/`deactivate`. **No `Trail` and no swept sheet ever** (SaberTrailPolicy133): the blade is a line redrawn per frame, and the census rejects any `Trail`.

### 4.3 Bolts (X13)

One pooled record per bolt row: a core and a glow Beam (C4: hot orange-red, distinct from the blade) between two attachments on one invisible anchored carrier. Each frame `h, tl = C.Bolt(i, τ)` places them, or disables them when nil. The single muzzle/bolt FX light follows the newest live bolt (C4 may drop it). Muzzle flashes, deflection flares and wall impacts are ordinary `burst` rows with the new `where = { bolt = "D3", at = "fire" | "deflect" | "end" }`.

### 4.4 Screen pulses and props (X14, X15)

The 323 `screen` kind (real t) gains `blur` (drives `VaderBlur324.Size`) and `cc` (adds to the grade) for FX-PUSH and FX-CATCH ⟂C4; both are zero under ReducedMotion except their grade part. Prop rows are BB §4.2's `kind = "prop"` restricted to `static` paths with a `show` window: debris, dents and scorch appear in place, nothing flies.

Unchanged: emitters, bursts on the τ cue window with LATE 0.25 and re-arm on rewind, `fit`, streams with `rateFrom`, R-47 ribbons (never on the blade), the FX light bell, followers and `TeardownSteps`.

## 5. The director `VaderDirector324` (copy of `SpiderDirector323`)

### 5.1 Top level (never errors)

- **Requires** (`WaitForChild` on RS.SpiderCombat, none streamed): `CinematicActors104`, `VaderChoreography324`, `VaderStage324`, `VaderFX324`, `CinematicMath101`, `UltimateConfig101`. If one is missing, requiring our module fails, `need()` returns nil and the client loads `VaderDirector264` (F1): the right outcome for a half-installed build, and the only automatic fall-through. Nothing else at the top level can error; `VaderDirector264` is required lazily inside `Fallback264`.
- **Preload** (R-65): `Vader324Assets` meshes and the `CinemaCues264.Vader324` ids. **Warm-up:** for a local Darth Vader with a 25.0 profile, `task.defer` the audio preload and `C.Load("strict")`.
- `player = _G.QAPlayer188 or Players.LocalPlayer`; `local DURATION, COVER, RESTORE_AT = 25.0, 24.30, 24.60`; warn prefix `[VaderDirector324] <code>`.

### 5.2 `Director.new(payload)`

```lua
-- 324y kill switch and fallbacks (C7 5.2 / 5.7): never returns nil (UltimateClient101 does not try the next list entry on nil)
local function Fallback264(payload, remap)
	local D = require(Folder:WaitForChild("VaderDirector264", 5))
	local d = D.new(payload)
	if not remap then return d end
	local w = { participant = d.participant, inner = d, fallback = true }
	function w:Update(t, dt) return d:Update(remap(t), dt) end
	function w:Destroy() return d:Destroy() end
	return w
end
-- v264 on the 324 clock: its damage pose (32.00) lands on 19.30, its end (40) on 25.0
local function remap264(t) if t <= 19.3 then return t * 32 / 19.3 end return 32 + (t - 19.3) * 8 / 5.7 end
```

1. `okP, profile = pcall(Config.ForHero, "DarthVader")`. **If `not okP`, or there is no profile, or `profile.Duration ~= 25.0`: `return Fallback264(payload, nil)`**, first, for every client including bystanders. This is the kill switch: with `Vader324 = false` the config block was skipped, the profile is v264's 40 / 32.0, and v264 is built and driven (with the 40-s `RealToAuthored`) exactly as today (QA-LIF-07).
2. **Bystanders** get the 323 no-op object (no data, no instances).
3. `C.Load("strict", nil, { profile = profile })`. On failure: `once("spec_invalid", err)`, then `Fallback324(payload)` (§5.7).
4. In `xpcall`: `_lease()`, flags, `Stage.new`, the actors folder `VaderActors324_<id>`, the caster double (§5.4), `self.tg = Actors.new(payload.target, folder)`, `C.Bind(self.sp.model, self.tg.model)`, `self:_dress()`, `FX.new(...)`, `self:_ui()`. On error: `Destroy()`, `once("setup_failed", err)`, then `Fallback324(payload)`.
5. Audio: `pcall(CinemaAudio264.Attach, self, C.AudioView, CinemaCues264.Vader324)`.
6. Watchdog `task.delay(DURATION + 4, …)`, except under the harness. Timings per phase (stage, actors, bind, fx, new) as in 323.

### 5.3 Camera lease `CameraLease324`

323 §5.3 with the attribute renamed, which is also BB's. Acquire saves Focus, FieldOfView, CameraType, CameraSubject, MouseBehavior and MouseIconEnabled, sets the GUID and `Cinematic101Active = true`. A foreign value means lease lost: `Destroy()` restores everything except the camera (QA-LIF-05). Release only if the lease is still ours, without the stale CFrame (R-44). After the restore, `_update` goes straight to the end cover (the 323 pass-2 fix).

### 5.4 The caster double, the cape, the hilt

```lua
-- 324 (C7 F2): CinematicActors104's 310 filter hides "saber", "cape" and "@cape" on the caster's double. 324 keeps the costume cape
-- and replaces only the saber, so the double is built with the registration cleared, the registration is restored for anything else
-- that reads it, and only the saber is hidden (the filter's own matcher, keys {"saber"}).
Actors.SetCutscene310(nil)
local okA, sp = pcall(Actors.new, payload.caster, self.actors)
Actors.SetCutscene310(payload.caster, "DarthVader")
self.sp = assert(okA and sp, "no Vader actor")
for _, o in self.sp.model:GetDescendants() do
	if o:IsA("BasePart") and o.Name ~= "HumanoidRootPart" and Actors.IsReplaced310(o, self.sp.model, { "saber" }) then
		o.Transparency = 1; o:SetAttribute("CutsceneReplaced310", true)
		for _, d in o:GetDescendants() do if d:IsA("Decal") or d:IsA("Texture") then d.Transparency = 1 end end
	end
end
```

- `Actors.new` already disables the costume blade's PointLight; the `VaderGrip` edge keeps posing the hidden saber parts (a few CFrame writes).
- **The cape** (roster `Cape` on Motor6D `VaderCape`, any `CapePanel`) rides its static C0·C1⁻¹ (Q6). **The opponent's double** is untouched (brief §3.3); a Vader target keeps his saber.
- **The hilt `VaderHilt324`:** a clone of `Vader324Assets.Hilt` (or the §3.6 stand-in, reason `hilt_missing`), anchored, Size × sV; after `self.sp:Pose` each frame, `self.hilt.CFrame = C.HiltCF(τ)`.
- **No actor lights and no Highlight** (brief §4.4: he stays a silhouette; 2026-10-10 rule).

### 5.5 `_update` order

```lua
function Director:_update(t, dt)
	if self.restored then return self:_endCover(t) end
	if not self:_leaseOk() then self.leaseLost = true; once("lease_lost"); return self:Destroy() end
	if not self.first then ...323 D1 subtitle prune... end
	if t >= RESTORE_AT then return self:_endCover(t) end
	local flags = self:_flags()
	local tau = C.Tau(t)
	self.stage:Update(t, tau)
	local rv, pv = C.Vader(tau); self.sp:Pose(rv, pv)
	self.hilt.CFrame = C.HiltCF(tau)
	local rt, pt = C.Target(tau); self.tg:Pose(rt, pt)
	self.stage:PoseExtras(tau)
	local cf, fov, focus, shot, dof = C.Camera(tau, t, flags)
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov; cam.Focus = CFrame.new(focus)
	self.fx:Update(t, tau)
	self:_present(t, tau, cf, dof, shot, flags)
end
```

Deleted from 323: `self.stage:Train(tau)` and the 28.0 rim move. The MicroProfiler label is `VaderDirector324`. `_present` is 323's (grade on τ, flashes and fade on t, letterbox 10 %, DOF, subtitles plain white), with the HUD hidden.

### 5.6 Flashes, the readiness hold and the end cover

- **Two latched flashes** (real t, `spec.flashes`): BB C7 §5.6's latch code, copied. The 14.05 flash is a **dark pulse**: colour (20, 6, 8), transparency {0.80, 0.86}, cc brightness {−0.04, −0.02} ⟂C4. The 19.30 flash is warm red: (255, 120, 80), {0.78, 0.84}, cc {0.03, 0.015} ⟂C4. Never white (QA-VFX-02). Under ReducedFlashes or HitFlash false, a vignette pulse replaces each, colour (40, 14, 12) ⟂C4.
- **Readiness hold:** black over [0, 0.30). `readyT` = the first t ≥ 0.30 at which `stage:Ready()` and the preload are done, capped at 1.00 (brief §8.3 fadeUp F+0.70). The fade lasts 0.20 s. A late first Update (t > 1.00) gets no hold.
- **End cover** (brief §8.3 L):
  - the cover is `smooth3((t − 24.30)/0.30)`, black at 24.60;
  - the first frame with t ≥ 24.60 runs `_restore(true)` under full black: bodies revealed, map, players, post, UI and lease restored at once, with heavy trees queued and spread by `_flush` at 0.8 ms per frame (323 pass 2);
  - the fade lifts as `smooth3((t − 24.60)/0.40)` to gameplay by 25.00;
  - `UltimateClient101` calls `Destroy` at 25.00 (`realElapsed ≥ Duration`). The real bodies have been back since 24.00 (RETURN310), hidden under the doubles.

### 5.7 Fallbacks (brief §9.7)

**`Fallback324(payload)`** is a local object, about 160 lines, that never touches the composer, stage or FX. It runs on the same clock, so the server's damage at 19.30 still reads.

1. Lease as §5.3. A ScreenGui `VaderFallback324` with the 10 % letterbox and a black fade.
2. **The dark hall:** a folder `VaderFallback324_<id>` at O. Floor 16 × 1 × 40 (top y 0), two walls 1 × 14 × 40 at x ±8.5, a ceiling; all SmoothPlastic (22, 23, 27). One red PointLight (255, 40, 34), brightness 1, range 16, at H (0, 10, 19). Lighting is not changed.
3. **Doubles** via `Actors.new` (with §5.4's saber filter): Vader's root at H (0, 3·sV, 17.6) facing +z; the opponent's at H (0, 3·s, 21.4) facing −z. The hilt as §5.4, with a single red Beam blade (width 0.22, LightEmission 1, colour (255, 40, 34)), length 4.5 · sV, on from 0.6.
4. **Poses** (torso-space Euler, brief §9.5):
   - Vader: guard, Right (60, 0, 15), Left (20, 0, −10); overhead from 18.45: Right (165, 0, 10), Left (160, 0, −10); stroke 19.1833–19.30 to Right (40, 0, 5), Left (35, 0, −5), Root (8, 0, 0) (smooth3).
   - Opponent: guard, Right (70, 0, 20), Left (70, 0, −20); from 19.30 to 19.80 the root tilts back 35° and drops 1.5 (out2), then holds.
5. **Camera** fixed on the −x side: H (−9, 4.2, 15.5) aimed at H (0, 3, 19.5), FOV 45 (the screen-direction law holds).
6. Fade up 0.30–0.60; cover 24.30 → 24.60; restore at 24.60; fade up to 25.00. Reason code `fallback_minimal`.
7. If any step errors: restore everything, `once("fallback_failed")`, then try `Fallback264(payload, remap264)` (v264 time-remapped so its damage pose lands at 19.30). If that also errors: `once("fallback264_failed")`, restore, and return the no-op object. The player then sees the arena until the server's Stop.

**Why not v264 first:** under the 324 profile an unmapped v264 would be cut off at 25 s before its blow at 32.00; the minimal fallback shows the stroke at the true damage time.

### 5.8 Reason codes (each printed once per client)

`fallback_264` (kill switch or profile mismatch, informational), `spec_invalid`, `setup_failed`, `update_error`, `lease_lost`, `stage_assets_missing`, `hilt_missing`, `extras_missing`, `caster_scale`, `fallback_minimal`, `fallback_failed`, `fallback264_failed`.

The Studio QA summary line (gated by `RunService:IsStudio()` and `VaderQA324 = true` on RS.SpiderCombat):

`[VaderQA324] id=… role=caster|target first=… ready=… assets=full|standin extras=n lights=max end=… lease=ours|lost fps=… dtmax=… upd=avg/max new=…ms err=…`

The timecode label shows `shot t τ rate frame fov`.

### 5.9 Timing contract with `UltimateService101`

| Server (elapsed) | Client (t) |
|---|---|
| `TryActivate`: startedAt = now + 0.25; both actors frozen until startedAt + 25.5; `Start` payload with duration 25.0, impactAt 19.30 | `start()`: waits ≤ 3 s for `AS310.has("DarthVader")`; `stop("replaced")`; `SetCutscene310(caster, "DarthVader")`; `VaderDirector324.new` on every client (bystanders get a no-op) |
| 0 ≤ elapsed < 24.00: both bodies parked at HOLD310 | the doubles play at O |
| ≥ 19.30 (first Heartbeat): `CityDestruction.Blast` (radius 12) at the arena target position, then `Combat.Hit(caster, target, 100)` and splash 35 within 14 of the arena position | τ 18.55 = K-05 contact, held 4 frames (19.30–19.3667) |
| 24.00: bodies return (RETURN310) | covered from 24.30 |
| 25.00: `finish("Complete")`, knockdown, `Stop` | `stop("complete")` → `Destroy` (idempotent); the later Stop is ignored |

## 6. The spec `VaderData324`

### 6.1 Layout, children and conventions

```lua
-- SS.OnDemand310.VaderData324 (streams to RS.SpiderCombat with the DarthVader entry of AssetStreaming310.Data322)
local function R(n) return require(script:WaitForChild(n, 10)) end
local X = R("extras")
return {
	version = 324, fps = 60, duration = 25.0, contact = 18.55, contactReal = 19.30,
	consts = {...}, timeRate = {...}, events = {...}, flashes = {...},
	contacts = {...}, impulses = {...}, snaps = {...}, slides = {...}, spins = {...},
	blade = {...}, bolts = {...}, set = {...}, props = {...},
	lighting = {...}, lightProgram = {...}, light = {...}, grade = {...},
	poses = R("poses"),
	actors = { vader = R("vader"), target = R("target"), t1 = X.t1, t2 = X.t2, t3 = X.t3, t4 = X.t4, t5 = X.t5 },
	camera = R("camera"), fx = R("fx"),
}
```

| Child | Values from | Contents |
|---|---|---|
| `poses` | C2 (`V_*`), C3 (`TG_*`, `TR_*`) | pose library |
| `vader` | C2 (includes C3's K-05 strike row) | `root`, `body`, `cons`, `witness` |
| `target` | C3 | `root`, `body`, `cons`, `witness`, `scaleShift` |
| `extras` | C3 | `{ t1 = {root, body, cons, witness}, …, t5 = … }` |
| `camera` | C1 | `{ shots = {...} }` |
| `fx` | C4 | emitter, ribbon, light, screen and prop rows; preset names |

The 323 rules hold:
- each child returns one table literal, with comments on their own lines (no `--` mid-line);
- a child over about 180,000 characters splits into `<child>_1..N` joined with `table.move`;
- units are seconds, degrees, studs and 0–255 colours; vectors are `{x, y, z}` in **H**;
- poses are `{rx, ry, rz[, x, y, z]}` in torso space (brief §9.5, for an actor whose root faces its travel direction: Vader's root faces +z);
- the ease vocabulary is 323 C7 §2.2's.

**Clock of every field** (the validator enforces it):
- **Real t:** `events` (all names, `cuts`, `holds`, `hits`), camera `t0`/`t1`, S08's keys (`clock = "real"`), every shot's `shake` and `drift`, `flashes`, `timeRate`, `timeScale`, and the whole `lightProgram`.
- **τ:** root segments, layers, constraints (strike `t` included), `scaleShift`, `snaps`, `slides`, `spins`, `impulses`, `blade.keys`, `bolts` times, `props.show`, `grade`, `light`, the keys of tau shots, `punch`, and every `fx` row.

**Writing τ.** Up to 12.85 τ = t. From 14.10 to 19.30, write `real - A` with `local A = 45 / 60`. After 19.3667, write `real - B` with `local B = 49 / 60`. Both are exact identities on the grid. Inside 12.85–13.90 use §6.4's ramp rows or the harness `tau` command. Four-decimal literals are accepted (the validator compares within 1e-4).

### 6.2 Top level and `consts`

| Field | Type | Value / rule |
|---|---|---|
| `version`, `fps`, `duration` | numbers | 324, 60, 25.0 (locked) |
| `contactReal` | number | 19.30 = `events.stroke` = profile DamageAt = ImpactAt (QA-CON-01/02) |
| `contact` | number | 18.55 = `C.Tau(contactReal)` within 1e-4 |
| `consts.origin` | vec3 | {−90000, 1600, −90000} (locked) |
| `consts.hall` | table | `{ floor = 0, ceiling = 14, wallX = 8, z0 = -36, doorFace = 43.0, z1 = 53, safe = { x = 7.4, y0 = 0.4, y1 = 13.4, z0 = -35, z1 = 42.6 } }` (brief §4.1–4.2) |
| `consts.points` | table | brief §4.3, in H: `TG0 {0.6,0,39.0}` ±0.5; `V0 {0,0,2.0}` (z ±1.5); `VA {0,0,11.5}` ±1; `VB {0,0,13.4}` ±0.5; `KC {0.3,3.2,18.6}` ±0.6; `TL {0.6,0,30.0}` ±1; `TLrest {0.6,0,31.0}` ±1; `VS {0,0,26.9}` ±0.6; `leap0 {0.4,0,33.5}`; `T1 {-5.3,0,32.8}`, `T2 {5.2,0,27.8}`, `T3 {-2.4,0,15.5}`, `T4 {2.6,0,19.0}`, `T5 {-3.0,0,21.0}`, `T4end {4.6,0,27.0}`, `T5end {-5.0,0,26.5}` |
| `consts.gCine` | number | 60 (60–120) |
| `consts.sV` | number | 1.0 (G1 measures the double) |

### 6.3 `timeRate`, `events`, `holds`, `flashes`

```lua
timeRate = { { 0, 1 }, { 12.85, 1 }, { 13.00, 0.2, "smooth" }, { 13.70, 0.2 }, { 13.90, 1, "smooth" } },
events = {
	start = 0.00, sting = 0.05, fadeUp = 0.30,
	panelsDie = { 1.10, 1.50, 1.90, 2.30, 2.70 }, strobesOn = 2.50, breath1 = 2.80,
	ignite = 4.30, headTurn = 5.60, fireOpen = 6.45,
	steps1 = { 6.70, 7.45, 8.20, 8.95, 9.70 }, D1 = 6.95, D2 = 7.30, D3 = 7.90, T2down = 8.05, D4 = 9.15, D5 = 9.55,
	pinRaise = 10.30, pin = 10.55, stepVB = 10.95, pushWind = 11.55, push = 11.80,
	T4wall = 12.05, T5wall = 12.10, T3drop = 12.20, oppCharge = 12.25, oppLeap = 12.75,
	slowIn = 12.85, slowFull = 13.00, slowOut = 13.70, realtime = 13.90,
	catch = 14.05, throw = 14.65, oppLand = 15.00, oppRest = 15.35,
	steps2 = { 15.30, 16.05, 16.80, 17.55, 18.30 }, oppKneel = { 16.20, 16.90 },
	windUp = 18.45, strokeStart = 19.1833, stroke = 19.30, oppCollapse = { 19.3667, 20.10 },
	breathFinal = { 20.60, 22.40 }, headRise = 21.40, deactivate = 22.80, lastStrobe = 23.60,
	returnCover = 24.30, restore = 24.60, ["end"] = 25.00,
	-- real seconds: the shot starts S01..S12 (C1 adds sub-cuts such as S10b inside these windows)
	cuts = { 0.30, 3.30, 4.90, 6.40, 8.50, 10.20, 11.40, 12.60, 14.10, 15.60, 18.40, 20.20 },
	hits = { 14.05, 19.30 },
	holds = { { 14.05, 3 }, { 19.30, 4 } },
},
flashes = {
	{ 14.05, color = { 20, 6, 8 }, transp = { 0.80, 0.86 }, cc = { -0.04, -0.02 }, tint = { 235, 220, 225 } },
	{ 19.30, color = { 255, 120, 80 }, transp = { 0.78, 0.84 }, cc = { 0.03, 0.015 }, tint = { 255, 225, 210 } },
},
```

The events are brief §8.3's names in real t (BB D17). C5's cue rows refer to them: `hush = "stroke"` gives the beds-silent window [19.18, 19.30) through `CinemaAudio264`'s HUSH 0.12 (QA-AUD-03), and `stop = "restore"`. The flash colours are ⟂C4.

### 6.4 The real ↔ τ conversion table (every brief §8.3 event)

Computed with the closed form of §2.2 (`ratemap.py`, asserted). Frame = real t × 60.

| Event | Real t | Frame | τ | Rate |
|---|---|---|---|---|
| start | 0.0000 | 0 | 0.0000 | 1 |
| sting | 0.0500 | 3 | 0.0500 | 1 |
| fadeUp / cut S01 | 0.3000 | 18 | 0.3000 | 1 |
| panelsDie 1 / 2 / 3 / 4 | 1.10 / 1.50 / 1.90 / 2.30 | 66 / 90 / 114 / 138 | = t | 1 |
| strobesOn | 2.5000 | 150 | 2.5000 | 1 |
| panelsDie 5 | 2.7000 | 162 | 2.7000 | 1 |
| breath1 | 2.8000 | 168 | 2.8000 | 1 |
| cut S02 | 3.3000 | 198 | 3.3000 | 1 |
| **ignite** | 4.3000 | 258 | 4.3000 | 1 |
| cut S03 | 4.9000 | 294 | 4.9000 | 1 |
| headTurn | 5.6000 | 336 | 5.6000 | 1 |
| cut S04 | 6.4000 | 384 | 6.4000 | 1 |
| fireOpen | 6.4500 | 387 | 6.4500 | 1 |
| step 1 / D1 / D2 / step 2 | 6.70 / 6.95 / 7.30 / 7.45 | 402 / 417 / 438 / 447 | = t | 1 |
| D3 / T2down (K-02) / step 3 | 7.90 / 8.05 / 8.20 | 474 / 483 / 492 | = t | 1 |
| cut S05 | 8.5000 | 510 | 8.5000 | 1 |
| step 4 / D4 / D5 / step 5 | 8.95 / 9.15 / 9.55 / 9.70 | 537 / 549 / 573 / 582 | = t | 1 |
| cut S06 | 10.2000 | 612 | 10.2000 | 1 |
| pinRaise / **pin** (K-03) | 10.30 / 10.55 | 618 / 633 | = t | 1 |
| stepVB | 10.9500 | 657 | 10.9500 | 1 |
| cut S07 | 11.4000 | 684 | 11.4000 | 1 |
| pushWind / **push** | 11.55 / 11.80 | 693 / 708 | = t | 1 |
| T4wall / T5wall (K-04) | 12.05 / 12.10 | 723 / 726 | = t | 1 |
| T3drop / oppCharge | 12.20 / 12.25 | 732 / 735 | = t | 1 |
| cut S08 | 12.6000 | 756 | 12.6000 | 1 |
| oppLeap | 12.7500 | 765 | 12.7500 | 1 |
| **slowIn** | 12.8500 | 771 | 12.8500 | 1 |
| **slowFull** | 13.0000 | 780 | 12.9400 | 0.2 |
| **slowOut** | 13.7000 | 822 | 13.0800 | 0.2 |
| **realtime** | 13.9000 | 834 | 13.2000 | 1 |
| **catch K-01** (hold 3: 14.0500–14.1000) | 14.0500 | 843 | 13.3500 | 0 |
| end of hold / cut S09 | 14.1000 | 846 | 13.3500 | 1 |
| **throw** | 14.6500 | 879 | 13.9000 | 1 |
| oppLand (K-06) | 15.0000 | 900 | 14.2500 | 1 |
| step 2-1 | 15.3000 | 918 | 14.5500 | 1 |
| oppRest | 15.3500 | 921 | 14.6000 | 1 |
| cut S10 | 15.6000 | 936 | 14.8500 | 1 |
| step 2-2 | 16.0500 | 963 | 15.3000 | 1 |
| oppKneel start / end | 16.20 / 16.90 | 972 / 1014 | 15.4500 / 16.1500 | 1 |
| step 2-3 / 2-4 / 2-5 | 16.80 / 17.55 / 18.30 | 1008 / 1053 / 1098 | 16.0500 / 16.8000 / 17.5500 | 1 |
| cut S11 | 18.4000 | 1104 | 17.6500 | 1 |
| windUp | 18.4500 | 1107 | 17.7000 | 1 |
| **strokeStart** (brief 19.18, off grid, F12) | 19.1833 | 1151 | 18.4333 | 1 |
| **stroke K-05 = DamageAt** (hold 4: 19.3000–19.3667) | 19.3000 | 1158 | 18.5500 | 0 |
| end of hold / oppCollapse start (brief 19.37, F12) | 19.3667 | 1162 | 18.5500 | 1 |
| oppCollapse end | 20.1000 | 1206 | 19.2833 | 1 |
| cut S12 | 20.2000 | 1212 | 19.3833 | 1 |
| breathFinal 1 / headRise / breathFinal 2 | 20.60 / 21.40 / 22.40 | 1236 / 1284 / 1344 | 19.7833 / 20.5833 / 21.5833 | 1 |
| **deactivate** (retraction to 22.95) | 22.8000 | 1368 | 21.9833 (to 22.1333) | 1 |
| lastStrobe | 23.6000 | 1416 | 22.7833 | 1 |
| **returnCover** | 24.3000 | 1458 | 23.4833 | 1 |
| **restore** | 24.6000 | 1476 | 23.7833 | 1 |
| **end** | 25.0000 | 1500 | 24.1833 | 1 |

Inside the ramps (for C2/C3 keys of the leap and C4's slowed particles):

| Real t | 12.8667 | 12.90 | 12.9333 | 12.95 | 12.9667 | 13.7167 | 13.75 | 13.7833 | 13.80 | 13.8333 | 13.8667 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| τ | 12.86666 | 12.89761 | 12.92026 | 12.92761 | 12.93279 | 13.08336 | 13.09113 | 13.10352 | 13.11250 | 13.13649 | 13.16695 |
| Rate | 0.991 | 0.832 | 0.518 | 0.368 | 0.261 | 0.204 | 0.283 | 0.477 | 0.600 | 0.832 | 0.972 |

In the 0.2 plateau (13.00–13.70), τ = 12.94 + 0.2·(t − 13.00): each real frame advances τ by 1/300 s. The leap spends 42 real frames on 0.14 τ-s, which is what makes it "barely progress" under S08's real-time orbit.

### 6.5 Actors (`vader`, `target`, `t1…t5`)

The 323 C7 §2.6 tables hold unchanged: root kinds `keys`, `ballistic`, `hang`, `follow` and `transfer`; layers `clip`, `keys` and `noise`; constraints `plant`, `hand`, `strike` and `look`; witnesses as `{part, off}` at scale 1. Deltas:

| Field | Delta |
|---|---|
| root `space` | `"hall"` (default); anything else is an error |
| root `scalePivot` | optional `{x, y}` (BB D07); grounded segments of `vader` and `target` give `{0, 0}` |
| roots tile | [0, 24.18333] τ, for all seven actors |
| `hand.at.self` | new: a witness of the same actor (D25), e.g. `{ self = "hilt_L" }` |
| strike `t` | equals `C.Tau(contact.real)` of its contact row (K-05: 18.55); K-01 (kind `standoff`) has no strike row |
| `witness` (vader) | 323's required set; `bladeBase`, `bladeMid`, `bladeTip`, `hilt_L` are injected from `blade.grip` (do not author) |
| `witness` (extras) | 323's required set plus `muzzle` on every trooper that fires |
| extras | roots `keys`/`ballistic`; layers `keys`/`noise`; cons `plant`/`look` (rule 15) |
| `scaleShift` (target) | `{ {13.35, contact = "K-01"}, {18.55, contact = "K-05"} }` ⟂C3 |

### 6.6 `blade`

```lua
blade = {
	-- studs at sV = 1 (the kit's gameplay blade is 5.5 from the hilt) ⟂C2
	len = 4.5,
	-- Right Arm space: grip at RightGripAttachment, hilt axis +Y turned to the arm's forward (-Z); emitter end of Vader_SaberHilt ⟂C2, G1
	grip = { off = { 0, -1.0, 0 }, rot = { -90, 0, 0 }, emitter = { 0, 0.63, 0 }, leftHand = 0.42 },
	-- tau: on 0..1; ignition 0.18 s from ignite (4.30), retraction 0.15 s from deactivate (real 22.80 = tau 21.9833) ⟂C2/C4
	keys = { { 0, 0 }, { 4.30, 0 }, { 4.48, 1, "out2" }, { 21.9833, 1 }, { 22.1333, 0, "in2" } },
	-- tau, informational for QA (the left-hand self constraint does the work) ⟂C2
	hands = { { 0, "Right" }, { 17.70, "both" }, { 18.95, "Right" } },
},
```

### 6.7 `bolts`

```lua
bolts = {
	-- id, shooter muzzle ({actor, witness} resolved at fire, or a point in H), fire tau, speed (studs per tau-second),
	-- optional deflect tau + point on the blade, end tau + point (or outDir from the deflect point), visual length
	{ id = "D1", from = { "t5", "muzzle" }, fire = 6.80, speed = 110, deflectT = 6.95, deflect = { 0.55, 3.55, 3.10 },
		endT = 7.07, to = { 6.9, 9.2, 13.5 }, len = 2.4 },
	{ id = "M01", from = { "t4", "muzzle" }, fire = 6.45, speed = 110, endT = 6.62, to = { -1.6, 4.2, -0.6 }, len = 2.4 },
	-- ... every bolt fired 6.45-11.80; D3 ends on C2's top edge (K-02) ⟂C3
},
```

The rows above are format examples with nominal values (⟂C3: muzzles, counts, speeds and points). The deflect point must sit within 0.15 of the blade segment at `deflectT` (rule 17, checked after Bind at s = 1 and at the target scales, since the blade does not depend on the target).

### 6.8 `contacts`, `impulses`, `snaps`, `slides`, `spins`

```lua
contacts = {
	-- K-01: the Force catch, no touch: the opponent's chest held gap * sV beyond the reach of Vader's open left palm (D11)
	{ id = "K-01", real = 14.05, hold = 3, kind = "standoff", striker = { "vader", "Left", "palm_L" }, receiver = { "target", "chest" },
		gap = 2.6, axes = "z", tol = 0.05 },
	-- K-05: the stroke, blade mid on the chest/guard; the blade may not sink more than 0.25 nor exit the far side (QA-ANI-12)
	{ id = "K-05", real = 19.30, hold = 4, striker = { "vader", "Right", "bladeMid" }, receiver = { "target", "chest" },
		axes = "z", tol = 0.2, maxDepth = 0.25 },
},
-- tau instants of intended root velocity steps (validator rule 7) ⟂C2/C3
impulses = { 12.75, 13.35, 13.90, 14.25, 18.55 },
-- declared hit snaps (QA-ANI-02) ⟂C2/C3: K-01's two-frame overshoot-and-settle on the opponent, the stroke on his arms
snaps = { { "target", "Root", 13.35, 13.3833 }, { "vader", "Right", 18.4333, 18.55 }, { "vader", "Left", 18.4333, 18.55 } },
-- declared skids (QA-ANI-06): the opponent's landing slide 1.0 along +z; T4/T5 wall falls ⟂C3
slides = { { "target", { "back", "sole_L", "sole_R" }, 14.25, 14.60, 1.0, dir = { 0, 0, 1 }, space = "hall", id = "K-06" } },
spins = { vader = {}, target = { { 13.90, 14.25 } }, t3 = {}, t4 = { { 11.80, 12.05 } }, t5 = {} },
```

- `kind = "standoff"` contacts are exempt from validator rule 10 (no strike row).
- Their tolerance is QA-ANI-10's K-01 rule: the root drifts ≤ 0.05 over 14.05–14.65 plus the declared tremor; the fist stays ≥ 1.0 from the blade and ≥ 2.0 from the palm.
- The shapes are fixed (the composer D09–D12, FX `where = { contact = "K-05" }` and QA324V's contact probe all read them). The values are ⟂C2/C3.

### 6.9 `set` and `props`

```lua
set = {
	crates = { { id = "C1", pos = { -5.3, 1.3, 31.0 }, size = { 2.4, 2.6, 2.0 } }, { id = "C2", pos = { 5.3, 1.2, 26.0 }, size = { 2.4, 2.4, 2.0 } } },
},
props = {
	-- id, source in Vader324Assets (group or part), position (H), yaw/pitch/roll, uniform scale, optional tau show window
	{ id = "DEB_1", src = "Debris.DV264_Debris1", pos = { -3.8, 0.0, 36.0 }, yaw = 20, scale = 1.0 },
	{ id = "DENT_T4", src = "WallDent", pos = { 7.9, 3.2, 27.0 }, yaw = -90, scale = 0.06, show = { 11.2500, 24.1833 } },
	{ id = "SCORCH_D3", src = "Scorch", pos = { 5.3, 2.45, 25.4 }, pitch = -90, scale = 0.05, show = { 7.92, 24.1833 } },
	-- ... ⟂C4 (at most 30)
},
```

### 6.10 Camera shots (`camera.shots`)

The 323 C7 §2.7 fields hold, plus BB's `clock` and `rollOk`. `space` is always `"hall"`. `side` is `"west"` (the −x half, the lateral law of brief §4.1) or `"neutral"` (axis shots S01, S02, S10a, S12 only). S00 is `rig = "black"`. A sketch with nominal values (azimuths, radii and heights ⟂C1; the orbit stays on the −x half):

```lua
{ id = "S08", t0 = 12.60, t1 = 14.10, rig = "orbit", clock = "real", side = "west", space = "hall",
	orbit = { center = { mid = { "vader", "target" } }, ref = "world",
		keys = { { 12.60, 250, 5.5, 1.6 }, { 13.70, 280, 4.6, 1.8, "smooth" }, { 14.05, 300, 4.2, 1.9, "smooth" }, { 14.10, 300, 4.2, 1.9 } } },
	aim = { mid = { "vader", "target" } }, fov = { { 12.60, 40 }, { 14.05, 36, "smooth" } },
	shake = { { 14.05, 0.25, 8, dir = { 0, 0, 1 } } }, punch = { { 13.35, -0.04, 0.05 } } },
{ id = "S11", t0 = 18.40, t1 = 20.20, rig = "keys", side = "west", space = "hall",
	pos = { { 17.65, { -8.6, 3.4, 24.6 } }, { 19.3833, { -8.2, 3.2, 25.0 }, "linear" } },
	punch = { { 18.55, -0.08, 0.07 } }, shake = { { 19.30, 0.40, 8, dir = { 0.3, -0.7, 0.2 } } } },
```

S08's keys are real (12.60–14.10) and its punch τ (13.35). S11 is a tau shot, so its keys are τ (17.65–19.3833), its shake real (19.30) and its punch τ (18.55).

### 6.11 `lighting`, `lightProgram`, `light`, `grade`, `fx`

```lua
lighting = { Brightness = 0, ClockTime = 0, GeographicLatitude = 0, Ambient = { 12, 10, 14 }, OutdoorAmbient = { 0, 0, 0 },
	EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = 0.25, ExposureCompensation = -0.2, FogStart = 0, FogEnd = 100000,
	ColorShift_Top = { 0, 0, 0 }, ColorShift_Bottom = { 0, 0, 0 },
	atmosphere = { Density = 0.35, Offset = 0, Color = { 30, 26, 30 }, Decay = { 20, 10, 12 }, Glare = 0, Haze = 1.2 } },   -- ⟂C4
lightProgram = {
	-- real t. Banks of ceiling panels (z of each panel, the one that carries the SurfaceLight), death time, flicker {dt, level}
	banks = {
		{ panels = { -32, -28, -24, -20 }, light = -24, die = 1.10, flicker = { { -0.25, 1 }, { -0.17, 0.3 }, { -0.11, 0.9 }, { -0.04, 0.15 }, { 0, 0 } } },
		-- ... banks 2-5: { -16..-4 } 1.50, { 0..12 } 1.90, { 16..28 } 2.30, { 32..40 } 2.70 ⟂C4
	},
	-- per lamp E1..E8 (z -18..38): pulse; light = true drives its PointLight (at most 4 at once, rule 14); fail windows near him
	strobes = { { lamp = "E1", from = 2.50, period = 1.10, phase = 0.00, rise = 0.05, decay = 0.45, peak = 1.2, light = false, fail = {} } },
	spill = { { 0, 2.0, 0.10 } },
},
light = {},   -- tau keys of Lighting changes inside the cut (323 whitelist; ClockTime fixed 0) ⟂C4
grade = {},   -- 323 format { tau, sat, con, bri, tint, vig, ease } incl. GRADE-PRESSURE's exhale dips ⟂C4
```

`fx` rows are 323 C7 §2.9 (`burst`, `stream`, `trail` as ribbon, `light`, `screen`) plus:
- `where = { bolt = "<id>", at = "fire" | "deflect" | "end" }`;
- `where = { blade = "base" | "mid" | "tip" }` (follower on the blade line);
- `kind = "prop"` static show rows;
- `screen.blur` and `screen.cc`;
- `lowTier = "drop"`.

All times are τ, and `timeScaled` follows the rate. The values are C4's.

### 6.12 The data build

As in 323 and BB. `tools/gen_data.py` assembles the children from the pasted chapter blocks (`blk_C1_camera.lua`, `blk_C2_poses.lua`, `blk_C2_vader.lua`, `blk_C3_target.lua`, `blk_C3_extras.lua`, `blk_C4_fx.lua`, `blk_C5_cues.lua`) and the 05 edits. Every edit must hit exactly once, with its reason logged to `data/_editlog.txt`. A later fix is an edit in that script, never a hand edit in `data/`.

## 7. Asset copy procedure

### 7.1 Inputs (recovery save; Phase C re-checks)

| Source | Parts | Size (studs) | Use |
|---|---|---|---|
| `SS.BlenderAssetLibrary086.Vader_SaberHilt` | 1 MeshPart + SurfaceAppearance (mesh 101931082652596) | 0.395 × 1.254 × 0.410 | `Hilt` (the kit's gameplay hilt) |
| `SS.OnDemand310.Vader264Assets.FX.DV264_Debris1…6` | 3 MeshParts each (Metal/Panel, Steel, Cable) | largest 2.00 × 0.86 × 1.48 (Debris1_01); smallest 0.30 × 0.31 × 0.69 | floor and impact debris props |
| `RS.SpiderCombat.DarthVader189Assets.C189_DarthVader_WallDent` | 1 | 40.49 × 40.49 × 6.97 | dent decal-geometry, scale ≈ 0.06 |
| `RS.SpiderCombat.DarthVader189Assets.C189_DarthVader_Scorch` | 1 (textured) | 26.44 × 26.46 × 0.54 | scorch, scale ≈ 0.05 |

Not copied: every mesh effect (`DV264_Blade`, `BladeTrail`, `ForcePushWave`, `ChokeGlow`, `SparkBurst`, `SteamBurst`, `ImpactFlash`, `CapeBillow`, `CapeHang`; `C189_*` Bolt, Deflect, ForceRing, Saber, ScorchGlow), and the Reactor groups. The reactor meshes are 70–110 studs wide and belong to v264's shaft, not to a 16-stud corridor.

### 7.2 The copy (one idempotent Edit-mode call, Play stopped)

1. **Assert** the four sources exist with the counts above. If `Vader324Assets` exists without `Built324`, refuse. If it carries `Built324`, delete and rebuild it.
2. **Create** `SS.OnDemand310.Vader324Assets` (Folder) with attributes `Built324 = "<date>"`, `PartCount324 = 21` and `Source = "BlenderAssetLibrary086, OnDemand310.Vader264Assets.FX, SpiderCombat.DarthVader189Assets"`. Its children:
   - `Hilt`: the MeshPart, cloned whole;
   - `Debris`: a Folder holding the six `DV264_Debris*` group folders, cloned whole;
   - `WallDent` and `Scorch`: the two MeshParts, renamed.
3. **Per part:** `Anchored = true, CanCollide = false, CanTouch = false, CanQuery = true, Locked = true`, plus the attribute `Src324 = <source full name>`. Write no fidelity property: the clone keeps it (QA-CON-05).
4. **Verify and report:** 21 parts; every clone's Size equals its source within 0.005; 21 MeshIds and the textured ones kept; the sources untouched (same counts, same bytes of nothing).

Never move a source. `Vader264Assets` stays listed in `AssetStreaming310` for v264, `DarthVader189Assets` is used by the kit's FX, and the asset library by the kit's `BlenderVisuals086`.

## 8. Game edits (exact-string insertions into the live source)

### 8.1 Rules for every edit (both 324 cutscenes edit these scripts)

1. **Read** the live `Source` just before the edit; record bytes and FNV-1a. A match with either expected base of §8.7 (staged, or staged + Battle Beast 324v) must give the listed result; any other base (a third agent) is still edited if the anchor is unique, and logged.
2. **Backup** `ServerStorage.UltimateBackups/<Name>_pre324y`, never overwriting one; `UltimateClient101_pre324y` gets `Disabled = true`.
3. **Idempotence:** a source already containing `324y` is skipped and logged.
4. **Insert, never overwrite.** Text goes in at a unique anchor; no staged full source is ever written over the live one, so Battle Beast's rows and anything newer survive by construction:

```lua
-- the one helper every 324y edit uses (Phase C installer, Edit mode)
local function insert(src, anchor, text, where)
	local i, j = string.find(src, anchor, 1, true)
	assert(i, "anchor missing: " .. anchor)
	assert(not string.find(src, anchor, j + 1, true), "anchor not unique: " .. anchor)
	if where == "before" then return string.sub(src, 1, i - 1) .. text .. string.sub(src, i) end
	return string.sub(src, 1, j) .. text .. string.sub(src, j + 1)
end
```

5. **After the write:** re-read `Source`; bytes and FNV; `loadstring(src)` compiles; the edit's own check; disk copies before/after to `RobloxGames/StudioBackups324y/`.

### 8.2 `RS.SpiderCombat.UltimateConfig101`: the 324y block

**Anchor** `"\nfunction Config.ForHero(hero)\n"`, insert **before** it. The block then follows every hero definition, including the v255 retime loop with `retime("DarthVader", 40, 32.0)` and its "DARK LORD" name. Inserted text, preceded by one `"\n"`:

```lua
-- 324y (owner 2026-10-24: "make sure its just like his hallway scene"): Darth Vader "THE HALLWAY" (the Rogue One hallway), 25 s,
-- ONE damage event at the stroke K-05 (19.30 real = VaderData324 contactReal, tau 18.55). VaderDirector324 presents
-- (UltimateClient101 V132N.DarthVader; 264 and 120 stay as fallbacks). Applied after the v255 retime (40 / 32.0, "DARK LORD"), so
-- these values win; Range, aim, damage, splash and destruction are kept from the current entry. No in-arena Staging (HOLD310 trip).
-- KILL SWITCH: attribute Vader324=false on this module skips this block (servers started after the change keep the v264 values,
-- and VaderDirector324 then hands the scene to VaderDirector264 unchanged).
do
	local old = Config.Heroes.DarthVader
	if old and script:GetAttribute("Vader324") ~= false then
		local n = table.clone(old)
		n.Name = "THE HALLWAY"; n.AuthoredDuration = 25.0; n.Duration = 25.0; n.ImpactAt = 19.3; n.DamageAt = 19.3; n.Timing = nil
		n.RealToAuthored = function(t) return math.clamp(t, 0, 25.0) end
		n.AuthoredToReal = function(t) return math.clamp(t, 0, 25.0) end
		n.Staging = nil
		Config.Heroes.DarthVader = n
	end
end
```

With Battle Beast's 324v block present, ours lands between it and `ForHero`; they touch different heroes, so order does not matter.

**Check:** `require(Config:Clone()).ForHero("DarthVader")` gives Name THE HALLWAY, 25.0 / 25.0 / 19.3 / 19.3, Staging and Timing nil, Range 60, Damage 100, Splash 35 / 14, Destruction 12 / 110, and `RealToAuthored(-1, 19.3, 30) = 0, 19.3, 25`. On a clone with `Vader324 = false`, it gives Duration 40, DamageAt 32.0 and Name DARK LORD (QA-LIF-07).

### 8.3 `StarterPlayer.StarterPlayerScripts.UltimateClient101`: `V132N.DarthVader`

Anchor `"\tDarthVader={\"VaderDirector264\",\"VaderDirector120\"},\n"` (staged line 56). Two insertions:
- before it: `"\t-- 324y: Darth Vader \"THE HALLWAY\" (264 and 120 stay as fallbacks)\n"`;
- after the unique `"\tDarthVader={"`: `"\"VaderDirector324\","`.

Result:

```lua
	-- 324y: Darth Vader "THE HALLWAY" (264 and 120 stay as fallbacks)
	DarthVader={"VaderDirector324","VaderDirector264","VaderDirector120"},
```

`LEGACY.DarthVader = "VaderDirector120"` is untouched. **Check:** a text search gives `V132N.DarthVader[1] == "VaderDirector324"` (QA-CON-03). The BB line (`BattleBeast={"BeastDirector324"},` before `Darkseid`) is unaffected in either order.

### 8.4 `RS.SpiderCombat.CinemaCues264`: `Q.Vader324`

Insert C5's `Q.Vader324 = { hush = "stroke", stop = "restore", beds = {...}, cues = {...}, vo = {...} }`, with its comment block on its own lines, **before the last `"\nreturn Q"`** of the file. Assert that only whitespace follows `return Q`. BB inserts at the same point. Whichever goes second lands after the first, so both tables survive. C5 owns the text. The expected bytes are recorded by the staging tool when C5's block is final. **Checks:** the table parses; every id is in `B` or a `HeroVO_DarthVader_*` attribute (QA-AUD-01); event names resolve through `C.AudioView.Events`; no bed sounds in [19.18, 19.30) (QA-AUD-03, computed at 240 Hz).

### 8.5 `RS.SpiderCombat.AssetStreaming310`: two insertions

- after the unique `DarthVader={"Vader264Assets"`: `,"Vader324Assets"`;
- after the unique `DarthVader={` that precedes `"Vader264Data"}` (the anchor is `DarthVader={"Vader264Data"},`, and the text goes after its `{`): `"VaderData324",`.

Result: `DarthVader={"Vader264Assets","Vader324Assets"}` and `DarthVader={"VaderData324","Vader264Data"}`. **Check:** in Edit, with all four folders in OnDemand310, `M.Folders.DarthVader` (after the Lazy322 merge) equals `{"Vader264Assets","Vader324Assets","VaderData324","Vader264Data"}`, and a server clone's `M.load("DarthVader")` parents all four. Never apply this edit before §7 and the data exist (F9).

### 8.6 `RS.SpiderCombat.Cutscenes324` (format unknown offline)

BB C7 §8.5's rule, with our names:
1. **Read first** (read-only): Source, bytes, FNV; every requirer (`script_grep "Cutscenes324"`) and what turns the owner badge to CUTSCENE; the exact entry shape (set by hero, hero → director, list, or derived). Log it.
2. **Edit by analogy only:** add `DarthVader` in the newest entry's shape, pointing at `"VaderDirector324"` where values are director names, with `-- 324y: Darth Vader THE HALLWAY` on its own line where the file's ordering puts it. If Battle Beast's entry is present, copy its form exactly. If Darth Vader is already listed (for example with v264), insert our name in front of the existing value rather than replacing it.
3. **No edit** if the list is derived from `V132N`, `Config.Heroes` or another table, or if the shape cannot be matched exactly (log why).
4. Backup `Cutscenes324_pre324y`, insert, re-read, FNV, compile; confirm the badge consumer's code path in Edit (the badge itself in the owner's Play session).

### 8.7 Expected fingerprints (bytes / FNV-1a, computed offline by `apply324y.py`)

| Script | Base staged → after 324y | Base with BB 324v → after 324y |
|---|---|---|
| `UltimateConfig101` | 37,290 / `12e0b612` → **38,452 / `f8728dcb`** (+1,162) | 38,689 / `e6bbf448` → **39,851 / `6c68eebd`** |
| `UltimateClient101` | 65,972 / `72401280` → **66,059 / `4d725667`** (+87) | 66,080 / `8422227a` → **66,167 / `09800cd5`** |
| `AssetStreaming310` | 6,178 / `9ea30208` → **6,210 / `0fb0c89f`** (+32) | 6,224 / `44ec1ff5` → **6,256 / `5fd881ec`** |
| `CinemaCues264` | 98,330 / `dc18dc21` → + C5's block | + BB's block → + ours |

If BB installs **after** us, their config block lands between ours and `ForHero`, and the file is 39,851 / `9471479f`. The client and streaming results are identical in either order. The protected and base list, recorded in step 0, is in §11.3.

### 8.8 Kill switch and full revert

- **Kill switch:** `Vader324 = false` on `RS.SpiderCombat.UltimateConfig101` (servers started afterwards). The block is skipped, so the profile is v264's (40 / 32.0, DARK LORD) and the server runs today's scene. On each client `V132N.DarthVader[1]` still loads `VaderDirector324`, whose `new` sees Duration ≠ 25.0 and returns `VaderDirector264.new(payload)` (§5.2); the client drives it with the 40-s `RealToAuthored` and its own 310 registration, so v264 plays exactly as before. `Vader324Assets` and `VaderData324` stay inert.
- **Full revert:** restore the five `_pre324y` backups in reverse install order (Cutscenes324, config, client, streaming, cues), then optionally delete the new instances (never while the streaming row lists them). If Battle Beast installed after us, restoring our backups would drop their rows: remove our inserted strings instead (each is known exactly) and log it.

## 9. The harness `VaderUltPreview324` (+ `QA324V`, `ActorsShim324V`)

**`ActorsShim324V`** is `ActorsShim323` byte for byte except its header comment ("324 Vader harness only") and one addition: `A.IsReplaced310 = <a copy of CinematicActors104.IsReplaced310>`, so §5.4's saber filter runs in the session. `SetCutscene310` stays a no-op.

**`VaderUltPreview324`** is `SpiderUltPreview323` with these changes:

| Item | Change |
|---|---|
| `MODS` | `VaderChoreography324`, `VaderStage324`, `VaderFX324`, `VaderDirector324`, `VFXTextures181`, `CinematicMath101`, `CinemaAudio264`, `CinemaCues264`, `LocoPack322`, `HitPack323`, `TacPack323`, `MovePack323` (no `SpiderWebs316`, no `SpiderClips316`) |
| `BORROW` | `VaderData324`, `Vader324Assets` (from `SS.OnDemand310`, `Archivable = false` clones) |
| config stub | `return { ForHero = function() return { Duration = 25.0, AuthoredDuration = 25.0, DamageAt = 19.3, ImpactAt = 19.3, Name = 'THE HALLWAY' } end }`; `config = "real"` clones the live module; `config = "killed"` clones it with `Vader324 = false` |
| caster source | a `StarterCharacter` clone, scripts stripped, attribute `Hero = "DarthVader"`, a Model `HeroCostume`. Dressed in the in-game order read in step 0 (UniverseRounds → kit `Equip` → `RosterWardrobe.Apply`): `require(<RosterWardrobe clone in a temp folder with a RosterMeshData clone>).Apply(sp, costume, "DarthVader")` (the SpiderUltPreview319 pattern), plus a **data copy** of the kit's `saber()` builder and `VaderGrip` lines, made from the live kit at Phase C and never required. The copy builds `VaderSaber` in `HeroCostume`, so the 310 test is real. `o.saber = false` skips it (the stand-in test) |
| target source | as 323 (`targetScale`), plus `o.targetHero` (sets the Hero attribute) and `o.targetCape = true` (a Part cape welded to the Torso for the "target with a cape" case) |
| payload | `hero = "DarthVader"`, `duration = 25.0`, `impactAt = 19.30`, `seed = 324` |
| `ctx` | `ctx.duration = 25.0`; `ctx.train` removed; `ctx.hall = C.O`; `ctx.rate = C.Rate`; `ctx.frame` returns `{ sp, tg, extras = {t1…t5 root and parts}, cam, fov, shot, blade = {C.Blade(τ)}, bolts = {…}, lights = stage:LightsAlive() }` |
| teardown | no web steps; name patterns `^VaderStage324_QA`, `^VaderActors324_QA`, `^VaderFX324_QA`, `^VaderFallback324_QA`, Lighting `324$` (Vader names only, never BB's); clears `_G.QAPlayer188` |
| `specPlants` | default space `"hall"`; extras included; declared slides and `C.Steps` cut out |
| `accExemptFn` | marks from `spec.events` (oppLeap, catch, throw, oppLand, stroke) and `spec.impulses` |
| `lease` | `CameraLease324` |
| `interrupt` defaults | 2.0, 4.31, 13.2, 14.07, 19.31, 23.0 (QA-LIF-03) |
| new commands | `tau {t…}` prints `C.Tau`/`C.Rate`; `blade {t…}` prints `C.Blade` and `C.HiltCF` against the hilt part (equal within 1e-4); `bolts {τ…}` prints every live bolt and the D1–D5 distance to the blade segment; `lights {t…}` prints `LightsAlive()` and the FX share; `fallback {missing = "data"}` runs Fallback324; `killswitch` builds the director with `config = "killed"` and reports the returned object's module (must be `VaderDirector264`) without stepping it |
| gate attributes | `VaderQA324`, `VaderQA324FX` |

**`QA324V`** is `QA323` with these changes:
- `Q.CONTACTS` is generated from `spec.contacts` (K-01 stand-off: the opponent's chest against Vader's Left Arm palm plus the gap; K-05: the blade mid against the chest);
- the support space is `"hall"`, the web census is removed, and the lease attribute is `CameraLease324`;
- every per-actor probe (pops, plants, accelerations, clearance) loops over `{ "vader", "target", "t1", …, "t5" }`;
- **every angular probe is per τ-frame:** it samples at `C.Tau(n/60)` for real frames n and divides by Δτ·60 when Δτ > 0. Inside holds it asserts zero motion except the declared tremor (QA-ANI-19).

C8 adds the new probes (blade penetration, bolt intercept, QA-CAM-10/11, QA-VFX-07/08, QA-AUD-05). The 323 rules are unchanged: one atomic `execute_luau` per session (setup → commands → teardown, teardown even after a failure), clones only, no connections, no game-wide `GetDescendants`, and a JSON result with the summary first. The harness never requires the kit, `Anim323` or any module another agent is editing.

## 10. Performance plan

| Item | Budget (brief §9.8) | Expectation and how measured |
|---|---|---|
| Composer per frame (Tau, seven actors, camera, blade, bolts) | ≤ 0.30 ms average | about 0.19 ms (§2.8). Harness `run` at 60 Hz over 1,501 frames, `os.clock` per call: average, p95, max |
| Director per frame (2× `Pose`, hilt, 1 BulkMoveTo of 65 trooper parts, stage programme, FX, UI) | ≤ 0.6 ms average, ≤ 1.5 ms worst | MicroProfiler label `VaderDirector324`. The light programme writes only changed values (≤ 13 lights, ≤ 27 Neon parts per frame) |
| `new()` | ≤ 80 ms | stage 8–15 ms (§3.7), `CinematicActors104.new` ×2 (its workspace overlay scan; reported, never edited), bind ≤ 25 ms at s = 1, FX ≤ 10 ms. The spec load (estimated 30–45 ms, seven actors) runs at warm-up for Vader players (§5.1) and once per server otherwise |
| Particles | ≤ 600 live | C4 budgets; C8 estimates from emit counts × lifetimes |
| Lights | ≤ 8 alive, ≤ 3 FX, brightness ≤ 2 | validator rule 14 from data, plus `LightsAlive()` per frame in the harness |
| Local parts | — | hall about 358, crates 2, troopers 65, props ≤ 30 (about 60 parts), hilt 1 |
| Streaming | — | `Vader324Assets` is 21 MeshParts plus the data; `Vader264Assets` (73 FX + reactor parts) stays listed because v264 is the fallback |
| Low / ReducedFlashes | halve particles, drop the FX impact light, calm the strobes | 323 tiers; `lowTier = "drop"` rows; strobe `peak` × 0.5 and no `fail` flicker under ReducedFlashes (C4) |

**Decision rules.**
1. **Hall build:** if `timings.stage` > 25 ms in Play, enable the park-and-reuse cache (§3.7).
2. **TimeScale writes** during the two ramps (0.35 s of real t): if the director average exceeds 0.6 ms there, quantise the written value to 0.02 steps (one line in `FX:Update`).
3. **Bind at other target scales** (323 pass 3 measured 30–52 ms): if `new()` exceeds 80 ms, cache the solved shifts per 0.1 scale bucket.
4. **Extras:** if the composer exceeds 0.30 ms, evaluate the extras on every second frame only in shots where they are not framed (C1's shot list says which), interpolating nothing (they hold). `ponytail:` the extras run every frame by default; this is the upgrade path, not a design.

## 11. Staging folder, manifest and Phase C install order

### 11.1 Layout (authored by the lead in Phase C; not created by this chapter)

```
RobloxGames/Pending324/vader324/
  manifest.json
  src/
    VaderChoreography324.lua  VaderStage324.lua  VaderFX324.lua  VaderDirector324.lua
    VaderUltPreview324.lua  QA324V.lua  ActorsShim324V.lua
    data/   VaderData324.lua  poses.lua  vader.lua  target.lua  extras.lua  camera.lua  fx.lua  _editlog.txt
    edits/  insertions.json   (anchor, where, text per edit, plus the expected results of 8.7; no full sources)
    blk_C1_camera.lua  blk_C2_poses.lua  blk_C2_vader.lua  blk_C3_target.lua  blk_C3_extras.lua  blk_C4_fx.lua  blk_C5_cues.lua
  tools/
    gen_data.py        (323 pattern: chapter blocks + 05 edits -> data/, exact-hit edits, edit log)
    ratemap_check.py   (section 2.2 closed form with asserts; prints 6.4)
    apply324y.py       (section 8 insertions on a base text; prints bytes/FNV; proves order-independence with BB)
    build_assets.lua   (section 7.2, one Edit call)
    install324y.lua    (the 8.1 helper and the edit list; refuses a missing or duplicate anchor; loadstring check)
```

`edits/` holds **insertions, not after-sources**, unlike 323 and BB, because the live base may already carry Battle Beast's rows. Lint every file offline with `selene` and `stylua` (`su323anim/lint/selene.toml`, std `robloxlite`).

### 11.2 `manifest.json`

```json
{
  "package": "vader324", "update": "324y", "killSwitch": "ReplicatedStorage.SpiderCombat.UltimateConfig101@Vader324=false",
  "files": [
    { "target": "ReplicatedStorage.SpiderCombat.VaderChoreography324", "class": "ModuleScript", "src": "src/VaderChoreography324.lua", "newLen": 0, "newFnv": "" },
    { "target": "ServerStorage.OnDemand310.VaderData324", "class": "ModuleScript", "src": "src/data/VaderData324.lua",
      "children": ["poses", "vader", "target", "extras", "camera", "fx"] }
  ],
  "edits": [
    { "target": "ReplicatedStorage.SpiderCombat.UltimateConfig101", "backup": "ServerStorage.UltimateBackups.UltimateConfig101_pre324y",
      "insert": [ { "anchor": "\nfunction Config.ForHero(hero)\n", "where": "before", "textFile": "edits/config_block.lua" } ],
      "expect": [ { "baseLen": 37290, "baseFnv": "12e0b612", "newLen": 38452, "newFnv": "f8728dcb" },
                  { "baseLen": 38689, "baseFnv": "e6bbf448", "newLen": 39851, "newFnv": "6c68eebd" } ] },
    { "target": "StarterPlayer.StarterPlayerScripts.UltimateClient101", "backup": "ServerStorage.UltimateBackups.UltimateClient101_pre324y", "backupDisabled": true,
      "expect": [ { "baseLen": 65972, "baseFnv": "72401280", "newLen": 66059, "newFnv": "4d725667" },
                  { "baseLen": 66080, "baseFnv": "8422227a", "newLen": 66167, "newFnv": "09800cd5" } ] },
    { "target": "ReplicatedStorage.SpiderCombat.AssetStreaming310", "backup": "ServerStorage.UltimateBackups.AssetStreaming310_pre324y",
      "expect": [ { "baseLen": 6178, "baseFnv": "9ea30208", "newLen": 6210, "newFnv": "0fb0c89f" },
                  { "baseLen": 6224, "baseFnv": "44ec1ff5", "newLen": 6256, "newFnv": "5fd881ec" } ] },
    { "target": "ReplicatedStorage.SpiderCombat.CinemaCues264", "backup": "ServerStorage.UltimateBackups.CinemaCues264_pre324y", "expect": [] },
    { "target": "ReplicatedStorage.SpiderCombat.Cutscenes324", "backup": "ServerStorage.UltimateBackups.Cutscenes324_pre324y", "expect": [], "rule": "C7 8.6" }
  ],
  "protected": [
    { "target": "ServerScriptService.UltimateService101", "len": 19415, "fnv": "4ca129e9" },
    { "target": "ReplicatedStorage.SpiderCombat.CinematicActors104", "len": 12176, "fnv": "7347a51e" }
  ],
  "assets": { "Vader324Assets": { "parts": 21, "Hilt": 1, "Debris": 18, "WallDent": 1, "Scorch": 1 } }
}
```

`0` and `""` are filled by the staging tool. The full protected list is §11.3.

### 11.3 Base and protected fingerprints (bytes / FNV-1a)

| Module | Bytes | FNV | Source |
|---|---|---|---|
| `UltimateService101` | 19,415 | 4ca129e9 | recovery save (= 323 and BB step 0) |
| `CinematicActors104` / `CinemaAudio264` | 12,176 / 7,216 | 7347a51e / de4dabea | recovery save |
| `AssetStreaming310Server` | 1,976 | 1abfe69e | recovery save |
| `VaderStage120` / `VaderDirector120` / `VaderChoreography120` / `VaderFX120` | 19,113 / 15,419 / 33,677 / 37,389 | 413dcebd / aafe0c1c / 2a306a63 / 9764d2c6 | recovery save |
| `VaderStage264` / `VaderDirector264` / `VaderChoreography264` / `VaderFX264` | 10,069 / 12,540 / 7,228 / 21,775 | 925bc7f6 / 004c5a9a / 0e422987 / 37a6ff8c | recovery save |
| `OnDemand310.Vader264Data` | 23,466 | 1d75b0f1 | recovery save |
| `ServerScriptService.DarthVader` (kit), `Duel170H_DarthVader` | 24,664 / 44,698 | 25aaa1e2 / 221991aa | recovery save. **The kit is being changed now: record live in step 0 and compare live before/after only** |
| 323 modules, `ActorsShim323`, `QA323`, `SpiderUltPreview323` | as BB C7 §11.3 | — | installed 323 pass 3 |
| Battle Beast 324 modules (if present) | live | — | step 0 |

`Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`, `RosterWardrobe`, `RosterMeshData` and `Cutscenes324` are fingerprinted live in step 0 and compared after the build.

### 11.4 Phase C install order

Each step ends with its check. Never start or stop Play; at most two Studio agents; no calls while Studio is in Play; never save or publish.

0. **Step 0, read-only (one call):** the §11.3 hashes and the five shared scripts' bases (staged, BB-applied or other); `Config.Heroes.DarthVader` (40 / 32.0 DARK LORD, no Staging), `V132N`/`LEGACY.DarthVader`; no `*324` Vader instances or `_pre324y` backups; `Cutscenes324` (§8.6); the live `HeroVO_DarthVader_*` attributes (C5); Vader's live dress order and the kit's `saber()`/`VaderGrip` lines, copied into the harness (§9); `StarterCharacter`'s R6 C0/C1; `Lighting.Technology`. Any mismatch: merge by hand, log, re-run the C7 self-checks.
1. **Backups** `_pre324y` of the five scripts; disk copies before.
2. **Assets** (§7.2) into OnDemand310 (not yet streamed: nothing in play changes).
3. **G1** (harness): the hall at O with nothing else within 400 studs; light look-dev in the dark (5 banks, ≤ 4 lamps, the spill shadow); sV; the hilt's emitter end and grip (`blade` command, adjust `blade.grip` ⟂C2); the trooper rig against the R6 table; clearance raycasts (C1/C3); stage build time. Values into `consts`/`blade`/`lighting` and the build log.
4. **Composer + validator + harness.** Checkpoint: the §2.13 self-test; `tau` equals §6.4 within 1e-4; QA-FPS-02 (dτ/dt = rate, 0 in holds) at 30/60/144 Hz and irregular.
5. **Stage + camera-only pass** with mannequins and troopers (geography and screen direction before animation, brief §9.9).
6. **Bodies:** B5–B7 effects off (catch stand-off, walk, two-handed stroke), then B3–B4 (deflections against the bolt table, pin, push, troopers), then B1–B2; then scales 0.8/1.0/1.3/1.6/2.0 (QA-ANI-10).
7. **FX** (blade, bolts, aura, light programme), grade; then **audio** (§8.4).
8. **Director** with Fallback324 and Fallback264; lifecycle probes including `killswitch` and `fallback`.
9. **Streaming edit** (§8.5), only once `Vader324Assets` and `VaderData324` exist.
10. **Client line** (§8.3). Harmless before the config: the profile is still 40 s, so `VaderDirector324.new` hands every scene to v264 (the kill-switch path, exercised live).
11. **Config block** (§8.2): the 324 cut is live for servers started after it.
12. **Cutscenes324** (§8.6).
13. **Full QA** (C8), evidence pack, the owner's Play checklist (session D: kill switch → v264), build log and the report ending "Press Ctrl+S, then Publish." Clear `VaderQA324` and `VaderQA324FX` before the owner saves.

## Conflicts and open questions for the lead

1. **Q1, the kill-switch mechanism (F1).** Brief §9.7 expects a nil from `new()` to fall through to v264; it does not (the list is walked at `require`; nil means no cutscene). *Default:* `new` returns `VaderDirector264.new(payload)` whenever the profile's Duration is not 25.0. The attribute stays the one switch.
2. **Q2, the cape (F2).** The 310 filter hides his cape as well as the saber. *Default:* keep the cape: clear the registration for our one `Actors.new`, restore it, hide only "saber" parts; `CinematicActors104` untouched. *Alternative:* let it hide the cape (v264's choice), losing the cape as an aura emitter.
3. **Q3, off-grid locked times (F12).** *Default:* strokeStart 19.1833 (frame 1151) and oppCollapse 19.3667 (frame 1162) in every chapter.
4. **Q4, skin-tinted blades.** The kit tints with `SkinVFXColor` (AnakinVader133 = blue). *Default:* the cutscene blade is always red (brief §1.2-5). *Question:* should a skin's colour win?
5. **Q5, fallback order.** *Default:* spec or setup failure → Fallback324 on the 25-s clock; if that fails, v264 time-remapped so its blow lands at 19.30; then the no-op.
6. **Q6, cape motion.** `VaderCape` is never keyed (the composer outputs six joints). *Default:* static, C2 poses clear of it. *Question:* is a keyed cape wanted (a seventh joint, about 30 composer lines plus C2 data)?
7. **Q7, light budget (F4).** *Default:* 5 bank SurfaceLights, ≤ 4 lit lamps, no vestibule or beacon light, validator rule 14 per frame; C4's programme must fit.
8. **Q8, trooper rigs (F7).** *Default:* Parts to the standard R6 frames, dark palette, nothing else (no Humanoid, clothing, decal, script, Animation).
9. **Q9, the hilt.** *Default:* the kit's `Vader_SaberHilt` (1.25 long), not `DV264_Hilt` (2.4); G1 confirms the emitter end.
10. **Q10, the shared lease attribute.** `CameraLease324` is also Battle Beast's. *Default:* shared (a GUID value; each director sees the other's lease as foreign, QA-LIF-05). Rename to `CameraLease324V` only if every name must differ.

## Reference receipts

No film or game idea is borrowed here; the sources are code, data and vault text.

| Source | Review mode | Taken | Not taken / limitation |
|---|---|---|---|
| `Pending323/spider323/src/*` (composer, stage, FX, director, harness, QA, shim, data, four game scripts) | offline read | the module structures and line numbers of every diff; `Ev.full`, `applyCons`, `pointOf` (the cross-pass self-reference defect), the shift solver (the gap line), `resetCaches`; the Fallback319 delegate; the flash latch and end-cover flush | 323 values |
| BB C7 (full) | text | D05–D18, the validator layout, the latch, prop rows, the harness and install pattern; the published fingerprints used to validate `apply324y.py` | Battle Beast's values and names |
| 323 C7, 05 Build sheet, 06 Build log | text | the schema tables (§2.6, 2.7, 2.9); pass 2/3 lessons (lease-lost spike, scale cap 2.65, new() cost, no held-open captures, the backups of 323 named `_pre324d`) | — |
| `UltimateClient101` (save and staged) | offline read | `need()`, the V132N walk at require, `s.director = director.new(payload)`, `SetCutscene310` registration and clearing, `RealToAuthored` driving | — |
| `UltimateConfig101` (staged) | offline read | the DarthVader entry, the v255 retime and name loop, the 323 block pattern, the `ForHero` anchor | — |
| `UltimateService101` (save) | offline read | startedAt + 0.25; HOLD310 / RETURN310 = 1; SPECTATED310 has no Vader; ImpactAt blast and DamageAt hit plus splash at the arena position | no server run |
| `CinematicActors104` (save) | offline read, full | `REPLACED310.DarthVader = {"saber", "cape", "@cape"}`, `IsReplaced310`, `DropReplaced310`, the clone pass (lights off, scripts and Animator destroyed), the Pose maths | runtime cost unmeasured |
| `CinemaAudio264`, `CinemaCues264` | offline read | Attach contract, HUSH 0.12, LATE 0.25, the final `return Q` anchor, `Q.Vader264`'s named gaps | audio not heard |
| `AssetStreaming310` (+ server) | offline read | `has()` needs every folder; the Data322 lazy merge; the two DarthVader rows | — |
| `VaderStage120` (dump) | offline read, full | the whole hall builder, its frame, seed, light inventory, door and spill, haze emitters, Lighting save list | its runtime programme (v120 composer) |
| `VaderDirector264` (save) | offline read | its API (`new`, `Update(t)`, `Destroy`), END 40, no profile check | its look (not reused) |
| `ServerScriptService.DarthVader` (kit, save), `RosterWardrobe`, `RosterMeshData` | offline read (data only) | the saber model, `VaderGrip`, armour parts, `SkinVFXColor` tint; Roster Helmet and Cape with `VaderCape`; the dress-order conflict | the live kit after the save (being upgraded now) |
| `Vader264Assets`, `DarthVader189Assets`, `Vader_SaberHilt`, `StarterCharacter`, `WardrobeTemplates089.Stormtrooper` | offline tree dump | groups, counts, sizes, MeshIds, the Animate and Animation children, the imperial wardrobe | appearance not seen |
| `ratemap.py`, `apply324y.py` (this chapter) | offline run | the §6.4 table; the §8.7 fingerprints; the parse check | Luau compile is `selene` parse only, not `loadstring` |

## Ledger adoptions

To be filled in the reconciliation pass (01 §2): every ledger entry whose "how it applies" line names C7, marked adopted (and where) or rejected (and why).
