---
title: "Battle Beast Ultimate 324 — C7 Technical implementation and data"
tags: [battle-beast, ultimate, cutscene, phase-b, chapter, technical, luau, composer, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C7 Technical implementation and data

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · precedent [323 C7](../../Spider-Man%20Ultimate%20323/chapters/C7%20Technical%20implementation%20and%20data.md) · [323 05 Build sheet](../../Spider-Man%20Ultimate%20323/05%20Build%20sheet.md) · [323 06 Build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md) · [Battle Beast](../../Battle%20Beast.md)

**Purpose.** This chapter turns brief §9 into module specifications that Phase C can type in without design decisions. It lists every line that the 324 copies change against the 323 modules, gives the closed-form slow-motion clock, the spec schema, the asset copy, the exact game-edit text with byte counts, the harness copy, the performance plan, the staging folder and the install order. Creative values (lens keys, poses, effect counts, cue rows) belong to C1–C5 and are marked `⟂Cn` with the brief's nominal value. Every code fact below was read offline (§0). Nothing was run in Studio.

## 0. Basis and evidence status

**Sources read in full.**
- **Staged 323 sources** (`RobloxGames/Pending323/spider323/`), the newest code: `SpiderChoreography323` (99,607 B), `SpiderStage323`, `SpiderFX323U`, `SpiderDirector323`, `SpiderUltPreview323`, `QA323`, `ActorsShim323`, the `data/` spec, and the four edited game scripts, `tools/gen_data.py` and `manifest_edits.json`.
- **Recovery save** `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl`, read with `%LOCALAPPDATA%\Temp\su323anim\tools\rbxl.py` (`python -I`). It parsed 92,069 instances and 6,149 scripts in 20 s. The dump and query scripts are in `%LOCALAPPDATA%\Temp\claude\bb324\c7`.
  - Scripts read: `UltimateService101`, `UltimateConfig101`, `UltimateClient101`, `CinematicActors104`, `CinemaAudio264`, `AssetStreaming310` and its server script, `Wardrobe134B`, `Pack135F` (mace seat), `Catalog135F`, `ExpansionCombat089` (scale), `RosterWardrobe`, `VoiceLines214`.
  - Instances read: `ServerStorage.OnDemand310.BattleBeast281Assets` (whole subtree) and the Battle Beast roster template.
- **The unfinished 281 cut** (`Blender/BattleBeast281/`): `CONTRACT.md`, both `out/` manifests and the `game/` modules (`BeastChoreography281`, `BeastStage281`, `BeastDirector281`, the data header).
- **Mace facts** from `tools/patch324h_bb.py` and `patch324s_bb.py`, read-only.

**Hashes.** The dump is byte-exact. `UltimateService101` is 19,415 B / FNV-1a `4ca129e9`, and the staged 323 files match the 323 build log's installed fingerprints (§11.3).

**The save predates the 324 work.** The save was taken 2026-10-22 21:45. It does not contain `Cutscenes324`, the 324 kit passes (324c–324s) or voice batch 5 (2026-10-24, `V324_NN`, which includes Thragg lines). Phase C's step 0 re-reads all of these (§11.4).

### 0.1 Offline facts that change the plan

| # | Fact (recovery save unless noted) | Consequence |
|---|---|---|
| F1 | `Config.Heroes` has **no `BattleBeast` entry**. No v255 retime loop names him, and `Config.ForHero("BattleBeast")` returns nil. `UltimateService101.TryActivate` refuses the T with "Your charge is saved…". `V132N` and `LEGACY` in `UltimateClient101` have no Battle Beast entry either. | Battle Beast **has no T ultimate today**. The 324v block creates his profile (§8.1). With the kill switch set, his T goes back to "charge saved", which is exactly the old behaviour. |
| F2 | The Battle Beast director chain has no module in the place: no `BeastDirector281`, `BeastChoreography281`, `BeastStage281`, `BeastFX281` or `BattleBeast281Data`. What exists is `CinemaCues264.Q.BattleBeast281` (an audio table), `AssetStreaming310.Folders.BattleBeast = {"BattleBeast281Assets"}`, and the asset folder itself. | 324 is his first director. No fallback cut exists, so the fallback is the minimal safe scene of brief §9.7 (§5.7). |
| F3 | The assets are at **`ServerStorage.OnDemand310.BattleBeast281Assets`**: 36 Folders and 168 MeshParts. `Ruins` has 9 groups and 107 parts: Banners 6, Cliffs 24, Colosseum 8, Columns 4, Gate 2, Ground 49, Mesas 10, Mounds 1, Rubble 3. `FX` has 24 groups and 61 parts. Every part carries `Offset` (centre in its set frame), `Role` and `Fidelity310` attributes, a MeshId, and the TextureIDs Sand 124835453872168, Stone 120475817648840 and Rock 139927471383411. | Copy the subset (§7). The textures are in the place, despite the 281 stage comment that says otherwise. |
| F4 | **No Sky** from 281 exists anywhere in the place. The six `BB281_Sky*.png` files are on disk only and were never uploaded. The only Sky is `Lighting.Sky` (stock ids 591058823…). | The brief §3.5 "281 sky with two moons" is not available, and there are no uploads. Default: a Sky with stock textures plus the warm Atmosphere and FX-SUN, as in the 281 NOSKY pattern (⟂C4, conflict Q2). |
| F5 | Battle Beast's in-game **scale is 1.12**. `Catalog135F` `K.BattleBeast.scale = 1.12` overrides 134B's 1, and `ExpansionCombat089` calls `c:ScaleTo(def.scale)` on equip. Wardrobe134B fits the roster model (Torso 2.361 tall, a 1.18 rig) to the player rig with ratio 2/2.361 first. | **sB_nom = 1.12**, so he is 5.6 studs tall, not the 1.5 / 7.5 studs the brief assumed (conflict Q1). Thragg is 1.08 (`Catalog135C`). |
| F6 | **The mace on his live body** is a MeshPart (`Weapon134 = true`) under `Character.HeroCostume`. Wardrobe134B welds it to the Right Arm (fit ratio 0.635: 2.61 × 3.42 × 1.22 studs at scale 1). After every equip, `Pack135F.seatMace` replaces the weld with a **Motor6D `MaceGrip135F`**, parented to the mace, with Part0 = Right Arm, `C0 = CF(0, −arm.Size.Y/2, 0)`, C1 = a canonical grip 20 % up the haft from the pommel, `PoseKey133 = "Weapon"`, and the attribute `MaceHead135F` (mace-space head point, 0.36 × length). | On the **double**, `CinematicActors104` turns that Motor6D into a solved edge named `MaceGrip135F`. The composer's pose table never sets it, so the mace rides the fist at the static C0·C1⁻¹ grip: shaft straight forward from the fist, about 3.8 studs long at 1.12. The 324s idle `Weapon` transform is not cloned. `REPLACED310` has no Battle Beast row, so the double keeps the mace. That gives the plant and the release a well-defined geometry (§2.9, §5.4). |
| F7 | `RS.SpiderCombat` carries `HeroVO_BattleBeast_Spawn/Hit/Kill/Ability1/Ability2` (5 ids). Their texts are in `VoiceLines214`. | A fact for C5 (VO is C5's decision; existing ids only). |
| F8 | `AssetStreaming310.M.has(key)` needs **every** listed folder. `UltimateClient101.start()` waits at most 3 s for it, and a listed-but-missing folder stalls every Battle Beast start (the 323 lesson). | The assets and data are created before the streaming edit (§11.4). |
| F9 | `UltimateClient101.start()`: if a hero has a profile but no director loads, the client falls through to the legacy **Mogo** timeline. | `BeastDirector324`'s top level must never fail (§5.1). The client line goes in before the config block (§11.4). |
| F10 | `UltimateService101`: `RETURN310 = 1` (bodies come back at elapsed 17.00). Battle Beast is not in `SPECTATED310` (HOLD310 trip). Damage is `Combat.Hit` at elapsed ≥ DamageAt, and splash and `CityDestruction` only run when > 0. | No server change is needed. The bodies are back under the doubles 0.8 s before the restore. |

## 1. Module map

### 1.1 Create and modify (brief §9.1, with byte intent)

| Instance | Kind | From | Intent | Expected size |
|---|---|---|---|---|
| `RS.SpiderCombat.BeastChoreography324` | ModuleScript | `SpiderChoreography323` | Diff list §2. The 323 maths are byte-identical except the rate map, the static spaces, the camera clock split, the data-driven contact table, the caster scale, the mace geometry and the validator. | ≈ 92 KB (the train, the C-09 search and the dip are deleted) |
| `RS.SpiderCombat.BeastStage324` | ModuleScript | `SpiderStage323` | Ruins placement, props, Lighting from data, readiness, stand-ins, hide players (§3). | ≈ 11 KB |
| `RS.SpiderCombat.BeastFX324` | ModuleScript | `SpiderFX323U` | Minus webs, plus prop tracks; `C.Train` becomes `C.Frame` (§4). | ≈ 27 KB |
| `RS.SpiderCombat.BeastDirector324` | ModuleScript | `SpiderDirector323` | Lease 324, two flashes, end cover 17.50/17.80/18.00, the mace, the minimal fallback (§5). | ≈ 25 KB |
| `SS.OnDemand310.BeastData324` + children `poses`, `beast`, `target`, `camera`, `fx` | ModuleScripts | `SpiderData323` layout | The spec (§6). | ≤ 120 KB each |
| `SS.OnDemand310.Beast324Assets` | Folder | `BattleBeast281Assets` subset | 137 MeshParts: `Ruins` 107 and `Props` 30 (§7). | — |
| `SS.BeastUltPreview324` + `QA324`, `ActorsShim324` | ModuleScripts | `SpiderUltPreview323`, `QA323`, `ActorsShim323` | Harness (§9). | ≈ 21 / 12 / 3 KB |
| `CinemaCues264.Q.Beast324` | table | new (C5) | Audio. | +6 KB |

**Modified** (backup `ServerStorage.UltimateBackups/<Name>_pre324v` first): `UltimateConfig101`, `UltimateClient101`, `CinemaCues264`, `AssetStreaming310` and `Cutscenes324` (§8).

**Never edited** (bytes and FNV must be equal before and after, QA-CON-05):
- every 323 module (`SpiderChoreography323`, `SpiderStage323`, `SpiderFX323U`, `SpiderDirector323`, `SpiderUltPreview323`, `QA323`, `ActorsShim323`, `SpiderData323`);
- `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324` and `HeroPower323`;
- every Batman file;
- `UltimateService101`, `CinematicActors104`, `CinemaAudio264`, `CinematicMath101` and `CinemaPost132`;
- `Wardrobe134B`, `Pack135F` and `BattleBeast281Assets` (copied, never moved).

The composer reads the clip packs (`LocoPack322`, `MovePack323`, `HitPack323`, `TacPack323`) **as data**, through its own decoders, exactly as 323 does. It never requires `Anim323`.

### 1.2 Data flow per rendered frame

```
UltimateClient101 render (BindToRenderStep "UltimateDirector101", Camera+20)
  t = clamp(GameClock150.Now() - startedAt, 0, 18.0)            -- RealToAuthored of the 324v profile
  director:Update(t, dt)                                         -- wrapped by CinemaAudio264 (step(t) after, real t)
    tau = C.Tau(t)                                               -- rate map + holds, closed form (2.3)
    stage:Update(t, tau)                                         -- late group scan, readiness, light keys
    rs, ps = C.Beast(tau); bb:Pose(rs, ps); mace.CFrame = C.MaceCF(tau)   -- 5.4
    rt, pt = C.Target(tau); tg:Pose(rt, pt)
    cf, fov, focus, shot, dof = C.Camera(tau, t, flags)          -- key clock per shot (2.6)
    camera write (lease held)
    fx:Update(t, tau)                                            -- bursts, streams, ribbons, light, props, TimeScale = C.Rate(t)
    UI: grade(tau), flashes(t), vignette, DOF, letterbox, subtitles, fade(t)
```

### 1.3 Clocks

| Clock | Source | Used by |
|---|---|---|
| server elapsed | `GetServerTimeNow() − startedAt` | `UltimateService101`: HOLD310, DamageAt 9.30, Duration 18.0, RETURN310 at 17.00 |
| **t** (real) | `GameClock150.Now() − startedAt`, clamped 0..18 | shot choice (cuts), `clock = "real"` shot keys, shake, drift, flashes, fade, letterbox, subtitles, audio, events (§6.3), watchdog |
| **τ** (body) | `C.Tau(t)` | roots, layers, constraints, `clock = "tau"` shot keys, FOV punch, grade, FX bursts/streams/ribbons/props, the light |
| particle TimeScale | `C.TimeScale(t) = clamp(C.Rate(t), 0.05, 1)` | every `timeScaled` emitter |

### 1.4 Ownership of everything created or changed

As 323 C7 §1.4, with these names and changes:
- the set folder is `BeastStage324_<id>` (Ruins 107, props ≤ 30 instances, backstop 4, stand-ins);
- the actors folder is `BeastActors324_<id>`; the FX folder is `BeastFX324_<id>`;
- the Atmosphere is `BeastAir324` and the Sky `BeastSky324`; both are parked in our folder when not applied;
- the ScreenGui is `BeastCinematic324`; the post effects are `BeastGrade324`, `BeastBloom324` and `BeastFocus324`;
- the player attributes are `CameraLease324` and `Cinematic101Active`;
- 323's web rows are removed;
- new: the mace part **on the double** (its CFrame is written by the director, and it is destroyed with the double). The real character is never touched.

## 2. The composer `BeastChoreography324` (diff list against `SpiderChoreography323`)

Line numbers are the staged 323 file (2,427 lines). Each diff names what changes and gives the replacement where it is code. Everything not listed is copied byte-for-byte. That covers the eases, quaternions, decoders, clip cache, layers, squad, `aimLimb` with the tuck solve, `rootShare`, `rootReach`, `slideOffset`, `applyCons`, the caches, the strike and guard corrections, the foot-lock edge drops, and the shift solver except the lines named here.

### 2.1 Header, constants, spaces

- **D01 (lines 1–7):** a new header: "324: BeastChoreography324, composer of Battle Beast's T ultimate WORTHY ADVERSARY (18.0 s; ONE damage event at real 9.30 = τ 7.3375). Spec: SmashBrain/04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324 (05 Build sheet wins; C7 §2). Pure functions of (t, τ); DataModel access only in C.Load and C.Bind." Every `[SpiderChoreography323]` warn tag becomes `[BeastChoreography324]` (lines 288 and 2411).
- **D02 (lines 9, 12):** `local C = { Duration = 18.0, ImpactAt = 9.30, Version = 324 }`; `C.AudioView = { Events = C.EventsReal, Subtitles = C.Subtitles, Duration = 18.0 }`.
- **D03 (lines 13–14):**

```lua
local O = CFrame.new(-90000, 1600, 90000)
local ARENA = O * CFrame.Angles(0, math.rad(-33.69), 0)
C.O, C.Arena = O, ARENA
```

- **D04 (line 26):** `ACTORS = { "spider", "target" }` stays (internal key; §2.8 maps `beast` to it).

### 2.2 The train is deleted

**D05 (lines 357–430):** delete `TR`, `buildTrain`, `C.TrainD`, `C.TrainV`, `lurchB`, `C.Train` and `C.TrainVelocity`. Replace `frameOf` with the static spaces:

```lua
-- 324: two static spaces (brief 4.1): "arena" = A (the chapters' space), "ruins" = R (the 281 set frame, O unrotated)
local function frameOf(space)
	if space == "ruins" then return O end
	return ARENA
end
C.FrameOf = frameOf
-- the frame BeastFX324 carries "T" (arena-space) particles in; static, so nothing rides it
function C.Frame() return ARENA end
```

Every other `frameOf(space, tau)` call keeps its second argument, which is ignored. Velocity through a static frame is zero, so `toLocalV` and `transfer` stay correct unchanged.

### 2.3 The τ map: rate keys and holds in closed form (D06, replaces lines 322–355)

The rate is keyed on real t (`spec.timeRate`, brief §8.2). The holds (`spec.events.holds`, real t, frames) become zero-rate segments. τ is the integral of the rate, and nothing catches up after a hold. Each segment uses the same closed-form integrals as 323's train (`E.int`):

τ(t) = cum_i + T_i·(r0·u + (r1 − r0)·E(u)), with u = (t − t0)/T_i.

```lua
-------------------------------------------------------------------------------
-- the tau map (brief 8.2, C7 2.3): tau = integral of the rate keys; holds are zero-rate segments (no catch-up)
-------------------------------------------------------------------------------
local RATE = { segs = {}, cum = { 0 } }
local HOLDS = {}
local function buildRate(spec)
	local K = spec.timeRate
	table.clear(HOLDS)
	for _, h in spec.events.holds do table.insert(HOLDS, { h = h[1], d = h[2] / 60 }) end
	table.sort(HOLDS, function(a, b) return a.h < b.h end)
	local segs = {}
	for i = 1, #K - 1 do table.insert(segs, { K[i][1], K[i + 1][1], K[i][2], K[i + 1][2], K[i + 1][3] or "linear" }) end
	local t, r = K[#K][1], K[#K][2]
	for _, H in HOLDS do
		table.insert(segs, { t, H.h, r, r, "linear" })
		table.insert(segs, { H.h, H.h + H.d, 0, 0, "linear" })
		t = H.h + H.d
	end
	table.insert(segs, { t, math.huge, r, r, "linear" })
	local cum = { 0 }
	for i = 1, #segs - 1 do
		local s = segs[i]
		cum[i + 1] = cum[i] + (s[2] - s[1]) * (s[3] + (s[4] - s[3]) * (E.int[s[5]] or E.int.linear)(1))
	end
	RATE.segs, RATE.cum = segs, cum
end
-- C.Tau(t) -> tau, holdActive
function C.Tau(t)
	t = max(t, 0)
	local S = RATE.segs
	for i = 1, #S do
		local s = S[i]
		if t < s[2] then
			local dt = t - s[1]
			if s[3] == s[4] then return RATE.cum[i] + dt * s[3], s[3] == 0 end
			local T = s[2] - s[1]
			local u = dt / T
			return RATE.cum[i] + T * (s[3] * u + (s[4] - s[3]) * (E.int[s[5]] or E.int.linear)(u)), false
		end
	end
	return t, false
end
-- C.Rate(t) = d tau / d t (0 inside holds); FX TimeScale and QA-FPS-02
function C.Rate(t)
	for _, s in RATE.segs do
		if t < s[2] then
			if s[3] == s[4] then return s[3] end
			return s[3] + (s[4] - s[3]) * E.get(s[5])((t - s[1]) / (s[2] - s[1]))
		end
	end
	return 1
end
-- C.TauToReal(tau): the first real t reaching tau (a held tau maps to the start of its hold)
function C.TauToReal(tau)
	local S, cum = RATE.segs, RATE.cum
	for i = 1, #S do
		local s = S[i]
		if i == #S or cum[i + 1] >= tau then
			if s[3] == s[4] then return s[3] > 0 and s[1] + (tau - cum[i]) / s[3] or s[1] end
			local lo, hi = 0, 1
			for _ = 1, 40 do
				local m = (lo + hi) / 2
				local T = s[2] - s[1]
				if cum[i] + T * (s[3] * m + (s[4] - s[3]) * (E.int[s[5]] or E.int.linear)(m)) < tau then lo = m else hi = m end
			end
			return s[1] + hi * (s[2] - s[1])
		end
	end
	return tau
end
function C.HoldAt(t)
	for _, H in HOLDS do if t >= H.h and t < H.h + H.d then return true end end
	return false
end
```

**Reference values.** These were computed offline with this exact closed form (`bb324/c7/ratemap.py`, which asserts them):

| Real t | τ | Rate |
|---|---|---|
| 6.40 | 6.4000 | 1 |
| 6.50 | 6.48594 | 0.55 |
| 6.60 | 6.5100 | 0.1 |
| 8.50 | 6.7000 | 0.1 |
| 8.60 | 6.71841 | 0.3857 |
| 8.75 | 6.8375 | 1 |
| 9.00 (hold to 9.05) | 7.0875 | 0 |
| 9.30 (hold to 9.3667) | 7.3375 | 0 |
| 18.00 | 15.97083 | 1 |

After 9.3667, **τ = t − 121.75/60 (= t − 2.029167)**. Every real frame after the second hold maps to τ = a 1/60 frame + 0.25 frame, so `snapT` (which snaps within 0.02 frame) never moves a converted τ. Data may write those times as `real - D` with `local D = 121.75 / 60` (§6.1).

Cost: at most 9 segments are scanned per call, all arithmetic. `TauToReal` bisects only inside the two smoothed ramps; it is used at Load (events) and by the harness.

### 2.4 Root segments and the caster/target scale (D07, D08)

- **D07 (`compileRoots`, line 1652):** the default space becomes arena, and a new optional `scalePivot` is read:

```lua
local g = { kind = R.kind, space = R.space or "arena", t0 = snapT(R.t0), t1 = snapT(R.t1), impulse = R.impulse, src = R,
	scalePivot = R.scalePivot and V3(R.scalePivot[1], R.scalePivot[2], 0) or nil }
```

- **D08 (`Ev.base`, lines 858–869):** replace the train-space target rule and the 0.8 dip with:

```lua
	if g.space == "arena" then
		-- 324 scale rule (C7 2.4): x and y scale about the segment's scalePivot by k = s / sNom (opt-in per segment:
		-- grounded segments give {0, 0}, airborne ones leave it nil); then the target's shell shift (323 C3 6.2 rule 3)
		local sp_ = g.scalePivot
		local k = a.rig.s / (a.sNom or 1)
		if sp_ and abs(k - 1) > 1e-3 then p = V3(sp_.X + (p.X - sp_.X) * k, sp_.Y + (p.Y - sp_.Y) * k, p.Z) end
		if a.name == "target" then
			local dz, dy = scaleShiftAt(a, tau)
			if dz ~= 0 or dy ~= 0 then p += V3(0, dy, dz) end
		end
	end
```

Why opt-in: 323 scaled every train-space target root about the roof, and that was right because the target always stood on the roof. In 324 the foe spends 0–10.2 s in the sky. Scaling the dive from Apex (0, 90, −76) by s = 2 about the floor would put him at y 180. Grounded segments set `scalePivot = {0, 0}`: the crater lying pose, Battle Beast's landings, steps and roar. That reproduces 323's exact rule there: the body's height above the floor is proportional to s, whatever the pose, because every limb length is.

- **Caster scale sB.** `a.sNom = spec.consts.sB` (1.12) for the caster and 1 for the target. Battle Beast's scale is a catalog constant, so k = 1 in normal play and his data is authored for 1.12 directly. Pose translations and witness offsets scale with `rig.s` as in 323. If his double measures more than 2 % away from `consts.sB` (an owner catalog change), `C.Bind` warns `caster_scale <s>` once, and his grounded segments still land correctly through `scalePivot` (C2 marks them ⟂C2).

### 2.5 Contacts, the shift solver and impulses (data-driven)

- **D09 (lines 1230–1236, `C.CONTACTS`):** filled at compile from `spec.contacts` (§6.6), keyed by id: `{ {strikerActor, strikerWitness}, {receiverActor, receiverWitness} }`. `C.ContactPoint(id, τ)` is unchanged.
- **D10 (`compile`, lines 2054–2059, `SH`):** built from `spec.contacts`:

```lua
local SH = {}
for _, c in Spec.contacts do
	SH[c.id] = { ALIAS[c.striker[1]] or c.striker[1], LIMBJ[c.striker[2]], c.striker[3], ALIAS[c.receiver[1]] or c.receiver[1],
		c.receiver[2], C.Tau(c.real), axes = c.axes or "z" }
end
```

- **D11 (line 2200):** `if own then` becomes `if own or m.axes == "zy" then`. Both fighters are airborne at K-05/K-06, so his blows may also lift or lower the receiver (no floor to step from). The worked numbers are ⟂C3.
- **D12 (lines 2092–2094 and 2213–2261):** delete the 0.8 uppercut dip (`A.spider.dip`) and the C-09 near-miss search. Both are 323-only. 324 has no near miss.
- **D13 (lines 1022, 1071, 1073, 1076, 2090, 2161, 2185, 2284, 2285):** every `"train"` literal becomes `"arena"`. Plants keep 323's x/y scaling about the floor through `targetPlant` (a planted foot on the floor stays on the floor at every scale).
- **D14 (line 1835, `IMPULSE_OK`):** `local IMPULSE_OK = {}`, filled at compile `for _, x in Spec.impulses or {} do IMPULSE_OK[snapT(x)] = true end` (τ values ⟂C2/C3: launch 6.20, K-05 recoil 7.0875, K-06 knock-off 7.3375).

### 2.6 Camera: the key clock and the body clock (D15)

**The latent 323 defect.** 323 evaluates a shot's paths at `ts = clamp(τ, sh.t0, sh.t1)`, with t0/t1 real. That was harmless when τ ≈ t. In 324, τ trails t by up to 2.03 s after 8.75. For S05 (real 8.75–9.55), τ is 6.84–7.52, so `clamp(τ, 8.75, 9.55)` would freeze the lens at its first key for the whole shot, and the same holds for every shot after it.

**Rule (brief §9.3.6).** Each shot has `clock = "tau"` (default) or `"real"`.
- In a tau shot, every key time (pos, follow offsets, orbit, fov, roll, dof, aim keys, aimBlend windows) is **τ**, and the lens freezes with the hit-stops. This is meant for S05.
- In a real shot those key times are **real t**. This is meant for S04's arc.
- In both, every **actor sample** (aim targets, follow roots, lag, lead, `speedFov`, the orbit centre) is taken on the body clock τ.
- Shake and drift stay on t. The FOV punch stays on τ (punch key times are τ).

The changes to `C.Camera`, `lensPos` and `target`:

```lua
-- compileCamera (line 1761): per-shot body-clock bounds
sh.clock = s.clock or "tau"
sh.tau0, sh.tau1 = C.Tau(sh.t0), C.Tau(sh.t1)
-- C.Camera (line 1449): two times instead of ts
local tb = clamp(tau, sh.tau0, sh.tau1)
local tk = sh.clock == "real" and clamp(t, sh.t0, sh.t1) or tb
```

- `lensPos(sh, tk, tb)`:
  - `vecAt(sh.posK, tk)`, `vecAt(sh.offK, tk)` and the orbit columns `orbitAt(…, tk)`;
  - the follow root at `tb − lag`, the orbit centre `target(ob.center, tk, sh, tb)`, and `ref = "facing"` read at tb.
- `target(T, tk, shot, tb)`:
  - `T.keys` interpolate on tk;
  - `T.actor` / `T.mid` sample at `(T.at or tb) − lag`, and `T.lead` at tb.
- In `C.Camera`, roll and fov keys use tk, `speedFov` uses `C.Velocity(actor, tb)`, the dof keys use tk with focus targets at tb, and the aimBlend windows use tk.
- The black-shot recursion (line 1446) passes `(C.Tau(nxt.t0), nxt.t0)`.

The validator checks that every key time of a shot lies inside its clock's window: [τ0, τ1] for tau shots and [t0, t1] for real ones (a warning beyond 1 frame). In S04 (real), keys every 0.1–0.4 s of real t drive the arc while the bodies move through only 0.33 τ-seconds. That is the brief's "camera at real-time speed while the pair barely move".

### 2.7 TimeScale, events and load (D16–D18)

- **D16 (`C.TimeScale`, lines 1560–1567):**

```lua
-- particle TimeScale follows the body clock (brief 8.1): the rate, 0.05 floor in holds; a spec.timeScale list (real t) overrides (C4)
function C.TimeScale(t)
	local K = Spec and Spec.timeScale
	if K and #K > 0 then return keyNum(K, t, 2) or 1 end
	return clamp(C.Rate(t), 0.05, 1)
end
```

- **D17 (`compile`, lines 2039–2040, 2358–2368):** `buildRate(spec)` replaces `buildHolds` and `buildTrain`. **Events are real-time in 324** (brief §8.3 is a real-time table; audio, cuts and flashes consume them directly), so:

```lua
table.clear(C.EventsReal); C.EventsTau = C.EventsTau or {}; table.clear(C.EventsTau)
for k, v in spec.events do
	if type(v) == "number" then C.EventsReal[k] = v; C.EventsTau[k] = C.Tau(v)
	elseif type(v) == "table" and k ~= "holds" then
		local a, b = {}, {}
		for i, x in v do a[i] = x; b[i] = type(x) == "number" and C.Tau(x) or x end
		C.EventsReal[k], C.EventsTau[k] = a, b
	end
end
```

- **D18 (`snapAll`, after line 1609):** add `for _, e in spec.timeRate or {} do e[1] = snapT(e[1]) end` and the same line for `spec.flashes`. `KEYLISTS` and `TF` are unchanged. `snapT` leaves converted τ values alone (§2.3).

### 2.8 Actor key mapping (D19)

The data names the caster `beast` (brief §9.3.7). The composer keeps its internal `spider` key, so none of the 2,400 lines of maths change. `ALIAS` is declared right after `ACTORS` (line 26), because D09/D10 use it. `C.Load` normalises the copied spec once, before compile:

```lua
local ALIAS = { beast = "spider" }
local function alias(spec)
	spec.actors.spider, spec.actors.beast = spec.actors.beast, nil
	local seen = {}
	local function walk(tb)
		if type(tb) ~= "table" or seen[tb] then return end
		seen[tb] = true
		for k, v in tb do
			if (k == "actor" or k == "of") and ALIAS[v] then tb[k] = ALIAS[v] elseif type(v) == "table" then walk(v) end
		end
	end
	walk(spec)
	for _, l in { spec.snaps or {}, spec.slides or {} } do for _, r in l do r[1] = ALIAS[r[1]] or r[1] end end
	if spec.spins and spec.spins.beast then spec.spins.spider, spec.spins.beast = spec.spins.beast, nil end
	for _, c in spec.contacts or {} do
		c.striker[1] = ALIAS[c.striker[1]] or c.striker[1]
		c.receiver[1] = ALIAS[c.receiver[1]] or c.receiver[1]
	end
end
```

Public aliases: `C.Beast = C.Spider`. `C.Witness("beast", …)`, `C.State`, `C.Velocity` and `C.AimPoint` map through `ALIAS` at their first line (`actor = ALIAS[actor] or actor`), so FX, the director and the harness may say `beast`.

### 2.9 The mace (D20, new): geometry from the double, frozen at release

`C.Bind` reads the mace joint from Battle Beast's double. Reading Motor6Ds is the Bind access that 323 already does.

```lua
-- the mace (C7 2.9): Pack135F seats it on MaceGrip135F (Part0 Right Arm) after every equip; Wardrobe134B's Weld otherwise
function C.MaceOf(model)
	local costume = model and model:FindFirstChild("HeroCostume")
	if not costume then return nil end
	for _, p in costume:GetDescendants() do
		if p:IsA("BasePart") and (p:GetAttribute("Weapon134") == true or p.Name:lower():find("mace")) then
			for _, j in p:GetChildren() do
				if j:IsA("JointInstance") and j.Part1 == p and j.Part0 and j.Part0.Name == "Right Arm" then
					local head = p:GetAttribute("MaceHead135F")
					return { part = p, rel = j.C0 * j.C1:Inverse(), head = typeof(head) == "Vector3" and head or Vector3.zero }
				end
			end
		end
	end
	return nil
end
```

In `C.Bind` after the rigs: `rigs.spider.mace = C.MaceOf(spModel)`, where `rel` is the Right Arm → mace CFrame (already scaled with the model). In `compileActor("spider")`, when `rig.mace` exists, add the witness:

`a.witness.maceHead = { 3, (rig.mace.rel * rig.mace.head) / rig.s }` (Right Arm, unscaled offset).

C2's three-point landing then plants the **mace head** with a hand constraint on that witness (D21). At the end of `compile`, with `tr = consts.maceRelease` (τ 1.80):

`A.spider.maceAt = Ev.full(tr).spider.parts[3] * rig.mace.rel` — a constant, the mace's arena pose at the release frame.

```lua
-- world CFrame of the mace at tau: on the fist until consts.maceRelease, then frozen where it stood (brief 7.4)
function C.MaceCF(tau)
	local a = A.spider
	local m = a.rig.mace
	if not m then return nil end
	if a.maceAt and tau >= Spec.consts.maceRelease then return a.maceAt end
	return Ev.full(tau).spider.parts[3] * m.rel
end
```

- **D21 (`compileActor`, line 1722):** `k.wname = c.witness or (c.hand == "Left" and "palm_L" or "palm_R")`, so a hand constraint may drive any witness on that arm (`maceHead`).
- **D22 (`compileActor`, line 1710 loop):** skip a constraint or layer row whose `mode` field is set and differs from `Spec.consts.maceMode` (`"plant"` or `"hidden"`). C2 writes the mace-head plant rows with `mode = "plant"` and the palm three-point rows with `mode = "hidden"`. The fallback is then a data switch, not new code.

When the double has no mace (`mace_missing`), `C.Bind` sets `consts.maceMode = "hidden"` on the compiled copy and recompiles once.

- **D25 (new export):** `C.KeysAt(keys, τ)` → position and rotation, the 323 `Seg.keysAt` Hermite and slerp over a compiled key list, plus `C.CompileKeys(rows, space)` (the `compileRoots` key branch). BeastFX324 uses them for `keys` prop paths, so props and roots share one interpolation.

### 2.10 Load and Bind (D23)

- `C.Load` (line 2375): `Folder:FindFirstChild("BeastData324")`; the error strings say `BeastData324`; call `alias(spec)` after `table.clone` and `snapAll`.
- `C.Bind`: the caster clamp stays `scaleOf(spModel, 0.5, 2)`; set `A.spider.sNom` (§2.4) and `rigs.spider.mace` (§2.9). The target clamp stays 0.8–2.65 (323 pass 3).

### 2.11 The validator (`C.Validate`, D24, replaces lines 1828–2029)

Rules, in order (errors unless marked warning):

1. **Types.**
   - version 324; fps 60; duration 18.0.
   - `contactReal` 9.30 and `|contact − C.Tau(9.30)| ≤ 1e-4`, i.e. contact 7.3375.
   - `consts.origin` {−90000, 1600, 90000}; `arenaYaw` −33.69; `gCine` 60–120.
   - `sB` 0.8–2.0; `maceMode` ∈ {"plant", "hidden"}; `maceRelease` in [1.75, 1.85].
   - every root segment space ∈ {"arena", "ruins"}; any `"train"` or `"city"` is an error.
2. **Grid.**
   - Real-clock fields lie on the 1/60 grid within 1e-6: shots t0/t1, `events`, `flashes`, shake keys, real-shot keys, `timeRate`, holds.
   - τ fields are on the grid or equal `C.Tau(n/60)` within 1e-4 (a warning otherwise).
   - Every key list increases strictly.
3. **Locked.**
   - `LOCKED` (real): start 0, sting 0.05, launch 6.20, slowIn 6.40, slowFull 6.60, slowOut 8.50, realtime 8.75, clash 9.00, blow 9.30, roar 13.30, returnCover 17.50, restore 17.80, `["end"]` 18.00.
   - `events.cuts` must contain 0.30, 2.60, 4.40, 6.60, 8.75, 9.55, 10.55, 11.75 and 14.60. C1's sub-cuts may add more.
   - `timeRate` must equal {{0,1},{6.40,1},{6.60,0.1,"smooth"},{8.50,0.1},{8.75,1,"smooth"}} exactly; holds must equal {{9.00,3},{9.30,4}}.
   - The `WINDOWS` table holds the F± events of brief §8.3 (nominal, minus, plus), e.g. `land1 = {1.43, 0.08, 0.08}`, `foeStir = {15.50, 0.30, 0.30}`, `fadeUp = {0.30, 0, 0.70}`.
   - Key points (`consts.points`) lie inside their brief §4.3 F windows; K = (0, 28, 0) exactly.
4. **Profile.** `duration == profile.Duration` and `contactReal == profile.DamageAt`, with `profile.ImpactAt == DamageAt` (`opts.profile`).
5. **Rate** (replaces 323's train rule).
   - Rate keys are > 0; no rate key lies inside a hold; holds do not overlap.
   - Self-check τ(6.60) = 6.51, τ(8.75) = 6.8375, τ(9.30) = 7.3375 and τ(18) = 15.97083 within 1e-4.
6. **Coverage.** Each actor's roots tile **[0, C.Tau(18.0)] = [0, 15.97083]** in τ.
7. **Continuity.** As 323: position within 0.05; velocity steps of 5 % are warnings; the impulse whitelist is `spec.impulses`.
8. **References.** As 323, plus every `prop` row names a declared prop, and every `contacts` witness exists.
9. **Layers.** As 323.
10. **Constraints.** As 323, plus every contact has a strike row whose `t` equals `C.Tau(contact.real)` within 1e-4.
11. **Double travel.** As 323 (warning).
12. **Camera.**
    - Shots tile [0, 18.0] real, and cut times equal `events.cuts`.
    - No cut inside a frozen window, and no cut in [8.95, 9.4167] (the two hits and their holds stay in one shot, S05).
    - A non-zero roll is allowed only in shots with `rollOk = true` (⟂C1).
    - `clock` ∈ {nil, "tau", "real"}; key times inside the clock window (warning).
13. **Props** (replaces webs).
    - Every prop's `src` exists in `Beast324Assets.Props` (checked in Bind; draft mode skips it).
    - Show windows are increasing; at most 40 prop instances.
14. **FX.**
    - Presets exist; a light `peak` is ≤ 2; at most 3 lights alive (two actor lights + one FX light).
    - `flashes` are exactly {9.00, 9.30}, with every transparency ≥ 0.75 (QA-VFX-02).

**Self-test** (harness `validate`):
- the shipped spec passes;
- `contactReal = 9.31` fails rule 3;
- a 1-frame gap in the target's roots fails rule 6;
- `timeRate[3][2] = 0.2` fails rule 3;
- an added cut at 9.10 fails rule 12.

### 2.12 Purity proof (QA-CON-05 static check, C8)

DataModel access in the composer copy happens in exactly four places:
- `script.Parent` (line 8);
- `Clips.get`'s `require(Folder:FindFirstChild(lib))`, reached only from `compile`, i.e. `C.Load`;
- `C.Load` (`FindFirstChild`, `require`);
- `C.Bind` (`FindFirstChild`, `GetScale`, `Motor6D.C0/C1`, `GetAttribute` inside `C.MaceOf`).

The C8 text audit greps the source for `workspace`, `game:`, `Instance.new`, `:Clone`, `:Destroy`, `.CFrame =`, `:SetAttribute` and `Connect`, and expects **zero** hits. It also greps `FindFirstChild|GetAttribute|require|GetScale|GetDescendants` and expects hits only inside `Clips.get`, `C.Load`, `C.Bind` and `C.MaceOf` (by line range). Every evaluator remains a pure function of (t, τ): `C.MaceCF` returns a value and the director writes it.

## 3. The stage `BeastStage324` (copy of `SpiderStage323`)

| API | Behaviour (diff from 323) |
|---|---|
| `Stage.new(payload, C, opts)` | Folder `BeastStage324_<id>`; saves Lighting (the 323 13 properties, plus `GlobalShadows` if `spec.lighting` sets it); parks map Atmosphere/Sky/Clouds by reference; hides other players (323 code unchanged, with the CharacterAdded/PlayerAdded hooks). Places **Ruins** groups from `Beast324Assets.Ruins` with the 323 Offset convention `q.CFrame = O * CFrame.new(Offset) * src.CFrame.Rotation` (R frame, unrotated: brief §4.1). Builds the props declared in `spec.props` (below). Adds the 281 far backstop (4 sand slabs 2048 × 1 × 2048, top y −2, colour (196,146,98), `CastShadow = false`). Calls `Apply()`. |
| `Stage:Frame(space)` | `C.FrameOf(space)` |
| `Stage:Prop(id)` / `Stage:Props()` | Prop handles for BeastFX324: `{ id, parts = {BasePart}, rel = {CFrame part-in-prop}, base = CFrame, size0 = {Vector3}, rest = {transparency}, visible = bool }` |
| `Stage:Update(t, τ)` | 323's late scan (every 0.5 s of t) now walks Ruins groups and props; `spec.light` keys applied once each on τ (323 code). No train. |
| `Stage:Ready()` | Ruins groups placed = children of `Ruins`; placed parts = `Ruins:GetAttribute("PartCount324")` (107); props placed = declared count; every MeshId's `GetAssetFetchStatus` other than Loading/None (a failed fetch counts as done). |
| `Stage:_restoreMap()`, `_unhide()`, `Destroy()` | 323 code unchanged; `BeastAir324`, `BeastSky324` destroyed. |

**Deleted:** `_buildTrack`, `_buildTrain`, `Train`, `CarPart`, the city `ROLE` table and the Fallback316 slabs.

**Part dressing.** The role table is copied from `BeastStage281`, whose values are the ruins manifest `_roles`:

| Role | Material | Colour, used only when the part has no TextureID |
|---|---|---|
| Sand | Sand | (205,160,110) |
| SandFar | Sand | (196,146,98) |
| SandDark | Ground | (150,108,72) |
| Stone | Sandstone | (199,153,107) |
| Rock | Rock | (158,87,56) |
| Crack | SmoothPlastic | (30,20,16) |
| CrimsonCloth | Fabric | (128,30,24) |
| TawnyCloth | Fabric | (196,146,80) |
| Wood | Wood | (72,50,36) |

- Every part: `Anchored = true, CanCollide = false, CanTouch = false, CanQuery = true, Locked = true`.
- `CastShadow = false` for the SandFar role and for the Cliffs and Mesas groups (manifest `_collision`).
- No plugin-only property is written.

**Lighting.** `Stage:Apply()` writes `spec.lighting` instead of 323's literals. The lighting values themselves are C4's job:
- `spec.lighting` holds the Lighting keys (whitelist as in 323, with ClockTime/latitude free: G1 chooses them so `Lighting:GetSunDirection()` is within 5° of A (−0.891, 0.454, −0.023)), plus `atmosphere = {…}` (281 sunset: Density .36, Offset .2, Color (236,150,96), Decay (160,64,46), Glare .4, Haze 2.0) ⟂C4.
- `sky = { CelestialBodiesShown = false, StarCount = 0, SunAngularSize = 21 }` builds `BeastSky324` with the stock skybox textures (F4) ⟂C4.
- `Stage.sun` records `GetSunDirection()` converted into A, for G1 and the build log.

**Props** (`spec.props`, §6.7). For each declared prop:
1. Clone the parts of `Beast324Assets.Props.<src>` (optionally only those whose `Variant` attribute equals the prop's `variant`).
2. Scale them by `scale`: Size × s, Offset × s.
3. Place them at `base = frameOf(space) * CFrame.new(pos) * CFrame.Angles(0, rad(yaw), 0)` with `part.CFrame = base * CFrame.new(Offset·s) * src.CFrame.Rotation`.
4. Start them hidden (`Transparency = 1`, the rest value kept in `rest`) when `hidden = true`.

Props are part of the stage folder and die with it. BeastFX324 only moves, shows and scales them.

**Stand-ins** (each warned once with a reason code):
- `Beast324Assets.Ruins` missing (`stage_ruins_missing`): a sand floor 200 × 2 × 200 (top y 0), the backstop, and five stand-in columns (cylinders 4.2 × 23.7 × 4.2, Sandstone (199,153,107)) at the brief §4.2 NW, NNW, NE, SE and SW positions. The geography, the lintel line and the screen direction still read, and the scene plays through (QA-LIF-06).
- Props missing (`stage_props_missing`): props are absent and FX skips their rows.

## 4. The effects `BeastFX324` (copy of `SpiderFX323U`)

### 4.1 Diff list

- **X01 (header, lines 1–8):** 324 text; the QA gate attribute is `BeastQA324FX` on `RS.SpiderCombat`.
- **X02 (lines 11–13):** require `BeastChoreography324` and `VFXTextures181`; **delete** `require(SpiderWebs316)`.
- **X03 (line 22):** `local END = 18.0`.
- **X04 (`LAYERS` / `PRESETS`, lines 24–85):** replaced by C4's tables (⟂C4). Delete `cornerBeam`. All colours obey QA-VFX-07 (no hue in 340°–20° unless saturation < 0.35).
- **X05 (lines 87–106):** delete the R-48 SpiderWebs316 hash guard (`fnv`, `WRAP_OK`).
- **X06 (lines 219–223):** keep `FIT`, `MIN1` and `REDUCED_ADD`; `LOW_DROP = {}` (rows use `lowTier = "drop"`).
- **X07 (`FX.new`):**
  - delete `self.color = W.colorFor(...)` and `self:_buildWebs()`;
  - the accent default becomes tawny `RGB(223,201,155)` instead of red `RGB(255,64,64)` (QA-VFX-07: the 323 default would put red into every ribbon on a caster with no `SkinVFXColor`);
  - add `self:_buildProps()` (§4.2).
- **X08:** delete `_buildWebs`, `_tension`, `_to`, `_fire`, `_kill`, `_wrap`, `_websUpdate` and `FX:Webs` (lines 455–736 and 987–998), and the web steps in `TeardownSteps`.
- **X09:** every `C.Train(τ)` becomes `C.Frame()` (lines 741, 779, 790, 797, 857, 866, 922, 926, 967). `pointAt`: `where.space == "train"` becomes `"arena"` and `"city"` becomes `"ruins"` (lines 343–357, 810). The stream `rateFrom.actor == "train"` branch is deleted.
- **X10 (`FX:Update`):** delete `_websUpdate` and the final `pcall(W.Step, 0)`; add `self:_propsUpdate(τ, gateOff)` before the light. TimeScale is written only when it changes (323 R-52), now from `C.TimeScale(t)` = the rate (§2.7), so the slowed particles and the hanging debris share one clock.
- **X11 (`FX:Stats`):** `lines` removed; add `props = <visible count>`.

Kept unchanged: emitter construction, bursts on the τ cue window (prev, cur] with LATE 0.25 and re-arm on rewind, `fit` sizing, streams with `rateFrom` (velocity laws), the R-47 ribbons, the one FX light (`lightHit` bell, env lights), the follower carriers and `TeardownSteps`.

### 4.2 Prop tracks (new; the motion C4 authors)

Rows of `kind = "prop"` in `spec.fx` drive stage props on **τ**. That is why the torn rocks hang in the slow motion and fall at full speed after 8.75 with no extra code.

```lua
-- one row per moving prop instance (values: C4)
{ id = "ROCK_01", kind = "prop", prop = "ROCK_01",
	show = { 6.20, 9.90 },                           -- tau window in which the prop is visible (outside: Transparency 1)
	path = { kind = "ballistic", space = "arena",     -- "static" | "keys" | "ballistic"
		p0 = { 0.6, 0.3, 15.2 }, v0 = { 3, 22, -6 }, g = { 0, -60, 0 },
		rot0 = { 0, 35, 0 }, spin = { axis = { 1, 0.3, 0 }, turns = 0.6 } },
	size = { { 6.20, 0.6 }, { 6.2333, 1, "out2" } },  -- optional uniform scale keys on tau (appear growth)
	floor = 0.0 },                                    -- optional: clamp the lowest point to y >= floor (arena) and stop there
```

- **`path.kind`:**
  - `static`: `{pos, yaw, pitch, roll}`;
  - `keys`: `{ {τ, pos, yaw, pitch, roll, ease} }`, evaluated with the composer's root-key maths (exported as `C.KeysAt(keys, τ)`, the 323 Hermite + slerp);
  - `ballistic`: p0 + v0·u + ½·g·u² with an angle-axis spin, as the root `ballistic`.
- **Per frame:** `prop.base = frameOf(space) * CF(p) * R`. All moving prop parts go through one `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)` on reused arrays. Visibility is written only when it changes. `Size` is rewritten only while a `size` key ramp is active (at most 0.12 s per prop).
- **Rewind:** pure functions of τ, nothing to re-arm.
- **Low tier:** a row with `lowTier = "drop"` is skipped and its prop stays hidden. Debris counts halve through C4's choice of rows.

**The prop motions C4 will author** (instances declared in §6.7):

| Effect | Props | Track |
|---|---|---|
| Torn rocks at the launch (FX-LAUNCH, 6.20) | `ROCK_nn`: copies of `BB281_Debris1` (sandstone chunk, 1.20 × 0.61 × 0.88), `Debris2` (red rock 0.84 × 0.69 × 0.83), `Debris3` (sand clod 1.14 × 0.64 × 0.95), scale 0.5–1.4 | `ballistic` from around L (0, 0, 16). In τ they rise for about 0.3 τ-s (real 6.20–6.6), so they hang around the pair through the S04 slow motion (real 6.6–8.5 is 0.19 τ-s). Hidden before the launch, hidden again when they land or by 10.5 real. ⟂C4 counts (≤ 12) |
| Slabs | `SLAB_n` from `BB281_Slab1–8` (two parts each), `ShatterRing` (3 parts) | The 281 rest → lifted poses (FX manifest `_frames`, e.g. Slab1 rest (0.68, 0.40, 5.43) yaw 7.1 tilt 28.7 → lifted (0.74, 3.35, 5.87) yaw 11.1 tilt 69.2), as `keys` rows at the launch point L or the crater X (⟂C4 picks) |
| Cracked-column swap (FX-PILLAR) | `PILLAR_INTACT` (`BB281_PillarCrack`, Variant intact: `_01_Stone`) and `PILLAR_CRACKED` (Variant cracked: `_02_Stone` + `_03_Crack`), both at R (0, 0, 31) = A (17.2, 25.8), yaw 0, struck face −Z_R | `show` windows that swap on the same τ frame (⟂C4 picks the frame in S06). Set columns cannot crack: `BB281_Columns_01…04` are merged meshes spanning several columns each (Columns_01 is 36 × 23.7 × 96) |
| Crater (FX-CRASH, real 10.20 = τ 8.1708) | `CRATER` (`BB281_Crater`, 4 parts, radius 4.6 at scale 1, everything above y 0, so no floor cut) at X (0, 0, −24), `scale` ⟂C4 (nominal 1.6) | `show` from τ 8.1708; `size` (0.6 → 1 over 0.12 s, the 281 rule) |
| Mace detach | the **double's** mace, not a stage prop | director, §5.4 |

## 5. The director `BeastDirector324` (copy of `SpiderDirector323`)

### 5.1 Top level (never yields, never fails)

- **Requires:** `CinematicActors104`, `BeastChoreography324`, `BeastStage324`, `BeastFX324`, `CinematicMath101` and `UltimateConfig101`, exactly as 323 (all with `WaitForChild` on RS.SpiderCombat, none of which streams). The data streams with the hero and is required lazily in `C.Load`.
- **Preload** (323 R-65 pattern):
  - `want = { Beast324Assets = true }` (MeshParts, Decals, Textures and SurfaceAppearances to `PreloadAsync`, started when the folder exists or arrives);
  - the audio ids of `CinemaCues264.Beast324` (beds, cues, VO attributes).
- **Warm-up:** if `LocalPlayer.Character:GetAttribute("Hero") == "BattleBeast"`, `task.defer` the audio preload and `C.Load("strict")`.
- `player = _G.QAPlayer188 or Players.LocalPlayer`.
- **Constants:** `local DURATION, COVER, RESTORE_AT = 18.0, 17.50, 17.80`.
- **Warn prefix:** `[BeastDirector324] <code>`.

### 5.2 `Director.new(payload)`

1. Bystanders get the 323 no-op object (no data, no instances).
2. `profile = Config.ForHero("BattleBeast")`. If it is missing or `profile.Duration ~= 18.0`: `once("profile_mismatch")` and return the **minimal fallback** (§5.7).
   - With the kill switch set this path is never reached: there is no profile, so the server refuses the T (F1).
3. `C.Load("strict", nil, { profile = profile })`. On failure: `once("spec_invalid", err)`, then the minimal fallback.
4. In `xpcall`:
   1. `_lease()`;
   2. flags;
   3. `Stage.new`;
   4. the actors folder `BeastActors324_<id>`;
   5. `self.sp = Actors.new(payload.caster)`, then `self.tg = Actors.new(payload.target)`;
   6. `C.Bind(self.sp.model, self.tg.model)`;
   7. `self:_dress()`;
   8. `FX.new(...)`;
   9. `self:_ui()`.

   On error: `Destroy()`, `once("setup_failed")`, then the minimal fallback (rethrow if that fails too).
5. Audio: `pcall(CinemaAudio264.Attach, self, C.AudioView, CinemaCues264.Beast324)`.
6. Watchdog `task.delay(DURATION + 4, …)`, except under the harness.
7. Timings per phase (as 323).

### 5.3 Camera lease `CameraLease324`

This is 323 §5.3 with the attribute renamed: acquire saves Focus, FieldOfView, CameraType, CameraSubject, MouseBehavior and MouseIconEnabled, generates a GUID, and sets `CameraLease324` and `Cinematic101Active = true`.
- Each frame: if `CameraLease324 ~= self.lease`, set `leaseLost`, `once("lease_lost")` and `Destroy()`, which restores everything except the camera (QA-LIF-05).
- Release only if the lease is still ours, without writing the stale CFrame (323 R-44).
- After the restore, `_update` goes straight to the end cover (323 pass-2 fix: no self-inflicted `lease_lost`).

### 5.4 Dress and the mace on the double

- **Lights** (two actor lights, ≤ 3 total with the FX light; values ⟂C4 in `spec.lights`): Battle Beast's warm key, nominal (255,214,170) brightness .8 range 8 at Torso (0, 1.2, −3); the foe's sun rim, nominal (255,226,186) 1.0 range 8 at Torso (0, 1.8, 2.6). Both are `Attachment` + `PointLight` `Shadows = false`, named `Light324`.
- **No costume piece is hidden on either double** (brief §3.3; the 323 rule "report prop overlaps, never hide props"). The brief §9.2 phrase "hide held weapons" is resolved in conflict Q7.
- **The mace:**
  - `self.mace = C.MaceOf(self.sp.model)` gives the **double's** mace part, found by the same search as Pack135F on the clone.
  - If it is nil, `once("mace_missing")` and the mace mode becomes hidden (§2.9).
  - If `consts.maceMode == "hidden"`: the part's `Transparency = 1` and its Decals/Textures are hidden; `self.mace = nil`; `once("mace_fallback_hidden")`.
  - Otherwise, in `_update` right after `self.sp:Pose(rs, ps)`:

```lua
if self.mace then local m = C.MaceCF(tau); if m then self.mace.part.CFrame = m end end
```

  `CinematicActors104.Pose` writes the mace each frame through the solved `MaceGrip135F` edge, at the same static grip `C.MaceCF` uses before the release. Our write comes after it in the same frame, so it wins. From τ 1.80 the mace stands where it was at the release, anchored like every part of the double, and it rewinds correctly because it is a function of τ. The real character's mace is never touched. The edge is not removed from `a.solved`, so the shared module's object is not mutated.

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
	local rs, ps = C.Beast(tau); self.sp:Pose(rs, ps)
	if self.mace then local m = C.MaceCF(tau); if m then self.mace.part.CFrame = m end end
	local rt, pt = C.Target(tau); self.tg:Pose(rt, pt)
	local cf, fov, focus, shot, dof = C.Camera(tau, t, flags)
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov; cam.Focus = CFrame.new(focus)
	self.fx:Update(t, tau)
	self:_present(t, tau, cf, dof, shot, flags)
end
```

Deleted from 323: `self.stage:Train(tau)` and the 17.50 rim move (moving actor lights becomes data: `spec.lights.<actor>.moves = {{τ, off}}` ⟂C4). The MicroProfiler label is `BeastDirector324`.

### 5.6 Flashes, the readiness hold and the end cover

**Two latched flashes** (real t, `spec.flashes`, defaults from 323 B8 ⟂C4):

```lua
-- spec.flashes = { { 9.00, color = {255,214,160}, transp = {0.78, 0.84}, cc = {0.04, 0.02}, tint = {255,228,200} }, { 9.30, ... } }
for i, f in C.Spec.flashes do
	local L = self.latch[i] or {}; self.latch[i] = L
	if t < f[1] then L.frame = nil elseif not L.frame then L.frame = frame end   -- rewind before f re-arms it
	local k = L.frame and frame - L.frame
	if k and k >= 0 and k <= 1 and t < f[1] + 0.2 then
		if noFlash then vigA = math.max(vigA, 0.8) else
			flashT = math.min(flashT, f.transp[k + 1]); self.flash.BackgroundColor3 = RGB(table.unpack(f.color))
			self.cc.Brightness = G.bri + f.cc[k + 1]; self.cc.TintColor = RGB(table.unpack(f.tint))
		end
	end
	if noFlash and t >= f[1] and t < f[1] + 0.4 then vigA = math.max(vigA, 0.8 * math.exp(-(t - f[1]) / 0.08)) end
end
```

- The first rendered frame at or after each flash time always shows frame 0, even after a hitch, and the next frame shows frame 1. No other frame flashes (QA-VFX-02).
- Under ReducedFlashes, or with HitFlash false, the warm vignette pulse replaces the flash. Its colour stays non-red: the 323 (60,20,20) pulse is replaced by C4's warm-brown value, nominal (70,48,30), because of QA-VFX-07.

**Readiness hold.** Black over [0, 0.30). `readyT` = the first t ≥ 0.30 with `stage:Ready()` and the preload done, else 1.00; the fade lasts 0.20 s. A late first Update (t > 1.00) gets no hold.

**End cover** (brief §8.3 L):
- the cover is `smooth3((t − 17.50)/0.30)`, black at 17.80;
- the first frame with t ≥ 17.80 runs `_restore(true)` under full black: bodies revealed, map, players, post effects, UI and lease restored at once, with the heavy trees queued and spread by `_flush` at 0.8 ms per frame (323 pass 2);
- the bars and subtitles are hidden;
- the fade lifts as `smooth3((t − 17.80)/0.20)` to gameplay by 18.00;
- `UltimateClient101` calls `Destroy` at 18.00 (`realElapsed ≥ Duration`), and the server's Stop follows. The real bodies have been back since 17.00 (RETURN310), hidden under the doubles.

### 5.7 The minimal fallback (brief §9.7)

`Fallback324(payload)` is a local object in the director, about 140 lines, that never touches the composer. It runs on the same clock, so the server's damage at 9.30 still reads.

1. Lease as §5.3. A ScreenGui `BeastFallback324` with the letterbox (10 % bars) and a black fade.
2. The stand-in floor: one sand Part 120 × 2 × 120, top y 0, at O324 (inside a folder `BeastFallback324_<id>`). Lighting is not changed.
3. Doubles: `Actors.new(caster)` and `Actors.new(target)`. Battle Beast's root is at A (0, 3·sB, 2.2) facing −z; the foe's at A (0, 3·s_t, −2.2) facing +z.
4. Poses, two hard-coded key poses per actor (torso-space Euler, brief §9.5):
   - Battle Beast guard: Right (40, 0, 20), Left (60, 0, −15). Punch at 9.30: Right (95, 0, 5), Left (10, 0, −20), Root (0, −15, 0), blended over 0.12 s before 9.30 (smooth3).
   - Foe: hit reaction from 9.30 to 9.80. Root tilts back 35°, and the root slides 4 studs along +z (eased out2) and stays.
5. Camera fixed wide at A (14, 5, 0), aimed at A (0, 3.5, 0), FOV 45.
6. Fade up 0.30–0.60; cover 17.50 → 17.80; restore at 17.80; fade up to 18.00.
7. Reason code `fallback_minimal`. If any step errors: restore everything, `once("fallback_failed")`, and return the no-op object. The player then sees the arena until the server's Stop.

The harness can run it with the `fallback` command (`missing = "data"`), unlike 323's 319 delegate, which could not run in a session.

### 5.8 Reason codes (each printed once per client)

`profile_mismatch`, `spec_invalid`, `setup_failed`, `update_error`, `lease_lost`, `stage_ruins_missing`, `stage_props_missing`, `caster_scale`, `mace_missing`, `mace_fallback_hidden`, `fallback_minimal`, `fallback_failed`.

The Studio QA summary line (gated by `RunService:IsStudio()` and the attribute `BeastQA324 = true` on RS.SpiderCombat) prints:

`[BeastQA324] id=… role=caster|target first=… ready=… assets=full|standin mace=plant|hidden|missing end=… lease=ours|lost fps=… dtmax=… upd=avg/max new=…ms err=…`

The timecode label shows `shot t τ rate frame fov`.

### 5.9 Timing contract with `UltimateService101`

| Server (elapsed) | Client (t) |
|---|---|
| `TryActivate`: startedAt = now + 0.25; both actors frozen until startedAt + 18.5; `Start` payload with duration 18.0, impactAt 9.30 | `start()`: waits ≤ 3 s for `AS310.has("BattleBeast")`, `stop("replaced")`, `BeastDirector324.new` on every client (bystanders get a no-op); `CinemaPost.Begin` for participants |
| 0 ≤ elapsed < 17.00: both bodies parked at HOLD310 | the doubles play at O324 |
| elapsed ≥ 9.30 (first Heartbeat): `Combat.Hit(caster, target, 100)`; no splash, no destruction | τ = 7.3375 is K-06's contact frame, held 4 frames (9.30–9.3667) |
| 17.00: bodies return (RETURN310) | still covered; cover from 17.50 |
| 18.00: `finish("Complete")`, knockdown, `Stop` | `stop("complete")` → `Destroy` (idempotent); the later Stop is ignored |

The pre-existing edge (a Stop that arrives during `AS310.await` is ignored) is unchanged, as recorded in 323 C7 §5.9.

## 6. The spec `BeastData324`

### 6.1 Layout, children and conventions

```lua
-- SS.OnDemand310.BeastData324 (streams to RS.SpiderCombat with the BattleBeast entry of AssetStreaming310.Data322)
local function R(n) return require(script:WaitForChild(n, 10)) end
return {
	version = 324, fps = 60, duration = 18.0, contact = 7.3375, contactReal = 9.30,
	consts = {...}, timeRate = {...}, events = {...}, contacts = {...}, impulses = {...},
	snaps = {...}, slides = {...}, spins = {...}, grade = {...}, light = {...}, lights = {...}, lighting = {...},
	flashes = {...}, props = {...},
	poses = R("poses"),
	actors = { beast = R("beast"), target = R("target") },
	camera = R("camera"), fx = R("fx"),
}
```

| Child | Values from | Contents |
|---|---|---|
| `poses` | C2, plus C3's target-only poses | pose library (`BB_*`, `TG_*`) |
| `beast` | C2 (includes C3's strike rows on his limbs) | `root`, `body`, `cons`, `witness` |
| `target` | C3 | `root`, `body`, `cons`, `witness`, `scaleShift` |
| `camera` | C1 | `{ shots = {...} }` |
| `fx` | C4 | emitter, ribbon, light and **prop** rows, plus `presets` names |

The 323 rules apply:
- each child returns one table literal, with comments on their own lines (no `--` mid-line);
- a child over about 180,000 characters splits into `<child>_1..N` joined with `table.move`;
- units are seconds, degrees, studs and 0–255 colours;
- vectors are `{x, y, z}`;
- poses are `{rx, ry, rz[, x, y, z]}` in torso space (brief §9.5);
- the ease vocabulary is 323 C7 §2.2's.

**Clock of every field** (one line per family; the validator enforces it):
- **Real t:** `events` (all names, `cuts`, `holds`), camera `t0`/`t1`, the keys of `clock = "real"` shots, every shot's `shake` and `drift`, `flashes`, `timeRate`, and `timeScale` if present.
- **τ:** root segments, layers, constraints (strike `t` included), `scaleShift`, `snaps`, `slides`, `spins`, `impulses`, `grade`, `light`, the keys of `clock = "tau"` shots, `punch`, and every `fx` row (`at`, `t0`/`t1`, `show`, `rate`, `size`, path keys).

**Writing τ.** τ = real t up to 6.40. After the K-06 hold, write `real - D` with `local D = 121.75 / 60` at the top of the child (an exact identity for every real time ≥ 9.3667). Inside 6.40–9.3667 use the §6.4 table, or C7's helper value `C.Tau(n/60)` printed by the harness `tau` command (§9). Four-decimal literals are accepted: the validator compares within 1e-4.

### 6.2 Top level and `consts`

| Field | Type | Value / rule |
|---|---|---|
| `version`, `fps`, `duration` | numbers | 324, 60, 18.0 (locked) |
| `contactReal` | number | 9.30 = `events.blow` = profile DamageAt (QA-CON-01/02) |
| `contact` | number | 7.3375 = `C.Tau(contactReal)` within 1e-4 |
| `consts.origin` | vec3 | {−90000, 1600, 90000} (locked) |
| `consts.arenaYaw` | number | −33.69 (locked) |
| `consts.points` | table | K {0, 28, 0} (exact); P0 {0, 36, 90} ±2; L1 {0, 0, 56} ±1; L {0, 0, 16} (z ±1.5); Apex {0, 90, −76} ±5; X {0, 0, −24} ±2; L2 {1.0, 0, −11.5} ±1.5; Rim {0.6, 0, −18.5} ±1 (A space) |
| `consts.gCine` | number | 60 (60–120) |
| `consts.sB` | number | 1.12, the nominal caster scale (G1 measures the double; brief nominal 1.5 superseded, Q1) |
| `consts.maceMode` | string | `"plant"` (default) or `"hidden"` (fallback) |
| `consts.maceRelease` | number | 1.80 (τ = real), F ±0.05 |
| `consts.sunA` | vec3 | (−0.891, 0.454, −0.023), direction toward the sun in A ⟂C4 |

### 6.3 `timeRate`, `events` and `holds`

```lua
timeRate = { { 0, 1 }, { 6.40, 1 }, { 6.60, 0.1, "smooth" }, { 8.50, 0.1 }, { 8.75, 1, "smooth" } },
events = {
	start = 0.00, sting = 0.05, fadeUp = 0.30, vaultCrest = 0.55, land1 = 1.43, rise = 1.75, maceRelease = 1.80, headSnap = 2.25,
	apexHold = { 2.60, 3.00 }, tipOver = { 3.00, 3.40 }, diveCommit = 3.40, sprint = { 3.40, 5.85 }, load = 5.85, launch = 6.20,
	slowIn = 6.40, slowFull = 6.60, splashFrame = { 8.10, 8.40 }, slowOut = 8.50, realtime = 8.75,
	clash = 9.00, blow = 9.30, crash = 10.20, land2 = 10.70, rise2 = { 11.20, 11.75 }, steps = { 11.95, 12.45, 12.95 },
	inhale = 13.05, roar = 13.30, roarEnd = 14.20, foeStir = 15.50, returnCover = 17.50, restore = 17.80, ["end"] = 18.00,
	-- real seconds: the shot starts S01..S09 (C1 adds sub-cuts inside these windows)
	cuts = { 0.30, 2.60, 4.40, 6.60, 8.75, 9.55, 10.55, 11.75, 14.60 },
	hits = { 9.00, 9.30 },
	holds = { { 9.00, 3 }, { 9.30, 4 } },
},
flashes = {
	{ 9.00, color = { 255, 214, 160 }, transp = { 0.78, 0.84 }, cc = { 0.04, 0.02 }, tint = { 255, 228, 200 } },
	{ 9.30, color = { 255, 214, 160 }, transp = { 0.78, 0.84 }, cc = { 0.04, 0.02 }, tint = { 255, 228, 200 } },
},
```

Events are names of brief §8.3 in real t (§2.7). The composer exposes them as `C.EventsReal` (= the table; `CinemaAudio264` reads it through `C.AudioView`) and `C.EventsTau` (for FX and C8). C5's cue rows refer to these names: `hush = "blow"` gives the beds-silent window [9.18, 9.30) (QA-AUD-03); `stop = "restore"`.

### 6.4 The real ↔ τ conversion table (every brief §8.3 event)

Computed with the §2.3 closed form (offline script `bb324/c7/ratemap.py`). Frame = real t × 60.

| Event | Real t | Frame | τ | Rate at t |
|---|---|---|---|---|
| start | 0.0000 | 0 | 0.0000 | 1 |
| sting | 0.0500 | 3 | 0.0500 | 1 |
| fadeUp / cut S01 | 0.3000 | 18 | 0.3000 | 1 |
| vaultCrest | 0.5500 | 33 | 0.5500 | 1 |
| land1 (K-01) | 1.4300 | 86 (85.8: F±0.08 window, nearest frames 1.4167 / 1.4333) | 1.4300 | 1 |
| rise | 1.7500 | 105 | 1.7500 | 1 |
| maceRelease | 1.8000 | 108 | 1.8000 | 1 |
| headSnap | 2.2500 | 135 | 2.2500 | 1 |
| cut S02 / apexHold start | 2.6000 | 156 | 2.6000 | 1 |
| apexHold end / tipOver start | 3.0000 | 180 | 3.0000 | 1 |
| tipOver end / diveCommit / sprint start | 3.4000 | 204 | 3.4000 | 1 |
| cut S03 | 4.4000 | 264 | 4.4000 | 1 |
| load / sprint end | 5.8500 | 351 | 5.8500 | 1 |
| **launch** | 6.2000 | 372 | 6.2000 | 1 |
| **slowIn** | 6.4000 | 384 | 6.4000 | 1 |
| **slowFull / cut S04** | 6.6000 | 396 | 6.5100 | 0.1 |
| splashFrame start | 8.1000 | 486 | 6.6600 | 0.1 |
| splash pose (C2 nominal) | 8.2500 | 495 | 6.6750 | 0.1 |
| splashFrame end | 8.4000 | 504 | 6.6900 | 0.1 |
| **slowOut** | 8.5000 | 510 | 6.7000 | 0.1 |
| **realtime / cut S05** | 8.7500 | 525 | 6.8375 | 1 |
| **clash K-05** (hold 3: 9.0000–9.0500) | 9.0000 | 540 | 7.0875 | 0 |
| end of the K-05 hold | 9.0500 | 543 | 7.0875 | 1 |
| **blow K-06 = DamageAt** (hold 4: 9.3000–9.3667) | 9.3000 | 558 | 7.3375 | 0 |
| end of the K-06 hold | 9.3667 | 562 | 7.3375 | 1 |
| cut S06 | 9.5500 | 573 | 7.5208 | 1 |
| crash K-07 / crater | 10.2000 | 612 | 8.1708 | 1 |
| cut S07 | 10.5500 | 633 | 8.5208 | 1 |
| land2 K-08 | 10.7000 | 642 | 8.6708 | 1 |
| rise2 start | 11.2000 | 672 | 9.1708 | 1 |
| rise2 end / cut S08 | 11.7500 | 705 | 9.7208 | 1 |
| step K-09 | 11.9500 | 717 | 9.9208 | 1 |
| step K-10 | 12.4500 | 747 | 10.4208 | 1 |
| step K-11 | 12.9500 | 777 | 10.9208 | 1 |
| inhale | 13.0500 | 783 | 11.0208 | 1 |
| **roar** | 13.3000 | 798 | 11.2708 | 1 |
| roarEnd | 14.2000 | 852 | 12.1708 | 1 |
| cut S09 | 14.6000 | 876 | 12.5708 | 1 |
| foeStir | 15.5000 | 930 | 13.4708 | 1 |
| **returnCover** | 17.5000 | 1050 | 15.4708 | 1 |
| **restore** | 17.8000 | 1068 | 15.7708 | 1 |
| **end** | 18.0000 | 1080 | 15.9708 | 1 |

Inside the ramps (for C2/C3 keys):

| Real t | 6.45 | 6.50 | 6.55 | 8.55 | 8.60 | 8.65 | 8.70 |
|---|---|---|---|---|---|---|---|
| τ | 6.44873 | 6.48594 | 6.50373 | 6.70570 | 6.71841 | 6.74591 | 6.78820 |
| Rate | 0.907 | 0.550 | 0.193 | 0.152 | 0.386 | 0.714 | 0.948 |

**Note for C2 on land1.** 1.43 s is frame 85.8, which is off the 60 fps grid. The validator requires grid times, so C2 writes 1.4333 (frame 86), inside its F±0.08 window, and C5 and C4 use the same frame.

### 6.5 Actors (`beast`, `target`)

The 323 C7 §2.6 tables hold unchanged: root kinds `keys`, `ballistic`, `hang`, `follow` and `transfer`; layers `clip`, `keys` and `noise`; constraints `plant`, `hand`, `strike` and `look`; witnesses as `{part, off}` at scale 1. Deltas:

| Field | Delta |
|---|---|
| root `space` | `"arena"` (default) or `"ruins"`; `"train"`/`"city"` are errors |
| root `scalePivot` | new, optional `{x, y}` in the segment's space; grounded segments give `{0, 0}`; nil means no scale rule (§2.4) |
| roots tile | [0, 15.97083] τ |
| `hand.witness` | new, optional (default `palm_R`/`palm_L`); `maceHead` is available on the beast when his double has a mace |
| any `cons`/`body` row `mode` | new, optional `"plant"` or `"hidden"`; compiled only when equal to `consts.maceMode` |
| strike `t` | must equal `C.Tau(contact.real)` of its contact row (7.0875 / 7.3375) |
| `witness` (beast) | required set of 323 (`sole_*`, `toe_*`, `heel_*`, `palm_*`, `fist_*`, chest, back, head, chin, `guard_*`), at scale 1; `maceHead` is injected at Bind (do not author it) |
| `scaleShift` (target) | `{ {τ, contact = "K-05"}, {τ, contact = "K-06"} }` ⟂C3 |

### 6.6 `contacts`, `impulses`, `snaps`, `slides`, `spins`

```lua
contacts = {
	-- id, real time, hold frames, striker {actor, limb, witness}, receiver {actor, witness}, shift axes, tolerance (QA-ANI-10)
	{ id = "K-05", real = 9.00, hold = 3, striker = { "beast", "Left", "fist_L" }, receiver = { "target", "fist_R" }, axes = "zy", tol = 0.2 },
	{ id = "K-06", real = 9.30, hold = 4, striker = { "beast", "Right", "fist_R" }, receiver = { "target", "chest" }, axes = "zy", tol = 0.2 },
},
-- tau instants where a root velocity step is intended (validator rule 7 whitelist) ⟂C2/C3
impulses = { 6.20, 7.0875, 7.3375 },
snaps = { { "beast", "Right", 7.2708, 7.3375 } },                       -- declared hit snaps (QA-ANI-02) ⟂C2
slides = { { "beast", { "sole_L", "sole_R" }, 1.4333, 1.5333, 0.6, dir = { 0, 0, -1 }, space = "arena", id = "K-01" },
	{ "beast", { "sole_L", "sole_R", "palm_R" }, 8.6708, 8.7708, 0.4, dir = { 0, 0, -1 }, space = "arena", id = "K-08" } },  -- ⟂C2
spins = { beast = {}, target = { { 7.3375, 8.1708 } } },                   -- declared root spins (QA-ANI-03) ⟂C3
```

The witness names, `axes` and the snap, slide and spin windows are nominal (⟂C2/C3). Their shape is fixed: the composer (D09–D11), FX `where = { contact = "K-06" }` and QA324's contact probe all read `contacts`.

### 6.7 `props` (instances the stage builds)

```lua
props = {
	-- id, source group in Beast324Assets.Props, optional Variant filter, space, position, yaw, static scale, start hidden
	{ id = "PILLAR_INTACT", src = "BB281_PillarCrack", variant = "intact", space = "ruins", pos = { 0, 0, 31 }, yaw = 0 },
	{ id = "PILLAR_CRACKED", src = "BB281_PillarCrack", variant = "cracked", space = "ruins", pos = { 0, 0, 31 }, yaw = 0, hidden = true },
	{ id = "CRATER", src = "BB281_Crater", space = "arena", pos = { 0, 0, -24 }, yaw = 0, scale = 1.6, hidden = true },
	{ id = "ROCK_01", src = "BB281_Debris1", space = "arena", pos = { 0, -5, 16 }, scale = 0.9, hidden = true },
	-- ... ROCK_02 .. ROCK_12, SLAB_1 .. SLAB_8, RING (BB281_ShatterRing) ⟂C4
},
```

Rules: at most 40 instances (validator rule 13), each with an `fx` row of `kind = "prop"` when it moves (§4.2).

### 6.8 Camera shots (`camera.shots`)

The 323 C7 §2.7 fields hold (`id`, `t0`, `t1`, `rig`, `side`, `space`, `pos`, `follow`, `orbit`, `aim`, `aimBlend`, `fov`, `roll`, `up`, `dof`, `shake`, `punch`, `drift`, `speedFov`, `pitchMax`), plus:
- `clock`: `"tau"` (default) or `"real"`, deciding which clock the key times use (§2.6);
- `rollOk = true` permits a non-zero roll (C1 declares);
- `space` is `"arena"` (default) or `"ruins"`.

S00 is `rig = "black"`. The shots tile [0, 18.0]. A sketch with nominal values ⟂C1:

```lua
{ id = "S04", t0 = 6.60, t1 = 8.75, rig = "orbit", clock = "real", side = "east", space = "arena",
	orbit = { center = { mid = { "beast", "target" } }, ref = "world",
		keys = { { 6.60, 86, 30, 1.5 }, { 8.10, 126, 26, 1.5, "smooth" }, { 8.40, 126, 26, 1.5 }, { 8.75, 120, 24, 2.0, "smooth" } } },
	aim = { mid = { "beast", "target" } }, fov = { { 6.60, 55 }, { 8.75, 50, "smooth" } } },
{ id = "S05", t0 = 8.75, t1 = 9.55, rig = "keys", side = "east", space = "arena",
	pos = { { 6.8375, { 16, 26, 0 } }, { 7.5208, { 17, 25, -2 }, "linear" } },
	punch = { { 7.0875, -0.06, 0.06 }, { 7.3375, -0.10, 0.08 } },
	shake = { { 9.00, 0.30, 9, dir = { 0, 0, -1 } }, { 9.30, 0.45, 8, dir = { 0.2, -0.6, -1 } } } },
```

S05's keys are τ (6.8375–7.5208) because it is a tau shot. Its shake is real (9.00 / 9.30) and its punch τ (7.0875 / 7.3375).

### 6.9 `fx`, `grade`, `light`, `lights`, `lighting`

- **`fx` rows:** 323 C7 §2.9 (`burst`, `stream`, `trail` rendered as a ribbon, `light`), plus `prop` (§4.2). Coordinate spaces `"arena"`/`"ruins"` or actor witnesses/contacts. All times τ; `timeScaled` follows the rate.
- **`grade`:** 323 format `{τ, sat, con, bri, tint, vig, ease}` ⟂C4.
- **`light`:** `{ {τ, Prop = value, …} }` Lighting changes inside the cut (323 whitelist with ClockTime free) ⟂C4.
- **`lights`:** `{ beast = {color, brightness, range, off, moves = {{τ, off}}}, target = {…} }` (§5.4) ⟂C4.
- **`lighting`:** the base look and atmosphere (§3) ⟂C4.

### 6.10 The data build

The data is built as in 323. `tools/gen_data.py` assembles the children from the pasted chapter blocks (`blk_C1_camera.lua` … `blk_C5_cues.lua`) and the 05 edits. Every edit must hit exactly once, and each edit is logged with its reason to `data/_editlog.txt`. Any later fix is an edit in that script, never a hand edit in `data/`.

## 7. Asset copy procedure

### 7.1 Inputs (recovery save; Phase C re-checks)

`SS.OnDemand310.BattleBeast281Assets`:

| Folder | Groups (parts) | Notes |
|---|---|---|
| `Ruins` | Banners (6), Cliffs (24), Colosseum (8), Columns (4), Gate (2), Ground (49), Mesas (10), Mounds (1), Rubble (3) = 107 | Offsets in R (y 0 = sand floor). Cliffs are 350–450 studs wide at about ±1255; far Ground tiles are 400² at ±1200 |
| `FX` | Crater (4), Debris1–4 (1 each), DustWall (2), Dust (1), HeatShimmer (1), ImpactStar (4), Mace (4), PillarCrack (3), RageEyes (2), RoarCone (10), SandBlast (3), ShatterRing (3), Slab1–8 (2 each) = 61 | Offsets in each group's own origin |

Sizes of the props kept (studs, scale 1):
- Crater_01_Sand 11.62 × 1.18 × 11.14; _02_SandDark 5.93 × 0.02 × 5.92; _03_Crack 13.08 × 0.02 × 13.36; _04_Stone 10.25 × 0.49 × 7.48.
- PillarCrack_01_Stone 7.73 × 23.70 × 7.73 (intact); _02_Stone 7.73 × 23.74 × 8.33 (cracked); _03_Crack 4.02 × 6.10 × 3.12 (cracked).
- Debris1 1.20 × 0.61 × 0.88; Debris2 0.84 × 0.69 × 0.83; Debris3 1.14 × 0.64 × 0.95; Debris4 1.78 × 0.80 × 0.96.
- Slab1–8 stone 3.1–4.0 × 1.05–1.35 × 2.5–3.3, each with a sand cap 0.16 thick.
- ShatterRing_01_Crack 19.54 × 0.02 × 18.35; _02_SandDark 5.37 × 0.02 × 5.39; _03_Sand 14.14 × 0.77 × 16.24.

### 7.2 The copy (one idempotent Edit-mode call, Play stopped)

1. **Assert** the source counts (Ruins 9 groups / 107, FX 24 groups / 61) and that every kept part has a non-empty MeshId. If `Beast324Assets` exists without `Built324`, refuse. If it carries `Built324`, delete and rebuild it.
2. **Create** `SS.OnDemand310.Beast324Assets` (Folder) with attributes `Built324 = "<date>"`, `Source = "ServerStorage.OnDemand310.BattleBeast281Assets"` and `PartCount324 = 137`. Its children:
   - `Ruins` (`PartCount324 = 107`): the 9 group folders, cloned whole.
   - `Props` (`PartCount324 = 30`): `BB281_Crater`, `BB281_PillarCrack`, `BB281_Slab1` … `Slab8`, `BB281_Debris1` … `Debris4` and `BB281_ShatterRing`, cloned whole.
3. **Per part** (clones keep MeshId, TextureID, Size, CFrame, Color, Material and the `Offset`/`Role`/`Fidelity310` attributes):
   - set `Anchored = true, CanCollide = false, CanTouch = false, CanQuery = true, Locked = true`;
   - set `CastShadow = false` for the SandFar role and the Cliffs and Mesas groups;
   - add the attribute `Src324 = <source full name>`;
   - on the PillarCrack parts, add `Variant = "intact"` (`_01_Stone`) or `"cracked"` (`_02_Stone`, `_03_Crack`), as in the FX manifest.
   - Write no fidelity property (they carry over in the clone; QA-CON-05).
4. **Not copied** (mesh VFX, owner rule 1.2-4; the 281 mace, brief §4.2): DustWall, Dust, HeatShimmer, ImpactStar, RageEyes, RoarCone, SandBlast, ShockRing and Mace (31 parts).
5. **Verify and report:**
   - counts 107 / 30 / 137;
   - every clone's Size equals its source within 0.005;
   - every `Offset` equals its source;
   - 137 MeshIds, and the 3 TextureIDs Sand, Stone and Rock present;
   - `BattleBeast281Assets` untouched (same 168 parts; bytes of nothing changed).

**Never move** the 281 folder: it stays listed in `AssetStreaming310` (§8.4) and must keep existing for `AS310.has("BattleBeast")`.

**`truth.json` rule.** No new solid prop is expected (brief §4.2). If one is ever built in Blender, its FBX travels with a `truth.json` (per object: name, centre, size, role, variant). Main imports it, and the copy step asserts the Studio sizes against `truth.json` within 0.005 before it may enter `Beast324Assets`, as 323 did with `truth_monorail.json`.

## 8. Game edits (exact text, exact-string replacement in Edit mode)

The bases are the live sources; the staged 323 files are their expected bytes (§11.3). Each edit:
- is preceded by its backup `ServerStorage.UltimateBackups/<Name>_pre324v` (never overwrite an existing one; `UltimateClient101_pre324v` gets Disabled = true);
- is followed by a re-read of `Source`, a bytes and FNV-1a check against `manifest.json`, a `loadstring` compile check, and the check named per edit.

### 8.1 `RS.SpiderCombat.UltimateConfig101`: the 324v block

**Anchor.** The unique string `\nfunction Config.ForHero(hero)\n`. Insert the block before `function Config.ForHero` (after the Sukuna 314 table, so it is applied after every hero definition and wins).

```lua
-- 324v (owner 2026-10-24: "work on a battle beast cutscene"): Battle Beast "WORTHY ADVERSARY" (Clash in the Sun), 18 s, ONE
-- damage event at the decisive blow K-06 (9.30 real = BeastData324 contactReal, tau 7.3375). BeastDirector324 presents
-- (UltimateClient101 V132N.BattleBeast). Remote set at O324 with the HOLD310 trip (no Staging); one target, no splash and no
-- city blast (the Sukuna 314 values). An existing BattleBeast entry, if one is ever added before this block, is cloned instead.
-- KILL SWITCH: attribute BattleBeast324=false on this module skips this block (servers started after the change): Battle
-- Beast then has no T profile, exactly as before 324 (the server refuses the T with the "charge saved" message).
do
	if script:GetAttribute("BattleBeast324") ~= false then
		local old = Config.Heroes.BattleBeast
		local n = old and table.clone(old) or {
			Hero = "BattleBeast", Range = 24, AimDegrees = 10, MaxAimOffset = 5, Damage = 100,
			SplashDamage = 0, SplashRadius = 0, DestructionRadius = 0, DestructionDamage = 0,
		}
		n.Hero = "BattleBeast"; n.Name = "WORTHY ADVERSARY"; n.AuthoredDuration = 18.0; n.Duration = 18.0
		n.ImpactAt = 9.30; n.DamageAt = 9.30; n.Timing = nil; n.Staging = nil
		n.RealToAuthored = function(t) return math.clamp(t, 0, 18.0) end
		n.AuthoredToReal = function(t) return math.clamp(t, 0, 18.0) end
		Config.Heroes.BattleBeast = n
	end
end
```

**Range and damage values.** There is no Battle Beast entry (F1). The values are those of the newest new cinematic hero, Sukuna 314: a remote set, one target, Range 24, AimDegrees 10, MaxAimOffset 5, Damage 100, no splash and no destruction. Battle Beast is a melee bruiser, so a 24-stud reach matches his kit (the Pounce is 20). `CityDestruction` must stay at zero because the bodies are away at HOLD310 when it would fire.

**Expected bytes** on the staged base (37,290 B / `12e0b612`): **38,689 B / `e6bbf448`** (+1,399). These were computed offline by applying this exact text.

**Check.** `require(Config:Clone()).ForHero("BattleBeast")` gives Name WORTHY ADVERSARY, 18.0 / 18.0 / 9.30 / 9.30, Staging and Timing nil, `RealToAuthored(-1, 9.3, 30) = 0, 9.3, 18`. With the attribute `BattleBeast324 = false` on a clone, `ForHero("BattleBeast")` returns nil (QA-LIF-07).

### 8.2 `StarterPlayer.StarterPlayerScripts.UltimateClient101`: `V132N.BattleBeast`

Replace the unique line `\tDarkseid={"DarkseidDirector132"},\n` with:

```lua
	-- 324v: Battle Beast "WORTHY ADVERSARY" (his first cinematic director)
	BattleBeast={"BeastDirector324"},
	Darkseid={"DarkseidDirector132"},
```

That places it right after the SpiderMan entry and keeps the comment on its own line. No `LEGACY` entry is added (none existed). Expected bytes on the staged base (65,972 B / `72401280`): **66,080 B / `8422227a`** (+108).

**Check.** A text search gives `V132N.BattleBeast[1] == "BeastDirector324"` (QA-CON-03).

**Rule if Phase C finds an existing `Config.Heroes.BattleBeast`** (an unexpected profile that would play the legacy Mogo path when the kill switch is set). Use the conditional form instead, so that the kill switch also removes the routing:

`BattleBeast=folder.UltimateConfig101:GetAttribute("BattleBeast324")~=false and {"BeastDirector324"} or nil,`

This is still one line. Log the reason.

### 8.3 `RS.SpiderCombat.CinemaCues264`: `Q.Beast324`

Insert C5's `Q.Beast324 = { hush = "blow", stop = "restore", beds = {...}, cues = {...}, vo = {...} }`, with its comment block on its own lines, immediately before the file's final `return Q`. The anchor is the unique `\n\nreturn Q\n` (staged line 1419, after `Q.Spider323`'s closing `}`). C5 owns the text; the expected bytes are recorded by the staging tool when C5's block is final.

**Checks.**
- The table parses; every id is in `B` or a `HeroVO_*` attribute (QA-AUD-01).
- Event names resolve through `C.AudioView.Events`: real t, brief §8.3 names, plus `cuts` indices if used.
- No bed sounds in [9.18, 9.30) (QA-AUD-03, computed at 240 Hz from the table).

### 8.4 `RS.SpiderCombat.AssetStreaming310`: two rows

- `BattleBeast={"BattleBeast281Assets"},` → `BattleBeast={"BattleBeast281Assets","Beast324Assets"},`
- `SpiderMan={"SpiderData323","SpiderData319","SpiderData316","Spider255Data","SpiderData197"},` → the same text followed by `BattleBeast={"BeastData324"},` (the Data322 list, after the SpiderMan row as the brief asks).

Expected bytes on the staged base (6,178 B / `9ea30208`): **6,224 B / `44ec1ff5`** (+46).

**Check.** In Edit, with all three folders present in OnDemand310, `M.Folders.BattleBeast` (after the Lazy322 merge) equals `{"BattleBeast281Assets","Beast324Assets","BeastData324"}`, and `M.load("BattleBeast")` (a server clone in a harness session) parents all three. Never apply this edit before §7 and the data exist (F8).

### 8.5 `RS.SpiderCombat.Cutscenes324` (format unknown offline)

The module was created after the recovery save (2026-10-24) and no staged copy exists. The rule for Phase C:

1. **Read first** (one read-only call):
   - its `Source`, bytes and FNV;
   - every script that requires it (`script_grep "Cutscenes324"`): who reads it, and what turns the owner badge to CUTSCENE;
   - the existing entries' exact shape: a set keyed by hero id, a hero → director-name map, a list, or something derived.

   Record all of it in the build log.
2. **Edit only by analogy.** Add `BattleBeast` with the same key spelling as the hero attribute (`"BattleBeast"`) and the same value shape as the newest entry, pointing at `"BeastDirector324"` where the values are director names.
   - The comment `-- 324v: Battle Beast WORTHY ADVERSARY` goes on its own line, in the position the file's ordering implies (alphabetical, or appended).
   - If it already lists Battle Beast (for example with a 281 name), replace only that value.
3. **Make no edit** if the module derives its list from `V132N`, `Config.Heroes` or another table. The 324v and client edits then already cover it. Also make no edit if the shape cannot be matched exactly. Log the reason either way.
4. **Backup** `Cutscenes324_pre324v`; exact-string replacement; re-read, FNV and compile check; then verify that the badge consumer reports Battle Beast as CUTSCENE (read its code path in Edit; the badge itself is checked in the owner's Play session).

### 8.6 Kill switch and full revert

- **Kill switch:** the attribute `BattleBeast324 = false` on `RS.SpiderCombat.UltimateConfig101`.
  - Config is required once per server and client, so it applies to servers started afterwards.
  - The server then has no Battle Beast profile and refuses his T with the old message. The client never starts `BeastDirector324` (no `Start`), and the HUD shows "SELECT A SUPPORTED HERO" / CHARGE SAVED as before.
  - The streamed `Beast324Assets` and `BeastData324` stay inert.
- **Full revert:**
  1. Restore the five `_pre324v` backups (config, client, cues, streaming, Cutscenes324).
  2. Optionally delete the new modules, `BeastData324` and `Beast324Assets`. They are inert once the streaming list is reverted. Never delete them while the streaming row still lists them.

## 9. The harness `BeastUltPreview324` (+ `QA324`, `ActorsShim324`)

**`ActorsShim324`** is `ActorsShim323` byte-for-byte except its header comment ("324 harness only"). The pose maths are identical, which matters for the mace: the shim keeps the `MaceGrip135F` edge, as `CinematicActors104` does.

**`BeastUltPreview324`** = `SpiderUltPreview323` with these changes:

| Item | Change |
|---|---|
| `MODS` | `BeastChoreography324`, `BeastStage324`, `BeastFX324`, `BeastDirector324`, `VFXTextures181`, `CinematicMath101`, `CinemaAudio264`, `CinemaCues264`, `LocoPack322`, `HitPack323`, `TacPack323`, `MovePack323` (no `SpiderWebs316`, no `SpiderClips316`) |
| `BORROW` | `BeastData324`, `Beast324Assets` (from `SS.OnDemand310`, `Archivable = false` clones) |
| config stub | `return { ForHero = function() return { Duration = 18.0, AuthoredDuration = 18.0, DamageAt = 9.30, ImpactAt = 9.30, Name = 'WORTHY ADVERSARY' } end }`; `config = "real"` clones the live module |
| caster source | a `StarterCharacter` clone, attribute `Hero = "BattleBeast"`, a Model `HeroCostume`, then `require(SSS.Wardrobe134B:Clone()).Apply(sp, costume, "BattleBeast")`, then `sp:ScaleTo(o.casterScale or 1.12)`, then the mace seat: the 20-line `seatMace` formula of `Pack135F` (§0.1 F6), copied into the harness because requiring `Pack135F` pulls `Kit135` and the runtime (`o.mace = false` skips it, which is the mace-missing test) |
| target source | as 323 (`targetScale`), plus `o.targetHero` to set a Hero attribute (Thragg 1.08) |
| payload | `hero = "BattleBeast"`, `duration = 18.0`, `impactAt = 9.30`, `seed = 324` |
| `ctx` | `ctx.duration = 18.0`; `ctx.train` removed; `ctx.arena = C.Arena`; `ctx.rate = C.Rate`; `ctx.frame` returns `{ sp, tg, cam, fov, shot, arena = C.Arena, ruins = C.O, mace = C.MaceCF(τ) }` |
| teardown | no web steps; name patterns `^BeastStage324_QA`, `^BeastActors324_QA`, `^BeastFX324_QA`, `^BeastFallback324_QA`, Lighting `324$`; clears `_G.QAPlayer188` |
| `specPlants` | plants' default space `"arena"`; cut out declared slides and `C.Steps` (unchanged) |
| `accExemptFn` | marks from `spec.events` (land1, land2, crash, launch) and `spec.impulses` instead of 323's literals |
| `lease` | `CameraLease324` |
| `interrupt` defaults | 1.0, 6.5 (inside the slow ramp), 8.99, 9.31, 13.0 (brief QA-LIF-03) |
| new commands | `tau {t…}` prints `C.Tau`/`C.Rate` for authoring; `mace {t…}` prints `C.MaceCF` and the double's mace CFrame (equal within 1e-4); `fallback {missing = "data"}` runs the minimal fallback (§5.7) |
| gate attributes | `BeastQA324`, `BeastQA324FX` |

**`QA324`** = `QA323` with these changes:
- `Q.CONTACTS` is generated from `spec.contacts` (K-05: Battle Beast's Left Arm against the foe's Right Arm; K-06: his Right Arm against the foe's Torso; tolerance ±0.2; holds 3 / 4);
- the support space test reads `"arena"`;
- the web census is removed;
- the lease attribute is `CameraLease324`.

C8 adds the new probes there (QA-ANI-19 per-τ-frame angles and zero motion in holds, QA-CAM-10 splash frame, QA-VFX-07 hue, QA-FPS-02 dτ/dt = `C.Rate`).

Rules unchanged from 323: one atomic `execute_luau` per session (setup → commands → teardown, teardown even after a failure), clones only, no connections, no game-wide `GetDescendants`, JSON result with the summary first.

## 10. Performance plan

| Item | Budget (brief §9.8) | Expectation and how measured |
|---|---|---|
| Composer per frame (Tau, both actors, camera) | ≤ 0.25 ms average | 323 measured 0.065–0.076 ms with a heavier spec and a train. Same method: harness `run` at 60 Hz, 1,081 frames, `os.clock` per call, average, p95, max |
| Director per frame (incl. 2× `Pose`, mace write, FX, props, UI) | ≤ 0.6 ms average, ≤ 1.5 ms worst | MicroProfiler label `BeastDirector324`. Props: one `BulkMoveTo` of ≤ 40 parts (≤ 0.05 ms) |
| `new()` | ≤ 60 ms | Spec load is smaller than 323's 23–42 ms (18 s, two actors, no webs); bind ≤ 20 ms at s = 1 (two contacts in the shift solve, not seven); stage clone of 137 + ≤ 40 parts ≤ 8 ms; `CinematicActors104.new` ×2 (workspace overlay scan; reported, never edited) |
| Particles | ≤ 600 live | estimated from emit counts × lifetimes (C8 method); C4 budgets |
| Lights | ≤ 3, brightness ≤ 2 | two actor lights + one FX light; validator rule 14 + runtime count |
| Local parts | — | ruins 107 + props ≤ 40 + backstop 4. The 49 Ground tiles and 24 Cliffs are large single meshes with CastShadow off (far ones) |
| Streaming | — | `Beast324Assets` (137 MeshParts) plus `BattleBeast281Assets` (168, still listed) replicate once per server that has a Battle Beast (Q5) |
| Mesh fetch | readiness ≤ 1.00 s | 137 unique MeshIds; preload at module load for Battle Beast clients and at `new()` for the target; hold-cap hits are counted in the evidence pack |
| Low / ReducedFlashes | halve particles, drop the FX light | 323 tiers (FIT, MIN1, `lowTier = "drop"`); props with `lowTier = "drop"` stay hidden |

**Risks and decision rules.**
1. The `CinematicActors104.new` workspace scan, as in 323: measure, report if > 25 ms, never edit.
2. The TimeScale writes during the two ramps (0.45 s of real t) touch every `timeScaled` emitter each frame. If the director average exceeds 0.6 ms there, quantise the written value to 0.02 steps (a one-line change in `FX:Update`).
3. The bind cost at non-default target scales (323 pass 3: 30–52 ms). If `new()` exceeds 60 ms, cache the solved shifts per scale bucket (0.1 steps).

## 11. Staging folder, manifest and Phase C install order

### 11.1 Layout (Phase C authoring by the lead; not created by this chapter)

```
RobloxGames/Pending324/beast324/
  manifest.json
  src/
    BeastChoreography324.lua  BeastStage324.lua  BeastFX324.lua  BeastDirector324.lua
    BeastUltPreview324.lua  QA324.lua  ActorsShim324.lua
    data/  BeastData324.lua  poses.lua  beast.lua  target.lua  camera.lua  fx.lua  _editlog.txt
    edits/ UltimateConfig101.lua  UltimateClient101.lua  CinemaCues264.lua  AssetStreaming310.lua  Cutscenes324.lua
    blk_C1_camera.lua  blk_C2_poses.lua  blk_C2_beast.lua  blk_C3_target.lua  blk_C4_fx.lua  blk_C5_cues.lua
  tools/
    gen_data.py        (the 323 tool's pattern: chapter blocks + 05 edits -> data/, exact-hit edits, edit log)
    ratemap_check.py   (the §2.3 closed form with asserts; also prints the §6.4 table)
    build_assets.lua   (the §7.2 copy, one Edit call)
    apply_beast324.lua (installer from su323anim/tools/apply_template.lua: refuses a base hash mismatch, loadstring check)
```

`edits/` holds full **after** sources. `Cutscenes324.lua` is written only after Phase C's read (§8.5). Lint every file offline with `selene` and `stylua` (`su323anim/lint/selene.toml`). Disk copies of before and after go to `RobloxGames/StudioBackups324v/` (the `receive.py` pattern).

### 11.2 `manifest.json`

One entry per created or edited script, plus the protected list and the asset counts. It is built by `su323anim/tools/stage.py` (bytes and FNV-1a 32 computed on the UTF-8 file, LF line endings).

```json
{
  "package": "beast324", "update": "324v", "base": "Studio live (expected = Pending323 staged); recovery save 2026-10-22 2145 for the protected list",
  "files": [
    { "target": "ReplicatedStorage.SpiderCombat.BeastChoreography324", "class": "ModuleScript", "src": "src/BeastChoreography324.lua",
      "newLen": 0, "newFnv": "", "baseLen": null, "baseFnv": null, "backup": null },
    { "target": "ServerStorage.OnDemand310.BeastData324", "class": "ModuleScript", "src": "src/data/BeastData324.lua", "children": ["poses", "beast", "target", "camera", "fx"] },
    { "target": "ReplicatedStorage.SpiderCombat.UltimateConfig101", "class": "ModuleScript", "src": "src/edits/UltimateConfig101.lua",
      "newLen": 38689, "newFnv": "e6bbf448", "baseLen": 37290, "baseFnv": "12e0b612", "backup": "ServerStorage.UltimateBackups.UltimateConfig101_pre324v" },
    { "target": "StarterPlayer.StarterPlayerScripts.UltimateClient101", "class": "LocalScript", "src": "src/edits/UltimateClient101.lua",
      "newLen": 66080, "newFnv": "8422227a", "baseLen": 65972, "baseFnv": "72401280", "backup": "ServerStorage.UltimateBackups.UltimateClient101_pre324v", "backupDisabled": true },
    { "target": "ReplicatedStorage.SpiderCombat.AssetStreaming310", "class": "ModuleScript", "src": "src/edits/AssetStreaming310.lua",
      "newLen": 6224, "newFnv": "44ec1ff5", "baseLen": 6178, "baseFnv": "9ea30208", "backup": "ServerStorage.UltimateBackups.AssetStreaming310_pre324v" },
    { "target": "ReplicatedStorage.SpiderCombat.CinemaCues264", "class": "ModuleScript", "src": "src/edits/CinemaCues264.lua",
      "newLen": 0, "newFnv": "", "baseLen": 98330, "baseFnv": "dc18dc21", "backup": "ServerStorage.UltimateBackups.CinemaCues264_pre324v" }
  ],
  "protected": [
    { "target": "ServerScriptService.UltimateService101", "len": 19415, "fnv": "4ca129e9" },
    { "target": "ReplicatedStorage.SpiderCombat.SpiderChoreography323", "len": 99607, "fnv": "532361ae" }
  ],
  "assets": { "Beast324Assets": { "parts": 137, "Ruins": 107, "Props": 30 }, "BattleBeast281Assets": { "parts": 168 } }
}
```

`0` and `""` are filled by the staging tool.

### 11.3 Base and protected fingerprints (bytes / FNV-1a)

| Module | Bytes | FNV | Source |
|---|---|---|---|
| `UltimateConfig101` (edit base) | 37,290 | 12e0b612 | staged 323 = installed (323 build log) |
| `UltimateClient101` (edit base) | 65,972 | 72401280 | same |
| `CinemaCues264` (edit base) | 98,330 | dc18dc21 | same |
| `AssetStreaming310` (edit base) | 6,178 | 9ea30208 | same |
| `UltimateService101` (protected) | 19,415 | 4ca129e9 | recovery save |
| `CinematicActors104` | 12,176 | 7347a51e | recovery save |
| `CinemaAudio264` | 7,216 | de4dabea | recovery save |
| `CinematicMath101` | 2,391 | fc17d3e7 | recovery save |
| `CinemaPost132` | 4,445 | 0f1207e4 | recovery save |
| `Wardrobe134B` | 12,310 | bc6abf43 | recovery save |
| `Pack135F` | 39,187 | 0f6fba8f | recovery save (the 324 kit passes may have changed it: record, do not edit) |
| `AssetStreaming310Server` | 1,976 | 1abfe69e | recovery save |
| `SpiderChoreography323` | 99,607 | 532361ae | installed (pass 3) |
| `SpiderStage323` / `SpiderFX323U` / `SpiderDirector323` | 12,796 / 35,581 / 22,861 | 9f57b9ab / 7470082d / b253fa42 | installed |
| `SpiderUltPreview323` / `QA323` / `ActorsShim323` | 20,976 / 12,586 / 3,119 | 57e0266a / 182cd4a9 / be9a9219 | installed |

`Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323` and the Batman files are fingerprinted live in step 0 (several changed after the save) and compared after the build.

### 11.4 Phase C install order

Each step ends with its check. Never start or stop Play; at most two Studio agents; no calls while Studio is in Play.

1. **Step 0, read-only (one call):**
   - the §11.3 hashes;
   - `Config.Heroes.BattleBeast` absent, `V132N.BattleBeast` absent, `LEGACY.BattleBeast` absent;
   - `BattleBeast281Assets` 107 / 61;
   - no `*324` Beast instances and no `_pre324v` backups;
   - `Cutscenes324` read (§8.5);
   - the live `HeroVO_BattleBeast_*` and Thragg attributes (for C5);
   - a Battle Beast double built in a harness session: `HeroCostume` mace with `MaceGrip135F` and `MaceHead135F`, `GetScale()` 1.12, mace Size about 2.93 × 3.83 × 1.37.

   Any mismatch: merge by hand, log it, and re-run the C7 self-checks.
2. **Backups** `_pre324v` of the five scripts; disk copies before.
3. **Assets** (§7.2) into OnDemand310. They are not yet streamed, so nothing in play changes.
4. **G1:**
   - the sun: choose ClockTime/latitude for `GetSunDirection()` within 5° of A (−0.891, 0.454, −0.023);
   - sB and the mace geometry from the double;
   - clearance checks on clones (C1/C3);
   - write the values into `consts`/`lighting` and the build log.
5. **Composer + validator + harness** (`BeastChoreography324`, `SS.BeastUltPreview324` with `QA324` and `ActorsShim324`). Checkpoint:
   - the validator self-test (§2.11);
   - `tau` command equals §6.4 within 1e-4;
   - QA-FPS-02 (dτ/dt = rate, 0 in holds) on 30/60/144 Hz and irregular patterns.
6. **Stage + camera-only pass** with mannequins (geography and screen direction before any animation, brief §9.9).
7. **Bodies:** B3–B6 with effects off, then B1–B2, then B7–B9; the mace plant and release (`mace` command); then the scales 0.8–2.0 (C3).
8. **FX** (`BeastFX324`, props), light and grade; then **audio** (`CinemaCues264.Q.Beast324`, edit §8.3).
9. **Director** (`BeastDirector324`) with the minimal fallback; full lifecycle probes.
10. **Streaming edit** (§8.4), only now that `Beast324Assets` and `BeastData324` both exist.
11. **Client line** (§8.2). It is harmless before the config: no profile means no `Start`, and the prefetch only requires the never-failing director top level.
12. **Config block** (§8.1). The T becomes live from here.
13. **Cutscenes324** (§8.5).
14. **Full QA** (C8), the evidence pack, the owner's Play checklist, then the build log and the report ending with "Press Ctrl+S, then Publish."

## Conflicts and open questions for the lead

1. **Q1, Battle Beast's scale.** Brief §9.6 assumes sB ≈ 1.5 (7.5 studs). The place gives **1.12** (Catalog135F, applied by ExpansionCombat089), so he is 5.6 studs tall against Thragg's 1.08. *Default:* `consts.sB = 1.12`. C2/C3 author for it, and K-05/K-06 geometry (reach, fist heights at K) uses 1.12. G1 confirms on the double.
2. **Q2, the 281 sky.** Brief §3.5 starts from the 281 two-moon sky, but it was never uploaded (no Sky instance in the place). *Default:* `BeastSky324` with stock textures, CelestialBodiesShown false, the warm 281 sunset Atmosphere and FX-SUN (C4). No upload.
3. **Q3, events in real t.** 323 stored events in τ. *Default:* 324 stores them in real t (brief §8.3 is real; audio and cuts consume real) and exposes `C.EventsTau` for body-side use.
4. **Q4, the camera clock.** 323 clamped τ into real shot bounds, which would freeze every shot after 8.75 in 324. *Default:* §2.6: tau shots are keyed in τ within [Tau(t0), Tau(t1)], real shots in t, and actors are always sampled on τ.
5. **Q5, double streaming.** The brief says `Folders.BattleBeast` *gains* `Beast324Assets`, so both the unused 281 folder (168 parts) and the 324 copy (137) stream. *Default:* append, per the brief. *Question:* after the owner accepts 324, may the row drop `BattleBeast281Assets`? Nothing reads it; `Q.BattleBeast281` is audio only.
6. **Q6, the kill switch with no prior profile.** "Exactly as before" means Battle Beast has no T (charge saved). *Default:* as §8.6. If Phase C finds a profile, use the conditional client line (§8.2).
7. **Q7, hiding held weapons.** Brief §9.2 "dress (hide held weapons…)" versus §3.3 "costume kept" and the 323 rule "never hide props". *Default:* nothing is hidden on either double. Battle Beast's mace follows the mace logic, and it is hidden only in the fallback mode.
8. **Q8, the cracked column.** The set's columns are merged meshes (Columns_01 alone spans 36 × 96 studs), so no set column can crack on its own. *Default:* FX-PILLAR is the separate `BB281_PillarCrack` prop at R (0, 0, 31) = A (17.2, 25.8), swapping intact to cracked (C4 picks the frame).
9. **Q9, particle TimeScale.** *Default:* `clamp(C.Rate(t), 0.05, 1)`, so particles and props share the body clock. A `timeScale` list (real t) from C4 overrides it.
10. **Q10, land1 at 1.43** is off the 60 fps grid (frame 85.8). *Default:* 1.4333 (frame 86), inside F±0.08. Every chapter uses that frame.

## Reference receipts

No film or game idea is borrowed here; the sources are code, data and vault text.

| Source | Review mode | Taken | Not taken / limitation |
|---|---|---|---|
| `Pending323/spider323/src/*` (composer, stage, FX, director, harness, QA, shim, data, four game scripts) | offline read, full | every module structure, the line numbers of the diff list, the τ map and train integrator (replaced), the scale solver, the camera evaluator (its clock defect), the flash latch, the end-cover flush, the asset `_place` convention, the harness atomic-session pattern | 323 values (times, positions) |
| 323 C7, 05 Build sheet, 06 Build log | text, full | the C7 structure; the pass-2/3 lessons (squad, tuck, foot lock, strike corrections, the guard rules, the lease-lost spike, the scale cap 2.65, no held-open captures); the base fingerprints | — |
| `UltimateService101` (recovery save) | offline read, full | refusal without a profile; startedAt + 0.25; HOLD310 / RETURN310 = 1; damage per Heartbeat; finish | no server run |
| `UltimateConfig101`, `UltimateClient101` (save and staged) | offline read | no Battle Beast entry; `ForHero`; the V132N format and its anchor line; the Mogo fall-through; `need()` caching; the prefetch | — |
| `CinematicActors104` | offline read, full | joint edges (Motor6D / Weld / WeldConstraint), static C0·C1⁻¹ when no pose key, `REPLACED310` (no Battle Beast row), Pose order | runtime cost unmeasured |
| `Wardrobe134B`, `Pack135F.seatMace`, `patch324h_bb.py`, `patch324s_bb.py` | offline read | the mace in `HeroCostume`, fit ratio 0.635, `MaceGrip135F` C0/C1, `MaceHead135F`, A.MACE324 calibration | the live 324 kit state after the save |
| `Catalog135F`, `Catalog135C`, `ExpansionCombat089` | offline read | scales Battle Beast 1.12, Thragg 1.08, `ScaleTo` on equip | — |
| `ServerStorage.OnDemand310.BattleBeast281Assets` | offline tree dump | groups, counts, sizes, Offsets, Roles, MeshIds, TextureIDs, no Sky | appearance not seen |
| `Blender/BattleBeast281/out/*_manifest.json`, `game/BeastStage281.lua`, `CONTRACT.md` | offline read | role materials and colours, CastShadow rules, sunset lighting, the backstop, the NOSKY haze, prop frames (slab rest/lifted, crater appear, pillar variants), key set positions | its animation and camera (failed QA, not reused) |
| `CinemaAudio264`, `CinemaCues264` | offline read | `Attach` contract (`C.Events`, `Subtitles`, `Duration`), HUSH 0.12, LATE 0.25, the `return Q` anchor | audio not heard |
| `AssetStreaming310` (+ server) | offline read | `has()` needs every folder; Data322 lazy merge; load on equip | — |
| `VoiceLines214`, `RS.SpiderCombat` attributes | offline read | five `HeroVO_BattleBeast_*` ids and texts (for C5) | batch 5 not in the save |

## Ledger adoptions

To be filled in the reconciliation pass (01 §2): every ledger entry whose "how it applies" line names C7, marked adopted (and where) or rejected (and why).
