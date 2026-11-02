---
title: "Spider-Man Ultimate 323 — 03 Current cutscene teardown"
tags: [spider-man, ultimate, cutscene, teardown, update-323]
date: 2026-10-22
status: phase-a-analysis
implementation: false
---

# 03 Current cutscene teardown (v319 + 320, "WEB OF MANHATTAN")

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) · [02 Note ledger plan](02%20Note%20ledger%20plan.md) · [Hero record](../Spider-Man.md) · [Ultimates system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)

## 0. Scope and method

This note records what the Spider-Man T ultimate does **today**, module by module, and why it reads as "terrible". It was produced in Phase A by reading the live place in Roblox Studio (Edit mode, place 123183928199368, studio id `4e4f6650-014e-46cd-ae02-1ac15fe40c69`) and the vault.

- **Read-only.** No script, instance, attribute or setting was changed. Nothing was saved or published. Play mode was never started. Every query was scoped to a named folder or module (no game-wide `GetDescendants`).
- **What was measured.** The numbers in section 4 were computed in Studio by decoding the live data module `ServerStorage.OnDemand310.SpiderData319` (a `Clone()` was required so the live module cache was untouched) with exactly the same conversion the runtime uses (`CFrame.Angles` per row, `CFrame:Lerp` between rows).
- **Studio closed mid-task.** After these reads, the owner's account received a one-day ban and Studio closed the place. No Studio call was made after that. The facts in this note were then re-verified **offline** from the recovery save `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` with the pure-Python reader `%LOCALAPPDATA%\Temp\su323anim\tools\rbxl.py`: the same module sizes (UltimateService101 19,415 B, UltimateConfig101 36,281 B, SpiderDirector319 16,095 B, SpiderChoreography319 5,139 B, SpiderStage319 9,839 B, SpiderFX319U 15,588 B, CinematicActors104 12,176 B, SpiderWebs316 24,275 B, CinemaCues264 82,137 B, SpiderData319 3,183 B), the same 319 config block, the same `V132N.SpiderMan` chain, the same 13 cuts and contact 16.3, the same warp, light-decay and wind code, 89 city MeshParts, and the monorail meshes the master brief reuses. No `Spider323Assets`, `*323` Spider modules or `_pre323s` backups exist yet. Phase B and C must read the game the same way (offline) until Studio is available again.
- **What was not done.** The cutscene was **not** watched in Studio or in Play. Earlier agents reported that Studio's 3D viewport renders dark, and the only visuals of v319 are the Blender previs strips in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/` (inspected for this note). The owner's verdict ("terrible") is the only Play evidence. Statements about how things look on screen are therefore inferences from data, code and previs, and are labelled as such.

## 1. The live lifecycle, end to end

### 1.1 Activation (client → server)

- `StarterPlayerScripts.UltimateClient101.activate()` fires `ReplicatedStorage.SpiderCombat.Ultimate101:FireServer("Activate", {origin = ray.Origin, direction = ray.Direction})`, where the ray is the camera's viewport-centre ray. Key: `Keybinds310` "Ultimate" (T), gamepad DPadRight, the on-screen button.
- Client-side guards: alive, not in lobby, no hero menu, not spectating, not already `Cinematic101Active`, 0.7 s debounce, and `UltimateTestAccess101 or UltimateReady`.

### 1.2 Server contract (`ServerScriptService.UltimateService101`, 300 lines)

This is the contract the new cutscene must keep. Nothing in it is Spider-Man specific.

| Step | Behaviour (as read) |
|---|---|
| Rate limit | One `Activate` per 0.35 s per player. |
| Eligibility | `playing(p)` (InMatch, alive, not in lobby, MapReady, RoundPhase "Round" or testing) or the 321 tutorial path; not in a duel; charge ready unless testing; caster not `disabled()` (BusyUntil, StunnedUntil, KnockdownUntil, PulledUntil, CinematicUntil, move flags, anchored), not blocking, no ForceField. |
| Aim validation | `aim.origin` within 18 studs of the caster root; direction length 0.9–1.1; no cover between root and origin. |
| Target | `CombatAssist088.Acquire(c, origin, dir, profile.Range=60, AimDegrees=10, MaxAimOffset=5)`; target alive, not disabled; a player target must be `playing`. |
| Staging | Only if `profile.Staging` (SpiderMan has `Staging = nil` since 317). |
| Start | `startedAt = server now + 0.25`. Both actors are frozen (`freeze`): anchored, WalkSpeed 0, JumpPower 0, AutoRotate off, `CinematicUntil = BusyUntil = start + Duration + 0.5`, network owner = server, an invisible `ForceField` named `UltimateProtection101`. `workspace.CinematicUntil101` is set. Charge is spent. `FireAllClients("Start", {id, hero, caster, target, origin, targetPosition, startedAt, duration, impactAt, seed, anchor})`. |
| Every Heartbeat (`stepScene`) | Ends the scene if a participant leaves, changes character, the arena changes (MapGeneration / MapReady), or someone dies before damage. **HOLD310:** from elapsed 0 until `Duration − 1` both real bodies are parked at `(12000, 4000, 40000)` (+14 studs per actor) — SpiderMan is not in `SPECTATED310`. |
| ImpactAt | `CityDestruction.Blast(targetPosition, DestructionRadius, DestructionDamage)` once. |
| DamageAt | The victim's ForceField is removed, `Combat.Hit(caster, target, Damage=100, false, "Ultimate101")`, the ForceField is re-added if the victim lives, then **splash** `SplashDamage` to every other valid enemy within `SplashRadius` of the original `targetPosition` (line of sight checked). |
| Duration | `finish("Complete")`: every frozen actor is restored to its original frame, walk/jump/rotate/ownership restored; **if the hit landed**, the victim gets `KnockdownUntil = now + Config.KnockdownDuration`, `CombatPose = "Knockdown"`, `PlatformStand = true` and a push of `origin.LookVector*14 + up*5`; then `FireAllClients("Stop", {id, reason})`. |
| Abort | Any `finish(reason ≠ "Complete")` refunds the charge if damage has not been committed. |

### 1.3 Timing profile (`ReplicatedStorage.SpiderCombat.UltimateConfig101`)

`Config.Heroes.SpiderMan` is built in layers; the **last block wins**:

1. v197 entry: 32 s, ImpactAt = DamageAt = 22.70, Range 60, AimDegrees 10, MaxAimOffset 5, Damage 100, SplashDamage 30, SplashRadius 12, DestructionRadius 10, DestructionDamage 100, in-arena `Staging` box.
2. v255 `retime("SpiderMan", 40, 33.4)`.
3. 316 block: 32 s, 23.1, `Staging = nil`.
4. **319 block (effective today): Name "WEB OF MANHATTAN", AuthoredDuration = Duration = 26, ImpactAt = DamageAt = 16.3, Staging = nil, `RealToAuthored`/`AuthoredToReal` = clamp(t, 0, 26).**

So today: 26.0 s, damage and city blast at 16.3 s, real bodies away from 0 to 25.0 s, back at 25.0 s, Stop at 26.0 s.

### 1.4 Client routing (`StarterPlayerScripts.UltimateClient101`, 1,153 lines)

- `V132N.SpiderMan = {"SpiderDirector319", "SpiderDirector316", "SpiderDirector255", "SpiderDirector197"}` — the first module that `require`s wins. Directors are lazy-loaded (322h) the first time the hero is seen in the server.
- `start(payload)`: validates the payload, waits up to 3 s for `AssetStreaming310.has("SpiderMan")`, calls `stop("replaced")` on any older scene, calls `CinematicActors104.SetCutscene310(caster, hero)`, then `director.new(payload)`; participants also get `CinemaPost132.Begin(hero)`.
- Render loop: `RunService:BindToRenderStep("UltimateDirector101", Camera + 20)` calls `director:Update(profile.RealToAuthored(GameClock150.Now() − startedAt), dt)` every rendered frame. It stops on `Stop`, on completion, if either original character instance disappears ("actor removed"), on `CharacterRemoving` ("respawn"), and on any render error.
- **There is no skip.** The scene is interruptible only by the server's `Stop` or by the client-side failure paths above.

### 1.5 The Spider-Man modules (all present, newest = 319)

| Module | Where | Size | Role today |
|---|---|---|---|
| `SpiderDirector319` | RS.SpiderCombat | 16.1 KB, 252 lines | Participant director: camera, UI, grade, flash, DOF, subtitles, black hold, restore, watchdog. |
| `SpiderChoreography319` | RS.SpiderCombat | 5.1 KB, 101 lines | Plays the baked rows; `C.Warp` time map; `C.Beats` (trauma, impact frame, speed). |
| `SpiderData319` (+12 row modules) | SS.OnDemand310 | 3.2 KB + ~270 KB | 780 frames at 30 fps: caster, target, camera rows; events; web schedule; meta points. Generated by Blender (`Blender/Spider316/ult/anim/sp_anim319.py`). |
| `SpiderStage319` | RS.SpiderCombat | 9.8 KB, 165 lines | The v255 NYC canyon (`Spider255Assets.City`, 89 MeshParts) placed at `CFrame(90000, 1600, −90000)`, blue-hour lighting + sky cubemap, readiness gate, fallback slabs, hides other players. |
| `SpiderFX319U` | RS.SpiderCombat | 15.6 KB, 263 lines | Webs through `SpiderWebs316`, hit layers, smear trails, wind streaks, billboard crash, the 320 pin web. |
| `CinemaCues264.Q.Spider319` | RS.SpiderCombat | (row in an 82 KB table) | Sound135 cue rows, two beds, hush at contact, three owner voice lines. |
| `SpiderUltPreview319` | ServerStorage | 6.8 KB | Edit-mode harness: dressed doubles, stepped clock, `W.manual` webs, teardown. |
| Older fallbacks | RS / SS | — | `SpiderDirector316/255/197`, `SpiderChoreography316/255/197`, `SpiderStage316/255`, `SpiderFX316U/255/197/122`, `SpiderData316`, `Spider255Data`, `SpiderData197`, previews 316. |

## 2. Module-by-module behaviour and problems

### 2.1 `SpiderDirector319`

**Does:** only participants (caster and target) see anything. On `new`: saves camera CFrame, focus, FOV, type, subject, mouse behaviour and icon; sets `Cinematic101Active`; builds the stage; clones both characters with `CinematicActors104.new`; hides the classic head under Spider-Man's mask; adds a warm PointLight on Spider-Man (brightness 0.7) and a cool rim on the target (1.0); hides CoreGui (chat, player list, backpack, health, emotes) and every other ScreenGui; creates a vignette, a warm flash frame, letterbox bars (10 % of the viewport each), a subtitle label (Montserrat SemiBold, white, `ExactType224`), a fade frame, and its own `ColorCorrection`, `Bloom` (threshold 1.25) and `DepthOfField`; disables the other Lighting post effects. Attaches `CinemaAudio264`. A watchdog destroys the director at `END + 4` s.

**Each frame:** `R = C.Warp(t)`; poses both doubles from rows; camera = `stage:Frame(set) * CFrame.lookAt(loc, aim) * roll`; trauma shake (respects `CameraShake`); FOV punches at the zip kick, slam and damage kick; warm 2-frame flash (or a vignette pulse with `ReducedFlashes`/`HitFlash` off); DOF on two close-ups; subtitles only while a recorded line plays; fade at `COVER = Duration − 0.5`; **black hold until `Stage:Ready()` and the mesh preload are done, up to 3 s**.

**Problems:**
1. **The black hold eats the opening.** The clock keeps running while the screen is held black (`self.fade` stays opaque until `Stage:Ready()`), so on a cold client the perch shot (0–2.2 s) and the "what he sees" shot (2.2–3.0 s) can be entirely black. The owner's first impression may literally be up to three seconds of black with a voice line over it ("Got a plan. Mostly." plays at 0.2 s).
2. **No ownership token.** Restoration writes the saved camera unconditionally. It is safe today only because `UltimateClient101` destroys the old director before the new one starts.
3. Hides *every* other ScreenGui including ones added during the scene (correct for HUD, but it is a blanket rule worth keeping deliberate).

### 2.2 `SpiderChoreography319` and `SpiderData319`

**Data format:** per frame (30 fps, 780 frames) `{set, x, y, z, rx, ry, rz, RootJoint xyz, Neck xyz, Right Shoulder xyz, Left Shoulder xyz, Right Hip xyz, Left Hip xyz, vis}` with **Euler degrees** (some unwrapped beyond 360°, e.g. Right Shoulder X = 552°), converted every frame with `CFrame.Angles` and blended with `CFrame:Lerp`. Camera rows `{set, px, py, pz, ax, ay, az, vfov, roll}`. `events.cuts` lists 13 hard cuts; `events.hits` 7 landed blows; `webs` 13 entries; `meta` named points.

**Time map (`C.Warp`):** every landed blow before the damage kick gets a 2-frame hold followed by a **catch-up at 1.36× speed for 0.18 s**; the damage kick gets a 3-frame hold, 0.3 s of 1/3-speed slow motion, then **a catch-up at 1.2× for 1 s**. Bodies, camera and FX share the warped clock; audio stays on the real clock.

**Problems:**
1. **Euler rows produce single-frame flips** (measured in section 4). The source bake stored unwrapped Euler angles and the importer re-composes them with a different decomposition; where the bake crossed a wrap or near-gimbal configuration the runtime pose jumps by up to 179° between consecutive frames.
2. **Cut bleed.** Cuts are declared at half-frame times (4.55, 5.55, 6.75, 9.95, 12.55 s = frame 136.5, 166.5 …). `rows()` only suppresses interpolation *into* the declared cut frame, but the Blender camera switched one frame earlier, so the runtime interpolates across the shot change for one frame: the camera whips 55–62 studs and up to 125° in 33 ms at 4.53, 5.53 and 6.73 s, and the FOV jumps at 9.93 and 12.53 s.
3. **Catch-up speed-ups after every hit** rush the follow-through, the part of a strike that sells weight — the opposite of the owner's "anticipation and settle time" rule.
4. **30 fps rows** under fast motion (139 studs/s swings, 360° spins) leave interpolation doing the work between frames that are far apart.

### 2.3 `SpiderStage319`

**Does:** clones the 24 groups of `Spider255Assets.City` (89 MeshParts; the avenue runs along Z, street at y = 0, facades at |x| ≈ 18, hero blocks for |z| ≤ 400, low-detail "Fill" facades beyond) at `CFrame(90000, 1600, −90000)`; re-scans every 0.5 s for groups that `AssetStreaming310` delivers late and removes the fallback slabs when complete; saves and overrides Lighting (ClockTime 17.7, latitude 41, Brightness 2.2, blue-hour ambients, ExposureCompensation 0.2) and parks the map's Atmosphere/Sky/Clouds; adds the uploaded blue-hour sky cubemap and an Atmosphere; emits non-mesh city-light bokeh; hides other players locally; `Ready()` is true only when the city is complete and every mesh's `ContentProvider:GetAssetFetchStatus` is no longer Loading/None.

**Problems:** blue hour flattens the red/blue suit against cool facades (the director adds PointLights to compensate); the set is excellent for vertical scale but the shots rarely use its street or landmarks to explain geography (see 3 and 5).

### 2.4 `SpiderFX319U`

**Does:** plays the web schedule from data through `SpiderWebs316` (fire → stick → tension → snap/release; swing, zip, whip, yank, shot, hang kinds), the 320 billboard pin (six strands from the target's limbs to the board + a cocoon), hit layers (warm flare, smoke dots, shock ring, spark streaks, a warm PointLight on the three big hits), dust on landings, smear trails on kicks and air tricks, wind streaks by speed, a spark-and-dust burst when the target hits the billboard.

**Problems (code defects, not taste):**
1. **Frame-rate-dependent light decay.** `self.light.Brightness -= 2 * (1/30) / .3` per `Update` call: the "0.3 s" fade lasts 0.3 s only at 30 fps; 0.15 s at 60 fps; about 0.06 s at 144 fps.
2. **Wind streaks never appear on high-refresh screens.** Speed is computed as `displacement_per_update * 30`; at 60 fps a 100 studs/s swing reads as 50, and the `−35` threshold kills the streaks almost entirely at 144 fps.
3. Hit detection uses "crossed this frame within 0.25 s", which is fine, but it runs on the *warped* clock while audio runs on the real clock, so sound and sparks drift apart during catch-ups.

### 2.5 Shared modules the cutscene depends on

- **`CinematicActors104`** clones a live character into an anchored local double (scripts, Animator, overlays removed; joints disabled) and poses it every frame: `root.CFrame = rootCF`, then each Motor6D edge is solved as `Part1 = Part0 * C0 * (C0rot⁻¹ * pose[name] * C0rot) * C1⁻¹`. It hides the real character's parts and overlays while the double exists. **Start-up cost:** `A.new` scans `workspace:GetDescendants()` once per actor to hide external Highlights/BillboardGuis — two full workspace scans on the client at the first frame of every cutscene (the place has about 145,000–165,000 instances in Studio). Not measured on a client; a possible start hitch.
- **`SpiderWebs316`** (the elastic web system, shared with the kit): `W.fire{from,to,width,color,splat,normal,slack,travel,tag}` → handle with `:tension(k)`, `:yank(p)`, `:snap()`, `:cut()`, `:release(t)`, `:retarget(spec)`; `W.net`, `W.cocoon`, `W.splat`, `W.wrist(char, side)`, `W.colorFor(char)` (symbiote = black, Noir = warm grey), `W.surface`, `W.clear`, `W.Step`, `W.manual`/`W.clock` for previews; a 16-line cap; opaque off-white `#F2F2EE` strand texture `80963139231692` (317); Low/ReducedFlashes halve segments.
- **`CinemaAudio264`** wraps the director's `Update/Destroy`; one-shots fire when their event time is crossed (never replayed if more than 0.25 s late), beds are owned loops, a hush drops beds 0.12 s before the named event, voice lines come from `RS.SpiderCombat` attributes and add matching subtitles, effects dip to 0.7 while a line plays. **`CinemaCues264.Q.Spider319`** uses Sound135 bank ids only and the owner's lines `SpiderVO_DLG02/03/05`.
- **`AssetStreaming310`** moves `ServerStorage.OnDemand310.Spider255Assets` (and the data modules `SpiderData319/316`, `Spider255Data`, `SpiderData197`) into `RS.SpiderCombat` when any combatant equips Spider-Man; clients `await`/`has`.
- **`CinemaPost132`** adds the house vignette/sun rays for participants.

### 2.6 The pose pipeline (RosterMotion, BlenderMotion174, CityDirectionalAnimation, Anim323)

The cutscene does **not** use the gameplay pose pipeline: `CityDirectionalAnimation` and `Anim323` explicitly stand down for bodies with `CinematicUntil`, and the doubles are unregistered clones without an Animator. The cutscene bodies come only from the Blender-baked rows.

What the pipeline offers (all in the same pose convention as `CinematicActors104`, so it can feed the doubles directly — see the master brief, section 6.2):

| Library | Clips relevant to Spider-Man's T |
|---|---|
| `SpiderClips316` (via `SpiderMotion316`) | Idle 3.2 s loop, M1 jab, M2 cross, M3 spinning back heel, M4 two-hand web uppercut (0.42 s each, contacts 0.10–0.16 s), Arachnid, Tornado, Slam, Sling 1.9 s, Swing 1.8 s, Zip 1.41 s, ZipLand 0.35 s, WebPull 0.45 s, WebJump 0.5 s, FeralIdle, FeralRun. |
| `BlenderClips177.SpiderMan` (via `BlenderMotion174`) | Apex, Fall, Idle, Land, Rise, Run, Walk; combos SpiderManMelee1–3; abilities AerialLand, AirBound, ArachnidActivate, DiveKick, Slam, Tornado, Uppercut, WebBound, WebJump, WebPull, WebSwing, WebZip, ZipLand. |
| `BlenderClips178.SpiderMan` | Apex, Fall, Jog, Land, Rise, Run, Sprint, Walk. |
| `HitPack323` (via `Anim323.Clip/Sample`) | Light1/2 (0.25 s), Medium1/2 (0.38), Heavy1/2 (0.50), Middle (0.50), Stunned (2.0 loop), Downed (2.18), DownedHit (1.58), GetUp (1.73), Died (2.0). |
| `MovePack323` | Boost 0.43, Climb 0.87 loop, Crouch 3.0, CrouchWalk, DashF (forward roll) 0.65, DashL/DashR (side lunges) 0.48, Fall 0.75 loop, Jump 0.83, Land 0.63, Leap 0.98, SlideStart/Loop/Cancel, WallJumpOff 0.75. |
| `TacPack323` | Bash (shoulder charge) 0.5, BlockStart 0.35, BlockIdle loop, BlockBreak 0.85, HurtIdle 2.63 loop, Slash1 (lunging finisher, 1.2, impact 0.392), Slash2 (hook), Slash3 (backhand), Slash4 (rising uppercut), Slash5 (jab), StanceA/B, MeleeIdle1/2, Equip1/2, Knife clips. |
| `LocoPack322` | The BZ1 walk/runs and Run2 (deep-lean sprint). |

**Pose convention (measured in Studio from `StarterCharacter`'s Motor6D C0/C1):** joint keys `Root, Neck, Right, Left, RLeg, LLeg` (CinematicActors104 names `RootJoint, Neck, Right Shoulder, Left Shoulder, Right Hip, Left Hip`); each value is a CFrame in torso space (Root in root-part space) applied as `C0rot⁻¹ * pose * C0rot`; with the character facing −Z: Root +X = lean back, Root +Y = turn to own left; Shoulder/Hip +X = limb swings forward/up (X +90° = horizontal forward); Right Shoulder +Z = arm out to the side, Left Shoulder −Z = arm out to the side; Right Hip +Z = splay out (the owner's crouch rule caps roll at 20°); Neck +X = chin up.

## 3. What happens today, shot by shot (v319 + 320)

Times are real seconds (`events.cuts` and the as-built brief). "Traced" references were drawn by the 319 author from the Marvel's Spider-Man 2 reveal and the Marvel Rivals trailer frames in the vault.

| # | Time | Camera (from data) | Action and poses | VFX / audio | Victim |
|---|---|---|---|---|---|
| S1 | 0.00–2.20 | Behind-right of Spider-Man on the east tower corner (roof 211), ~58° vfov, 2-stud push | Crouched on the corner, head turns down at 1.3, rises at 1.77 | Black hold until the city is fetched (up to 3 s); "Got a plan. Mostly." at 0.20 | Not on screen. |
| S2 | 2.20–3.00 | Medium-wide on the fight roof, 60° | — | — | Idles by the water tank. |
| S3 | 3.00–4.55 | Above/behind him looking down the façade, cranes 10 studs | Anticipation 2.95–3.10, spring 3.10, swan dive, first web 4.15 | Bokeh on | Off screen. |
| S4 | 4.55–5.55 | Behind and below, FOV opens with speed | Swing 1 | Wind streaks (rarely at 60+ fps) | Off screen. |
| S5 | 5.55–6.75 | Low ahead looking up | Release, corkscrew, swing 2 | **Cut bleed 4.53 / 5.53** | Off screen. |
| S6 | 6.75–8.30 | Chase above and behind | Two swings, tuck flip | **Cut bleed 6.73** | Off screen. |
| S7 | 8.30–9.95 | Low on the roof, 82° → 50° | Zip at 8.33 (**root flips 116° in one frame**), two-foot kick 8.97, slide | Warm flash, ring, sparks | Folds, rolls, kneels. |
| S8 | 9.95–12.55 | Over the shoulder → side two-shot, 40° | Sway, jab 11.30, cross 11.57 (fists end 1.44 studs from the head centre, about 0.9 studs short of its surface: a visible miss), spinning heel 12.00 (**right hip flips 161–179° in one frame at 12.03**) | Hits, trauma | Haymaker 10.97, reactions. |
| S9 | 12.55–14.40 | Low wide, 66–70° | Rising kick 12.77, web-whip overhead 13.25–13.85 (**right shoulder +104° in one frame at 13.13**) | Slam dust | Launched, whipped, slammed at 13.87. |
| S10 | 14.40–16.45 | Profile from the south, 46–58° | Twin webs 15.37, yank 15.60, run, two-foot flying kick **contact 16.30 = damage**, 3-frame hold + 0.3 s slow motion + 1.0 s catch-up | Big flash, punch, shake | Kicked across the canyon. |
| S11 | 16.45–17.60 | Wide over the canyon | — | — | One ballistic arc into the billboard, crash 17.37. |
| S12 | 17.60–19.20 | Medium on the billboard, 31° | Three pin shots 17.77/18.00/18.27 | 320 pin strands + cocoon; "Little too slow!" at 18.10 | Pinned to the board. |
| S13 | 19.20–20.90 | High crane | Zip across 19.30, lands on the board top 20.20 | — | Pinned. |
| S14 | 20.90–26.00 | Close two-shot → slow pull-back | Tips back, hangs upside-down on a short web beside the target (21.4), wave, point; fade cover 25.5 | "That should hold. Nice view, though." at 21.60 | Pinned, struggles, glares. |

**End state:** both participants' cameras are restored to the saved state at 25.65 s (fade), the real bodies have been back in the arena since 25.0 s, the server stops the scene at 26.0 s and knocks the victim down with a small push. Bystanders saw both players vanish for 25 s and reappear.

## 4. Measurements (live data, Studio, this pass)

Method: each consecutive pair of rows was converted exactly as the runtime does and the relative rotation angle measured (deg per 1/30 s frame). Root translation speed from consecutive root positions. Camera aim change measured only *within* declared shots.

| Metric | Spider-Man | Target |
|---|---|---|
| Frames with a joint or root rotation step > 30° | **81** | 22 |
| > 45° | 29 | 11 |
| > 60° | **16** | 3 |
| Worst steps | 179° Right Hip at 12.03 s; 116° root at 8.33; 107° Right Shoulder at 13.13; 99° at 3.17; 94° Left Shoulder at 15.97; 89° at 15.63 | 100° Right Shoulder at 12.83; 80° Right Hip at 12.03; 63° Neck at 12.80 |
| Max root speed | 139 studs/s | 81 studs/s |
| Acceleration spikes (> 600 studs/s²) | 17 | 7 |

| Camera metric | Value |
|---|---|
| Shots / cuts | 14 shots, 13 cuts |
| Shot lengths (s) | 2.20, 0.80, 1.55, 1.00, 1.20, 1.55, 1.65, 2.60, 1.85, 2.05, 1.15, 1.60, 1.70, 5.10 |
| Aim steps > 8° per frame inside a shot | 15 (worst 125° at 5.53 s and 90° at 4.53 s — the cut-bleed frames) |
| Position jumps > 15 studs per frame outside declared cuts | 3 (62.5 studs at 4.53 s, 55.6 at 5.53 s, 25.8 at 6.73 s) |
| FOV range | 30.0°–81.8° |

The 319 as-built note reported "max 62°, 61 steps over 30°". That figure was taken before the runtime Euler conversion; the runtime sees the larger numbers above.

## 5. Diagnosis: why it reads as "terrible"

Ranked by how much each defect probably costs on screen. Items 1–4 are measured; 5–10 are inferences from code, data and previs.

1. **Visible pops in the most important moments.** The spinning heel kick snaps the leg through ~180° in one frame, the zip start flips the whole body 116° in one frame, the web-whip throws the shoulder 104° in one frame. These land exactly where the owner looks hardest (strikes) and match his standing complaint: "twitchy", "weird leg movement", "random and weird animation things".
2. **Camera whips between shots.** Five of thirteen cuts interpolate a one-frame swing across the cut (up to 62 studs and 125°). At 60+ fps that is several rendered frames of smeared, unmotivated camera motion right at the start of the swing chase.
3. **Rushed follow-through.** The time map accelerates every hit's recovery (1.36×) and the damage kick's aftermath (1.2× for a full second). Weight comes from follow-through; this removes it.
4. **Contacts that miss.** The jab and cross stop about 0.9 studs short of the head surface; the brawl previs shows the two bodies overlapping into one silhouette from an over-the-shoulder angle.
5. **Nothing happens for eight seconds.** The first contact is at 8.97 s. The opening is a perch, a long-lens shot that could not see the target, a dive and four swings in which the target is off screen. In the previs the swing camera stares up at façades; the street, the target and the destination are rarely in frame, so the chase has no geography and no stakes.
6. **The opening can be black.** On a cold client the readiness hold covers up to the first three seconds while the clock runs, with a voice line over black.
7. **Small figures, flat light.** The "speck" problem (fixed only for one shot), blue-hour lighting with a red/blue suit against cool facades, and wide angles on tiny figures make many shots read as empty city.
8. **No signature movie moment.** The pieces are generic Spider-Man actions (swing, zip kick, brawl, pin, hang). None is staged as a recognisable film moment, which the owner now explicitly asks for.
9. **Dialogue out of context.** "Little too slow!" is said after the target is already pinned; "Got a plan. Mostly." is said over black before anything happens.
10. **Frame-rate-dependent effects.** The hit light and wind streaks behave differently on 60/144 Hz screens than in the 30 Hz assumption of the code.

Things that are **not** the problem and should be kept: the server contract and HOLD310 trip; the participant-only director pattern and its restore list; the opaque web system and its API; the canyon set (`Spider255Assets.City`) and its proven raycast-checked anchors; CinemaAudio264's crossing-based cue model; the owner's recorded lines; the warm, never-white hit flash and the ReducedFlashes path; the letterbox and plain white subtitles.

## 6. Reuse and replace (feeds the master brief)

| Keep as is | Reuse with changes | Replace |
|---|---|---|
| `UltimateService101`, `Ultimate101` remote, HOLD310, `CinematicActors104` API, `SpiderWebs316`, `CinemaAudio264`, `AssetStreaming310` mechanism, `Spider255Assets.City`, the owner's five recorded lines (all five ids exist, see master brief), Sound135 bank ids | `SpiderDirector319` → `SpiderDirector323` (lease token, no warp, readiness that never eats a shot, frame-rate independent effects); `SpiderStage319` → `SpiderStage323` (adds the train and track, golden hour); `SpiderFX319U` → `SpiderFX323U`; `SpiderUltPreview319` → `SpiderUltPreview323` + QA probes | The Blender-baked Euler rows and `C.Warp` → the runtime choreography composer `SpiderChoreography323` reading the spec `SpiderData323` (quaternion poses, clip segments from the existing packs, constraint layers, discrete camera shots). |

## 7. Unknowns carried into Phase C

- How v319 actually looks in Studio Play (never captured).
- How the Metropolis monorail car meshes (`ServerStorage.Monorail188Assets`) read at close range under the canyon lighting (the master brief's train relies on them; Phase C's first gate checks this).
- Client cost of `CinematicActors104`'s workspace scans at cutscene start.
- Whether `Spider255Assets` content is cached on a cold target client at the moment of activation.
