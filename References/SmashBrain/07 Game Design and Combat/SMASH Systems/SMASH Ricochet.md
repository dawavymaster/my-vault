---
title: SMASH Ricochet
tags: [game, ricochet, mode]
date: 2026-10-18
---
# SMASH: Ricochet (Ricochet300)

Bouncing hero-ball duel mode inside the Smash Universe place, adapted from the owner's "Ball vs Ball" reference video. Built 2026-10-18. Isolated from the main game: own lobby, remote, DataStore and player attribute. Not saved or published by Claude; the place is in Team Create, so edits sit in the Team Create session until the owner publishes.

Related: [Game overview](INDEX.md) · [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md) · [Timeline](../../99%20Vault%20Administration/History/Timeline.md) · [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md)

## Where it lives
| Part | Path |
|---|---|
| Shared config + heroes | `ReplicatedStorage.Ricochet.Config`, `.Heroes` |
| Client modules | `ReplicatedStorage.Ricochet.Client.FX / Render / UI` |
| Client bootstrap | `StarterPlayer.StarterPlayerScripts.RicochetClient` |
| Server | `ServerScriptService.Ricochet` (`RicochetServer` script; `Sim`, `Mechanics`, `MatchService`, `Data` modules) |
| Remote | `ReplicatedStorage.Ricochet.Net` (created at runtime) |
| Lobby | `Workspace.RicochetLobby` (Hall of Justice rotunda meshes copied to Z+2000; stations, barriers, signs, 2x hero statues at runtime) |
| Dev tools | `ServerStorage.RicochetTools` (`Sync`, `Balance` headless sweep, `MatchTest` multiplayer harness) |
| Source of truth | session folder `ricochet/src` (synced into Studio over a localhost file server) |

## Loop
Lobby → queue (Station A/B consoles or QUICK MATCH) or PRACTICE vs bot → hero pick (3 cards, 30 s, auto-pick; practice shows the whole roster) → aim (arrow + LOCK AIM, 15 s, auto-launch) → 3-2-1 → combat → round result → next round. Three hearts each; health and hazards reset every round. Sudden death (x2 damage) announced at 60 s, forced result at 90 s (higher health wins, exact tie = double KO). Double KO costs both a heart, unless that would eliminate both, then the round is replayed as a decider. Match result: Rematch / Return to lobby; leaving or disconnecting forfeits.

## Rules
- Server-authoritative fixed 60 Hz 2D simulation, 20 Hz snapshots, client interpolation (0.12 s). Wall reflection with small jitter, circle collision with overlap correction, swept checks for fast projectiles, per-target hit cooldowns, per-owner hazard caps, everything cleared at round end.
- Ball radius 3.6 (owner asked for bigger balls twice), board 40 x 46, base speed 21. Collision damage 6 scales with each ball's own speed.
- Aimed attacks show a short aim line and lock their direction; a foe that bounces out of the line escapes (owner: "not 100% aimbot").
- Owner 2026-10-18: Superman, Darth Vader, Wolverine and Green Lantern get fuller kits; everyone else keeps one automatic mechanic. No buttons in combat.

## Roster (25) and kits
Dexter (Dark Passenger lunge), Walter (toxic flask cloud), Superman (laser vision + frost breath), Batman (batarang), Spider-Man (web strands), Flash (Speed Force), Green Lantern (construct rotation: hammer, wall, fist), Iron Man (homing missile), Thor (lightning strike), Hulk (smash collisions), Wolverine (claws + pounce), Darth Vader (lightsaber + Force choke), Goku (Kamehameha), Gojo (Infinity barrier), Homelander (laser sweep), Kratos (Blades of Chaos), Captain America (ricochet shield, real shield model), Wonder Woman (lasso yank), Cyclops (ricocheting optic blast), Thanos (power wave), Deadpool (pistol burst), Naruto (shadow clone), Storm (tornado), Venom (tendril lash), Joker (time bombs). Tuning lives in `Heroes.lua`; the HUD shows a cooldown meter per hero (plate + under the ball).

## Visuals
Client-only stage far from every map (`Config.STAGE_ORIGIN`), Inked Steel board (gunmetal frame, gold lip, ink outline, restrained halftone), SMASH preview models as avatars and card renders, health numbers in a screen overlay above all effects. Effects are native spatial ParticleEmitters / Beams / Trails reusing the Forge-style `ReplicatedStorage.VFXLibrary165` templates; GL constructs are parts (allowed). VFX Forge's editor itself was not operated.

## Progression
Credits, wins, XP, cosmetic trails (Ink, Gold Leaf, Ember, Frost, Venom, Royal). DataStore `SmashRicochet_v1`; session-only fallback when unavailable. Rewards granted once per match id.
