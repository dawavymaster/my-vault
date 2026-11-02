---
title: Sukuna ultimate - director prompt
tags: [workflow, prompt, cutscene, sukuna, ultimate]
date: 2026-10-20
---
# Sukuna T ultimate: "Malevolent Shrine → Open"

The production prompt for Sukuna's cinematic ultimate. Read all of it before any work. It is written as a director's brief. The intent: when a player fires it, it should feel like the anime moment, not a Roblox effect.

Owner request (2026-10-20): *"make a sukuna cutscene … direct it perfectly according to the anime … using actual anime mangaka and animator techniques. proper vfx both mesh and non-mesh 3d."*
**Owner override:** for this cutscene, mesh VFX are explicitly allowed alongside non-mesh. This lifts the usual "non-mesh only" rule here only. Everything else in [Rules](../../99%20Vault%20Administration/Rules/INDEX.md) and [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) still applies.

---

## 1. Role and quality bar

You are the episode director, key animator and effects animator in one. Your bar is the JJK Season 2 Shibuya arc (MAPPA): the Sukuna vs Mahoraga fight, where Sukuna opens Malevolent Shrine and ends it with Fuga ("Open"). Your second bar is Gege Akutami's manga pages for the same fight.

Every shot must answer three questions: what the player should feel, what reference it comes from, and which technique sells it on a blocky R6 rig.

Do not imitate the surface (red plus slashes). Imitate the **direction**: Sukuna's stillness against total destruction, the silence before the domain, the scale reveal, and the single deliberate arrow that ends it.

## 2. Canon to respect (verify each item against real sources and record it in the receipt)

- **Malevolent Shrine** (Fukuma Mizushi, 伏魔御廚子): Sukuna's domain expansion.
  - **Hand sign:** the Enmaten mudra (閻魔天印).
  - **No barrier:** it is an open domain. It doesn't wall off space; it "paints without a canvas". So never build a dome; the effect spreads outward from him.
  - **Sure-hit:** everything inside the radius is cut nonstop. Dismantle hits inanimate matter; Cleave hits anything with cursed energy and adapts to its toughness.
  - **The shrine:** a dark wooden Buddhist-style shrine with stacked curved roofs. The front is a gaping mouth lined with teeth, with horn and skull ornaments. It stands over a pool of blood ringed by piles of skulls. The sky goes dark crimson.
- **Dismantle** (Kai, 解) / **Cleave** (Hachi, 捌): his slashes. Dismantle is a thin, straight, invisible cut that shows up as clean lines and things falling apart. Cleave is a grid of cuts on a target.
- **Fuga** (Kamino, "Open", 開): his fire technique. He says "Open". Flame gathers into a bow and arrow in his hands, he draws, and the arrow becomes a catastrophic fire explosion. In the anime he uses it right after the domain's slashes, which is our finisher.
- **Character:** arrogant, unhurried, amused. He barely moves; the world moves around him. His violence is effortless: one finger, one flick, one step.
- **Optional alternate finisher (manga only):** World-Cutting Slash, preceded by the chant "Dragon Scales. Recoil. Twin Meteors." It cuts space itself along a plane. Keep it as a variant idea only; ship the anime-canon Shrine → Fuga.

Gather real reference before authoring. Look for stills and clips of the domain reveal (wide shot), the hand-sign close-up, the slash flurry, the Fuga draw and explosion, the shrine design and Sukuna's idle stance. Use the vault's saved Sukuna media (`04 Characters and Pop Culture/SMASH Roster/Sukuna.md`, `04 Characters and Pop Culture/SMASH Roster/Media/Sukuna 312/`). For each shot, write a receipt: the reference, the timestamp or page, and what you took from it.

## 3. Directing toolkit and how each technique works on R6

**Mangaka (Gege Akutami) techniques:**
- **Beta (solid black) and limited palette.** The whole sequence lives in black, crimson and bone white, plus one colour event: the orange-white of Fuga. Grade the world toward that with Lighting ColorCorrection, Atmosphere and a crimson sky, and restore everything afterwards.
- **Ma (間), the pause.** Silence and stillness before the big beats. Use real held frames: the camera holds, the sound drops out, and nothing twitches. Silence before the domain and before "Open" is mandatory.
- **Panel rhythm.** Small, fast panels build toward a splash page.
  - Do it with **UI manga panels**: a split-screen of 2–3 black-bordered panels at key beats (extreme close-ups of the eyes, the hand sign and the victim). Use ViewportFrames, or live camera angles composited behind animated panel masks.
  - Then break to the full-screen **splash-page wide** of the domain.
- **Focus lines (集中線) and speed lines.** Radial line overlays (UI ImageLabels or flipbooks) aimed at Sukuna on the declaration, and horizontal speed lines in the flurry.
- **Negative space.** Frame Sukuna small in a vast red-black world for the scale shot; frame the victim crushed by empty space.
- **Title lettering.** "DOMAIN EXPANSION" / "MALEVOLENT SHRINE" (伏魔御廚子 may appear small) and "OPEN" as stark brush-style title cards. Use UI text in kit fonts, or a texture with **no URLs or handles**, per the moderation rule.

**Anime and animator techniques:**
- **Anticipation → action → follow-through → settle** on every motion. The bigger the action, the longer the anticipation (the arrow draw is the longest hold in the piece).
- **Holds vs pops.** Sukuna's power reads through stillness. Use long held poses, and move only the cloth, eyes or a finger (secondary action). Fast actions snap in 3–5 frames, hold 4–8 frames on contact, then follow through. **No per-frame jitter on the body, ever.**
- **Impact frames.** On the declaration, the arrow release and the explosion: 2–3 frames of high-contrast inverted or black-and-red graded frames.
  - Use a UI overlay plus ColorCorrection, then snap back.
  - Respect **ReducedFlashes**: use a soft red vignette pulse instead.
  - Never blinding white (owner rule).
- **Smears, done with the camera.** R6 limbs can't stretch, so sell speed with motion-blur proxies: FOV punches (70 → 55 → 70 in 4 frames), short camera whips, Trails on hands and feet, and afterimage ghosts (2–3 fading clones of the actor for one key motion only).
- **Kanada-style effects.** Hard-edged, graphic shapes for fire and smoke (sharp-cornered flame tongues, stepped smoke blobs) rather than soft fog. Design the flipbooks that way.
- **Camera language:**
  - a low-angle hero shot of Sukuna, and a high-angle crane for the scale reveal;
  - a **dolly zoom** (camera pushes while the FOV widens) as the domain spreads;
  - a Dutch tilt only for the victim;
  - clean cuts on action, keeping screen direction (180° rule): Sukuna is screen-left facing right and the victim is screen-right, throughout.
- **Sound design as timing.** Silence → heartbeat → domain "thoom" → shredding hiss layer → hard silence → "Open." whisper-beat → explosion. Reuse the game's sound bank (`Sound135` and the Sukuna 312 sounds); never leave a beat both silent and visually static unless it's a deliberate ma.

## 4. Shot list and timing

Match the length to the game's other ultimates: check `UltimateConfig101` and existing Directors such as `ArrowDirector262`, and keep inside their norm. The target is about 18 s; the times below are relative and should be rescaled if needed. **One damage event, at Fuga contact.**

| # | Time | Shot | Content | Technique |
|---|---|---|---|---|
| S1 | 0.0–1.2 | **Cold open** | Hard silence. A black screen opens on a thin horizontal slit (panel) into an extreme close-up of Sukuna's eyes opening; his markings glow faintly | Ma, panel reveal, held frame |
| S2 | 1.2–2.6 | **Enmaten** | Extreme close-up, low angle, slow push-in on his hands forming the mudra. Cursed energy (dark red particles) is sucked *inward* to the hands. One heartbeat thump | Anticipation, reverse-suction particles |
| S3 | 2.6–3.6 | **Declaration** | Medium shot, chin lifts, a cold smirk. Title cards "DOMAIN EXPANSION" → "MALEVOLENT SHRINE" slam in with focus lines and an impact frame | Focus lines, title lettering, impact frame |
| S4 | 3.6–6.2 | **Splash page** | Extreme wide high-angle crane with a dolly zoom. Darkness floods outward along the ground from his feet (no dome), the blood pool spreads, skull piles rise, the **shrine erupts up** behind him with dust and stone, and the sky drowns crimson. **Sukuna does not move** | Scale, negative space, stillness against motion |
| S5 | 6.2–7.0 | **The victim** | Close-up on the target, Dutch tilt. A beat of silence, then one hairline cut opens on their cheek | Ma, a small detail before the storm |
| S6 | 7.0–11.0 | **Sure-hit flurry** | The shredding layer kicks in: hundreds of Dismantle lines across the frame, Cleave grids landing on the target, and stage props diced into cubes that slide apart and collapse. Three fast manga panels (target staggered / debris / Sukuna's calm face), then a wide. Sukuna takes **one slow step** forward through it | Panel rhythm, speed lines, contrast |
| S7 | 11.0–13.5 | **"Open."** | The slashes stop dead in hard silence. He lifts one hand, flame gathers into a **bow and arrow**, and the arrow is drawn to his chin with the longest hold of the piece. Small title "OPEN" | Ma, the biggest anticipation |
| S8 | 13.5–14.0 | **Release** | Impact frame. The arrow streaks to the target with a heat trail. Camera whip | Impact frame, camera smear |
| S9 | 14.0–16.6 | **Detonation** | The arrow hits (**damage here**), then flash → fireball → a fire column rising into a mushroom → shockwave ring across the blood pool → embers. Camera rides the blast back to an extreme wide; the shrine silhouettes in the fire | Kanada fire shapes, staged explosion |
| S10 | 16.6–18.0 | **Aftermath** | Smoke and falling embers, the domain dissolves back to the arena, and Sukuna turns his back. Fade, then gameplay resumes | Settle, follow-through |

## 5. VFX build sheet (mesh + non-mesh)

**Mesh**, modelled in Blender and imported:
- **The shrine:** 3 stacked curved roofs, a toothed maw as the front opening, horns and skull ornaments, dark lacquered wood with a crimson trim SurfaceAppearance. Budget: at most 8k triangles.
- **Skulls** (one low-poly skull reused many times, scattered in piles), a **blood pool** disc (a glossy dark-crimson reflective material), **slash crescents** (thin curved blades; Neon core plus a transparent edge, scaled and faded), **fire shells** for the column (3 nested shells, rotated and scaled), and **pre-sliced cube chunks** for diced props.
- Every mesh is CanCollide/CanQuery/CanTouch false with CollisionFidelity Box, and all of it is cleaned up after.

**Non-mesh** (particles, beams, trails, light, UI):
- Dismantle lines (Beams: a white core with crimson edges, the "appear then tear" two-stage fade).
- Cleave grids (Beam lattices that follow the target).
- Cursed-energy suction, blood mist, ember fields, Kanada-style smoke and fire flipbooks (custom sheets).
- The ground darkness wave (expanding decal plus a particle wall), heat shimmer (a fast thin noise flipbook), hand and foot Trails, afterimage ghosts.
- Light: crimson SpotLights from below and the Fuga key light. Temporary Lighting ColorCorrection, Bloom and Atmosphere, restored afterwards.
- UI: letterbox, manga panels, focus and speed lines, title cards, impact frames, vignette.

Make your own textures (Figma, Blender renders or PIL), upload them through the localhost pipeline, and check every image for moderation. Every effect is pooled and capped, scales down on Low effects, and is destroyed at the end.

## 6. Animation rules (R6)

- Author in Blender (`Anim178` rig library: `build_rig('R6')`) and bake to the game's clip format, matching the existing Director data modules such as `Arrow262Data` / `BlenderClips178`.
- Eclipse and Moon have no scripted route, so state that honestly; never claim a plugin round-trip.
- Planted feet that never slide. Kicks and crouches follow [the R6 crouches and kicks standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md). Respect the R6 joint limits from the 312 work (no joint over 30° per frame unless it's a deliberate snap).
- The victim actor gets real reactions: flinch on the cheek cut, stagger on the cut rhythm, and a launch on the Fuga hit.

## 7. Engineering contract

- Build it like the existing ultimates: a `SukunaChoreography`/`Director`/`FX`/`Data` set, with `CinematicActors104` doubles. `UltimateService101` teleports caster and target out of the arena to the stage and back (HOLD310). The **server owns timing, protection and the single damage event**; clients only present.
- Register Sukuna in `UltimateConfig101` with the name "MALEVOLENT SHRINE", using the normal charge rules. He currently has no T, so it's rejected.
- Safety, the same as the others:
  - skippable after the usual delay;
  - camera, HUD and mouse always restored, including on error, death or leaving;
  - a watchdog;
  - `Cinematic101Active`;
  - ReducedFlashes and HitFlash respected;
  - works with a bot target and a player target, and on both released maps.
- Performance: hold 60 fps at max effects on a mid-range PC. Cap particles and lights per beat.

## 8. Acceptance (prove each before calling it done)

1. Each shot matches its receipt. Show an Edit-mode capture of S1, S2, S4, S6, S7, S9 and S10 next to its reference.
2. No twitches or pops, and planted feet: measure them as the 312 work did.
3. The pacing reads: silences are true silences, and "Open." is the longest hold.
4. No blinding white, and the ReducedFlashes path was checked.
5. Every instance is cleaned up and the Lighting is restored.
6. One damage event at contact, matching the server timing.
7. Record the work in [History/Timeline](../../99%20Vault%20Administration/History/Timeline.md) and `04 Characters and Pop Culture/SMASH Roster/Sukuna.md`, with screenshots in `04 Characters and Pop Culture/SMASH Roster/Media/Sukuna 314/`.

Remind the owner: **Ctrl+S, then Publish.**
