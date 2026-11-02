---
title: Portals 322
tags: [vfx, non-mesh, portal, tutorial]
date: 2026-10-22
---
# Portals 322

## For players
The two training portals are now real 3D energy portals instead of flat panels: a thick electric rim, a swirling vortex of light streaks pulled into a deep tunnel of rotating rings, fog and a glowing vanishing point, with lightning crackling across the rim. Walking in plays an electric shock ring, a puff of sparks and a whoosh.

- **Lobby arch** (Hall of Legends, `UniverseLobby.TrainingPortal`) leads to the Batcave training grounds.
- **Batcave exit** (spawn balcony, `TrainingGrounds.TutorialExit321`) leads back to the lobby. It has no stone frame, so the rim is its frame, and the LOBBY sign floats above it.

## Owner direction
- First ask: "can you make it an actual portal using non mesh vfx, make the vfx 3d".
- After seeing the first Batcave version: "remove the gold bit, make the portal thicker and cooler more lines and better VFX". So there is **no gold**, both portals share one electric palette, the rim is thick, and there are many more lines.

## Where
| Piece | Path |
| --- | --- |
| Lobby FX objects | `workspace.UniverseLobby.TrainingPortal.PortalFX322` |
| Batcave FX objects | `workspace.TrainingGrounds.TutorialExit321.PortalFX322` (inside the trigger part, so the Batcave rebuild keeps it) |
| Animation (client only) | `StarterPlayerScripts.PortalFX322` |
| Edit-time builder | `RobloxGames/StudioBackups322/PortalFX322_build.lua` (re-run in Edit to rebuild both; it loads the client script for the shared geometry) |
| Source copy | `RobloxGames/StudioBackups322/StarterPlayerScripts.PortalFX322.lua` |

The tutorial scripts were not touched. They still use `TutorialPortalTrigger321` (lobby) and `TutorialExit321` (Batcave) as triggers.

## How it is built (per portal)
Non-mesh only: Beams, ParticleEmitters, Trails, one PointLight, and invisible anchor Parts (anchored, CanCollide/CanQuery/CanTouch off, Locked).

| Layer | Carrier | Notes |
| --- | --- | --- |
| Rim | 10 elliptical layers x 2 Beams | Different radii and depths (a torus about 3.5 studs thick): bright white-cyan inner edge, cyan energy layers, violet and deep-blue soft outer glow, one dark inner shadow band. TextureSpeed makes the energy flow round the ring; widths flicker. |
| Vortex lines | 30 Beams | Thin spiral streaks from under the rim into the tunnel, each with its own depth, twist, spin and texture flow speed. The client slides them round the rim. |
| Tunnel | 8 ring parts x 2 arcs | Broken rings receding into the depth, smaller and bluer/darker deeper in. All swirl the streaks' way, faster deeper in (Spin 2.2 to 5.35 rad/s; 322w, after the owner saw the inner lines standing still. The old counter-rotating values are kept in `SpinOrig322`). |
| Lightning | 4 pooled Beams | Random arcs across the rim (one re-roll flicker, then rest). They become the expanding shock ring on pass-through. |
| Particles (8) | InStreaks, FogDark, FogGlow, Core, Leak, 2 rim Sparks, Puff | Inward streaks are VelocityParallel with Squash, born on a front cap and pulled in by negative Drag. FogDark keeps the tunnel dark even in the white lobby. Core is the pulsing vanishing point. |
| Comets | 2 Trails | Orbit the rim in opposite directions. |
| Light | 1 PointLight | Cyan, pulses gently on the floor and frame. |

Palette (both portals): white-cyan core `#CFF8FF`, electric cyan `#38D2FF`, deep blue `#123A8C`, violet `#7A5CFF`, dark fog `#0A1640`. LightEmission stays at 0.75 or below; Bloom thresholds in Lighting are 1.35+.

Textures are existing game uploads (VFXTextures181/165): energy strip, trail soft, wind strip, lightning strip, spark dot, spark streak, orb, smoke. Whoosh = Sound135 `magicSwoosh` (rbxassetid://9116411685).

## Runtime rules (StarterPlayerScripts.PortalFX322)
- Animates only within 120 studs of the local player; emitters are switched off further away.
- Low graphics (saved quality 1-4) halves every emitter rate and the lightning frequency.
- Seen from behind, the tunnel (streaks, rings, fog, core) hides. Seen from the side, the tunnel depth is squeezed so it never pokes out past the rim (Roblox has no stencil; depth only shows where the opening reveals it).
- Pass-through: a character entering the trigger box plays the burst once (2.5 s debounce). The whoosh is 2D for the local player (they are teleported straight away) and 3D at the portal for others.
- It hides the old 321 flat panel (`Energy321_*` SurfaceGuis, `Motes321`, `Glow321`) on the portal parts. `Tutorial321.BuildPortals` only re-adds missing pieces, so disabling sticks.

## Site constraints
- **Lobby:** the arch's back plate `T315_Portal_Recess` is now invisible (old value in its attribute `Transparency322v`), so the tunnel shows through the opening. The tunnel is 14 studs deep; the wall behind is about 15.7 studs back.
- **Batcave:** the balcony rail is about 4 studs behind the exit, so that tunnel uses forced perspective: ring sizes for a 14-stud tunnel, squeezed into 3.9 studs (`squash = 0.28` in the builder). The old LOBBY label was re-created above the thicker portal (`PortalFX322.Sign`).

## Budget
70 Beams, 8 ParticleEmitters, 2 Trails, 1 PointLight per portal. The client pose costs about 0.1 ms per frame for the nearby portal (measured in Edit).

## Not yet verified
- Play-mode look and feel (animation, lightning, the burst on a real teleport) needs the owner's playtest.
- Performance in Play is unprofiled (CLEANUP-15).

Related: [Tutorial](Tutorial.md), [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md), [VFX deep dive](../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md)
