---
title: VFX deep dive
tags: [workflow, vfx, research, particles, vfxforge]
date: 2026-10-14
---
# VFX deep dive

A practical VFX guide for SMASH Universe, covering non-mesh and hybrid effects, texture design, timing, camera integration, runtime behavior, performance and VFXForge. Use the chapter links to retrieve only the material relevant to a future task. Research notes are not authorization to change the game.

## Contents

- [Choose by visual job](#choose-by-visual-job)
- [Particle behavior: the decisions that change the result](#particle-behavior-the-decisions-that-change-the-result)
- [Flipbooks: animated texture, not an automatic simulation](#flipbooks-animated-texture-not-an-automatic-simulation)
- [Beams: controlled energy paths](#beams-controlled-energy-paths)
- [Trails: motion history needs reset rules](#trails-motion-history-needs-reset-rules)
- [Hit flashes, UI and surface graphics](#hit-flashes-ui-and-surface-graphics)
- [Lights, post-processing and camera effects](#lights-post-processing-and-camera-effects)
- [Advanced dynamic images and capability boundaries](#advanced-dynamic-images-and-capability-boundaries)
- [Runtime architecture and cleanup](#runtime-architecture-and-cleanup)
- [Performance, placement and evidence](#performance-placement-and-evidence)
- [Original study recipes](#original-study-recipes)
- [Review gates for future authorized implementation](#review-gates-for-future-authorized-implementation)
- [A deeper way to design an effect: information before ornament](#a-deeper-way-to-design-an-effect-information-before-ornament)
- [Timing as a set of overlapping envelopes](#timing-as-a-set-of-overlapping-envelopes)
- [Shape dynamics and useful mathematical intuition](#shape-dynamics-and-useful-mathematical-intuition)
- [Texture design for non-mesh effects](#texture-design-for-non-mesh-effects)
- [Material language without relying on one renderer](#material-language-without-relying-on-one-renderer)
- [Hybrid construction: deciding where a mesh is still necessary](#hybrid-construction-deciding-where-a-mesh-is-still-necessary)
- [Performance reasoning through concrete experiments](#performance-reasoning-through-concrete-experiments)
- [Diagnosis: isolate the layer that is lying](#diagnosis-isolate-the-layer-that-is-lying)
- [A structured study sequence](#a-structured-study-sequence)
- [How to record a useful reference](#how-to-record-a-useful-reference)
- [VFXForge field guide and compatibility audit](#vfxforge-field-guide-and-compatibility-audit)
- [Art direction across the roster](#art-direction-across-the-roster)
- [Making camera movement and effects cooperate](#making-camera-movement-and-effects-cooperate)
- [Comparing non-mesh and hybrid solutions fairly](#comparing-non-mesh-and-hybrid-solutions-fairly)
- [Texture and asset authoring responsibilities](#texture-and-asset-authoring-responsibilities)
- [A study sequence that produces usable knowledge](#a-study-sequence-that-produces-usable-knowledge)

Roblox effects combine native renderers, authored assets and deliberate timing. This guide separates documented engine behavior, inspected VFXForge source and proposed production studies. The studies have not been implemented or playtested in SMASH Universe.

The owner's latest request explicitly expands learning to non-mesh VFX. Keep the earlier preference for convincing depth, hero-specific color, restrained brightness, and readable action, while considering the full toolkit. A particle is not automatically low quality, and a mesh is not automatically convincing. Choose the representation that solves the shot.

## Choose by visual job

The examples in this table are proposed art direction; the technical behavior is expanded and sourced below.

| Visual job | Starting representation | Why it fits | Review risk |
| --- | --- | --- | --- |
| Tiny sparks, embers, dust and droplets | ParticleEmitter | Many small pieces with variation | Overdraw, recognizable repeated texture |
| Evolving smoke puff or hand-drawn impact | Particle flipbook | Shape changes over time | Atlas bleed, memory, billboard appearance |
| Connection between moving endpoints | Beam | Explicit start and end | Wrong attachment orientation, flat edge views |
| Sword wake, projectile ribbon, tire streak | Trail | Records motion through space | Teleport streaks, excessive tail length |
| Precise enemy hit flash | Highlight | Body-shaped fill and outline | Revealing through walls, lingering ownership |
| Headlights or a flash lighting nearby walls | PointLight / SpotLight / SurfaceLight | Changes actual scene illumination | Excess range and shadows |
| Punchy local image treatment | Camera post-processing | Changes the player's rendered view | Lost contrast, obscured combat |
| Crosshair impact, speed lines, vignette | ScreenGui with images | Stable placement in the player's view | Overlays masking the target |
| Scorch, rune, ripple mark on a prepared face | Decal / Texture / SurfaceGui | Surface-relative design | Z-fighting and false terrain conformity |
| Solid silhouette, changing perspective, large physical body | Authored mesh, often with secondary non-mesh layers | Volume and silhouette | Backfaces, intersections and cost |

## Particle behavior: the decisions that change the result

**Verified:** ParticleEmitter renders 2D images. An Attachment gives a precise source point; a BasePart can distribute emission over a shape. Orientation can face the camera or align relative to motion. PNG alpha provides a clean silhouette. `LightEmission = 1` uses additive blending; dark portions become less visible. Consequently, opaque black smoke needs a normally blended texture rather than a black additive glow. `WindAffectsDrag` needs positive `Drag`. For Sphere or Cylinder emission shapes, the current guide recommends a BasePart parent because these shapes do not display correctly under an Attachment. [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)

**Verified:** `Enabled = false` stops automatic emission; existing particles can remain. `Emit(n)` creates a burst and `Clear()` removes existing particles. `LockedToPart` makes living particles follow their source. `VelocityInheritance` takes parent velocity at emission. `TimeScale` ranges from 0 to 1; zero freezes the particle simulation. Changing `Speed` is not a retroactive velocity rewrite. Native flipbook `OneShot` runs through the frames over particle lifetime; it does not use `FlipbookFramerate` the way a looping mode does. [ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), [official descriptive source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml)

**Proposed workflow:** Decide whether each layer belongs to the fighter, the impact point, or the air left behind. A hand charge belongs to the hand. Dust from the fighter's foot should normally remain at the foot-contact location after departure. A projectile trail should demonstrate travel rather than hang rigidly off its tip. Review these separately before adjusting color. Many apparent “bad textures” are actually incorrect coordinate-space choices.

Author particle timing around four beats: gather, release, aftermath, clear. Let one layer supply the dominant silhouette. Keep supporting particles smaller and less contrasty. Compare a still frame at maximum size with the same frame stripped of secondary particles; the impact direction should remain obvious in both.

## Flipbooks: animated texture, not an automatic simulation

**Verified:** Native particle atlases support 2×2, 4×4, 8×8 and custom layouts. Frame spacing helps prevent neighboring frames bleeding under filtering. Unique animated textures consume memory, and memory pressure can disable flipbooks on clients. Reuse and smaller texture sizes can reduce that pressure. This capability belongs to ParticleEmitter; it does not establish native flipbook playback on every MeshPart. [Particle flipbooks](https://create.roblox.com/docs/effects/particle-emitters#flipbooks)

**Proposed workflow:** Before exporting a sheet, review its alpha on black, white and mid-gray. Keep the visible mass inside each cell with padding. For a blast, paint a real silhouette progression: compact seed, asymmetrical opening, separated lobes, dissipating gaps. Scaling the same star larger is a different effect. A short smoke flipbook can remain convincing at modest resolution if silhouette and transparency carry the motion. Test the non-animated fallback too: it must not expose the entire tiled atlas.

## Beams: controlled energy paths

**Verified:** Beam joins two Attachments. Its width, texture, transparency and curve are independent controls. The apparent surface is not a solid tube. A curved beam depends on endpoint attachment orientation as well as curve size; simply moving endpoints does not define every tangent. [Beams guide](https://create.roblox.com/docs/effects/beams)

**Verified:** `CurveSize0` and `CurveSize1` affect the two inner control points of a cubic Bézier curve. `Segments` controls subdivision; color sequences require enough segments to display their transitions. `TextureSpeed` scrolls the texture and `SetTextureOffset()` sets its phase. `FaceCamera` controls facing. [Beam reference](https://create.roblox.com/docs/reference/engine/classes/Beam), [official source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Beam.yaml)

**Proposed workflow:** For lightning, design a readable trunk first, then sparse branches with differing lengths. For an energy stream, use a narrow high-contrast center and a broader softer contour only if both remain readable together. Animate the endpoint path intentionally. Randomly replacing every control point every frame usually reads as static noise. A beam is a renderer; collision and damage need their own game logic.

## Trails: motion history needs reset rules

**Verified:** Trail draws between two moving Attachments, whose spacing establishes width. Lifetime controls how long past segments remain. `FaceCamera` can improve visibility across viewing angles, while texture modes alter repetition and stretching. [Trails guide](https://create.roblox.com/docs/effects/trails)

**Verified:** `MaxLength` can cap length in studs; zero leaves lifetime as the limiting factor. Disabling a Trail does not immediately delete its old segments. `Clear()` removes current segments, and disabling it also prevents new ones. [Trail API source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Trail.yaml)

**Proposed workflow:** Clear and disable before teleporting a reused effect to a different location, then enable after placement. Establish a deliberate sword-active window rather than leaving the ribbon on throughout idle and recovery. Test quick reversal and a 180-degree turn; a beautiful straight sprint trail may fold into a bright knot during combat. Keep the actual blade visible at the leading edge.

## Hit flashes, UI and surface graphics

**Verified:** Highlight has independently controlled fill and outline, an `Adornee`, and depth behavior. `AlwaysOnTop` can reveal it through nearer objects; `Occluded` respects occlusion. Current documentation lists 255 simultaneous client slots; disabled instances still consume slots. Do not retain obsolete “31 highlights” guidance. [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight)

**Proposal:** Give each victim one managed hit-feedback channel. On repeated hits, update its current flash envelope instead of stacking arbitrary Highlights. A suggested subtle flash peaks briefly in red, then resolves promptly; color should communicate contact without making an unlit Gotham character permanently glow. Exact intensity and duration require gameplay review.

**Verified:** ImageLabel supports `ImageRectOffset` and `ImageRectSize`, allowing an atlas subregion to display. This enables a scripted UI animation workflow distinct from ParticleEmitter flipbooks. [ImageLabel](https://create.roblox.com/docs/reference/engine/classes/ImageLabel), [official source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/ImageLabel.yaml)

**Verified:** UIGradient applies to its parent GuiObject rather than automatically propagating to descendants. Offset, rotation, color and transparency are relevant authoring controls. [UIGradient source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/UIGradient.yaml)

**Proposal:** Build crosshair sparks and border speed lines from Figma-authored images with generous transparent areas. Use screen coordinates for feedback that must stay attached to the crosshair; use world-relative placement for something that belongs to the enemy. Those are different jobs. Preserve subtitle and HUD contrast during every effect peak.

**Verified:** Decal and Texture apply images to part faces; Texture includes repeat and offset controls. These APIs do not by themselves promise a scorch that automatically wraps arbitrary scene geometry. [Decal](https://create.roblox.com/docs/reference/engine/classes/Decal), [Texture](https://create.roblox.com/docs/reference/engine/classes/Texture)

**Proposal:** A small surface mark needs a placement normal and a suitable receiving surface. Avoid pretending a floating square is a physically conforming crater. An irregular mesh may be the correct choice when the silhouette or terrain contour matters.

## Lights, post-processing and camera effects

**Verified:** PointLight illuminates from a point; SpotLight provides directional illumination; SurfaceLight emits from a selected face. Actual lights and an apparently glowing texture perform different jobs. Their parent and range must be valid for illumination. [Light sources](https://create.roblox.com/docs/effects/light-sources)

**Proposal:** One brief, correctly colored light near a major impact can integrate the effect with a nearby wall more convincingly than another dense glow layer. Use a dramatic headlight cone for the Batmobile, but review whether the road and Batman's silhouette are still readable. Do not use the same lighting envelope for a tiny hit and an ultimate climax.

**Verified:** Use replicated Lighting effects for shared environment treatment and the local CurrentCamera for player-specific treatment. A client-created Lighting effect also remains local; parentage alone does not determine replication. Bloom exaggerates bright regions; BlurEffect applies Gaussian blur; DepthOfFieldEffect distinguishes focus; color correction adjusts the image treatment. These features should not be described as native per-object velocity motion blur. [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)

**Verified:** Roblox exposes a per-client camera with scriptable position/orientation and field of view. [Camera guide](https://create.roblox.com/docs/workspace/camera)

**Proposal:** Drive camera shake, FOV and color accents from the same impact timeline, but give them different envelopes. For example, a short translation impulse, a slightly slower FOV recovery, and an even gentler color release can feel weighted. Do not randomize the whole camera transform independently each frame. Compose effects over the intended shot and release camera ownership when the cutscene ends or cancels, restoring saved state only if the same ownership token is still current.

## Advanced dynamic images and capability boundaries

**Verified:** EditableImage offers runtime pixel drawing and image manipulation. Official documentation describes strict client memory budgets, a maximum 1024×1024 image size, asset permission requirements, experience API requirements, and only one displayed EditableImage update per frame. It is not evidence of general GPU fragment-shader access. [EditableImage source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/EditableImage.yaml)

**Proposal:** Consider it for a genuinely changing drawing or specialized procedural UI after proving a static atlas cannot do the job. Do not make it the default path for every slash, smoke puff or full-screen distortion. Do not alter experience security settings merely to research it.

**Capability boundary:** The native ParticleEmitter API inspected here has no documented per-particle collision callback or arbitrary force-field/attractor control. A tutorial showing wall-bouncing particles, fluid simulation, mesh-particle emitters, depth-based soft intersections, screen refraction, dissolve shaders or vertex displacement may use a separate system, offline rendering, a different engine, or a plugin-specific approximation. Record the actual export/runtime dependency before promising parity. A moving tinted overlay can imitate heat haze stylistically; it does not prove the scene behind it is being refracted.

## Runtime architecture and cleanup

**Verified:** Animation markers can trigger named events through `GetMarkerReachedSignal()`. Their values can carry event parameters. [Animation events](https://create.roblox.com/docs/animation/events)

**Proposal:** Author meaningful markers such as Charge, Release and Contact alongside the Blender animation's intended beats. Blender timeline labels are not assumed to transfer as Roblox markers. Author or verify the named Roblox marker events in the actual animation asset after import. Avoid independent chains of waits that drift when playback speed changes. Marker callbacks are presentation cues; a server still validates combat outcomes.

**Verified:** TweenService animates supported properties and exposes easing evaluation. [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService)

**Proposal:** Give each effect a single start time and cancellation token. Each layer evaluates its current age against that timeline. A canceled effect should stop spawning, disconnect listeners, cancel active property animations, clear lingering trails where appropriate, remove local post-effects and release only the camera or input state acquired by this effect, checking its ownership token so an old cancellation cannot overwrite a newer owner. Keep these cleanup actions safe to call twice. Do not assume a completed visual implies a valid hit.

**Verified:** Roblox recommends local creation of cosmetic effects when only the outcome needs server knowledge, and warns against unnecessary every-frame replication and server-side cosmetic tweens. [Performance: networking and replication](https://create.roblox.com/docs/performance-optimization/improve#networking-and-replication)

**Proposal:** Replicate a compact validated event: effect type, actor/target, origin, direction, start time and optional deterministic seed. Clients render an appropriate quality tier. Local randomness can decorate a confirmed event; it must not decide damage or whether a target was hit. Validate requests at the server boundary. [Client-server security](https://create.roblox.com/docs/scripting/security/client-server-boundary)

**Verified:** UnreliableRemoteEvent is unordered and may be lost; its documentation recommends it for short-lived or continually changing data. Payloads over 1000 bytes are dropped. [Official UnreliableRemoteEvent source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml)

**Proposal:** Only use unreliable delivery when a missing event is acceptable. Ultimate start/end, required control restoration and confirmed damage must not depend on a disposable cosmetic packet arriving.

**Verified:** Debris schedules destruction without yielding, but its 1000-item cap can destroy oldest entries early. Its lifetime is therefore a maximum, not an exact animation timer. [Debris source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Debris.yaml)

**Proposal:** Use explicit effect ownership for cleanup, with Debris as a fallback where appropriate. A pooled object needs a complete reset: emitters, trail history, attachment transforms, colors, subscriptions and active tweens. Pooling without reset exchanges allocation cost for visual bugs.

## Performance, placement and evidence

**Verified:** Large transparent overlap causes overdraw; draw calls and shadow-heavy lighting also matter. Engine culling does not justify treating every off-screen effect as free. Particle property updates and excessive instance replication can be costly. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)

**Proposal:** Budget by screen coverage, concurrency, lifetime, unique textures, update work and lights—not just triangle or particle count. Create high/medium/low variants that preserve the same release direction and hit location. Remove decorative branches and secondary wisps before removing the information that explains the attack. Keep a cap on simultaneous expensive layers. Measure both a single effect and a crowded fight.

**Verified:** MicroProfiler can identify frame-time work, with custom profiling labels available for specific code sections. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler)

**Proposal:** Compare a repeatable baseline with the effect enabled. Record frame time, memory trend, instance trend, camera distance, graphics level and overlapping effect count. “Smooth in Studio once” is insufficient evidence. Perform repeated start/cancel/respawn cycles and check for survivors after the maximum visual lifetime.

**Verified:** Raycasts provide hit position, normal, material and instance. Streaming means a client may not possess distant geometry to query. [Raycasting](https://create.roblox.com/docs/workspace/raycasting)

**Proposal:** Orient ground dust and impact accents using the receiving normal. Separate cosmetic surface placement from authoritative hit detection. If geometry is absent, use a controlled fallback or skip the decorative layer rather than spawning it at the world origin.

**Verified:** ContentProvider provides `PreloadAsync` with per-asset status callbacks and fetch-status inspection. [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider)

**Proposal:** Prepare the assets needed for the upcoming hero or sequence, inspect failures, and keep a fallback. Do not block combat indefinitely while a decorative texture downloads. Record failed asset IDs in test results instead of silently accepting missing layers.

## Original study recipes

These are new construction exercises inspired by the owner's preferences, not claims about how the supplied clips were made. Numbers are starting points for an isolated study; none have been measured in SMASH gameplay.

**1. Purple directional burst without a main mesh.** Start with a tight hand-centered charge and two curved Beam paths that lean forward. On release, move an invisible, non-colliding carrier along the authored path. Its locked particle flipbook supplies the visible purple head, while two carrier attachments define a separate native Trail. Native particles cannot own attachments or be individually positioned through the emitter API. At contact, remove the traveling head and emit a separate outward punctuation layer. Keep a dark purple edge around the bright interior so the shape survives a pale background. The emitter that creates aftermath wisps stays at impact. First test: can the direction still be read with bloom and camera shake disabled?

**2. Red-and-black strike using distinct blending jobs.** Use a dark, normally blended main slash silhouette and a thinner red edge. A few red streaks lead the motion, then a short pale accent confirms contact. Let the dark shape retract or dissolve through authored frames while sparse particles escape forward. Do not add black into an additive emitter and expect opaque shadow. First test: compare the effect on a bright plaza and a dark Gotham wall; both should preserve the target outline.

**3. Non-mesh charge and radial release.** Stage three staggered gathering arcs around a central point, each with a different size and start offset. Contract them before the release. A one-shot radial flipbook supplies the opening silhouette, with separate outward sparks providing depth cues. Use a restrained light pulse and a low-amplitude camera impulse for the observer nearest the event. First test: freeze the release frame, remove secondary layers, then ensure the center and radius remain understandable.

**4. Flash speed ribbon with controlled lightning.** Attach two narrow Trails to readable body-relative positions, and add sparse short lightning Beams only at changes of direction or acceleration beats. For a cinematic orbit, the camera must expose the ribbon's path rather than hide Flash behind the brightest part. Clear history before any cinematic teleport. First test: sprint, stop, reverse, circle the camera, then cancel. No line should connect the old scene to the new one.

**5. Batman smoke arrival.** Keep the main character silhouette almost still for the reveal. Emit a few irregular smoke puffs at staggered positions around the feet and lower cape, with the center kept relatively open. Use foreground smoke to establish depth, but make its slow drift subordinate to Batman's decisive gesture. A short local exposure or contrast accent may support the reveal, but the Bat-Signal composition must also work without it. First test: the eye should find the cowl before the smoke.

**6. Green Lantern energy transfer.** Show a coherent path from ring to construct using one dominant Beam and a few offset gathering strands. Add small particles moving in the same visual direction, not arbitrary confetti. For a giant battery, use real geometry for scale and silhouette; reserve non-mesh effects for the moving charge, surface pulses and residual sparks. First test: can a viewer explain where energy starts, where it goes and when it arrives without audio?

## Review gates for future authorized implementation

Review all proposed effects at combat distance and cinematic distance, from front/side/rear angles, on bright and dark backgrounds, and at minimum and maximum graphics quality. Repeat while fighters move and abilities overlap. Include small screens, aspect-ratio changes and camera proximity to large transparent layers.

A study passes visual review when its start, direction, contact and end are readable; the hero remains recognizable; the environment is not washed out; the effect clears completely; and reduced intensity preserves essential combat cues. It passes technical review only after actual client testing confirms asset loading, cancellation, cleanup, replication and a measured performance budget. Research, downloaded video, sampled viewing, scripted prototype and gameplay validation are separate evidence levels.

## A deeper way to design an effect: information before ornament

The following sections are original design analysis and proposed study methods. They are not additional engine promises, quotations from a tutorial, or claims of testing.

An effect has an information hierarchy. The first layer tells the viewer what happened: a hit landed, a projectile left the hand, an area became dangerous, a vehicle accelerated, or a character arrived. The second layer identifies the source: red speed energy, emerald willpower, a physical engine, dust and smoke, or another hero-specific material. The third layer rewards attention: little forks, drifting fragments, subtle rings, texture breakup and environment interaction. If the third layer obscures the first, adding detail has made the effect worse.

Write one sentence before building: “The enemy receives a hard forward hit from the hero's right hand.” Every major shape should support that sentence. A circular blast expanding equally in every direction may contradict it. The problem would not be solved by higher texture resolution. For a different sentence—“Pressure erupts from the ground under the enemy”—a radial composition may be correct. Strong VFX are specific to the action's meaning.

Give an effect three distances: recognition distance, appreciation distance and inspection distance. At recognition distance the viewer understands the attack category and direction. At appreciation distance they see the principal shape and timing. At inspection distance they discover texture and small secondary motion. Do not require inspection distance for gameplay readability. Conversely, a large cinematic close-up cannot rely entirely on a single tiny texture that was acceptable at recognition distance.

When studying a reference, first hide the colors mentally and describe its value masses: dark body, medium contour, narrow bright core, sparse detached pieces. Then describe the silhouette: fan, spear, ring, crescent, column, spiral or cloud. Finally describe the motion verbs: gather, coil, snap, stretch, fan out, curl, separate, settle. This makes the reference reusable without reducing it to “make something purple and bright.”

## Timing as a set of overlapping envelopes

Use normalized age `u = clamp((time - start) / duration, 0, 1)` as an authoring idea. It allows a curve to describe the same beat across different durations. A short impact and a long cinematic blast can share a curve shape while retaining different pacing. The equation does not determine which clock, scheduler or networking scheme the production game must use; those choices require integration with its current systems.

Different layers should have different envelopes. A contact sparkle can appear almost immediately and clear rapidly. A surrounding contour can reach maximum width just after contact. A smoke puff can rise later and stay longer. If every layer grows, brightens and vanishes on the same uniform tween, the result often feels like one object being resized. Offset the layers just enough to make the action unfold, while keeping the actual contact moment unambiguous.

A proposed three-part intensity curve is a steep rise, a short controlled peak and a longer taper. Another effect might deliberately omit the peak hold and move directly into decay. These are composition choices, not mandatory rules. Avoid the assumption that every curve should ease in and ease out. A punch already contains anticipation in its animation; an additional long VFX fade-in can make the hit appear late.

Keep time units explicit. “Two frames” is ambiguous unless a reference frame rate is named: two frames at 60 fps is about 0.033 seconds; at 30 fps it is about 0.067 seconds. Store intended runtime durations in seconds, and annotate frame-based references with their frame rate. Review the actual result at both 30 and 60 fps, because an accent that reads perfectly in a slow scrub may be nearly invisible in a lower frame-rate recording.

Design four cancellation moments: during anticipation, exactly at release, during maximum extent and during residual decay. A normal ending can fade the tail, while a scene change may need immediate removal. Document which behavior applies. Otherwise a system may leave a half-charged ring attached to a respawned fighter or continue a smoke cloud through the next cutscene.

## Shape dynamics and useful mathematical intuition

Constant radial expansion is not the only option. For a proposed shockwave study, a radius curve such as `r(u) = R * (1 - (1-u)^3)` expands quickly and then slows. A different effect could use `r(u) = R*u*u` to begin cautiously and accelerate. Neither formula is inherently more realistic or better; each communicates a different force. Plot the curve and describe its story before assigning it to a visual layer.

Decouple radius, thickness and opacity. An expanding ring that retains a thick bright band can become a wall. Let its radius grow while its band narrows and its transparency increases. A simple authored curve can describe each channel separately. For example, a proposed study might reach most of its radius early, then spend the remaining time thinning and breaking into gaps. That preserves the feeling of rapid propagation without leaving a large opaque disk over the fight.

Motion paths need a tangent as well as a position. A projectile moving along a curve should usually point along its direction of travel rather than toward the final destination throughout the journey. For visual experiments, a short forward difference between nearby path samples gives a tangent estimate. Avoid dividing by a near-zero displacement at a hold or endpoint; retain a known valid orientation. This is a mathematical construction idea, not a claim that a particular plugin automatically does it.

Use a stable local frame for directional effects. Define forward as the intended travel direction, then derive the lateral and vertical axes from a suitable reference direction. If that reference becomes almost parallel to forward, choose a different one rather than allowing the basis to collapse. This matters for an effect aimed vertically: a setup that behaves correctly on a level arena can twist unexpectedly when pointed straight up.

Distance-based decoration can be more consistent than time-based decoration on a changing-speed path. Consider a trail of sparks intended to appear every two studs. An accumulator can add traveled distance, emit at each threshold, and keep the remainder. At a teleport, reset the accumulator rather than filling the entire gap. This is a proposed sampling strategy; it requires a maximum work cap so a large movement step cannot create an unbounded burst.

Separate intentional randomness from noise. Choose a seed once per effect, then derive its branch offsets, start rotations and variation from that seed. Do not choose a completely unrelated composition at every frame. A continuous effect may vary slowly, while a single impact usually needs a stable readable silhouette. Reproducible randomness also makes comparisons meaningful: changing a texture should not simultaneously change every branch placement.

## Texture design for non-mesh effects

Author a texture at its expected screen size, not only at full resolution. A beautifully detailed spark may become an unreadable dot after it is displayed in the corner of a phone screen. Conversely, a soft glow enlarged to cover half the screen may expose a square boundary or muddy center. Build a small preview board with the same image displayed at several sizes against dark, mid-value and bright backgrounds.

For Figma-authored flat art, organize separate export frames for the visible silhouette, supporting soft contour and any UI-specific variant. Use predictable names and consistent padding. Keep the working file editable. Exporting a single flattened image of the entire effect makes later color, timing and layer changes unnecessarily difficult. If a shape needs perspective or surface curvature, decide whether to author that in geometry instead of forcing a flat graphic to do every job.

Design a texture's empty area as carefully as its painted area. A slash with a strongly filled rectangular interior will still read as a rectangle when tinted. A smoke image that is uniformly opaque across its square becomes a card. Irregular alpha and internal openings can reveal the environment and the enemy. Avoid turning every texture into a perfectly symmetrical star; asymmetry can establish direction, but should not make the impact feel randomly lopsided.

Atlas layout involves a useful arithmetic check. A 1024-pixel-wide image divided into eight columns gives 128 pixels per cell. With six pixels of padding on both horizontal edges, the visible content has only 116 pixels of width. That is not a texture-resolution limit claim; it is an example showing why many frames can reduce detail per frame. A smaller frame count with clearer silhouettes can outperform an atlas whose cells are too small to preserve the intended shapes.

For a hand-drawn sequence, preserve a consistent center of mass unless deliberate movement is part of the animation. If the first frame sits left of center and the next sits right of center, the particle can appear to jump even while its world position is steady. Onion-skin neighboring frames during authoring. Align the intended anchor, then allow the outer silhouette to evolve. This is especially important for a projectile head sharing a moving carrier with Trail attachments.

Texture animation and world motion should cooperate. If a flipbook already contains a fast forward sweep and the particle also moves rapidly forward, the combined motion may exaggerate distance or make the contact seem detached. Decide which motion belongs inside the image and which belongs in world space. Test each independently before combining them. This is also a useful way to diagnose whether a reference relies mainly on animated imagery or on moving geometry.

## Material language without relying on one renderer

Fire suggests expansion, curling edges, changing luminous regions and rising residual motion. Smoke suggests softer boundaries, broken density, gradual separation and a tendency to reveal rather than flash. Electricity suggests narrow branching paths, discontinuous accents and purposeful connections. Water suggests continuity, stretched droplets, pooling or splashing, and reflections from its surroundings. These are proposed visual vocabularies, not physical simulations or requirements for every stylized effect.

Keep the vocabulary distinct even when two effects use the same underlying renderer. A Beam can become a rigid energy link, an elastic tendril or a crackling arc depending on its path and timing. A flipbook can be either smoke or an explosive graphic. The renderer is an implementation choice; the material impression comes from the authored shapes, cadence and interaction with the scene.

Red and black effects need careful value separation. A dark body can provide force and weight while the red contour identifies the power. If the red is too broad, the black body disappears into a red blob. If the black mass is too large, it masks the animation. A useful study is to gradually reduce the red layer until the dark shape remains readable, then add only enough brightness to mark the active edge.

Purple effects can become visually muddy when every layer uses an identical saturated value. Try separating a deep outer mass, a mid-purple body and a very narrow lighter accent. Keep the center of attention compact. Emerald effects can similarly use darker interior structure and a controlled luminous border, especially when the environment is already green. These palette suggestions are starting points for art review rather than fixed hero color specifications.

## Hybrid construction: deciding where a mesh is still necessary

Use a mesh when the visible form needs a reliable silhouette from multiple angles, a physical profile, recognizable mechanical detail or a convincing relationship with the character. Use non-mesh layers to animate energy transfer, fragmentation, glow, smoke, streaks and atmosphere around it. A large Green Lantern battery needs a clear physical shape; its charging energy does not need to be built entirely from solid geometry.

A hybrid effect should have a clear ownership map. The construct owns its physical silhouette. A surface graphic owns a design stamped onto it. Beams own energy paths between meaningful points. Particles own detached pieces and residual material. A light owns the nearby illumination accent. The camera owns the audience's response. When two layers compete for the same job, simplify until one is dominant.

For a spinning slash, a curved mesh might provide the visible body while a Trail proves the blade's movement. Add a short impact graphic only where contact occurs. For a rainstorm, particles can supply nearby falling streaks, surface splashes can mark selected wet surfaces, and environment lighting can set the mood. Neither example requires choosing exclusively mesh or exclusively non-mesh. The right mix depends on the viewpoint and the action.

Do not treat a showcase camera as a guarantee of all-angle quality. If an effect is built specifically for a locked cinematic composition, document that constraint. If it must work in free gameplay, orbit around it and test the ugly angles deliberately. A flatter representation may be perfectly appropriate for one use and visibly wrong for the other.

## Performance reasoning through concrete experiments

Consider two hypothetical designs. One uses twelve small sparks and one compact impact accent. The other uses three enormous semi-transparent clouds filling most of the screen. The second design has fewer visible pieces but could still be the worse rendering choice. This comparison is a reason to measure screen coverage and overlap, not a benchmark prediction about a particular device.

Estimate the lifetime burden of a continuous emitter with a simple steady-state model: particles alive are approximately emission rate multiplied by average lifetime, assuming TimeScale equals 1, a stable rate, no extra bursts, and no active caps or clears. A study emitting twenty particles per second with an average one-second lifetime has about twenty living particles; increasing the lifetime to four seconds changes that estimate to eighty without changing the rate. This arithmetic explains why shortening an unnecessary tail can be more effective than merely lowering the launch intensity.

Build a controlled matrix rather than relying on memory. Use one effect, four effects, and the intended worst believable combat overlap. Repeat at near, middle and far viewing distances. Record the graphics quality and camera angle. Include a baseline with the same characters and map but no new VFX. A result without a baseline cannot distinguish an effect problem from an already overloaded scene.

For quality tiers, preserve causality. The cheapest version must still show where an attack originates, its travel direction where relevant, its contact point and its ending. Reduce secondary branches, tiny motes and lingering decoration first. If a tier removes the only impact cue, it is not merely lower quality; it changes how the player understands combat.

Object pooling needs a budget as well as a reset routine. Decide maximum concurrent instances per effect type and what happens when the pool is exhausted. A graceful reduction in decorative detail may be preferable to allocating an unlimited new tree. Do not evict a still-important attack cue to spawn a distant cosmetic sparkle. Priority should follow gameplay relevance and camera visibility, with a deliberate fallback for each effect family.

For sustained effects, test stability over time. A one-minute aura that looks fine at startup may accumulate timers, connections or hidden objects after repeated interruptions. Capture instance and memory trends before activation, after repeated use, and after a quiet recovery period. A climbing trend is a reason to investigate; one isolated memory reading is not enough to prove a leak.

## Diagnosis: isolate the layer that is lying

| Symptom | First isolation experiment | Likely authoring question |
| --- | --- | --- |
| A blast looks like a flat sticker | View it from the side with secondary layers hidden | Does the main silhouette require volume or a different facing strategy? |
| Dark smoke vanishes on bright backgrounds | Inspect texture alpha and blending alone | Is a dark shape being asked to behave as additive light? |
| The visual hit occurs late | Display only contact marker and contact accent | Is timing drifting or does the texture start with too much empty anticipation? |
| A trail connects two scenes | Disable and clear it before repositioning | Is pooled or teleported history being retained? |
| A curved beam bends the wrong way | Show endpoints and their orientations | Are the tangents aligned with the intended curve? |
| A particle cloud follows a sprinting fighter like a sticker | Freeze the fighter, then move only the source | Should this layer remain in world space after emission? |
| The effect looks sharp only on a black backdrop | Preview on gray and bright surfaces | Does its visual hierarchy depend entirely on background contrast? |
| A glow hides the enemy | Disable broad contour and bloom individually | Which layer contributes information, and which only adds brightness? |
| A flipbook pops or jitters | Preview the atlas without world motion | Are frame anchors, padding or silhouette progression inconsistent? |
| Performance collapses when the camera approaches | Hold effect count constant and vary distance | Does projected size or transparency overlap dominate? |
| An effect works once and breaks on reuse | Compare fresh spawn with pooled spawn | Which state was not reset? |
| An ultimate leaves the view tinted | Cancel at each timeline stage | Is post-processing owned and released by the same lifecycle? |

These are investigation prompts, not guaranteed diagnoses. Change one variable, repeat the same trigger, and retain a short before/after comparison. If a supposed fix only works from the original showcase angle, it has not resolved the general problem.

## A structured study sequence

**Exercise 1: one texture, five meanings.** Use one simple irregular texture to study a spark, a puff, a charge mote, a falling fleck and a soft residual haze. Change timing, scale, orientation and motion while preserving the texture. The goal is to understand how much personality comes from behavior. Deliver a short comparison clip and a property sheet, not five unexplained asset folders.

**Exercise 2: one effect, three representations.** Build the same directional slash as a flat animated image, a path-driven ribbon and a simple curved mesh. Use the same color and duration. Compare front, oblique and side views. Write where each version succeeds and fails. This prevents ideology about one “correct” VFX technique and builds a practical representation vocabulary.

**Exercise 3: timing without brightness.** Create an impact with no bloom and restrained brightness. Make it feel decisive through anticipation, silhouette change, contact and decay. Only after that works, add a small highlight accent. If the effect requires a full-screen flash to feel strong, return to timing before increasing intensity.

**Exercise 4: world anchoring.** Place the same effect on a stationary hand, a moving hand, a projectile and a ground impact. Explain which layers follow their source and which remain behind. Test a fast turn and a sudden stop. This study targets the spatial mistakes that make otherwise attractive effects feel disconnected from the character.

**Exercise 5: quality tiers with preserved meaning.** Produce three versions of one attack. Keep the main action legible while progressively removing decoration. Review them without identifying the quality labels. Ask whether every version still communicates the same event and whether the cheapest version merely looks simpler or actually becomes confusing.

**Exercise 6: cancellation laboratory.** Trigger an effect repeatedly and interrupt it at different stages. Include death, respawn, target removal, camera change and scene teardown in an isolated test context. Record any leftovers and fix their owner rather than adding unrelated cleanup loops. Completion means the same effect can be reused without inheriting old state.

**Exercise 7: recreate the rhythm, then reinterpret the look.** Pick a reference and describe its event times, dominant silhouette and decay pattern. Rebuild those relationships with placeholder art. Once the rhythm reads well, replace the placeholder with an original hero-appropriate palette and shape vocabulary. This separates transferable craft from superficial imitation.

## How to record a useful reference

Every reference entry should identify the creator, original URL, local file if downloaded, duration, review method and the exact useful time range. Add a short observation such as “the bright core appears before the outer ring reaches maximum radius.” Keep a separate construction hypothesis such as “this could be recreated using a one-shot particle plus a curved mesh.” Do not merge them into a statement that the creator used those tools unless the source actually shows it.

For tutorials, record the demonstrated plugin and version when visible, the asset types it produces, the exported files or scripts, and any runtime dependencies. A polished preview is not proof that the result runs in multiplayer or on mobile. Note whether the tutorial demonstrates integration or only authoring. If it shows a script but no explanation of cleanup, mark cleanup as an unanswered question.

For a downloaded clip, preserve its provenance and do not rename it into something that suggests it is an original project asset. The knowledge base can contain inspiration and analysis while the game uses separately authored assets. When a reference is particularly useful, write one reusable lesson and one limit. For example: “Excellent release silhouette; camera stays near frontal, so side-angle quality is unverified.” That turns a large video folder into working knowledge.

## VFXForge field guide and compatibility audit

VFX Forge is a broad effect authoring and playback system, not just a mesh animator. It can help assemble native particles, beams and trails alongside geometry, timed property changes, camera effects and procedural motion. For SMASH Universe, the most useful lesson is to choose the rendering technique by its job, then use Forge to coordinate timing. A mesh is valuable when its silhouette and changing perspective matter; it is unnecessary for every spark, wisp, streak or flash.

This guide was researched on 2026-10-14. The Studio inspection was read-only. No effects were emitted, no modules were required, no plugin was installed or updated, and no game code was changed. The guide separates the public current product, the locally present plugin file, and the actual runtime currently inside the game.

### Identity and version evidence

The intended product is **VFX Forge by zilibobi / Checkmate**, Creator Store asset **133927382668067**. Its [official product page](https://zili.dev/forge), [creator announcement](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553), [documentation](https://docs.zilibobi.dev/vfx-forge/) and [runtime repository](https://github.com/zilibobi/forge-vfx) all refer to the same product. Do not substitute the unrelated Unity package named VFX Forge, Particle Forge by another creator, or similarly named AI projects.

| Layer | What was verified | What this does not prove |
|---|---|---|
| Local authoring plugin | `C:/Users/hayks/AppData/Local/Roblox/Plugins/forge-v2.4.0-rc1.rbxm` exists; 1,309,462 bytes, modified 2026-10-03. SHA-256 recorded in the research workspace. | Filename alone does not prove the active plugin version, enabled state, license activation or UI behavior. |
| Live game runtime | `ReplicatedStorage.EmitModule` exists in Smash Universe, place 123183928199368. Root source is 903 lines / 24,583 characters; 27 descendants, including 11 effect modules. | No explicit semantic version was established. Do not label it 2.4.0 because the local plugin filename says that. |
| Live game integration | `ReplicatedStorage.SpiderCombat.VFX181` calls the module and uses native ParticleEmitters with Forge attributes. | Source review is not a live playback or performance test. |
| Current public runtime | Official repository pinned to commit `f3faf4f42ce4e87d9748c3ac4763e2cc039a0512`, dated 2026-07-26 UTC. README advertises package 2.4.0. | Current upstream behavior must not be assumed available in the existing game. |

The [Creator Store listing](https://create.roblox.com/store/asset/133927382668067/33-OFF-VFX-Forge) now explicitly says the Store edition will no longer receive updates there; buyers can obtain updates through the creator's community channel. The older installation documentation still recommends Store installation for automatic updates. Treat that older recommendation as stale. No update or purchase is needed to study the existing copy.

### What the tool actually covers

The current [official product description](https://zili.dev/forge) lists particles, beams, trails, mesh/decal flipbooks, beam flipbooks, 3D Beziers, lightning, property tweens, rocks, spin models, camera shakes and screen effects. It also advertises path previews, retiming, resizing, recoloring and texture preloading. This is a feature inventory, not a promise that every feature exists in the live runtime.

Use that inventory as a palette. An electric attack may need a short beam core, a handful of sparks, an explicit endpoint impact and a restrained light pulse. It does not need twelve effect systems just because the plugin has them. Give each visible layer one purpose: direction, silhouette, energy, scale, contact, atmosphere or aftermath. Remove layers whose contribution cannot be identified at normal gameplay speed.

### A practical authoring workflow

The creator's [quick introduction](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553) says selecting a VFX instance brings up its UI; the backquote shortcut opens effect creation, while Ctrl + backquote hides the UI. These shortcuts are configurable. Use the installed plugin's actual UI if its version differs. Do not invent menu names from a video made for another version.

1. Define the effect's readable event: launch, sustained connection, contact, shield break, movement accent, environmental reaction or cinematic reveal. Pick its origin, direction, duration and cancellation condition before layering visuals.
2. Build one primary layer in an isolated test container. For a hit, first make the point of contact unmistakable. For a slash, first make the direction and arc readable. For a dash, first make the start and travel path clear.
3. Add complementary layers in separate named containers. Example names: `Charge`, `Core`, `DirectionalStreaks`, `Contact`, `Dust`, `Residue`. These are project naming suggestions, not Forge-reserved names.
4. Establish start values and end values. Change one timing curve at a time. Watch the effect against both bright and dark backgrounds, close and far camera distances, and moving targets.
5. Set burst versus sustained behavior explicitly. A momentary impact should not become an indefinite loop because an Enabled property or tag was left active.
6. Preview individual layers, then the composition. Validate the event's exact frame against animation, sound and camera. A beautiful preview emitted at the wrong combat frame is still a bad result.
7. Export or preserve the template with its attributes, tags, children, textures and attachment references intact. Then validate it through the same runtime path the game actually uses.

The [Attributes documentation](https://docs.zilibobi.dev/vfx-forge/tutorial/attributes/) describes editing the selected effects and toggling associated features there. Its `New VFX` and `Utilities` pages currently contain almost no body content. Missing documentation is not evidence that a feature does not exist; it is a reason to inspect the matching version or a direct creator demonstration.

### Curves: the most reusable skill

The [Curve Editor documentation](https://docs.zilibobi.dev/vfx-forge/tutorial/curve_editor/) describes normalized curves, Ctrl-click point creation, Shift tooltip deltas and a point shifter for keeping timing aligned after duration changes. Curves authored by the plugin can be loaded back through the context menu. Curve presets replace one selected property's curve; effect presets can replace multiple curves and their edited inputs. That distinction matters when reusing a preset on a nearly finished effect.

Creative application: separate size, opacity and travel. An impact can grow fast, slow near its widest readable silhouette and then lose opacity without shrinking back into a ball. A smoke layer can emerge after the hard core has already faded. A slash can traverse its arc rapidly while its faint trailing edge lives slightly longer. Matching every property to the same generic ease produces a mechanical pulse.

For a new preset, save a neutral version before recoloring it for a hero. Record its intended scale, camera distance and duration. A curve that works for a small hand spark can look sluggish on a building-sized blast. Retiming should preserve the relationship between anticipation, peak and decay, not just multiply every unrelated property indiscriminately.

### Native particle bursts and sustained emission

The live `EmitModule.effects.particle` source establishes these exact behaviors:

| Field | Live behavior |
|---|---|
| `EmitDelay` | Wait before emission; default 0. |
| `EmitCount` | Explicit burst count; default 1. |
| `EmitDuration` | If greater than 0, enable the emitter for that interval in addition to the explicit burst, then disable it. |
| `TimeScale_Start`, `TimeScale_End` | Start/end particle time scale used by the module. |
| `TimeScale_Duration`, `TimeScale_Curve` | Control the time-scale transition when the values differ. |

The old [particle documentation](https://docs.zilibobi.dev/vfx-forge/effects/particle/) accidentally describes `EmitDuration` as another delay. The inspected implementation distinguishes it from `EmitDelay`. For a pure burst, use a disabled emitter, Rate 0 and EmitDuration 0. For a brief spray, choose Rate and EmitDuration deliberately and remember the burst count also emits.

In the live game, `VFX181` already builds non-mesh effects this way: disabled Rate-0 ParticleEmitters, explicit count/delay attributes, native flipbook fields, size/transparency sequences and camera-distance LOD. Its helper currently writes `EmitCount` and optional `EmitDelay`; it does not write `EmitDuration` in that factory. This means the knowledge base's older preference for physical effect bodies should not be misread as proof that the game contains no particle work.

Avoid setting TimeScale to zero indefinitely without a lifecycle plan. Source inspection shows lifetime handling depends on particle time; an apparently frozen effect is not necessarily finished. Verify cancellation and cleanup in the actual runtime before making slow-motion presets reusable.

### Beams, trails and non-mesh motion

The [Forge beam guide](https://docs.zilibobi.dev/vfx-forge/effects/beam/) documents delay, an `EffectDuration` range, width curves, transparency curves and speed changes. The live beam implementation reads `Width0_Start`, `Width0_End`, `Width1_Start`, `Width1_End`, `Transparency_Scale_Start`, `Transparency_Scale_End` and the associated curves. Its duration is sampled from EffectDuration, with a legacy Duration fallback. Use fixed endpoints of the range when synchronizing to a precise cinematic beat; random duration is more suitable for secondary variation.

A beam is useful for a tether, laser, energy strand or controlled arc whose two endpoints must remain legible. A trail records movement and is useful when the history of motion is the effect. Do not use a trail when you need a stable beam between two independently moving endpoints. For a weapon trail, enable it only over the intended attack window and remove old history when resetting or teleporting the weapon.

**Verified lifecycle limitation:** the live runtime's Trail branch simply sets the actual `Trail.Enabled` property to true. It has no corresponding timed disable in that branch. The inspected current public `emitters.trail` does the same. Moreover, the current public `api.disable` changes actual Enabled properties only for ParticleEmitter and Beam; other classes receive an Enabled attribute. Therefore, do not teach `api.disable(trail)` as a verified way to stop a native Trail. A project-owned wrapper needs to control the native property and retirement explicitly. This is a source-derived concern, not a gameplay-tested defect report.

### Meshes and flipbooks, with the important distinction

The [mesh documentation](https://docs.zilibobi.dev/vfx-forge/effects/mesh/) uses a model containing `Start` and `End` parts. For its SpecialMesh/decal workflow, each endpoint holds corresponding children; paired decals need matching, individually unique names. The documentation warns that its pooled basic-Part/SpecialMesh route differs from MeshPart/Union handling. This is a Forge implementation distinction, not a universal rule that every SpecialMesh will outperform every MeshPart.

The [mesh decal documentation](https://docs.zilibobi.dev/vfx-forge/effects/mesh_decal/) describes `FlipbookEnabled`, ordered `FlipbookTextures` data and a transition curve. It says to populate that data through the importer. This is different from Roblox's native ParticleEmitter sprite-sheet properties. Do not assign a native particle atlas layout to a mesh and expect it to animate automatically.

The current [flipbook helper source](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/mod/common/flipbook.luau) decodes ordered texture IDs and changes the texture over time. It distinguishes Studio-local temporary textures from published assets. A preview using `rbxtemp://` is not proof that an uploaded game can load those frames. Preserve ordering, check every frame for permission/loading failures and validate the published asset path before declaring the effect ready.

Original workflow recommendation: in Figma or another approved graphics tool, design masks with consistent pivots and padding. For a mesh effect, verify UV orientation against the actual mesh before creating many frames. A flipbook can add surface breakup to a coherent shape; using many nearly identical high-resolution frames increases asset cost without necessarily improving motion. Use the smallest frame count that gives the required readable evolution.

### Paths, lightning, rocks and screen effects

The [Bezier guide](https://docs.zilibobi.dev/vfx-forge/effects/bezier/) documents numerically ordered control points and tangent children, `FacePath`, `ArcSpace`, `SyncPosition`, an optional projectile phase and visual hitbox stopping. ArcSpace is intended to give more uniform travel along the path; FacePath aligns the traveling object to its motion. SyncPosition changes whether the effect follows its origin. Decide this deliberately: a muzzle flash may follow a weapon briefly, while a fired projectile should normally separate from it. Visual collision stopping is not server-authoritative damage validation.

The current [lightning source](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/effects/lightning.luau) reads segment count, jaggedness, refresh rate, nested-effect mode, widths, length, fades and dissipation settings. The live game's EmitModule has no dedicated lightning module. Study those parameters as available upstream, not as confirmed in-game functionality. Artistic recommendation: preserve a clear primary bolt, use branches sparsely, keep refresh coherent and avoid filling the entire frame with equally bright random segments.

The [shockwave guide](https://docs.zilibobi.dev/vfx-forge/effects/shockwave/) describes surface-dependent rock effects. The live source uses tagged origin attachments and expected Rings/Lines/Debris grouping. It reads raycast/filter settings to determine the surface. Diagnose missing or floating rubble through ray direction, hit surface and filtering before increasing the amount of debris. In a cinematic, airborne debris should support the force direction; it should not hide the hero's pose or become unintended gameplay collision.

The [camera shake guide](https://docs.zilibobi.dev/vfx-forge/effects/camera_shake/) documents amplitude, frequency, fade-in, sustain, fade-out, positional/rotational influence and distance falloff. Treat default values as defaults, not an artistic target. Give one shared camera system responsibility for composing shake with scripted camera motion; independent writers fighting over camera CFrame can make a smooth shot jitter.

The [screen-effect guide](https://docs.zilibobi.dev/vfx-forge/effects/screen_effect/) describes a part positioned and scaled in front of the camera as a container for other effects. That is not a general engine shader or guaranteed screen-space refraction system. The docs call PartScale a Vector2, while the inspected live implementation defaults it to a three-component vector. Use the installed editor to author the expected data and validate it instead of copying a type blindly. Check viewport changes, near-camera clipping and all camera restoration paths.

### Runtime integration: use the matching version

The official [usage guide](https://docs.zilibobi.dev/vfx-forge/module/usage/) initializes the module on the client and exposes emission through both its returned API and `shared.vfx`. Optional server initialization is described as collision-group setup. It is not a substitute for sending validated, compact effect cues to each relevant client. The existing game's `UseForge` function already owns an initialization path; adding a second unrelated startup owner can complicate teardown and ordering.

| Capability | Live game source | Current upstream source |
|---|---|---|
| `init`, `deinit`, `emit` | Present | Present |
| Returned `Finished` | Present | Present |
| Returned `Clear` | Not present | Present in effect service |
| `emitWithDepth` | Not present | Present |
| `enable`, `disable` helpers | Not present | Present, with native Trail caveat above |
| `retime`, `resize`, `recolor` | Not present | Present |
| Attribute cache/restore | Not present | Present |
| Dedicated lightning, sound, randomizer | Not present in effect folder | Present |

Sources: live read-only root scan and [current API implementation](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau), [effect dispatch](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/emitters.luau), [effect service](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/services/effects.luau).

Additional source-derived caution: the current upstream signature accepts a numeric scale argument, but the inspected `fullEmit` does not forward its scale argument to the effect service. Do not promise that `emit(scale, effect)` scales all effects in this revision. Use a separately verified resizing workflow on a disposable template copy when scale variation is required. Do not silently upgrade the runtime to fix this during a research task.

The current API's attribute cache operates on client-side ReplicatedStorage templates and strips attributes into memory. That can surprise debugging tools which only inspect visible Instance attributes. Do not cache a template before the authoring or diagnostic workflow has finished reading its configuration. Validate cloning and restore behavior against that exact version before using it as an optimization.

### Diagnostic checklist before calling an effect broken

| Symptom | Focused inspection | Useful verification |
|---|---|---|
| Works in plugin, missing in gameplay | Compare authoring version and runtime feature set; inspect tags, hierarchy and asset IDs. | Emit one copied test effect through the real client path in an isolated test session. |
| Burst appears late | Check animation event timing and EmitDelay; do not confuse it with duration. | Record the contact frame and first visible frame. |
| Spray lasts indefinitely | Inspect native Enabled, Rate, duration and any continuous-effect tag. | Stop it, then wait longer than maximum particle/trail lifetime. |
| Effect follows the caster incorrectly | Inspect parent/attachment transform and SyncPosition. | Move and rotate the caster immediately after emission. |
| Mesh disappears at an angle | Inspect normals, intended sidedness, UV mapping and opacity. | Orbit the effect against a neutral background. |
| Flipbook flickers or loses frames | Check local temporary IDs, ordered uploaded IDs and loading. | Restart the client and replay from a cold asset cache. |
| A helper method is nil | Compare the actual installed export table with tutorial version. | Inspect source; do not repeatedly retry the missing method. |
| Trail survives the attack | Inspect actual Trail.Enabled and its retirement owner. | Cancel, teleport and respawn during the attack window. |
| Camera does not restore | Find all camera writers and cancellation/finish cleanup paths. | End normally, interrupt, remove target and respawn. |
| One effect is fast but a battle stutters | Check concurrent effects, transparent screen coverage, lights, emitted geometry and per-frame work. | Test realistic overlapping combat on the target device tier. |

These are recommended tests. They were not run during this research pass. The previous cutscene study's visual sampling also does not substitute for these runtime checks.

### Focused learning exercises for SMASH Universe

These are original practice designs, not verified reproductions of the owner's clips.

**Non-mesh hit study:** use a tiny burst for the contact, a few directional streak particles and a sparse dust tail. No custom mesh is required. Make three variants with the same color and count but different peak/decay timing. Compare which one reads as a sharp hit, a heavy hit and a soft magical hit. This isolates timing from asset complexity.

**Beam control study:** build one endpoint-to-endpoint beam and animate its width. Add one supporting beam only if it improves structure. Move both endpoints during playback, then test a fast target turn. The success condition is a readable connection that survives movement without visual detachment.

**Trail lifecycle study:** give a practice blade two attachment endpoints and enable its trail over one attack window. Test a miss, hit, cancelled swing and teleport. A successful result leaves no long line across the arena after a reset and retires without cutting off the desired fade.

**Owner-style purple release:** use the clip's observed strong leading silhouette and successive circular layers as the compositional goal. Try a non-mesh version first using directed particles and shaped beam arcs; compare a hybrid version with one curved mesh shell. Let perspective and silhouette decide whether the mesh contributes enough to justify it. Preserve a brief bright peak and a fast return of background visibility.

**Red radial detonation study:** stage anticipation, a compact eruption and then separate ring, fragment and haze decays. First tune it without camera shake, then add a small impact impulse. If the effect only feels strong when the camera shakes violently, improve the timing and silhouette before increasing shake.

**Cinematic integration study:** choose one existing animation contact marker. Align VFX and sound there, then make the camera arrive at its intentional framing just before the contact. Render an A/B with effects isolated and with full lighting. The goal is readable choreography with restrained accents, not a continuous full-screen flash.

### Further direct sources and review limits

- [VFX Forge beginner walkthrough, video mz9wyhawm_c](https://www.youtube.com/watch?v=mz9wyhawm_c). The downloaded English auto-caption transcript was reviewed. Useful study points: 0:15 emitter count/delay/duration; 1:40 resize and retime; 2:08 recoloring; 2:18 curves; 2:42 shifter; 3:07 copier; 3:28 attributes and path previews; 3:50 effect creation; 4:15 shake; 4:22 debris; 4:42 screen effects; 5:04 runtime setup. This is a transcript-grounded navigation aid, not confirmation that every pictured button matches the installed version. Cross-check caption mistakes against the video and official source.
- [DoubleCats: mesh flipbook workflow using VFX Forge](https://www.youtube.com/watch?v=C2aZSfmZYs8). Already downloaded in the prior research batch. Review the curved mesh/flipbook setup and backside treatment; sampled visual review, not a certified exact-version UI walkthrough.
- [Rayka: Creating Run Meshes](https://www.youtube.com/watch?v=nCTatB_JvM8). Already downloaded. Useful for layered form and motion; the sampled purple UI alone is insufficient to prove an exact plugin version.
- [Creator announcement and discussion](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553). Use author posts for product statements; other replies are user reports, not verified guarantees.
- [Official runtime README](https://github.com/zilibobi/forge-vfx/blob/main/README.md). Identifies the package and installation options. Read the applicable runtime license separately from the documentation site's footer; they are different materials.
- [Official current API types](https://github.com/zilibobi/forge-vfx/blob/main/index.d.ts). Useful for discovering exposed operations, but compare actual code for behavior, especially the scale and trail cases documented above.

The beginner walkthrough's demonstration anchors the player temporarily before emitting. That is a demonstration setup, not a suitable instruction to copy into SMASH Universe combat. For an effects-only test, immobilize a separate preview rig if necessary; production movement, interrupts and ability state must stay under their existing owners. Likewise, a fixed destroy delay is not automatically enough for every layered effect. Record which owner stops emission, which owner retires remaining particles/trails, and which owner removes the template clone. Test the cancelled path as deliberately as the successful path.

The local plugin was identified by its file and fingerprint, not opened or activated. The current source was inspected but never executed. No conclusion here certifies runtime compatibility, asset permissions, frame rate, visual quality or multiplayer cleanup without the specific gameplay tests above.

## Art direction across the roster

The following direction translates the owner's references into original production choices. It is deliberately more specific than a list of fashionable effects. A technique earns its place when it clarifies a character, a force, a location or a dramatic beat. It should also survive the camera angles and hardware on which the game will actually be played.

Riot's educational introduction emphasizes that effects must communicate the action and remain coherent across a character kit and the whole game. It also explicitly rejects the idea of one standard construction method. Its fireball breakdown separates a head, surrounding motion and smaller sparks, making it a useful reference for understanding layers with different jobs. Use the underlying communication principle in SMASH rather than copying League's visual language. [Riot visual effects education](https://www.riotgames.com/en/artedu/visual-effects), [downloaded creator video](https://www.youtube.com/watch?v=3QKK2o5rWSQ).

VFX Apprentice organizes its fundamentals around gameplay, shape, value, color, timing and composition. Those categories give a useful critique order: identify the information the viewer needs, determine the main shape, then decide where brightness and color should direct attention. Fine texture is a later decision. This ordering helps diagnose a visually expensive effect that still feels confusing. [Artistic principles of VFX](https://www.vfxapprentice.com/blog/five-artistic-principles-gaming-vfx).

For this project, define a small visual vocabulary for each hero before authoring a move. Flash's vocabulary might use narrow forward strokes, brief branching accents, momentum-preserving ribbons and a clear red body silhouette. Superman's vocabulary can use displacement of air, pressure contours, restrained heat and immense changes of scale. Batman's vocabulary can emphasize practical light, localized smoke, metal sparks, dust and deliberate darkness. Green Lantern can use precise constructive contours, purposeful energy transfer and designed geometry. These proposed vocabularies are not replacements for the approved effects or permission to revise them.

The same contact event should still share a recognizable language across the roster. A confirmed hit may receive a brief localized accent; a miss should not receive the same contact punctuation. If every character has a completely unrelated visual grammar for damage, players must relearn basic feedback whenever a new hero appears. Reserve large differences for hero identity while keeping the cause and outcome legible.

Color alone is insufficient identification. View a grayscale capture, then imagine a distant player seeing the move through overlapping effects. Does its direction or silhouette still communicate the attack? A red cloud and a purple cloud can remain indistinguishable when small, blurred or desaturated. Different proportions, motion rhythms and dominant shapes provide additional identity. This is especially useful when several heroes share red, blue or green palettes.

Create a comparison board with one still from anticipation, one from release and one from dissipation for each proposed effect. Keep camera distance and background similar. A board full of maximum-brightness frames hides timing problems and encourages every move to compete at the same intensity. The three-stage board exposes whether the effects possess distinct beginnings and endings as well as impressive peaks.

## Making camera movement and effects cooperate

For a cinematic, the camera and the effect form a composition together. Plan a clear region for the fighter's head, leading hand and target. Place supporting rings or wisps around that region rather than directly over it. A camera path that moves behind a dense particle sheet at the precise contact moment can undo careful choreography. Test the effect from the actual animated camera before committing to its final density.

An orbit changes the relationship between camera-facing particles and physical silhouettes. A non-mesh blast may look rich from the opening angle yet reveal a stack of flat layers halfway around. A mesh shell may preserve volume but show a hard backside seam. Neither choice is automatically superior. For a study, hold the actor pose and orbit slowly around the proposed composition with shake, bloom and exposure accents disabled. Identify which layer fails first and change that layer's representation or orientation.

The Flash's Mawarikomi-inspired move should keep the dramatic subject readable while the viewpoint travels around it. It is useful for revealing the spatial relationship among Flash, his target and a surrounding speed path. The circular camera movement must have a motivated beginning and end; an arbitrary continuous spin adds no information. Let a foreground streak cross briefly to emphasize depth, then reopen the silhouette before the next important pose. The technique does not require a complete revolution or one fixed number of degrees. [Camera terminology reference](https://www.inouejet.com/camera/).

During a view of Flash running around Earth, prioritize the path's continuity. Keep a visible leading point that advances along the route. Separate older, dimmer portions of the path from the current energetic front. Several rings appearing simultaneously would communicate a glowing planet rather than repeated laps. A staged progression of one lap, another lap, then tighter interleaved energy can tell the intended story without needing every meter of the route to be physically simulated.

For Superman's transition from Earth to space, make atmosphere a sequence of changing cues. Near the ground, use displaced dust and local pressure. Above the skyline, expose cloud layers and the shrinking city. Higher up, reduce dense local haze and reveal the curved horizon. In the space composition, the Earth supplies scale and the character's pose supplies direction. The sound treatment can shift artistically, but persistent wind-blown particles in every environment would make all stages feel like the same room with a changed background. These are cinematic proposals rather than claims of physical realism.

For Batman overlooking Gotham, the strongest effect may be restraint. Let the skyline, a rim of practical light and a cape contour establish the reveal. Introduce smoke only where it gives depth or hides a motivated entrance. Keep the cowl against a contrasting region of sky instead of outlining the entire character in bright neon. When the Batmobile arrives, its moving headlight pools and tire spray can take over the visual rhythm. The reveal and the impact should not both spend the full brightness budget.

For Green Lantern's battery or Mogo reveal, establish relative sizes through overlapping planes. A nearby Lantern, a medium-distance formation and the distant giant object create scale more effectively than a large green sphere alone. Make energy converge toward a destination the viewer has already seen. At the release, temporarily simplify the surrounding activity so the dominant beam or construct has room to read. Do not add random Corps members merely to fill the frame; place them to frame the central action and give their effects a supporting intensity.

## Comparing non-mesh and hybrid solutions fairly

Build comparison studies around one visual question. For example: can a curved beam and two flipbook layers preserve a slash silhouette during the camera orbit, or does the shot need a narrow authored mesh? Keep timing, palette, camera and intended size the same between variants. Otherwise an appealing color change can be mistaken for proof that one rendering method is better.

Record what the geometry adds. It might contribute a silhouette at an edge-on angle, a twisting contour, a surface that receives light, or a sense of thickness. If it contributes none of those in the final view, a simpler representation may be enough. Likewise, record what the particle layer adds. It may break up a solid edge, imply heated air, show tiny fragments leaving the main shape or bridge a transition between two poses. A layer should not survive merely because it took time to make.

Use a temporary neutral environment for comparison, but finish the review on the intended map. A purple outline may disappear against a saturated night sky. Black debris may merge into Gotham pavement. Yellow sparks may vanish against a sunlit Kahndaq wall. The answer may be a slight value adjustment or a different contour, not a global increase in brightness. Keep the primary event consistent across environments while allowing cosmetic supporting layers to adapt.

Riot's VALORANT technical article gives a useful production example: broad translucent aim volumes were replaced with thin outlines after performance problems, while essential gameplay information was preserved. It also explains why cosmetic detail can scale down without changing the meaning of an ability. This supports a review principle for SMASH: reduce optional visual cost before compromising the cue players rely on. It does not imply Roblox exposes VALORANT's custom shaders. [VALORANT shaders and gameplay clarity](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity).

Compare visual quality with intensity matched. If the non-mesh version is twice as bright, it may look more impressive for the wrong reason. Compare peak screen coverage, duration of obstruction and the clarity of the target. Then compare frame time in the same gameplay test. A still image cannot establish cost, and a low particle count cannot establish readability.

## Texture and asset authoring responsibilities

Figma is useful for deliberate graphic masks, clean rings, shaped streaks, gradients and UI accents. Begin with the intended alpha silhouette at the size at which it will be seen. Keep the drawing editable so a contour can be narrowed or an empty center enlarged without regenerating a whole effect. Export a transparent image and inspect it on multiple backgrounds. A texture that looks correct only against the Figma canvas may expose an unwanted rectangle in Studio.

Blender should supply authored volume, deformation and animation where those properties matter. A mesh intended for a fast rotating slash needs predictable local axes and UV orientation. A modeled shock ring should have a silhouette that reads from the camera angle selected for the scene. Offline simulations can become rendered sprite sequences, but importing a mesh does not import Blender's entire material node network or simulation. Document which result becomes geometry, which becomes texture frames and which must be recreated by the Roblox runtime.

Keep reference media separate from reusable game assets. A downloaded tutorial demonstrates a workflow; it is not a source of automatically approved production textures. Record creator attribution and the specific terms for any asset actually selected for the game. Inspect Toolbox models before importing executable content. For this research pass, videos and documentation are study materials only; they do not grant permission to install their linked scripts or replace the project's tools.

Give each reusable effect a short specification: visual purpose, coordinate space, duration, allowed attachment types, required assets, expected quality tiers and cleanup owner. Include one reference capture from the approved angle and one from a difficult angle. This turns an attractive loose model into something another AI or artist can use reliably without guessing why it was built that way.

## A study sequence that produces usable knowledge

Start a lesson by predicting what a change will do. Increasing beam curvature should change the path rather than merely brighten it. Increasing particle lifetime should change the residual history rather than the contact frame. After testing an isolated copy in a future authorized session, compare the prediction with the observation. Write the reason for any mismatch. This creates useful understanding instead of a collection of copied slider values.

Jason Keyser's block-in demonstration removes elaborate materials and colors to expose timing and composition. Its examples show that simplified versions can retain the force of a finished effect and can be retimed to suggest different actions. The useful lesson is to solve the readable event early enough that changes remain cheap. [Block-ins and timing](https://realtimevfx.com/t/block-ins-and-timing/29830).

For each reference, store a compact observation, a transferable lesson and one implementation question. An observation might be that the dark contour persists after the bright center disappears. The lesson might be that the contour carries direction during recovery. The question might be whether a flipbook or a shaped beam preserves that contour from the game's camera. Keep the question open until a test answers it; do not convert an appealing theory into a supposedly verified implementation fact.

Finish a study by producing a reusable decision. Examples include choosing a trail only when motion history is required, preferring a stable beam for a tether, retaining one mesh for a changing silhouette, or reducing large transparent overlap at close range. A useful library should help the next worker make such decisions faster. It should not force every future effect to use the same ingredients, timing or dramatic structure.


Related: [Tutorial catalog](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20animation%20tutorial%20catalog.md), [Animation deep dive](../../02%20R6%20Animation/Production%20Guides/Animation%20deep%20dive.md), [Existing VFX pipeline](../SMASH%20Production/VFX%20pipeline.md), [Owner reference clips](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20cinematic%20research%20library.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md).

<!-- nonmesh-production-20261016 -->
## Focused non-mesh construction follow-up

For current non-mesh authoring tasks, retrieve the [production atlas](../Non-mesh%20Production/INDEX.md) and [Claude production brief](../Non-mesh%20Production/Prompts/Claude%20non-mesh%20VFX%20production%20brief.md). Pair the relevant recipe with actual reference frames and the lifecycle contract. A sampled showcase is appearance evidence; a matching logical event count is not proof of matching native rendering.
<!-- /nonmesh-production-20261016 -->

<!-- nonmesh-expansion-02 -->
## Non-mesh expansion 02

[Expanded non-mesh research](../Non-mesh%20Production/Expansion%2002/INDEX.md) adds water/frost, shield contact, projectile wakes, poison/acid, teleport and environmental design; alpha, contact frames, scene ownership, streaming, replication, R6 clocks and accessibility contracts. Use the [failure-driven Claude protocol](../Non-mesh%20Production/Expansion%2002/Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md) alongside the original production brief. Select relevant actual reference excerpts, preserve evidence labels and confirm visual/lifecycle behavior in the authorized environment. [Verified scope and totals](../Non-mesh%20Production/Expansion%2002/Completion%20and%20validation.md).
<!-- /nonmesh-expansion-02 -->

<!-- eclipse-forge-20261017 -->
## Current tool choice and runtime evidence — 2026-10-17

The owner selected VFX Forge for effects and Eclipse Animator for animation. Read [current training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) and [installed-runtime evidence](../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md). All VFX remain spatial non-mesh except Green Lantern constructs; older general mesh advice in this research is historical. The current inspected game module returns Finished without Clear, and newer public runtime methods must not be assumed. No live effect was emitted during this research.
<!-- /eclipse-forge-20261017 -->
