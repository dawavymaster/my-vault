---
title: Cutscene and VFX references
tags: [references, cutscenes, vfx]
date: 2026-10-11
---
# Cutscene and VFX references

> 2026-10-11 update: For long-form direction, use the [Cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md) and [new video study](Wydkendrixk%20cinematic%20reference.md). The new guide corrects older blanket camera/easing rules and post-processing assumptions. Saving or reading these notes does not authorize implementation.


The owner sent 8 videos of top-quality Roblox cutscenes and VFX (2026-10-11). Claude pulled frames out of each one with headless Blender and studied them. **This note is the quality bar for every ultimate, cutscene and big effect in Smash Universe.** Read the [Playbook](#playbook-for-smash-universe-cutscenes-and-vfx) before you build one.

- Videos: `01 Cutscenes/References/cutscene-vfx/videos/` (8 mp4 files).
- Frames: `01 Cutscenes/References/cutscene-vfx/frames/<video>/`. File names end in the timestamp, so `sukuna-02.58s.jpg` is 2.58 s into the clip. Each folder has 10 to 16 frames; only the most useful ones are embedded below.

---

## 1. Sukuna cutscene showcase (11 s, 60 fps)
**What it is:** a Roblox Studio ultimate cutscene with a black-and-white world, red as the only colour, and anime-style impact frames. The cinematic itself runs from 1.1 s to 8.2 s, so about 7 seconds.

![Gameplay before the trigger](../../01%20Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-01.03s.jpg)
![Cut to a black-and-white close-up while red smoke creeps in](../../01%20Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-01.25s.jpg)
![Impact frame: white silhouette on black, with slash lines](../../01%20Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-02.58s.jpg)
![Radial zoom with an eye glint](../../01%20Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-05.63s.jpg)
![Low-angle hero pose against a bright red sky](../../01%20Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-06.23s.jpg)
![Final pose with glowing red rings](../../01%20Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-07.93s.jpg)

**Beat timing, read frame by frame:**
| Time | Shot |
|---|---|
| 1.03 s | Wide gameplay shot. |
| 1.17 s | Hard cut to a medium close-up. The world is fully desaturated, and red smoke wipes in over about 0.25 s. |
| 1.42 to 2.1 s | Extreme low-angle close-up (Dutch tilt of about 15°). Red glow underneath, embers rising. Slow push-in. |
| 2.17 to 2.42 s | The exposure ramps up until the hero washes out pink-white (about 0.25 s). |
| 2.50 s | One frame of inverted colour (teal), used as the "snap". |
| 2.58 to 4.8 s | **Impact-frame strobe.** Pure white hero on pure black, or the reverse, with thin black and white slash lines all around. The two versions alternate every 5 to 10 frames, with red splashes in between. |
| 4.83 to 4.93 s | Short white-out. |
| 5.03 to 5.23 s | Near-black frame where only rim highlights are visible (a silhouette shot). |
| 5.33 to 6.03 s | Radial zoom blur, all red. A star glint flashes on the face. |
| 6.13 to 6.63 s | Hero shot from below against a bright pink sky, red "wings" behind. |
| 6.73 to 7.93 s | **Rapid cuts about every 0.1 s:** extreme close-ups of hands, hood and slashes. Ends on the hero framed by glowing red ring shapes. |
| 8.2 s | Back to the gameplay camera. |

**Lessons**
- A **limited palette** sells it: a grey world plus one element colour. In Roblox that is `ColorCorrectionEffect.Saturation = -1`, with the red coming from Neon/emissive parts and lights.
- **Impact frames** (two-tone silhouettes plus slash lines) make the hit land harder than any particle can. Keep them as short strobes, never long holds.
- **Cut rhythm speeds up**: opening shots last 0.3 to 0.8 s, the climax cuts every 0.1 s, and the final pose is held about 0.3 s.
- **Camera**: extreme low angles, a Dutch tilt, close-ups that crop the hero's body, and push-ins. The hero is never shown small and centred in the middle of the cinematic.

---

## 2. Asta Evo ultimate cutscene, Anime Apocalypse (14 s, 30 fps, vertical)
**What it is:** an anime-game ultimate, uploaded as a vertical clip with the 16:9 picture in the middle (frames are cropped to that picture).

![Demon silhouette against a giant sun](../../01%20Cutscenes/References/cutscene-vfx/frames/asta/asta-01.07s.jpg)
![Dark silhouette with glowing red cracks](../../01%20Cutscenes/References/cutscene-vfx/frames/asta/asta-02.13s.jpg)
![Rage close-up graded red and white](../../01%20Cutscenes/References/cutscene-vfx/frames/asta/asta-05.27s.jpg)
![The sphere held still on black just before the slash](../../01%20Cutscenes/References/cutscene-vfx/frames/asta/asta-09.50s.jpg)
![A blue beam cuts through the sphere](../../01%20Cutscenes/References/cutscene-vfx/frames/asta/asta-09.80s.jpg)
![Spark and shard explosion flying at the camera](../../01%20Cutscenes/References/cutscene-vfx/frames/asta/asta-12.93s.jpg)

**Structure**
- 0 to 4 s: **slow reveal**. The hero is a black silhouette in front of a huge glowing sun, then a dark figure with emissive red cracks and eyes. The darkness makes every glow read.
- 4.5 to 9 s: **emotion close-up**. The face fills the frame, with a heavy red and white two-tone grade, motion blur and a shaking hand-held feel.
- 9.5 s: **0.3 s of total stillness**: a lone sphere on black. That pause is the anticipation.
- 9.8 to 10.5 s: a straight blue beam slices through the sphere, and fire flares burst off the edges.
- 11 to 12 s: white-out with a slow fade back to clouds and sky.
- 12.5 to 13.6 s: shards, sparks and fire fly at the lens, then embers drift and everything fades to black.

**Lessons**
- **Silhouette plus emissive** reads best: a dark body with glowing lines (Neon parts or SurfaceAppearance emissive) in front of a bright backdrop.
- **Hold still just before the big hit.** Contrast in motion matters as much as contrast in light.
- The big impact gets an **aftermath** (embers drifting, a fade), so it doesn't just stop.

---

## 3. Rell Seas vs Blox Fruits gravity cutscenes (16.5 s, split screen)
**What it is:** the same gravity ultimate shown side by side. On top is Blox Fruits, with saturated sprite effects and the HUD left on screen. Below is Rell Seas, with physical rocks and clean framing.

![Blox Fruits: gravity dome and ripple rings on the ground](../../01%20Cutscenes/References/cutscene-vfx/frames/rell/rell-bloxfruits-01.05s.jpg)
![Blox Fruits: black-hole star with a purple corona](../../01%20Cutscenes/References/cutscene-vfx/frames/rell/rell-bloxfruits-05.60s.jpg)
![Blox Fruits: meteor in space](../../01%20Cutscenes/References/cutscene-vfx/frames/rell/rell-bloxfruits-06.20s.jpg)
![Blox Fruits: the meteor breaks into mesh debris](../../01%20Cutscenes/References/cutscene-vfx/frames/rell/rell-bloxfruits-11.37s.jpg)
![Rell Seas: the hero rides a floating rock island](../../01%20Cutscenes/References/cutscene-vfx/frames/rell/rell-rellseas-04.13s.jpg)
![Rell Seas: vortex swirl in the sky](../../01%20Cutscenes/References/cutscene-vfx/frames/rell/rell-rellseas-12.90s.jpg)

**Lessons**
- **Rell Seas looks more cinematic** (and matches the owner's taste): real mesh rocks lifting off the ground, debris orbiting the hero, a low camera near the feet, a real sky behind, and no HUD.
- **Blox Fruits wins on spectacle**: cosmic scale (pulling a meteor down from space), black-hole cores with bright coronas, radial light rays, and mesh debris chunks when the meteor breaks.
- Both use the same **chain of escalation**: ground ripple, then lifting the hero, then a sky or space shot, then the projectile coming in, then impact and fire, then a white-out.
- **Always hide the HUD during a cinematic.** Blox Fruits looks cheaper because of the on-screen UI.
- Cutting to a **space or sky shot** in the middle of the cinematic shows the scale of the power.

---

## 4. "How To Make Cutscenes Like A Pro", Roblox Studio tutorial (9.5 min)
**What it is:** a tutorial on the camera-rig method. Its demo cutscene runs from 42 to 48 s.

![Demo: impact frame with a jagged red burst](../../01%20Cutscenes/References/cutscene-vfx/frames/tutorial/tutorial-44.25s.jpg)
![Demo: dark shot with red wings framing the hero](../../01%20Cutscenes/References/cutscene-vfx/frames/tutorial/tutorial-44.75s.jpg)
![Demo: speed-line dash with afterimages](../../01%20Cutscenes/References/cutscene-vfx/frames/tutorial/tutorial-45.75s.jpg)
![Demo: low angle on the feet with radial streaks](../../01%20Cutscenes/References/cutscene-vfx/frames/tutorial/tutorial-48.25s.jpg)
![CameraRig hierarchy in the Explorer](../../01%20Cutscenes/References/cutscene-vfx/frames/tutorial/tutorial-explorer-115.77s.jpg)
![AnimPlayer code: weld the rigs and drive the camera every frame](../../01%20Cutscenes/References/cutscene-vfx/frames/tutorial/tutorial-code-424.45s.jpg)

**What the tutorial shows on screen**
1. **What you need:** the player animation, a camera rig, and a camera animation.
2. **CameraRig model**: a `HumanoidRootPart` with a Motor6D named `Cam` that drives a `Cam` part. The Cam part carries a SurfaceGui/Frame so you can see which way it faces. The model also has an `AnimationController` with an `Animator`, plus `AnimSaves` (Moon Animator). The hero and the camera are **animated together in Moon Animator**, then exported as two Animation objects, `Hum` and `Cam`.
3. **Storage**: `ReplicatedStorage.CinematicAnimations.Example1` holds `AnimPlayer` (a ModuleScript), `Cam`, `Hum` and `CameraRig`. A trigger part calls `animPlayer:PlayAnimation(char)` through a debounce.
4. **What AnimPlayer does** (code read from frames at 6:16 to 8:12):
   - Freezes the hero: `WalkSpeed = 0`, `JumpPower = 0`, `AutoRotate = false`.
   - Clones the CameraRig, finds `Cam`, `HumanoidRootPart` and the Animator, and parents the clone to workspace.
   - Loads `humTrack = animator:LoadAnimation(Hum)` and `camTrack = camAnimator:LoadAnimation(Cam)`.
   - `camRig:PivotTo(hrp.CFrame)`, then a `WeldConstraint` between the hero's HRP and the rig's HRP, so the shot is relative to the hero wherever they stand.
   - `cam.CameraType = Scriptable`, then `RunService.RenderStepped:Connect(function() cam.CFrame = camPart.CFrame end)`.
   - `humTrack:Play(0)` and `camTrack:Play(0)` start on the same frame. It waits `humTrack.Length`, destroys the rig, disconnects, sets `CameraType = Custom` and gives movement back.

**Lessons**
- **Animate the camera as a keyed rig alongside the body animation** rather than tweening positions by guesswork. That gives you exact sync, eased arcs and repeatable shots. Smash Universe already does this in Blender (see [Required tools per job](../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md)), so bake a camera bone or part next to the R6 rig.
- **Weld the rig to the hero's root** so the cinematic plays correctly anywhere in the arena.
- **Always restore everything** at the end: camera type, connections, walk speed, and any lighting or post-processing.
- The demo's style choices: impact frame, then a dark shot with wings, then speed lines with afterimages, then a cross-shaped light flash, then a low angle on the feet. That is about 6 shots in 6 seconds.

---

## 5. JJS-style VFX library suggestions (30 s, vertical)
**What it is:** a creator adds viewer-requested auras to a VFX library: an energy orb, an ice/freeze aura, ice fists and a flower aura.

![Energy orb: dark core, bright corona, orange light on the floor](../../01%20Cutscenes/References/cutscene-vfx/frames/jjs/jjs-05.00s.jpg)
![Energy orb pulse with star-shaped rays](../../01%20Cutscenes/References/cutscene-vfx/frames/jjs/jjs-05.27s.jpg)
![Ice aura hugging the body](../../01%20Cutscenes/References/cutscene-vfx/frames/jjs/jjs-12.38s.jpg)
![Ice fists crackling on both hands](../../01%20Cutscenes/References/cutscene-vfx/frames/jjs/jjs-17.53s.jpg)
![Flower aura with orbiting petals](../../01%20Cutscenes/References/cutscene-vfx/frames/jjs/jjs-21.65s.jpg)

**Lessons**
- **The energy orb recipe**: a black or dark core sphere, a bright corona ring around it, star-shaped ray spikes that **pulse** every few frames, sparks flying out, and a **big PointLight that tints the floor orange**. The light on the ground is half of the effect.
- **Auras hug the body.** Particles are emitted from body-part attachments with short lifetimes, with a light rim colour plus a few detail bits (frost shards, petals).
- Every element has **one palette and one shape language**: ice is pale blue with sharp shards, fire is orange with round sparks, flowers are pink with soft petals.

---

## 6. Chromatic Opus by Plebarae (17 s)
**What it is:** a showcase of a monochrome VFX move with chromatic (rainbow-prism) fringes, on a dark checker floor.

![Projectile trail with lightning-like wisps](../../01%20Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-01.83s.jpg)
![Impact frame: full white bloom with RGB fringes](../../01%20Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-02.37s.jpg)
![Pillar, ground ring and smoke ring](../../01%20Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-02.57s.jpg)
![A halo ring rises above the pillar](../../01%20Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-02.83s.jpg)
![Burst coming at the camera, with a colour-split vignette](../../01%20Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-07.17s.jpg)
![Ground shockwave ring with shards and debris](../../01%20Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-15.08s.jpg)

**Effect timing (60 fps)**
| Time | Event |
|---|---|
| 1.83 to 2.30 s | Travel: a bright head, a streak trail, and twisting wisps behind. |
| 2.37 to 2.43 s | **Impact frame**: the screen is mostly white bloom for 2 to 4 frames, with RGB edge fringes. |
| 2.50 to 2.60 s | A vertical pillar, a flat ground ring, a low smoke torus, and shards flying outward. |
| 2.70 to 3.00 s | A thin halo ring rises above the impact. |
| 3.0 to 4.1 s | Smoke thins out. Everything has cleared by about 1.5 s after the hit. |

**Lessons**
- **One hue plus white**, and the colour comes from **chromatic fringes**: a red-cyan screen-edge vignette and rainbow edges on the brightest shapes. That looks expensive while staying readable.
- Every hit has **5 or more layers**: flash, pillar, ground ring, halo ring, smoke torus, shards, debris (with small green leaf bits for contrast).
- **Camera shake and tilt on the hit**, then the shot settles.
- Every effect **clears within about 1.5 s**, which matches the owner's "no lingering effects" rule.

---

## 7. Ultimate VFX Pack by BZ1 Studios (3 min)
**What it is:** a showcase of a texture and asset library: impact bursts, shockwave rings, energy cores, stylised orbs, portals, ground-skill decals, vortex/storm/eruption volumes, lightning flipbooks and particle textures.

![Pack overview](../../01%20Cutscenes/References/cutscene-vfx/frames/bz1/bz1-03.12s.jpg)
![Shockwave ring textures](../../01%20Cutscenes/References/cutscene-vfx/frames/bz1/bz1-62.12s.jpg)
![Stylised orbs](../../01%20Cutscenes/References/cutscene-vfx/frames/bz1/bz1-93.18s.jpg)
![Vortex, blood storm and volcanic eruption](../../01%20Cutscenes/References/cutscene-vfx/frames/bz1/bz1-139.75s.jpg)
![Lightning flipbooks](../../01%20Cutscenes/References/cutscene-vfx/frames/bz1/bz1-155.28s.jpg)

**Lessons**
- These are mostly **flat textures**, so for Smash Universe they are **surface detail, never the body of an effect** (owner rule). Put the shockwave textures on Blender torus or disc meshes, use the orb textures on layered spheres, and use the lightning as `ParticleEmitter` flipbooks (`FlipbookLayout` Grid4x4/8x8, `FlipbookMode = OneShot`) for secondary sparks.
- The useful idea is the **library**: a reusable shelf of rings, cores, bursts and decals per element, so each ultimate starts from a kit. That kit already lives in FX135 and VFX181 (see [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md)).
- The 3D volumes (vortex funnel, eruption column) show how far stacked, rotating mesh layers can go.

---

## 8. VFX Pack 3 by Smile_Dev (60 s)
**What it is:** a showcase of ground-impact skills on a grey baseplate: crystal spikes, a lightning strike, a wind swirl, a purple ground ring, a lava field with light beams, purple slash arcs, and an ice star.

![Glossy orange crystal spikes erupt from a scorched hole](../../01%20Cutscenes/References/cutscene-vfx/frames/pack3/pack3-03.70s.jpg)
![The lightning bolt lands](../../01%20Cutscenes/References/cutscene-vfx/frames/pack3/pack3-06.08s.jpg)
![Light beams erupt from a lava crack field](../../01%20Cutscenes/References/cutscene-vfx/frames/pack3/pack3-24.33s.jpg)
![Ring, beams and embers over the glowing cracks](../../01%20Cutscenes/References/cutscene-vfx/frames/pack3/pack3-24.60s.jpg)
![Purple slash beam ripping along the ground](../../01%20Cutscenes/References/cutscene-vfx/frames/pack3/pack3-41.82s.jpg)

**Lessons**
- **Mesh spikes** (glossy, a gradient from light tip to dark base) rise in about 3 frames, hold 0.5 to 0.7 s, then sink or shrink. Each spike has a dark scorch decal, smoke and sparks at its base.
- The **lightning strike** builds up first: about 0.3 s of thin wisps, then 2 or 3 frames of bolt, then a flash, spikes and arcs.
- **Lava ground**: a black cracked mesh decal with glowing orange cracks, light beams shooting out at angles, a fast ring sweep, then embers. Cracks glow and fade; the beams last only 0.15 to 0.25 s.
- A grey, neutral test scene shows you whether an effect reads on its own. Test there before testing on a busy map.

---

## What makes these read as "high quality"
1. **Contrast**: a dark or desaturated world against one bright element colour, and bright effects against dark silhouettes.
2. **Layering**: every hit stacks a flash, a shockwave, a vertical element, debris, sparks, smoke and light. No single layer carries it.
3. **Timing contrast**: stillness before the hit, a 2 to 4 frame flash on it, fast follow-through, a slow aftermath.
4. **Camera authorship**: low angles, Dutch tilts, close-ups that crop the body, push-ins, whip cuts, shake only on impacts.
5. **Physicality**: real mesh debris, rocks, spikes and craters, and light that hits the ground.
6. **A clean frame**: no HUD during cinematics, the hero always readable, and a short return to gameplay at the end.

---

## Playbook for Smash Universe cutscenes and VFX
Concrete rules for building ultimates and cinematics. They work together with the existing system: per-hero `Director/Choreography/FX/Set/Sound` modules, tracks authored on an **18 s clock** and mapped to real time through `UltimateConfig101.AuthoredToReal`, and remote sets from CineSet132 (see [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)). **Owner rules win over the references**: geometry-built, physical, high-detail effects (Blender meshes plus Figma textures, no picture sprites as the body), element colours, **no blinding white or heavy bloom, nothing that blocks the screen**, and fast-clearing craters (see [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md)).

### A. Shot list template (about 6 to 9 s real time)
| # | Beat | Length | Camera | What happens |
|---|---|---|---|---|
| 1 | Trigger snap | 0.2 to 0.3 s | Hard cut from gameplay | Hide the HUD, freeze targets, start the grade tween (0.2 s). |
| 2 | Hero intro | 0.6 to 1.0 s | Low angle, medium close-up, slow push-in (FOV 70 to 55) | Aura starts, light from below, Dutch tilt of 8 to 15°. |
| 3 | Charge / anticipation | 0.8 to 1.5 s | Orbit 30 to 60° around the hero, or a crane up | Particles drawn inward, cracks spread, debris and rocks lift (Rell Seas), low rumble shake. |
| 4 | Signature insert | 0.3 to 0.6 s | Extreme close-up of eyes, hand or weapon | Star glint, emissive eyes, cloth or hair whip. |
| 5 | Stillness | 0.15 to 0.3 s | Locked camera | Effects pause or dim: the breath before the hit (Asta). |
| 6 | Release | 0.5 to 1.5 s | Smash cut or whip pan, then a **wide shot for scale** (sky or space shot if it fits) | Beam, meteor, slash. Impact-frame strobe of 3 to 6 short frames. |
| 7 | Impact | 0.3 to 0.6 s | Shake, FOV punch, optional slow-mo | 2 to 3 frame flash, shockwave, spikes, debris, light spike. |
| 8 | Climax cuts (optional) | 0.6 to 1.2 s | Cuts every 0.1 to 0.15 s | Close-ups of hits and poses (Sukuna). |
| 9 | Aftermath and return | 0.6 to 1.0 s | Wide hero pose, then a 0.3 to 0.5 s ease back to the player camera | Smoke, embers, grade back to normal, HUD back on. |

Rules of thumb: don't hold one shot longer than 1.5 s unless the camera is moving. Shots get shorter as the tension rises. The hero fills at least 40% of the frame height in every shot except the scale shots.

### B. Camera techniques (Roblox)
- **Keyed camera rig, the preferred method:** animate the camera next to the body in Blender (a camera bone or part on its own rig), export both, and play them on the same frame. Each frame, `cam.CFrame = camPart.CFrame`. Bind it with `RunService:BindToRenderStep("Cine", Enum.RenderPriority.Camera.Value + 1, fn)`, which is safer than a raw RenderStepped connection. Use `CameraType = Scriptable`, and pivot plus weld the rig to the hero's HRP (or the CineSet anchor) so the shot works anywhere.
- **Spline fallback:** place CFrame keyframe parts and interpolate with a Catmull-Rom curve, or tween a `CFrameValue` with `TweenService` (Quad/Quint easing, never Linear).
- **FOV punch on impact:** FOV 70 to 55 in 0.06 s, then back to 70 in 0.25 s (Quint Out). For a dolly-zoom feel, push the camera in while widening the FOV.
- **Whip pan:** rotate 60 to 90° in 0.08 to 0.12 s, and for those frames set `BlurEffect.Size` to 12 to 20, then back to 0.
- **Shake:** `math.noise`-based offsets of 0.3 to 1.2 studs and 1 to 3° roll, decaying exponentially over 0.25 to 0.4 s. **Only on impacts and rumbles**, never constant.
- **Speed ramp / slow-mo:** `AnimationTrack:AdjustSpeed(0.25 to 0.4)` for 0.2 to 0.4 s around the hit, then back to 1, with particle `TimeScale` matched. Keep the authored-clock mapping in sync.
- **Angles:** low angles for power, Dutch tilt (`CFrame.Angles(0, 0, math.rad(10))`) for intensity, over-the-shoulder for targeting, top-down only for showing area.
- **Clean frame:** hide the HUD (ScreenGuis `Enabled = false`) and restore it afterwards. Check that the camera doesn't clip into walls (keep CineSet stages clear).

### C. Post-processing tweens (always restore)
- **Grade:** `ColorCorrectionEffect` in Lighting. For an element-only look, set Saturation to -0.6 to -1 for the world and keep the element colours emissive. Contrast 0.2 to 0.5, and a `TintColor` toward the element colour. Tween in 0.2 s and out 0.4 s.
- **Flash:** `Brightness` +0.25 to 0.4 for **2 or 3 frames** (0.03 to 0.05 s). Tint it with the element colour rather than pure white (owner: no blinding white). **No white-out longer than 0.1 s.**
- **Bloom:** keep it modest (`Intensity` 1 or less, `Threshold` 0.9 or more), and only during the cinematic.
- **Depth of field for close-ups:** `DepthOfFieldEffect` with FocusDistance set to the hero, InFocusRadius 5 to 10, FarIntensity 0.4 to 0.7.
- **Blur:** only for whip pans and transitions (2 to 6 frames).
- **Chromatic look:** a thin red/cyan screen-edge vignette (a ScreenGui gradient frame at 0.85 transparency or more) during the climax only. Keep it light; it must never block the view.
- **Impact frames, built from geometry:** put the hero in front of a large black backdrop part (or white, for the inverted version) placed behind the hero relative to the camera. Add a `Highlight` with fill and outline (white or black, `FillTransparency = 0`, `DepthMode = AlwaysOnTop`). Add thin black or white wedge "slash" parts around the hero that exist only for those frames. Alternate the two versions every 3 to 6 frames for 0.2 to 0.4 s in total. Mark it **unverified in Studio**: check how Highlight interacts with ColorCorrection before relying on it.

### D. VFX layering recipe (per hit)
| Phase | Time | Layers (Roblox instances) |
|---|---|---|
| Anticipation | 0.3 to 0.8 s before | Inward-moving particles (`ParticleEmitter` with negative Speed, or attachments tweened toward the core), ground dust lifting, cracks starting (Blender crack mesh with an emissive texture), light dimming, low rumble. |
| Impact (frame 0) | 0 to 0.05 s | Core flash (a Neon sphere mesh scaling 0.5 to 3 in 0.05 s and fading), a `PointLight` spike (Brightness up to 3, the F.light cap; Range 20 to 40; tween off over 0.3 s), FOV punch, shake, impact frame. |
| Follow-through | 0.05 to 0.6 s | **Shockwave ring** (Blender torus or disc, scale 0.2 to N in 0.3 to 0.5 s, Quint Out, Transparency 0 to 1). **Vertical pillar or halo** (a cylinder mesh or `Beam` with `TextureSpeed`). **Spikes** (Blender crystals, rise in 3 frames, hold 0.5 s, sink 0.3 s). **Sparks** (`:Emit(20 to 40)`, Speed 40 to 80, Lifetime 0.2 to 0.5, `LightEmission = 1`, Drag 4 to 6, `Orientation = VelocityParallel`, Size tapering to 0). **Debris** (real mesh chunks with `AssemblyLinearVelocity` and spin, fading at 0.8 s). |
| Dissipation | 0.6 to 1.5 s | Smoke torus or puffs (`ParticleEmitter`, `LightInfluence = 1`, large Size, slow, Transparency up to 1), embers (a few slow sparks), crater and cracks fading. **Everything is gone within 1.5 to 2 s.** |

More recipes:
- **Energy orb / charge:** a dark core sphere, a Neon or emissive corona shell, 4 to 8 ray spikes (thin cones) scaling in and out every 0.1 to 0.2 s, a spark ring, and a big PointLight lighting the floor.
- **Aura:** emitters on body-part attachments (short Lifetime 0.3 to 0.6 s), a rim colour from a `Highlight` outline at about 0.6 transparency, plus element bits (shards, petals, embers).
- **Beam or slash:** a solid mesh core, a soft outer shell, an edge `Trail` for smear frames, and sparks at the contact point. Weapon smears use `Trail` (Lifetime 0.1 to 0.2 s, width tapered with `WidthScale`).
- **Meteor / cosmic:** a real mesh rock (smooth, sculpted, never faceted), a fire trail (`Trail` plus emitters), a space or sky insert shot, and mesh chunks on impact.
- **Floating rocks (gravity, earth):** Blender rock meshes rising with slow spin and slight bobbing, dust falling from their undersides.
- **Flipbook or texture layers** (BZ1-style) only as secondary detail on meshes or particles. **No text in any texture** (see [Figma textures and moderation](../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md)).

### E. Animation
- **Anticipation poses** before every strike (wind-up 0.15 to 0.4 s), a **held impact pose** of 2 to 4 frames at contact, then overshoot and settle.
- **Smear frames:** stretch a limb mesh or use a Trail during the fastest 2 to 3 frames.
- Keep body, camera and effect keys on **one shared timeline** (Blender), so a hit, a flash and a shake land on the same frame.

### F. Titles and text
- If the ultimate shows a name card, use Oswald Bold in caps with a black outline (the UI rule). Slide it in over 0.15 s and hold 0.6 to 1.0 s. Keep it small, at the edge, during the hero intro shot; never cover the hero.

### G. Avoid
- Long white-outs or full-screen bloom (owner rule). Use 2 to 3 frame tinted flashes instead.
- Flat picture sprites as the main body of an effect. Constant camera shake. Linear easing.
- Effects that linger longer than 2 s, and craters that stay.
- HUD visible during a cinematic. The hero tiny and centred for more than one scale shot.
- Too many colours per hero: one element colour plus white and black.
- Faceted rocks and debris (smooth, sculpted only).

Related: [References](INDEX.md), [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md), [Required tools per job](../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md), [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Heroes and ultimates](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md), [Smash Universe Brain](../../INDEX.md)

## Additional owner VFX examples and research

- 2026-10-14: [VFX and cinematic research library](VFX%20and%20cinematic%20research%20library.md) adds three owner videos, eight downloaded YouTube references, timestamped visual studies, and practical camera/effect guidance. Sampled visual observations are distinguished from proposed implementation.
