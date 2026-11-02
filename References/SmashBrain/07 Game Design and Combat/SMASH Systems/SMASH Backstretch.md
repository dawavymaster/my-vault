---
title: SMASH Backstretch
tags: [game, racing, backstretch, mode]
date: 2026-10-18
---
# SMASH: Backstretch (Racing301 / Backstretch301)

12-car straight-line stock-car sprint inside the Smash Universe place, modelled on Roblox's *Backstretch Battles*. 40 heroes, each with exactly ONE player-activated ability. Built 2026-10-18. Isolated from the main game: own track, garage, remote, DataStore and player attribute. Not saved or published by Claude. The place is in Team Create, so edits sit in the session until the owner publishes.

Related: [Game overview](INDEX.md) · [SMASH Ricochet](SMASH%20Ricochet.md) · [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Timeline](../../99%20Vault%20Administration/History/Timeline.md) · [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md)

## Where it lives
| Part | Path |
|---|---|
| Shared config, heroes, car physics | `ReplicatedStorage.Backstretch.Config`, `.Heroes`, `.CarSim` |
| Client modules | `ReplicatedStorage.Backstretch.Client.FX / Render / UI` |
| Client bootstrap | `StarterPlayer.StarterPlayerScripts.BackstretchClient` |
| Server | `ServerScriptService.Backstretch` (`RaceService` script; `Race`, `Abilities`, `Bots`, `Data` modules) |
| Remote | `ReplicatedStorage.Backstretch.Net` (created at runtime) |
| Track | `Workspace.BackstretchTrack` (origin 0,2,6000; 8,400-stud straight + 1,300 run-off; Metropolis city kit scenery, grandstands, gantries every 700, "TO GO" boards) |
| Garage / lobby | `Workspace.BackstretchGarage` (0,2,5560): Practice / Garage / Race kiosks, turntable, exit portal |
| Dev tools | `ServerStorage.BackstretchTools` (`RaceTest` headless races + pit/draft scenarios, `RacePreview` edit-mode bot race with the real renderer) |
| Source of truth | session folder `ricochet/src/bs` (synced into Studio over a localhost file server) |

## Loop
Main menu button **SMASH: BACKSTRETCH** → garage (pick hero car, paint, buy) → Race kiosk (public queue: intermission 15 s, grid 4 s, 5-light countdown) or Practice kiosk (you + 11 bots) → race (~55-65 s) → results (RACE AGAIN / GARAGE). Late joiners spectate. Disconnects become DNF. DataStore `SmashBackstretch_v1`: rewards are granted exactly once per race id.

Controls: W/S or triggers = throttle/brake, A/D or stick = steer, **Space / ButtonX = ability**. Right-drag moves the normal camera. Touch pads on mobile.

## Physics cars (rebuilt 2026-10-18 after owner feedback)
Cars are real Roblox physics, not a custom sim. `ReplicatedStorage.Backstretch.CarPhysics` builds one invisible hull box (the only part with mass or collision) and welds the liveried body to it as massless visuals.
- **Who simulates what:** each driver's client network-owns and simulates its own car, so there's no input delay. The server simulates bots.
- **Why drivers sit under the road:** the server keeps each racer's character anchored 30 studs under their car. That keeps the car inside the player's physics range. The character isn't welded into the car, because main-game character scripts (camera-relative rotation) were steering a welded car.
- **What the server still does:** reads every car into track space (`car.sim`), owns abilities, effects, drafting, catch-up, checkpoints, finishes and recovery, and runs a speed/teleport sanity check that reclaims ownership. Ability shoves, portals and recovery go to the owner as `phys` commands.
- **Not used:** `Workspace.AuthorityMode = Server` (Server Authority). It's place-wide and forces Deferred signals, fixed simulation and server-owned predicted characters, which would risk breaking the arena.
- **World mapping:** looking down the track, the driver's right is world -X (`CarSim.World/Dir/Right`). This fixed the reversed steering.
- **Handling:** raycast suspension; hold to keep turning, with no heading limit. Grip-limited sideways and yaw correction. A car breaks LOOSE when a hit yaws it past what the tyres hold, or when it slides past about 13° (hard swerving). Lifting off catches it.
- **Contact:** bouncy hulls (elasticity 0.32). "Light" cars: a car touching your side shoves you, because your tyres resist only 25%, and steering into a car alongside adds a shove. Touching the wall scrubs 45% of your speed per second. Tall invisible walls (`BackstretchTrack.CollisionWalls`) keep wrecks on the track.
- **Blowovers:** physics only. A car travelling backwards gets air lift under its leading end (speed²) and flips by itself. Airborne cars get air drag on falling and tumbling, so they float down like a feather. They are now rarer than the old scripted version (0 in two 12-bot races), so tune `AERO_LIFT` if needed.
- **Drafting (Backstretch Battles):** stacks along lines: 0.28 from a single car, 0.42 train cap, range 85. Catch-up (from the BB update log): cars more than 60 studs behind the leader get up to 30% drag relief, full strength at 510 studs back.
- **Draft lines:** each car's slipstream is drawn on the road in its colour, toggled in Settings.
- **Camera:** the standard Roblox camera (Custom, subject = your car hull; zoom range 28-90 while racing, restored afterwards). While racing, the client sets the player attribute `Cinematic101Active` (client-side only), so the main game stands down exactly as it does for ultimate cutscenes: CityShoulderCamera, HUDs, voice lines and weather.
- **Ability key:** Space (gamepad X, touch button). Thrown objects (batarang, shield, web, arrow, slash, omega beam) and the dropped TNT and Joker box are about 2x bigger, with hitboxes scaled to match.
- **Collision groups:** `BSRace1-4` (one per concurrent race; practice shares the road with the main race), `BSGhost` (recovering and finished cars). Clients hide other races' cars locally.
- **Studio dev hook:** `ServerStorage.BackstretchDev` (BindableFunction): `:Invoke("botRace", playerName?, botCount?)`, `:Invoke("stats")`.

## Tuning
- Handling, draft, contact, pitting, blowovers, flow and rewards: `bs/Config.lua`
- Abilities (kind, cooldown, numbers, text): `bs/Heroes.lua`; handlers in `bs/Abilities.lua`; universal caps (`ABILITY_UNLOCK`, `MIN_ENGINE`, `MAX_SHOVE`, `DISPLACE_PROTECT`...) in Config.

## Abilities
40 cars, one activated ability each. The owner's ABILITY REVISION replaces 12 entries: Iron Man Broadside Repulsors, Flash Speed Force Circuit, Black Adam Chain Lightning, Doctor Strange Cross-lane Portals, Sasuke Amenotejikara, Sonic Spin Guard, Aang Air Vortex, Hulk Thunderclap, Magneto Polarity Field, Wolverine Claw Turn, GL Construct Divider, Goku Kamehameha Sweep. The full list is in `Heroes.lua`.
