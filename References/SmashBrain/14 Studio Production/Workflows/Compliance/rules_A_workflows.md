# Rules A: workflows, rules and references (cutscene VFX and animation)

Distilled 2026-10-17 from the SmashBrain vault slice listed in "Files read". Each rule: **id · category · rule · check · source**. Numbers come from the notes; where a note marks a value as a "starting point", the rule says so. Newer dated owner lines override older ones; overridden rules are in the **Superseded** section and must not be applied.

Source keys (vault root `SmashBrain/`):
- **OP** = `99 Vault Administration/Rules/Owner preferences.md` · **RI** = `99 Vault Administration/Rules/INDEX.md`
- **RF** = `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`
- **AQ** = `02 R6 Animation/Production Guides/Animation quality workflow.md` · **AD** = `02 R6 Animation/Production Guides/Animation deep dive.md`
- **VD** = `03 VFX/Production Guides/VFX deep dive.md` · **CM** = `01 Cutscenes/Production Guides/Cinematic master prompt.md`
- **SP** = `01 Cutscenes/Production Guides/Spider-Man cutscene prompt.md`
- **CR** = `91 Shared References/Reference Collections/Cutscene and VFX references.md` · **RL** = `91 Shared References/Reference Collections/VFX and cinematic research library.md`
- **VH** = `91 Shared References/Reference Collections/VFX visual reference hunt.md` · **WY** = `91 Shared References/Reference Collections/Wydkendrixk cinematic reference.md`
- **TC** = `91 Shared References/Reference Collections/VFX and animation tutorial catalog.md` · **DI** = `91 Shared References/Reference Collections/VFX and animation deep dive index.md`
- **DC** = `91 Shared References/Reference Collections/DC cinematic prompt package.md`

---

## Active rules

### ANIM: body mechanics, contact, R6

1. **A-001 · ANIM** · No twitches or pops: no joint changes direction for 1-2 frames and reverses back unless it is a planned contact accent. · Check: per-joint angular-velocity sign flips in the keyframe data (flag reversals lasting <=2 frames); watch the flagged intervals at normal speed in Studio. · OP (2026-10-16), RF
2. **A-002 · ANIM** · Planted feet never slide: a weight-bearing foot moves < 0.05 studs/frame in world space during its support interval (tolerance tuned to rig scale per AD 12). · Check: evaluate foot world position over each support interval in the exported cutscene data (root + motor chain); inspect a side view in Studio. · OP (2026-10-16), AD 4/12, CM 6/15, SP acceptance
3. **A-003 · ANIM** · Every cutscene carries a support/contact ledger: for each beat, which foot/hand bears weight or "airborne", who owns root travel, and the recovery destination. · Check: ledger exists in the cutscene package/Blender folder and matches the keyed contacts. · RF (before building, step 5)
4. **A-004 · ANIM** · Respect rigid R6: no invented knees, elbows, wrists or ankles; poses come from shoulder/hip rotation, torso attitude, root placement and head. · Check: no keys on non-existent joints; no limb mesh deformation; Motor6D translations stay at rest offsets (no "joint translation" to fake bends). · RF, AQ, AD 2, CM 6/15, SP
5. **A-005 · ANIM** · Exactly one owner of root travel: baked root displacement is never also applied by a Director PivotTo/CFrame path. · Check: grep Director/Choreography modules for PivotTo/CFrame writes on actors that also have baked root keys; compare intended vs actual travel distance. · CM 6, AD 2/11, SP Blender
6. **A-006 · ANIM** · Readable pacing: key poses are held, big moves get anticipation and settle time, and no beat crams several actions into one blink. · Check: in the event table, every major action has anticipation >= 0.15 s before and a settle/hold after; no two distinct major actions inside the same ~0.2 s window. · OP (2026-10-16)
7. **A-007 · ANIM** · Strikes are snappy: the strike travel itself takes 4-8 frames, flurries carry real hit reactions, no dead holds. · Check: frame count from end of anticipation to contact in keyframe data = 4-8 frames; every flurry hit has a target reaction key. · OP (2026-10-11 Spider197, 2026-10-13 "boom boom bam")
8. **A-008 · ANIM** · Anticipation before every strike (wind-up 0.15-0.4 s), a held impact pose of 2-4 frames at contact, then overshoot and settle. · Check: keyframe timing around each contact marker. · CR playbook E
9. **A-009 · ANIM** · Author clean curves instead of runtime smoothing: no heavy multi-pass runtime smoothing (the 8-pass smoother dulled snap) and no low per-frame rate limit on poses. · Check: grep cutscene runtime for smoothing passes / rate-limit clamps on joint CFrames; diagnose twitches at source before adding keys or smoothing. · OP (2026-10-11), RF, R6 note in AQ
10. **A-010 · ANIM** · Smoothness is not uniform easing: do not ease every segment in/out; spacing follows the action. · Check: curve data is not uniformly ease-in-out on every key pair. · AQ (R6 update), AD 3, CM 5
11. **A-011 · ANIM** · Body choreography reads with effects off: silhouettes and poses alone communicate anticipation, acceleration, contact, follow-through and recovery. · Check: Studio playback/capture with VFX disabled and a stable diagnostic camera. · CM 6, RF, SP review 1, AD 7
12. **A-012 · ANIM** · Contact is real: the striking limb/weapon visibly meets the planned target region at the shared contact time; a miss is never hidden with a flash. · Check: at each contact event time, measure gap between striking part and target hit region in the frame (should be ~0, no penetration of face). · CM 7/15, SP 10, AD 7, RL
13. **A-013 · ANIM** · Target reacts after contact, never before, in the direction of the force, on a continuous trajectory into the next shot. · Check: target reaction keys start at or after the contact event time; reaction vector vs strike vector. · CM 7, AD 7, SP 10, RL
14. **A-014 · ANIM** · Recovery keeps weight: land into support, compress, then settle or redirect; no hovering feet, abrupt upright reset, torso folding into legs, or idle breathing fighting a combat pose. · Check: landing keys show contact -> compression -> settle; feet at ground height on landing frame. · CM 7, AD 6
15. **A-015 · ANIM** · Combos change intention (path, height, rhythm vary per hit); the off hand is purposeful, neither limp nor flailing. · Check: consecutive hits in the keyframe data differ in arm path/height; off-arm has guard keys. · AD 7, CM 6
16. **A-016 · ANIM** · Heavy heroes get longer preparation and visible settling; agile heroes cleaner redirects and faster recovery. Avoid identical recoil on every hero. · Check: compare anticipation/settle durations across hero cutscenes. · CM 6, AD 1
17. **A-017 · ANIM** · Contact poses read from the actual camera: no full extension pointed straight down the lens; three-quarter angle preferred. · Check: Studio frame at each contact time. · AD 7, SP 10
18. **A-018 · ANIM** · Grip contract: a held weapon pivots from its grip in the same evaluated frame as the hand; no drift, lag or spin around the wrist. · Check: weapon-to-hand relative CFrame constant across frames. · CM 6/15, AD 7
19. **A-019 · ANIM** · Secondary motion (cape, accessories) follows the main action with bounded lag; no unrelated loop, no penetration; only one spring system owns a visible part. · Check: isolate cape/accessory writers in code; frame-check for clipping at worst-case poses. · CM 6, AD 8
20. **A-020 · ANIM** · Classify clipping by cause before fixing (pose path / rig / grip / root); moving the camera only hides it for a locked cinematic angle. · Check: no limb, weapon or body passes through torso, wall, railing, parapet or anchors in Studio frames. · AD 8, SP acceptance
21. **A-021 · ANIM** · Airborne characters do not reverse trajectory without an action that explains it; no floating "slow fall" while unrelated actions happen. · Check: root path keys; no unsupported interval longer than the explained jump/fling. · CM 5, SP 6/9
22. **A-022 · ANIM** · Body poses are continuous across cuts unless a time jump is intended (match velocity, orientation, eyeline; no body snap at shot boundaries). · Check: compare actor pose/root at last frame of shot N and first frame of shot N+1. · CM 5/15, SP continuity
23. **A-023 · ANIM** · Approved locomotion is preserved: Loco190 walk/run, walk and run clearly different; reverted animation199 is never reapplied. · Check: gameplay locomotion modules unchanged (backup compare). · OP (2026-10-10), AQ, AD intro, RF
24. **A-024 · ANIM** · Actors placed into formation travel there smoothly or are placed believably; no instant dash/teleport into position on screen. · Check: actor root paths have no single-frame jumps while in view. · OP (2026-10-16 GL v253)
25. **A-025 · ANIM** · Verify the export path with a short calibration round-trip (neutral, raise right hand, head left, root forward known distance) before authoring long animation. · Check: calibration result recorded; in Studio forward stays forward, hands where Blender had them, no double scaling. · AD 2, CM 6, SP Blender
26. **A-026 · ANIM** · Keep the Roblox block avatar identity: no organic/realistic remodel, costume and mask preserved, R6 hands not given extra fingers. · Check: actor models in the cutscene are the in-game character. · CM 6, SP, WY
27. **A-027 · ANIM** · Final pose: clear support, readable hands/weapon, asymmetry, intentional eyeline, held long enough to register, not a frozen world. · Check: final shot hold >= ~1 s with subtle settle; Studio frame of the final pose. · CM 15, SP 13
28. **A-028 · ANIM** · Only G abilities knock down or stun; cinematic hit reactions never introduce knockdown/stun for X/C/V. · Check: no knockdown/stun state set outside G in combat/cutscene code. · OP (2026-10-12), AD 7, RF
29. **A-029 · ANIM** · Stage contact positions relative to measured target bounds (opponent size varies); no fixed villain sculpt. · Check: contact offsets computed from target bounding box in code. · SP, AD 7

### VFX: construction, layering, readability

30. **A-030 · VFX** · Choose representation by visual job: non-mesh world-space particles, beams, trails and flipbooks for sparks, trails, energy connections, puffs, auras and short accents; meshes when solid silhouette, parallax, constructed shape or occlusion is needed. Document the choice. · Check: per-effect note of representation and why; grep FX modules for ParticleEmitter/Beam/Trail use where the job is a spark/trail/tether. · OP (2026-10-16, supersedes geometry-only), RF, RI, VD "Choose by visual job"
31. **A-031 · VFX** · Non-mesh effects have depth, correct origin and direction, and phase timing; no flat screen-filling stickers. · Check: orbit/side view of the effect in Studio; the main shape still reads from the side; billboard planes do not impersonate large 3D objects in close orbits. · OP (2026-10-16), RF, CM 8, VD diagnosis
32. **A-032 · VFX** · Every effect has a source, direction, duration and causal phase: preparation, contact, primary release, environmental response, aftermath, each on distinct timing (not one simultaneous cloud). · Check: FX event table lists each layer with its own start/end; start times staggered. · CM 8, VD timing envelopes, RL five phases
33. **A-033 · VFX** · Layered impact stack for big hits: burst + shockwave + arc + sparks + ground cracks (5+ layers: flash, pillar/halo, ground ring, smoke, shards/debris, light). · Check: count distinct layers spawned at each major impact in FX module. · OP (2026-10-16 "improve vfx"), CR 6/D
34. **A-034 · VFX** · "Improve vfx" pass items present where relevant: lock-in flares on construct pieces, dissolve motes, gatling muzzle flashes, beam/breath ripples. · Check: grep FX modules for these layers per hero. · OP (2026-10-16)
35. **A-035 · VFX** · One dominant layer per effect; supporting layers smaller and less contrasty; remove any layer whose job cannot be named at normal speed. · Check: freeze peak frame, hide secondary layers: direction still obvious. · VD particle beats, Forge field guide, RL
36. **A-036 · VFX** · Particle coordinate space is deliberate: hand charge locked to the hand, foot dust stays at the contact point, projectile trail shows travel. · Check: LockedToPart / parent attachment per emitter matches its job; move source after emission and see what follows. · VD particles, exercise 4
37. **A-037 · VFX** · Dark/opaque smoke uses normal blending (LightEmission 0), never black in an additive (LightEmission 1) emitter. · Check: grep emitters with dark Color and LightEmission > 0. · VD particles, recipe 2
38. **A-038 · VFX** · Bursts are explicit: disabled emitter, Rate 0, Emit(n) (EmitDuration 0 for pure burst); a momentary impact never becomes an indefinite loop. · Check: grep FX code for Enabled = true without a matching disable/timer. · VD Forge section
39. **A-039 · VFX** · Sphere/Cylinder emission shapes parent to a BasePart, not an Attachment; WindAffectsDrag only with Drag > 0. · Check: grep emitter Shape and parent class. · VD particles
40. **A-040 · VFX** · Beams: endpoint attachment orientations set to give the intended curve; Segments high enough for color sequences; endpoints animated intentionally, not random per-frame control points. · Check: show endpoints/orientations in Studio; look for per-frame random CurveSize writes. · VD beams
41. **A-041 · VFX** · Lightning: readable trunk first, sparse branches of differing length, coherent refresh; never a frame of equally bright random segments. · Check: Studio frame at strike; count branches. · VD beams, Forge lightning, VH
42. **A-042 · VFX** · Trails are enabled only over the action window (weapon smear lifetime 0.1-0.2 s) and are Clear()ed + disabled before any teleport/cut so no line connects two locations. · Check: grep Trail enable sites for matching Clear/disable; cut frames show no cross-scene streak. · VD trails, recipe 4, CR E/D
43. **A-043 · VFX** · Forge native Trail is not stopped by api.disable; project code sets Trail.Enabled = false and retires it explicitly. · Check: grep for api.disable on Trails. · VD Forge beams/trails
44. **A-044 · VFX** · Flipbooks: padded cells, consistent center of mass across frames, OneShot for single plays; non-animated fallback must not show the whole atlas. · Check: atlas inspected on black/white/grey; grep FlipbookLayout/Mode. · VD flipbooks, texture design
45. **A-045 · VFX** · Expanding rings decouple radius, thickness and opacity (radius grows fast, band thins, transparency rises); no thick opaque wall. · Check: ring tween data has separate size/width/transparency curves. · VD shape dynamics
46. **A-046 · VFX** · Directional projectiles face their path tangent; local frames do not collapse when aimed vertically. · Check: projectile orientation vs velocity in frames; test a vertical shot. · VD shape dynamics
47. **A-047 · VFX** · Randomness is seeded once per effect, not recomposed every frame. · Check: grep FX for math.random inside per-frame loops on composition. · VD shape dynamics
48. **A-048 · VFX** · Effects never hide the hero, target, face or contact: keep a clear region for head, leading hand and target; debris doesn't cross the face or the final silhouette. · Check: Studio frames at contact and final pose: face/hands/target visible. · CM 8/9/15, VD camera cooperation, WY, SP
49. **A-049 · VFX** · Colors match the element and hero (one element color plus white and black); no unrelated colored lightning or magic rings. · Check: palette review per hero cutscene. · OP (2026-10-10 visual style), CR G, SP palette
50. **A-050 · VFX** · Owner-liked direction: layered red/black or purple effects with curved directional shapes, expanding rings, brief bright release and quick dissipation; dense moving head vs lighter trailing wake. · Check: compare against `03 VFX/References/vfx-research-20261014/videos/Owner_01-03.mp4` at normal speed. · OP (2026-10-14), RL
51. **A-051 · VFX** · Red/black effects keep value separation: dark body readable, red only on the active edge; test on bright (Metropolis) and dark (Gotham) backgrounds. · Check: two Studio frames on contrasting backgrounds; target outline preserved. · VD material language, RL
52. **A-052 · VFX** · Speedster trails: Reverse-Flash style body ribbon + afterimages in hero color; Flash copies are see-through clones of the real model, no tint; A-Train blue, Reverse-Flash red; Flash yellow electricity is a separate layer. · Check: Flash cutscene clone transparency/color in Studio. · OP (2026-10-10), RL speed
53. **A-053 · VFX** · Meshes for solid constructs/props/large shapes are smooth and sculpted, never faceted (24+ segments, shade smooth); shards get thickness or deliberate two-sided treatment. · Check: zoom Studio frame on mesh FX/debris for facets and missing backfaces. · OP (2026-10-11 model style), CM 8, CR G
54. **A-054 · VFX** · Destruction has inertia: big chunks slower than sparks, dust lags, smoke disperses after the hero is visible; cinematic fragments are non-colliding. · Check: debris velocities by size in FX code; CanCollide false. · CM 8
55. **A-055 · VFX** · Textures carry no text, links, hashtags or moderation-risk words. · Check: inspect every texture used by the cutscene. · RI moderation, CR F
56. **A-056 · VFX** · Ground dust/impact accents orient to the raycast hit normal; if no geometry, skip the decorative layer rather than spawn at origin. · Check: grep FX for Raycast-normal use; no effects at (0,0,0). · VD performance/placement
57. **A-057 · VFX** · Webs (Spider-Man): every strand starts at the correct wrist emitter, reaches a real structural anchor, and shows fired/taut/slack states coherently; no strand from chest or empty space. · Check: web attachment origins in Spider FX data; Studio frames at web shots. · SP web rules
58. **A-058 · VFX** · Effects are judged at combat and cinematic distance, front/side/rear, bright and dark backgrounds, min and max graphics quality. · Check: review captures exist for these views. · VD review gates

### CAMERA

59. **A-059 · CAMERA** · Every shot has a subject, dramatic purpose, action vector and a reason for its camera movement (shot contract: start/end time, composition, path, look target, FOV, transition). · Check: shot table in the cutscene package/Director data has these fields. · CM 1/4, AD 10
60. **A-060 · CAMERA** · Camera swept path never passes through faces, torsos, capes, walls or floors (check the whole path, not just endpoints). · Check: sample camera CFrame along path and raycast/overlap vs geometry; Studio frames along the move. · CM 4/15, SP acceptance
61. **A-061 · CAMERA** · No unintended one-frame camera jumps, horizon flips, look-at singularities straight up/down, or unmotivated roll; banking recovered intentionally. · Check: camera CFrame delta per frame inside a shot (flag spikes); up-vector dot with world up. · CM 5/15, SP camera
62. **A-062 · CAMERA** · Maintain screen direction; if the action axis is crossed, re-establish with a neutral or wide shot. · Check: action direction in frame across consecutive shots. · CM 5, AD 10, SP
63. **A-063 · CAMERA** · Camera paths are continuous, time-based, tangent-continuous within a shot; linear for constant-speed moves; no repeated start-stop. · Check: camera keyframe interpolation and velocity continuity. · CM 5, SP camera
64. **A-064 · CAMERA** · Starting FOV ranges: 35-50 deg portraits, 50-65 medium action, 65-80 wide speed/scale; avoid extreme wide-angle face distortion and frantic zoom pulses. · Check: FieldOfView values per shot in Director data. · CM 5, SP shots
65. **A-065 · CAMERA** · Camera authored relative to a stable stage origin, not welded to a rotating character root for the whole scene; follow targets blend, not snap. · Check: Director code binds camera to stage origin/camera rig, not HRP rotation. · CM 12, SP camera, AD 10
66. **A-066 · CAMERA** · Keyed camera rig on the same timeline as the body (camera bone/part baked next to the R6 rig), played on the same frame; bound via BindToRenderStep after Camera priority; CameraType Scriptable. · Check: grep Director for BindToRenderStep / CameraType. · CR B, RL, CM 6
67. **A-067 · CAMERA** · Shake is brief and directional: ~0.5-1.25 deg impulses for ordinary hits (larger only for big impacts), smooth decay over ~0.25-0.4 s, no sustained random jitter, no physical root shake, none in establishing or final hold shots. · Check: grep shake calls; amplitude/decay values; no continuous noise loop. · CM 9, CR B, SP camera, AD 10, VD
68. **A-068 · CAMERA** · Shake begins at the contact event, never anticipates it, and does not run through the following beat. · Check: shake start time == contact time in event table. · SP 10, VD
69. **A-069 · CAMERA** · The scene stays coherent with CameraShake disabled and ReducedFlashes on. · Check: grep Director for these user settings; playback with them toggled. · CM 9, SP quality, AD 10
70. **A-070 · CAMERA** · Shake/FOV/color accents share the impact timeline but use different envelopes; one shared camera system composes shake with scripted motion (no competing CFrame writers). · Check: single camera writer in code. · VD lights/post, Forge camera shake
71. **A-071 · CAMERA** · Use three scale levels (intimate detail, readable full body, environmental consequence); reserve the widest view for the biggest escalation, keep a quiet beat before the largest release. · Check: shot list shot-size progression. · CM 3, WY, AD 10
72. **A-072 · CAMERA** · Foreground parallax sells speed (near structures move faster than distant landmarks); keep one stable landmark for orientation. · Check: tracking shots include near geometry. · CM 5, WY, RL, SP
73. **A-073 · CAMERA** · Orbits (Mawarikomi) have a motivated start and end and keep the subject framed; no arbitrary continuous spin or twelve identical circles. · Check: count orbit moves and their arc extent in shot data. · CM 4/5, AD 10, VD camera
74. **A-074 · CAMERA** · Camera arrives at its framing just before contact; contact viewed from an angle that exposes it (not along the kick axis). · Check: camera settled (low velocity) at contact frames. · VD cinematic integration study, SP 10, CM 7
75. **A-075 · CAMERA** · Return to gameplay is designed: final image visible before transition, no arbitrary black screen, no whip back. · Check: last 1 s of Director timeline. · CM 15, SP 14, CR A
76. **A-076 · CAMERA** · Hero framed meaningfully: not tiny and centred for more than one scale shot; hero ~40% of frame height in non-scale shots (guideline). · Check: Studio frames per shot. · CR A/G
77. **A-077 · CAMERA** · Depth of field never blurs the target at contact; focus follows the intended subject. · Check: DepthOfField focus distance at contact frames. · CM 9, SP camera

### TIMING

78. **A-078 · TIMING** · Cutscene length ~40 s for the current queue (Spider-Man, Superman, Batman, Ant-Man, Deathstroke, Bane, Joker, Green Arrow, Goku, Darth Vader) unless the owner says otherwise; longer length is filled with meaningful beats, not slowed movement. · Check: total timeline duration in Director. · OP (2026-10-16), CM 2, WY
79. **A-079 · TIMING** · One event table drives Director, Choreography, FX and Sound (web shots, contacts, impacts, cuts, audio); no module hardcodes slightly different times. · Check: grep for duplicated literal contact times across modules. · SP event schedule, CM 12, AD 11
80. **A-080 · TIMING** · Visible hit is aligned with server DamageAt (or a documented timing change); cosmetic contacts never create extra damage. · Check: compare contact time with DamageAt in UltimateConfig/Director. · CM 3/12, SP
81. **A-081 · TIMING** · Authored-to-real time mapping (UltimateConfig101.AuthoredToReal) is applied exactly once; camera, bodies, cues and DamageAt stay in sync. · Check: grep for AuthoredToReal use; no double mapping. · CM 12, CR playbook, SP
82. **A-082 · TIMING** · Use short beats and hit-stops instead of slow motion; little slow-mo; never slow the final punch. · Check: count AdjustSpeed/time-scale ramps in Director; final punch at speed 1. · OP (2026-10-11, 2026-10-13, 2026-10-16 Flash v254)
83. **A-083 · TIMING** · Any hit-stop/speed ramp is one coherent mapping across animation, camera, particle TimeScale, cues and web/FX; never slow only AnimationTrack playback. · Check: if AdjustSpeed used, matching particle TimeScale and camera time scaling in same window. · CM 12/15, SP 9/10, AD 7
84. **A-084 · TIMING** · Stillness before the big hit: a brief held anticipation (~0.15-0.3 s, owner refs use ~0.3 s) before the largest release. · Check: event table has a hold before the main release. · CR A/2, CM 3
85. **A-085 · TIMING** · Shots generally get shorter as tension rises; holds are allowed when they serve the moment (final pose, scale reveal). · Check: shot length trend in shot list. · CR A, CM 2/5
86. **A-086 · TIMING** · Impact flash/accent lasts 2-4 frames (0.03-0.05 s at 60 fps); store durations in seconds and annotate frame rates. · Check: flash tween durations in FX code. · CR C/D/6, VD timing
87. **A-087 · TIMING** · Effect layers use staggered envelopes (fast-rise contact sparkle, contour peaks just after contact, smoke later and longer); not one uniform tween; no long VFX fade-in that makes the hit late. · Check: per-layer start/duration in FX data. · VD timing envelopes
88. **A-088 · TIMING** · Contact VFX and sound fire on the animation contact marker (named markers like Charge/Release/Contact), not on drifting wait chains. · Check: grep for GetMarkerReachedSignal or a shared clock vs chained task.wait. · VD runtime, AD 11, RL
89. **A-089 · TIMING** · Hero-specific owner beats: Flash v254 Earth zoom transitions seamlessly into running, keeps the in-game sprint-through-continents technique, includes a punch barrage; GL ending is a much larger, longer Mogo blast seen from an angle that shows the beam's size; Ant-Man has a smooth quantum-realm transition and giant finale. · Check: compare each hero's Director beat list. · OP (2026-10-16)
90. **A-090 · TIMING** · Cutscene subtitles are plain white text; movie-style black letterbox bars. · Check: subtitle TextColor3 white, letterbox frames present during cutscene. · OP (2026-10-11), AD 12

### LIGHT

91. **A-091 · LIGHT** · No blinding white or heavy bloom; no white-out longer than 0.1 s; flashes tinted with the element color. · Check: Bloom Intensity <= 1, Threshold >= 0.9 during cinematic; flash/white-out durations <= 0.1 s. · OP (2026-10-10), CR C/G, CM 9, VH
92. **A-092 · LIGHT** · Nothing blocks the screen: no full-screen transparent sheets, smoke or bloom hiding the focal silhouette at decisive beats; exposure recovers quickly after impact. · Check: Studio frames at max effect density. · OP, CM 9/15, WY, VD performance
93. **A-093 · LIGHT** · Characters don't glow in dark maps (Gotham): hit flashes resolve promptly; no permanent highlight glow. · Check: Highlight lifetimes in FX code. · OP (2026-10-10 maps), VD hit flashes
94. **A-094 · LIGHT** · Lighting hierarchy: readable subject with key + edge separation, brightest effect leads the eye to the action; limited palette with intentional warm/cool contrast. · Check: Studio frames per shot. · CM 9, SP 13
95. **A-095 · LIGHT** · A brief, correctly colored PointLight/SpotLight at major impacts ties the effect to the ground (Brightness up to 3, Range 20-40, off over ~0.3 s as starting values); no persistent lights. · Check: light spawn/tween in FX code. · VD lights, CR D, CR 5
96. **A-096 · LIGHT** · Don't mislabel engine features: BlurEffect is Gaussian, not motion blur; global Saturation -1 also desaturates Neon; selective color needs set/material design. · Check: grep for BlurEffect used as "motion blur" and saturation -1 relying on Neon color. · CM 9, VD lights
97. **A-097 · LIGHT** · Post-processing (grade, bloom, DoF, blur) is created/owned by the cutscene and restored on end and on cancel. · Check: grep for ColorCorrection/Bloom/Blur creation and matching restore in cleanup. · CR C, VD runtime, CM 12

### CLEANUP and lifecycle

98. **A-098 · CLEANUP** · Fast-clearing effects: impact effects clear within ~1.5 s, nothing lingers past 2 s; craters and cracks clear fast. · Check: max lifetime of every FX instance after its spawn (debris, smoke, decals, cracks). · OP (2026-10-10), CR 6/D/G
99. **A-099 · CLEANUP** · Each effect has one start time and a cancellation token; cancel stops spawning, disconnects, cancels tweens, clears trails, removes post-effects, releases only state it owns; cleanup safe to call twice. · Check: grep FX/Director for token/ownership checks and idempotent cleanup. · VD runtime, CM 12, AD 10
100. **A-100 · CLEANUP** · HUD hidden during the cinematic and restored after. · Check: ScreenGui Enabled false at start, restored at end/cancel. · CR 3/B/G
101. **A-101 · CLEANUP** · End/skip/death/respawn/map change/missing assets restore the CURRENT character's camera subject and settings (no stale subject), release controls, hide cosmetic actors, stop scene audio, remove strands/lights/post-processing; no leftover collision, anchoring or forced pose. · Check: run normal end, repeat play and one interruption; inspect workspace for survivors after max lifetime. · CM 12/15, SP 14/acceptance, AD 10/12, VD
102. **A-102 · CLEANUP** · Pooled effects are fully reset (emitters, trail history, attachment transforms, colors, subscriptions, tweens); Debris is a fallback, not the timer. · Check: pool reset function covers these fields. · VD runtime
103. **A-103 · CLEANUP** · Quality tiers preserve causality: low tier still shows origin, direction, contact and end; cut decorative layers first. · Check: low-quality playback still shows contact. · VD performance, SP quality
104. **A-104 · CLEANUP** · Performance measured at the heaviest moment (overdraw, screen coverage, lights), with repeated start/cancel cycles checked for instance/memory growth. · Check: MicroProfiler capture and instance count before/after repeated plays. · VD performance, CM 14, SP quality, AD 12
105. **A-105 · CLEANUP** · Preload cutscene assets before the first frame; record failed asset IDs; use a validated fallback instead of a frozen character or empty set. · Check: PreloadAsync call and fallback path in Director. · SP scope, VD performance
106. **A-106 · CLEANUP** · Damage and combat validation stay server-authoritative; cosmetic actors and debris deal no damage; balance, cooldowns and other heroes untouched. · Check: no damage calls in client FX; diff limited to scoped modules. · CM 12, SP, VD runtime
107. **A-107 · CLEANUP** · Back up affected scripts (`ServerStorage.UltimateBackups/<Name>_preNNN`) before editing; never save/publish; preserve Theme089/Inked Steel UI. · Check: backup exists for each edited script. · RI, CM 12, RF

### Process gates (apply to every ANIM/VFX/CAMERA item above)

108. **A-108 · ANIM/VFX** · Reference receipt before authoring: exact local path/URL, creator, time range/frame, review mode (metadata/sampled/continuous/audio), observed feature, intended adaptation, limitation; a downloaded file is not a watched file. · Check: receipt present in the cutscene package/vault note. · RF, CLAUDE.md, VD "record a reference", VH
109. **A-109 · ANIM/VFX** · Build in stages: block rigid R6 masses -> planted support/steps -> speed -> effects; review body with effects off and diagnostic camera, then the composed shot. · Check: staged captures exist. · RF, CM 6/14, SP review
110. **A-110 · ANIM/VFX** · No completion claim from parser, numeric continuity check, QAUlt or self-score; motion claims need normal-speed motion review of the delivered candidate plus the known failing intervals; unverified stages reported as unverified. · Check: evidence list in the handoff names playback method and scope. · RF completion gate, CLAUDE.md, CM 14, SP review, AD 12
111. **A-111 · ANIM/VFX** · Inspect -> Fix -> Test -> Improve -> Report; fix root cause (competing writers, double root) rather than add smoothing; report as FIXED / IMPROVED / TESTED / FOUND / NEXT. · Check: report format. · AQ, CM 14/16, AD 12, SP
112. **A-112 · ANIM/VFX** · Every change recorded in the vault the same session (hero note + dated `99 Vault Administration/History/Timeline.md` line); unverified work goes to `99 Vault Administration/History/Open issues.md`. · Check: vault diff. · CLAUDE.md
113. **A-113 · ANIM/VFX** · The cinematic master prompt is flexible guidance: adapt shot order, pacing and effects per hero; do not give every hero the same charge-up, sky vortex, explosion and landing. · Check: compare beat structures across heroes for copy-paste. · OP (2026-10-11), CM, SP
114. **A-114 · ANIM/VFX** · Cutscenes are original per hero (e.g. GL must not be built off the Flash v250 cinematic). · Check: module diff between heroes. · OP (2026-10-16)

---

## Superseded rules (do NOT apply)

- **A-S01 · VFX** · "Effects must be geometry-built, physical (Blender meshes + Figma textures); no flat picture sprites as the body of an effect." **Superseded 2026-10-16** by A-030/A-031 (non-mesh where suitable; meshes for solid form). · OP (2026-10-10 visual style), OP "Cutscenes and ultimates" first bullet
- **A-S02 · VFX** · CR playbook: "flat textures are surface detail, never the body of an effect"; "Avoid flat picture sprites as the main body"; Owner-rule box "geometry-built ... no picture sprites as the body". **Superseded 2026-10-16** (same as A-S01). · CR 7/playbook/G
- **A-S03 · VFX** · Memory/Brief line "no static picture sprites" (Blender/CUTSCENE_BRIEF.md stale line). **Superseded 2026-10-16**; corrected per OP. · OP (2026-10-16 block)
- **A-S04 · CAMERA** · "Spline/tween easing: Quad/Quint, never Linear"; "Avoid linear easing". **Superseded** by A-063 (linear for constant-speed moves; don't ease every segment). · CR B/G vs CM 5 and "Relationship to older notes"
- **A-S05 · CAMERA** · "Don't hold one shot longer than 1.5 s unless the camera is moving" / every shot must move. **Superseded** by CM (deliberate holds allowed; no compulsory orbit/cut every second). · CR A vs CM 2/"older notes"
- **A-S06 · LIGHT** · "Saturation = -1 world, red comes from Neon" as a selective-color recipe. **Superseded**: global ColorCorrection also desaturates Neon (A-096). · CR 1/C vs CM 9
- **A-S07 · TIMING** · Shot-list template of 6-9 s real time and 30 s (25-32 s) default length. **Superseded 2026-10-16** by ~40 s per new cutscene (A-078). · CR A, CM 1, SP (32 s)
- **A-S08 · TIMING** · Optional slow-mo on impact (AdjustSpeed 0.25-0.4) and SP's ~half-speed slow-motion passage 18.0-21.1 s. **Superseded** by owner 2026-10-11/13/16: little slow-mo, hit-stops instead, never slow the final punch (A-082). · CR B/7, SP 9
- **A-S09 · TIMING** · Earlier "slow it down" direction for Batman G. **Superseded 2026-10-13** (fast, punchy). · OP
- **A-S10 · LIGHT** · Impact-frame strobe of long white-outs (Sukuna 0.25 s exposure ramp, Asta 1 s white-out, Marumi long whiteout). Reference features only; **overridden by owner rule** no white-out > 0.1 s (A-091). · CR 1/2, VH 23
- **A-S11 · TIMING** · GL finale = battery power-up (v251) -> giant titan (v253) -> construct dragon. **Superseded in order on 2026-10-16**; latest: the Mogo blast is the ending, much larger, angled, longer (A-089). · OP
- **A-S12 · VFX** · 2026-10-10 dash rule "no avatar copies / generic afterimage rejected" applies to Q dashes, not cutscene speedster clones; not a cutscene rule. Listed for clarity. · OP
- **A-S13 · VFX** · Highlight limit "31 simultaneous". **Superseded** by documented 255 client slots. · VD hit flashes

---

## Files read (in full)

- SmashBrain/03 VFX/Production Guides/VFX deep dive.md
- SmashBrain/02 R6 Animation/Production Guides/Animation deep dive.md
- SmashBrain/02 R6 Animation/Production Guides/Animation quality workflow.md
- SmashBrain/14 Studio Production/Workflows/Reference-first creation and visual acceptance.md
- SmashBrain/01 Cutscenes/Production Guides/Cinematic master prompt.md
- SmashBrain/01 Cutscenes/Production Guides/Spider-Man cutscene prompt.md
- SmashBrain/99 Vault Administration/Rules/Owner preferences.md
- SmashBrain/99 Vault Administration/Rules/INDEX.md (only other note in 99 Vault Administration/Rules/)
- SmashBrain/91 Shared References/Reference Collections/Cutscene and VFX references.md
- SmashBrain/91 Shared References/Reference Collections/VFX and cinematic research library.md
- SmashBrain/91 Shared References/Reference Collections/VFX and animation deep dive index.md
- SmashBrain/91 Shared References/Reference Collections/VFX and animation tutorial catalog.md (linked from deep dive index)
- SmashBrain/91 Shared References/Reference Collections/DC cinematic prompt package.md (linked from deep dive index)
- SmashBrain/91 Shared References/Reference Collections/VFX visual reference hunt.md
- SmashBrain/91 Shared References/Reference Collections/Wydkendrixk cinematic reference.md
- SmashBrain/91 Shared References/Reference Collections/INDEX.md and SmashBrain/91 Shared References/Reference Collections/Owner screenshots.md (checked; image lists only, no rules)
- Also project CLAUDE.md (instructions in context).

Grep of `References/*.md` for vfx|animation|cutscene|cinematic found no other top-level notes. Not in this slice, but linked as mandatory by RF and AQ, so another slice must cover them: `90 Research Archive/Campaigns/R6 Animation and Non-mesh VFX 2026-10-17/INDEX.md` and its `Prompts/Claude R6 animation production directive.md`; `03 VFX/Non-mesh Production/` (production brief, Expansion 02 failure-driven protocol); `14 Studio Production/Workflows/Required tools per job.md`; `Blender/CUTSCENE_BRIEF.md`. No media files were viewed for this distillation.
