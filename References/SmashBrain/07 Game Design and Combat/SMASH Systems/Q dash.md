---
title: Q dash
tags: [controls, abilities, movement]
date: 2026-10-10
aliases: [Special key, RMB special]
---
# Q dash

Owner rule (2026-10-10): **no RMB abilities.** Every hero's special is a movement dash on **Q** (gamepad R1) with a **2 s** cooldown. It never deals damage. Flying RMB abilities (flight toggles, aimed flight) are gone. Speedsters keep their old side ability exactly as before.

## For players
- Press Q to dash. The ability card shows key **Q**, "TAP Q", and a 2 s cooldown.
- Q does nothing in the lobby (same as the old special).
- RMB now only aims Deathstroke's sniper scope (weapon aiming, not a special) and looks around in the lobby.

## Hero kinds (`ReplicatedStorage.SpiderCombat.Dash191`)
| Kind | What Q does | Heroes |
|---|---|---|
| speed | old side ability, old cooldown | Flash, Reverse-Flash, A-Train, Sonic, Shadow |
| move | the hero's **own** old special (grapple, blink, leap, roll), same move and VFX, but it cannot hit anyone; 2 s | Naruto, Rick Grimes, Goku, Godzilla and about 85 more (full list in `Dash191.Move`) |
| grapple | own grapple only, **never** a dash (`Dash191.Grapple`) | Spider-Man, Batman, Carnage, Daredevil, Levi, Link, Martian Manhunter, Moon Knight, Venom |
| dash | a plain 16-stud, 0.2 s dash with a directional Blender animation and a hero-themed effect (DashFX191) | everyone else: flight heroes (Iron Man, Thor, Storm, Superman, Supergirl...), buff/shield/reveal heroes (Light, Optimus, Predator, Walter White, Bowser...), Kratos, Gojo, Isagi, Green Lantern, Vader, Deathstroke, Trump, Kakashi, Ben 10 |
| none | nothing | Superboy-Prime (owner rule 2026-10-06) |

If a "move" special cannot start (no room to blink...), Q falls back to the plain dash. Grapple heroes never fall back.

### Spider-Man and Batman (owner 2026-10-10)
- Zip only while the white aim-assist circle shows (ZipLedgeAssist ledge in reach, cooldown ready). No circle = nothing happens.
- Reach `Config.ZipRange` 50 studs (was 140; Batman 95). Cooldown 4 s (`Dash191.Cooldowns`, `Config.ZipCooldown` 4).
- Server checks the hint with `ZipLedgeAssist.ValidateHint` before the old zip runs.

### Plain dash effects (DashFX191, 2026-10-10)
- Owner: "theres no VFX for the dashes, add VFX ... the VFX should make sense". `StarterPlayerScripts.DashFX191` plays an effect that fits each hero when a Dash191F/B/L/R pose starts. Built from FX135 pieces (parts, bolts, rings, small particle bursts), hero colours, soft lights (brightness 1.1). No avatar copies.
- Kits: thruster (Iron Man boots + repulsor glow, Boba Fett and Blue Beetle back jets), lightning (Thor, Storm + wind, Zeus, Black Adam, Shazam), sonic boom rings (Superman, Supergirl, Homelander + red eye glint, Sentry, Thragg), lantern energy plates (Green Lantern, Sinestro, Atrocitus), magic (Doctor Strange sigils, Scarlet Witch, Raven), psychic/magnetic (Tatsumaki, Magneto, Gojo), sand (Gaara), cosmic (Silver Surfer, Starfire, Sebastian), ground push-off (Battle Beast, Bowser + embers, Optimus + sparks, Kratos + frost, Vader + Force ripple), human dust kick (everyone else) with extras: Black Panther kinetic arcs, Ben 10 Omnitrix flash, Chainsaw Man sparks, Kakashi smoke puff + lightning, Obito Kamui swirl, Predator cloak glitch, Walter White crystals, Isagi metavision streaks, Light dark wisp.
- Particles come from anchored hosts that follow the body (emitted in quick bursts), and dust is placed behind the fighter using a floor ray that ignores characters.
- Map in `DashFX191` table `H`; add a hero there to change its kit.

### 191e changes
- Travel 0.38 s, sine ease in-out blend (smooth glide, not a teleport). Pose plays over 0.5 s.
- No dash pose while flying or airborne (fliers keep the flight animation); effects still play.
- Sideways/backward dodgers moved to plain dash (list in Timeline).
- Green Lantern: GreenLantern189Assets ShockRing + Comet meshes (TextureID cleared, Neon green).

### Plain dash animation
- Owner rejected the first look (avatar copies, ring, streaks: "look terrible"); then asked for effects that make sense per hero (see DashFX191 above).
- Four Blender clips (`Blender/Dash191/dash191.py`, Anim178 R6 rig, references in `REFERENCES.md`): Dash191F (Injustice forward dash), Dash191B (Injustice back dash with guard), Dash191L/R (side-steps). 0.34 s.
- The hero keeps facing the same way; the server picks the clip from the travel direction relative to the facing and plays it as `CombatPose`. Clips live in `SpiderCombat.DashClips191`; `LocomotionMotion178` decodes them (M.Sample hook).

## How it works
- Server: a `Combat.Action` wrapper (block "191" in `ServerScriptService.SpiderCombat`, just under the 138 wrapper) owns the Zip action. It gates on `Dash191Ready`, resets `CooldownZip` before calling an old special, then holds `CooldownZip` at 2 s (old specials try to set their long cooldown later).
- No damage: a "move" cast sets `DashOnly191` (its busy time + 0.15 s, 1.4-2.6 s). `Combat.Hit` ignores every hit from that caster while it runs, except M1s (`Punch191At` within 0.9 s) and ultimates.
- Plain dash: server-owned CFrame travel (like NewHeroes084 `travel`), Blockcast stops at walls, other fighters are ignored, facing kept, directional clip as CombatPose. (Dash191Client, the old effect script, was deleted.)
- Client input (`SpiderClient`): one `SpiderZip` binding on Q/R1 replaced the old Q quick-special and the RMB special. Sends `aim.dash191` (move direction, or camera forward).
- Text updated: SpiderClient HUD, UniverseMenu (hero move lists, Controls page), CityShoulderCamera help line, IsagiClient key labels.
- Duel mode (DuelClient158) is separate and was not changed.

## Backups
`ServerStorage.UltimateBackups`: SpiderCombat_pre191, SpiderClient_pre191, UniverseMenu_pre191, CityShoulderCamera_pre191, IsagiClient_pre191, Config_pre191, LocomotionMotion178_pre191.

Related: [Camera and controls](Camera%20and%20controls.md), [Movement and speed tiers](Movement%20and%20speed%20tiers.md), [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Game overview](INDEX.md)

## Glide331: one shared smooth 16-stud travel (installed 2026-10-26)
Owner: "make sure all dashes travel the same distance and that they are all smooth". He chose "Keep their look, fix travel".

**What it does**
- Every special Q move (Dash191 "move" heroes) is claimed by `ReplicatedStorage.SpiderCombat.Glide331`. Each hero keeps its pose, VFX, hits and timing, but the root travels one eased 16-stud glide.
- The glide stops short of walls and follows the floor.
- A player's own client flies it from the published attributes; the server flies bots.
- Blinks and teleports are now fast glides.

**Files and backups**
- Patched: NewHeroes084, PackA089, Kit324J, SpiderCombat (merged on top of the Web Slam fix) and SpiderClient.
- Backups: `*_pre331` in `ServerStorage.UltimateBackups`. Patch and docs: `Blender/Dash331/` (INSTALL.md, CLASSIFICATION.md, README.md).
- Kill switch: the attribute `Glide331=false` on the module.

**Install-time tuning (332)**
- `MaxStep` lowered from 2.15 to 1.75.
- Blinks last 0.22 s (was 0.18), and every glide has a 0.25 s floor (was 0.14). The fastest blinks peaked above 2.2 studs/frame on real server frames.

**Test (Play, bots on an open pad)**
- The first harness run was invalid: it sent only `{dash191}`, so every hero's own Q rejected it and the generic dash ran. Fixed to send the full key-press aim.
- Result: every Glide331 hero lands at exactly 16.00 studs, and the fast heroes are under 2.2 studs/frame after the floor.
- Remaining harness FAILs are measurement artefacts (traced by hand):
  - Aizen's Q blocks until it ends: 16.00 studs, 1.78 max step;
  - Luffy: 1.10 max step;
  - Hulk and Deadpool: smooth.
- Player client checks:
  - Hulk: 16.00 studs, max 0.93/frame, starts 0.23 s after the press;
  - Goku: 16.00 studs, max 1.89/frame, 0.23 s.

**Known**
- The plain generic dash for **bots** travels about 15.3 studs (Iron Man control row). Players were measured at 15.5–16.4 after the 331 Comp tune.
- The glide stops at real obstacles (a statue plinth beside the caster stopped one test), as designed.
- **Not tested:** latency (Incoming Replication Lag), stairs and drops, interrupts mid-glide, Doom/Ock players, Steve's pearl and Terminator in a live match.
