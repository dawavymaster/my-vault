> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: audio + vfx (game feel)
updated: 2026-10-16
tags: [ufo-for-eggs, audit, juice, audio, vfx]
---
# Juice Spec 2026-10-16 - Audio + VFX
READ-ONLY audit (no Studio, no code edits). Sources: Sound Kit, Asset IDs, MASTER_PROMPT_FULL Part 22 (lines 2044-2097) + Part 23 (2098-2139) + 38.5 / accessibility (3451-3453), Throw an Egg Research (Sounds = UNKNOWN, no audio reviewed), `references/Throw-an-Egg-Look.md`, `audits/TAE Copy Audit 2026-10-16 - Run.md` (#7 trail), code in `.tools/UFOForEggs/*.luau`.

**Reference evidence on sound:** none. Throw an Egg's Sounds section is UNKNOWN; Steal An Egg research has no audio notes. So every sound below follows Part 22 + our own Sound Kit, not a copy. Visual beats that ARE known from TAE: white streak trail on the flying egg (copy), PERFECT! word, confetti on reveals/upgrades (SAE), no shake / speed lines seen in TAE flight (so: no shake during cruise, only on impact beats).

**Id labels:** every Sound Kit id is VERIFIED loaded + public in the Egg VS Egg place (2026-10-10, Sound Kit.md). UNVERIFIED in the UFO place: the install step must check `IsLoaded` / `TimeLength` once in Edit. Owner "yours" ids (LevelUp 7151570575, Pickup 90752223133261, EggPop 105421357826843) are already in `UfoUI.luau:196-198`.

## 0. What we have now (summary)
- One SFX engine: `U.sfx(name, vol, pitch)` `UfoUI.luau:204-213` - new `Sound` per play, `PlayLocalSound`, +-5 % pitch, 0.04 s per-name throttle. 14 ids in `SFX` table `UfoUI.luau:196-202`.
- **Missing infra:** no SoundGroups (Part 22.1 wants SFX / UI / Music / Ambience), no looped sounds at all, no 8-sound concurrency cap, ids not in config with semantic keys (22.1), no 3D sounds.
- **Music: none plays.** `C.Music` is not set anywhere in `UfoConfig.luau`, so `UfoUI.luau:215` makes nothing.
- **Settings `Shake` and `LowFx` exist** (`UfoServer.luau:359`) **but no client reads them**; there is no camera shake anywhere and no Low/High VFX switch. `GuiService.ReducedMotionEnabled` is never read (Part 38 accessibility).
- **Run VFX = neon parts only** (`UfoRun.luau:449-494`): scanner ring, beam cylinder, lid jitter, ForceField bubble. Zero ParticleEmitters, Trails or Beams in the run. Only plot sparkles use an emitter (`UfoPlot.luau:330`).
- **Silent beats:** board, launch ignition + cruise, zone pass, landing, scan, beam, ground crack, escape engine, guardian wake / wings, danger rising, upgrade buy success, menu close.
- **Bugs / risks found:**
  1. `U.confetti` always plays `Chime` (`UfoUI.luau:528`), so every confetti beat stacks two stings (Succeeded = LevelUp + Chime, hatch = EggPop + Chime, milestone = Chime only).
  2. Lunge warning edge flash pulses at `sin(now*22)` = ~3.5 Hz (`UfoEscape.luau:293`) - above the 3 flashes/s photosensitivity line. Cap at 2 Hz, steady border when ReducedMotion.
  3. Caught flash is 0.25 s at alpha 0.2 (`UfoRun.luau:524`); Part 23.1 caps full-screen flashes at 0.15 s.
  4. Hatch "Crack" is a wooden temple block (9120917438, `UfoUI.luau:198`), not an egg crack; the kit has three Crack Egg ids.
  5. Train tick uses `Pop` = Roblox_UI_Cute_Pop (2.70 s tail, the menu-open sound) every 0.5 s (`UfoTrain.luau:296`) - same sound as opening a window.
  6. Lunge warning uses `Error` (UI Delete) - reads as "you pressed wrong", not "danger".
  7. Camera shake cannot be added naively: `R.camTo` lerps from the current `cam.CFrame` (`UfoRun.luau:79-85`), so an offset written to the camera would feed back into the lerp. Keep a `R.camBase` CFrame, lerp that, then write `cam.CFrame = R.camBase * shakeOffset`.

## 1. Global rules for the build
- All new ids go to `UfoConfig` dated section `C.SFX` (semantic key -> {Id, Vol, Pitch?, Cd?, Loop?, Group}); id `0` = silent + one Studio warn (Part 22.1). UfoUI reads `C.SFX` and keeps the old names as aliases.
- SoundGroups under SoundService: `SFX` (0.5), `UI` (0.5), `Music` (0.45), `Ambience` (0.4); the Sfx slider drives SFX + UI + Ambience, Music slider drives Music.
- Concurrency: max 8 one-shots; priority High (results, warnings, caught, safe) > Mid (launch, extraction) > Low (ticks, clicks); drop lowest first. Repeats keep +-5 % pitch and a per-key cooldown.
- Pool: reuse up to 3 Sound instances per key instead of make + destroy each play.
- 2D (non-positional) for everything the owner must hear; 3D only for guardian wings / other players (RollOffMaxDistance 200, RollOffMinDistance 20, Inverse-tapered).
- VFX budgets (Part 23.1): <= 6 emitters live, <= 100 particles/s per emitter, <= 150/s total, <= 8 transient parts, <= 4 lights. `LowFx` = half counts, no secondary layers, no lights. Bursts use `Emit(n)` on pooled emitters with `Enabled = false`.
- Flashes <= 0.15 s, never above 2 pulses/s. ReducedMotion or `Shake = false` => no camera shake, no UI shake, flashes become a steady 0.3 s tinted border. Gameplay cues (lunge warning, DANGER) never turn off, only change form.
- Shake helper `U.shake(amp, dur)`: decaying Perlin offset, amp in studs, frequency 18 Hz, decay `(1 - t/dur)^2`, max 1 live (bigger replaces smaller). UI shake = Position offset 4 px, 0.15 s.
- Music never plays during the timing meter (Part 22.3): duck Music to 0 over 0.3 s on Timing, back over 0.6 s at Launching.

## 2. Beat-by-beat spec (ranked by player impact)
Ids: kit = Sound Kit. OWNER = owner must supply (see section 4). Vol = before group volume.

### P1 - Launch (the signature moment is silent)
| Beat | Now | Build |
|---|---|---|
| Ignition | `UfoRun.luau:402-407` bigWord + FOV punch +6 for 0.15 s (PERFECT only, :422) | **IgnitionBoom** Massive Footstep Impact 8 `9116477065`, vol 0.35 WEAK / 0.45 GOOD / 0.55 GREAT / 0.65 PERFECT. Layer launch whoosh Roblox_UI_Whoosh_03 `15674975792` vol 0.45 at +0.05 s. **Shockwave ring:** neon Cylinder, colour (140,240,255), thickness 0.3, diameter 4 -> 30 over 0.4 s (Quad Out), Transparency 0.3 -> 1, at the pad. **Spark burst:** Emit 20 (Low 10), Texture sparkles_main, Color (255,240,200)->(255,150,40), Lifetime 0.3-0.6, Speed 20-35, SpreadAngle 60, Drag 4, LightEmission 1, Size 0.8 -> 0. **Shake** 0.35 studs / 0.25 s (PERFECT 0.6 / 0.3). FOV punch +8 for PERFECT, +4 for GREAT (0.15 s). |
| Cruise | `UfoRun.luau:423-434` FOV 70 + 22 x cruise, no sound, no trail | **LaunchWhooshLoop** Roblox_UI_Loop_Air_Whooshes `15675021174` (10.6 s loop), vol 0.10 + 0.25 x cruise, PlaybackSpeed 0.8 + 0.5 x cruise, fade in 0.2 s, out 0.3 s. **Trail** (TAE copy, Run audit #7): two Attachments across the replica UFO at +-0.3 x diameter, white, Lifetime 0.5 s, Transparency 0.2 -> 1, WidthScale 1 -> 0, LightEmission 0.6, FaceCamera; only during Launching. **Engine glow:** emitter under the UFO, Rate 40 (Low 20), cyan (80,230,255), Lifetime 0.25-0.4, Speed 6-10 downward, Size 1.2 -> 0. No shake, no speed lines in cruise (not seen in TAE). |
| Zone pass | `UfoRun.luau:363-377` label scale 1.25 -> 1, no sound | **ZonePass** Roblox_UI_Whoosh_02 `15675028888` vol 0.35, pitch 1.0 + 0.08 x zone index; segment flashes white (BackgroundColor lerp 0.15 s). Skip the sound at distance 0 (place(0) call). |
| Landing / air brake | none (end of launch curve) | **AirBrake** placeholder Roblox_UI_Whoosh_04 `15675012262` pitch 0.7 vol 0.35 at u = 0.85 (OWNER hiss optional). Dust puff on the ground under the UFO: Emit 12 (Low 6), Color (200,185,150), Lifetime 0.6-1.0, Size 2 -> 5, Transparency 0.4 -> 1, Speed 6-10 outward, SpreadAngle (180, 10). Loop fades out. |

### P2 - Escape (tension carries the whole chase)
| Beat | Now | Build |
|---|---|---|
| Escape engine | none; FOV 70 + 12 x speed (`UfoEscape.luau:321`) | **UfoEngineLoop** OWNER (soft sci-fi hum loop). Placeholder: `15675021174` loop vol 0.12, PlaybackSpeed 0.7 + 0.5 x speed/vmax. Engine emitter (same as cruise) Rate 20 + 40 x speedFrac (Low half). |
| Guardian wake / screech | threat widget only; state Awakening in Snap (`UfoSim.luau:147`) | **GuardianScreech_Farm** OWNER (Honkzilla goose honk-screech, 0.8-1.2 s). Play 2D at vol 0.6 when Snap.s first = Awakening; shake 0.3 studs / 0.5 s; red PointLight on the head (Range 8, Brightness 3) during Awakening (off on Low). Pairs with the 2 s chaser reveal from the Run audit #1. |
| Wings | sine flap 9 Hz / 18 Hz lunging (`UfoEscape.luau:276-279`), silent | **GuardianWings** OWNER loop, **3D** Sound in the guardian body, vol 0.5, RollOffMin 20 / Max 200, PlaybackSpeed 1.0 (1.4 while Lunging). |
| Danger rising | red edge pulse ~1.6 Hz (`UfoEscape.luau:283-285`), silent | **ChaseWarning** (kit Low-HP rule) Roblox_UI_Sweep `15675046931`: CLOSE = every 1.0 s vol 0.2 pitch 1.0; DANGER = every 0.5 s vol 0.35, pitch 1.0 -> 1.4 as dist 60 -> 0. Escape music layer up (section P7). |
| Lunge warn | red "!" + WATCH OUT + edge flash ~3.5 Hz + `Error` (`UfoEscape.luau:286-313`) | **GuardianTelegraph** OWNER (wind-up honk). Placeholder: Sweep `15675046931` pitch 1.5 vol 0.5, twice 0.15 s apart, High priority. Flash -> 2 Hz max (`sin(now*12.6)`); ReducedMotion = steady red border. Keep the "!" scale pulse. |
| Shield hit | none client-side (server "Shield" event, `UfoGuardianServer.luau:5`) | **ShieldHit** Shield Clang `9119072660` vol 0.35 + Synth Sparkle Bell Ding `9126073001` vol 0.3; spark ring Emit 16 white-gold, Speed 15-25, Lifetime 0.3. Needs an Fx/Snap flag to the client. |
| Caught | white flash 0.25 s a 0.2 + EGG LOST + `Error` (`UfoRun.luau:522-528`) | **EggLost** Balloon Pop 3 `9113263649` vol 0.5 + Massive Footstep `9116477065` vol 0.4 pitch 1.2, then Roblox_UI_Cute_Goodbye `15675081158` pitch 0.8 at +0.3 s (gentle descending). Flash 0.12 s, colour (255,220,220), alpha 0.3. Shake 0.8 studs / 0.3 s, then cleanup (delay `R.cleanup` 0.3 s so the shake and shards show). Shell shards: Emit 14 egg colour + 6 sparkles, Speed 15-25, Acceleration (0,-60,0), Lifetime 0.5. |
| Safe crossing | EGG SECURED + confetti(60) + LevelUp + Chime (`UfoRun.luau:517-520`) | **SafeStinger** Roblox_UI_Tonal_Stinger `15675043410` vol 0.5 (keep LevelUp for real level-ups). Confetti without its Chime. Gate neon flash (Transparency 0 -> base over 0.3 s). Escape music layer out. |

### P3 - Hatch (the payoff)
| Beat | Now | Build |
|---|---|---|
| Crack | `Crack` = wood temple block, then 0.6 s to reveal (`UfoPlot.luau:128-131`) | **EggCrack1-3** Crack Egg Crunchy 11 `9113959343`, Crack Egg 15 `9113959737`, Crack Egg 18 `9113959955` at 0 / 0.25 / 0.5 s, vol 0.5, pitch 1.0 / 1.05 / 1.1. Egg model wobble 8 / 12 / 16 deg (0.1 s each). Shell chips Emit 4 per crack (egg colour, Speed 8-12, Lifetime 0.4). Reveal at 0.8 s. |
| Reveal by rarity | card + confetti(40) + EggPop (+Chime) (`UfoPlot.luau:96-118`) | Common / Uncommon: EggPop `105421357826843` vol 0.7, confetti 25. Rare / Epic: Magic Glows Chiming Hits 4 `9116395089` vol 0.5, confetti 40, rays `U.RAYS` (121739948461622) behind the card tinted rarity colour, rotating 30 deg/s, 1.5 s. Legendary: Magical Exit Sparkling `9125635442` vol 0.55, confetti 60, rays + card scale 0.6 -> 1.08 -> 1 (Back). Mythic+: add Kazoo Fanfare 9 `9114898840` vol 0.5, duck music to 30 % for 2.5 s, UI shake 4 px / 0.15 s. Burst on the animal: Emit 20 (Low 10) rarity colour sparkles. |
| Index new | toast at +2.8 s (`UfoPlot.luau:131`), claim = Pickup (`UfoIndex.luau:51`) | Synth Sparkle Bell Ding `9126073001` vol 0.45 with the NEW toast; Index HUD button scale pop 1.15 + "!" badge. |

### P4 - Timing meter
| Beat | Now | Build |
|---|---|---|
| Charge | none (music also not ducked) | **MeterChargeLoop** `15675021174` loop vol 0.18, PlaybackSpeed 0.8 + 0.6 x pos each frame (Part 22.2). Stop on tap. UFO engine emitter Rate 10 + 50 x pos (Low half). |
| Band tick | Click 0.12 pitch 1.4 at band edges (`UfoRun.luau:296`) | Roblox_UI_Small_Click `15675032796` vol 0.15, pitch 1.2 + 0.4 x pos. |
| Tap | Click 0.6 (`UfoRun.luau:275`) | keep; indicator scale 1 -> 1.3 -> 1 (0.1 s). |
| Results | Ding on PERFECT only (`UfoRun.luau:308`) | WEAK: Cute_Goodbye `15675081158` vol 0.3 pitch 0.9. GOOD: Bright_Click `15675059323` vol 0.4. GREAT: Synth Sparkle Bell Ding `9126073001` vol 0.45. **PERFECT** (unique): Magic Glows Chiming Hits 4 `9116395089` vol 0.55 + Ding layered vol 0.4. |
| Perfect VFX | gold flash a 0.35, 0.12 s (`UfoRun.luau:305-307`) | keep flash; add ring burst at the meter: Frame + UICorner(0.5) + UIStroke 6 px gold, size 0.2 -> 1.4 x meter width over 0.25 s, stroke Transparency 0 -> 1; meter UI shake 4 px / 0.15 s. |

### P5 - Extraction (`UfoRun.luau:438-506`, 3.0 s beat sheet)
| Beat | Now | Build |
|---|---|---|
| Scan ring (0.3 s) | neon ring to 36 studs, silent | **ScannerHum** placeholder Roblox_UI_Sweep `15675046931` vol 0.3 pitch 0.8; second echo ring at 0.45 s (Low off). |
| Beam (0.6 s) | neon cylinder a 0.45, silent | **BeamOn** Magic Swoosh 15 `9116411491` vol 0.35, stop at 1.4 s. Beam Transparency 0.45 +- 0.1 at 6 Hz. Spiral motes: emitter at ground, Rate 30 (Low 0), Speed 10 up, Lifetime 0.8, Size 0.4, cyan, RotSpeed 180. |
| Ground crack (0.9-1.6 s) | lid jitter 0.15 studs, sink, silent | **GroundRumble** Massive Footstep `9116477065` pitch 0.6 vol 0.3 at 0.9 s + Wood Break 1 `9120801590` vol 0.45 at 1.3 s. Shake 0.25 studs over 0.9-1.3 s. Soil burst at 1.3 s: Emit 16 (Low 8), Color (120,85,50) + (95,205,60), Speed 12-20 up, SpreadAngle 35, Acceleration (0,-60,0), Lifetime 0.6-0.9, Size 0.8 -> 0.3. |
| Egg rise (1.6-2.5 s) | spin + "X EGG!" + Sparkle (3.48 s) | **EggRise** Magic Glows Chiming Hits 2 `9116394876` vol 0.45, pitch 1.0 + 0.05 x rarity order; Sparkle only Legendary+. Rarity sparkles on the egg Rate 25 (Low 12), rarity colour, Lifetime 0.5-0.9; white ring flash at 1.6 s (0.2 s). |
| Capture (2.5 s) | ForceField bubble + Chime | **EggCapture** Synth Sparkle Bell Ding `9126073001` vol 0.5 + Balloon Pop 4 `9113263647` vol 0.25 pitch 1.3. Bubble size 0 -> 8 over 0.2 s (Back Out), then Transparency 0.75 +- 0.08 at 2 Hz for the run. |

### P6 - Train, board, plot, upgrades
| Beat | Now | Build |
|---|---|---|
| Train tick | Cute_Pop, pitch 1 + 0.04 x streak cap 1.6 (`UfoTrain.luau:296`) + float text | **TrainTick** Small_Click `15675032796` vol 0.3, pitch 1.0 + 0.05 x streak cap 1.6. Thruster burst Emit 6 at the machine: Thrust orange (255,150,40)->(255,230,120), Speed blue (80,180,255); Lifetime 0.25-0.4, Speed 8-12, Size 0.6 -> 0, LightEmission 1. |
| Train loop | none | **TrainRumbleLoop** OWNER optional; placeholder `15675021174` vol 0.08 pitch 0.6, fade 0.3 s. |
| Milestone | announce + confetti (Chime) (`UfoTrain.luau:306-308`) | **StatMilestone** Tonal_Stinger `15675043410` vol 0.5. |
| Level up | LevelUp `7151570575` (`UfoHud.luau:251`) | keep. |
| Walk to pad | none | Pad ring pulse Transparency 0.3 <-> 0.6, 1.2 s sine; no sound. |
| Board | camera ease only (`UfoRun.luau:196-202`) | **BoardClunk** Soccer Chip Shots 10 `9119333597` vol 0.5 pitch 0.9; **DomeClose** Whoosh_04 `15675012262` vol 0.35 at +0.8 s. PointLight Range 16 Brightness 3 -> 0 over 0.3 s (Low off). |
| Carry | ASSUMED none (eggs go to Pending) | only if a carried model is added: sparkle Rate 6 on the egg. |
| Place | EggPop 0.5 + toast (`UfoPlot.luau:133-136`) | add Wood Temple Blocks 1 `9120917438` vol 0.4 first; white dust ring Emit 8 at the slot. |
| Upgrade buy | sends Act, no success feedback (`UfoPlot.luau:186`) | on the State level change: RBLX UI Purchase `10066947742` vol 0.5, board scale 1 -> 1.15 -> 1 (0.25 s Back), Emit 20 green/gold sparkles at the pad, confetti 20. |
| Income pop | "+$N" billboards, silent (`UfoPlot.luau:392-415`) | keep silent (Part 22.2 "heavily rate-limited"); CashTick only on collect (Cash Register 2 `9113728049`, `UfoHud.luau:180` already). |

### P7 - UI + music
| Beat | Now | Build |
|---|---|---|
| Click / hover | Bright_Click on press, Small_Click hover (`UfoUI.luau:250-252`) | keep. |
| Open | Cute_Pop 0.4 + 0.25 s Back scale (`UfoUI.luau:607-625`) | keep. |
| Close | none (X plays Click, `UfoUI.luau:559`) | Cute_Goodbye `15675081158` vol 0.35 when `U.open(nil)` closes a visible window. |
| Hub music | none (`C.Music` unset, `UfoUI.luau:215`) | OWNER picks the track (Sound Kit rule: owner chooses music). Music group 0.45, loop. |
| Run music | none | Escape tension layer OWNER; crossfade 0.6 s in at Escaping, +3 dB at DANGER, out on Succeeded/Failed. Muted during Timing. |

## 3. Build tasks by file ownership (do in this order)
1. **UfoConfig** (owner of config): `C.SFX` dated section with every key above; `C.FX` numbers (counts High/Low, shake amps, flash caps). Mirror in `TUNING.md`.
2. **UfoUI** (infra, blocks the rest): SoundGroups; `U.sfx` priority + cap 8 + pool; `U.loop(key)` handle (`:set(vol, pitch)`, `:stop(fade)`); `U.shake(amp, dur)` + UI shake; `U.burst(name, cf, n)` pooled emitter templates (Sparks, Soil, Dust, Shards, Motes, Sparkle) built once in code; read `Settings.Shake`, `Settings.LowFx`, `GuiService.ReducedMotionEnabled`; drop the Chime inside `U.confetti`; Close sound; music duck/crossfade API (`U.music(layer, on)`).
3. **UfoRun**: `R.camBase` so shake does not feed the lerp; Board, meter loop + ticks + result stings + Perfect ring, launch ignition/ring/sparks/trail/loop/zone pass/air brake, extraction sounds + soil/motes/sparkles/bubble pop, caught/safe changes (flash 0.12 s, delayed cleanup 0.3 s).
4. **UfoEscape**: engine loop, ChaseWarning cadence, screech on Awakening, 3D wings, telegraph sound + 2 Hz flash cap, shield hit (needs a server flag - coordinate with UfoRunServer/UfoGuardianServer owner).
5. **UfoPlot**: crack sequence + wobble, rarity reveal tiers + rays, place thunk + dust, upgrade success feedback, Index-new ding.
6. **UfoTrain**: tick sound swap, thruster bursts, milestone sting, optional rumble loop.
7. **UfoHud**: Settings rows for Shake and Low Effects (keys already saved server-side).
Each step: `local\check.ps1` CHECK PASS, then the Studio IsLoaded check for every new id, play every beat on PC + phone emulator, MicroProfiler: <= 150 particles/s during launch + extraction.

## 4. Sounds the owner must supply (or approve a Creator Store pick)
Only creators Roblox / ProSoundEffects / APMOfficial, or the owner's own uploads (Part 38.5). Claude can search (`search_asset`, PSE-style names in brackets) and check `IsLoaded`; the owner approves.
| Key | Need | Length / loop | Search hint |
|---|---|---|---|
| Hub music | upbeat, light, 90-110 BPM | loop | owner's pick |
| Escape tension layer | same key/tempo, drums + pulse | loop | APM "Chase" / "Tension" |
| UfoEngineLoop | soft cartoon sci-fi hum | 2-4 s seamless loop | "Spaceship Hum", "Sci Fi Engine Loop" |
| GuardianScreech_Farm | Honkzilla: big goose honk-screech, funny not scary | 0.8-1.2 s | "Goose Honk", "Geese" |
| GuardianWings | big wing flaps | 1-2 s loop | "Wings Flapping", "Bird Flutter" |
| GuardianTelegraph | wind-up honk / inhale before the dive | 0.5-0.8 s | "Goose Hiss" |
| TrainRumbleLoop (optional) | light engine rumble | loop | "Engine Idle Small" |
| AirBrake (optional) | air hiss | 0.5 s | "Air Brake", "Pneumatic Hiss" |
| AnimalCry_Wobblechick (optional) | cute chick chirp | 0.3-0.6 s | "Chick Chirp" |
Everything else is covered by Sound Kit ids above (placeholders marked).
