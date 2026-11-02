# Rules B: Knowledge slice (VFX production, Animation and rigging, Cinematography, Concepts, Topics, Agent profiles)

Audit date: 2026-10-17. Source vault: `SmashBrain/` (paths below are relative to it). Read-only distillation; no vault, Studio or Blender edits.

Path shorthand: `VFX/` = `03 VFX/Development Studies/VFX production/`, `ANIM/` = `02 R6 Animation/Development Studies/Animation and rigging/`, `CINE/` = `01 Cutscenes/Development Studies/Cinematography/`, `CON/` = `14 Studio Production/Knowledge/Concepts/`, `AG/` = `14 Studio Production/Agents/`, `PREF` = `99 Vault Administration/Rules/Owner preferences.md` (cited only to resolve supersession).

## Supersession notes (newer dated owner lines win)

- **S1. Geometry-only / no-sprites is SUPERSEDED.** The undated PREF line "Effects must be geometry-built ... No flat picture sprites" (and the auto-memory "VFX taste" note) is overridden by PREF 2026-10-16: use non-mesh world-space particles, beams, trails and flipbooks deliberately; meshes for solid constructs and required silhouettes. Echoed in `VFX/INDEX.md` and all three agent profiles ("obsolete blanket no-sprites direction"). Rule B-031 applies the current version.
- **S2. "Slow it down" for Batman G is SUPERSEDED** by PREF 2026-10-13 (fast, punchy, short beats and hit-stops, not slow motion).
- **S3. "No dead holds" (2026-10-11) vs "hold key poses" (2026-10-16) are reconciled, not contradictory:** brief readable holds on key poses, anticipation and settle are required; long dead holds and slow motion filler are not (B-005, B-006).
- **S4. Heavy runtime smoothing is rejected** (PREF 2026-10-11 Spider197: 8-pass smoothing dulled snap). This is the same stance as `ANIM/Preserving snap...` and `CINE/Sampling camera motion...` (B-008, B-009).
- All Knowledge notes in this slice are dated 2026-10-15 (`status: researched-guidance`, `implementation: false`). Where a 2026-10-16/17 owner line or agent-profile addendum is stricter, the stricter newer line is used.

## Rules

### TIMING

1. **id: B-001** | **category:** TIMING
   - **Rule:** Every effect burst, sound and camera beat that belongs to a contact or release is triggered from a named marker/cue tied to the pose (e.g. `PalmContact`, `EnergyRelease`), never from a hard-coded delay copied from an older clip version.
   - **Check:** In module code, grep for `task.wait(`/`delay(` numbers that precede `:Emit(` or VFX spawns; each should be replaced by `GetMarkerReachedSignal` or a cue table keyed by name. In cutscene data, each VFX entry must reference a cue name that exists in the clip.
   - **Source:** `ANIM/Animation markers as semantic production cues.md`; `ANIM/Retiming an action without moving its meaning.md`; `VFX/Burst timing that survives variable playback speed.md`

2. **id: B-002** | **category:** TIMING
   - **Rule:** When a clip is retimed, every dependent effect, camera move and sound is re-checked so the largest burst lands on the visible release/contact pose (zero visible lag at normal speed).
   - **Check:** Step the Studio frame at the contact cue time: the fist/weapon must be at full extension on the same frame the burst first appears. Log cue time vs first visible burst vs last visible residue.
   - **Source:** `VFX/Burst timing that survives variable playback speed.md`; `ANIM/Retiming an action without moving its meaning.md`; `ANIM/Reducing animation keys by contact error.md`

3. **id: B-003** | **category:** TIMING
   - **Rule:** Impact bursts use explicit `ParticleEmitter:Emit(n)` with a defined envelope (burst / sustain / tail), not an emitter left `Enabled` for an approximate time.
   - **Check:** grep module code for `.Enabled = true` followed by a wait then `false` on impact emitters; flag them. Repeat activation 5x and confirm density does not accumulate.
   - **Source:** `VFX/Burst timing that survives variable playback speed.md`

4. **id: B-004** | **category:** TIMING
   - **Rule:** Retimes are phase-specific: anticipation, strike, contact emphasis and recovery are timed separately in a time-based beat sheet; uniform `AdjustSpeed` across a whole action is not accepted as a fix.
   - **Check:** Cutscene data has per-phase durations (seconds); a lone `track:AdjustSpeed(x)` on a full action without a beat sheet is a defect.
   - **Source:** `ANIM/Retiming an action without moving its meaning.md`; `CON/Anticipation within responsive combat.md`

5. **id: B-005** | **category:** TIMING
   - **Rule:** Every shot in a cutscene has a stated piece of new information (intent, power mechanism, contact, outcome); a shot that repeats information already shown (e.g. a second charge-up) is cut.
   - **Check:** Cutscene shot list has a `purpose`/info field per shot; reviewer can describe the action after one silent viewing. Two adjacent shots with the same purpose = defect.
   - **Source:** `CINE/Shot timing driven by information rather than duration.md`; `CON/Shot purpose and spatial continuity.md`; `CINE/A cinematic validation pass organized by shot intent.md`

6. **id: B-006** | **category:** TIMING
   - **Rule:** Fast pacing comes from selecting meaningful frames and short beats with hit-stops, not slow motion fill or long holds; contact is held long enough to read (brief key-pose hold), never crammed.
   - **Check:** Scan cutscene data for slow-motion time scales or holds over ~0.5 s outside a deliberate settle/close-up; also flag contacts with no readable hold frame.
   - **Source:** `CINE/Shot timing driven by information rather than duration.md`; `CINE/Matching action across cuts without hiding the hit.md` (with PREF 2026-10-13 and 2026-10-16, see S2/S3)

7. **id: B-007** | **category:** TIMING
   - **Rule:** Anticipation starts promptly and points in the true attack direction; weight is added by pose contrast and body-first overlap, not by lengthening every windup.
   - **Check:** Step frames: the first 1-3 frames after the cue show a shoulder/stance change toward the target; the windup direction vector matches the strike direction.
   - **Source:** `CON/Anticipation within responsive combat.md`; `CON/Weapon arcs and motion spacing.md`

8. **id: B-008** | **category:** TIMING
   - **Rule:** Strike spacing keeps deliberate high acceleration; smoothing may only be applied to a narrow jitter interval after marking extrema (first intent, peak extension, reversal, settle).
   - **Check:** Compare source vs candidate curves: peak-extension time must not move later; no extra ease-in frames before contact; no ringing after reversals. Runtime code must not run multi-pass smoothing or low per-frame rate limits on authored keyframes.
   - **Source:** `ANIM/Preserving snap when smoothing noisy motion.md` (with PREF 2026-10-11, see S4)

9. **id: B-009** | **category:** TIMING
   - **Rule:** Camera, animation and effects evaluate from one shared sequence clock (elapsed seconds), sampling the authored curve at current time instead of advancing one key per rendered frame or accumulating deltas.
   - **Check:** In module code, camera update reads `t = os.clock()-start` (or a shared clock) and samples `curve(t)`; flag `index += 1` per `RenderStepped` or `cf = cf * delta` accumulation. Test at throttled FPS: final shot must arrive on its beat.
   - **Source:** `CINE/Sampling camera motion from time instead of frame count.md`; `ANIM/Retiming an action without moving its meaning.md`

10. **id: B-010** | **category:** TIMING
    - **Rule:** Hard cuts are explicit discrete events in camera data and are never interpolated across.
    - **Check:** Cutscene camera data marks cut keys (`cut=true` or separate shot entries); no tween runs between two shots' CFrames. Step the cut frame in Studio: no in-between frame flying through the arena.
    - **Source:** `CINE/Sampling camera motion from time instead of frame count.md`

11. **id: B-011** | **category:** TIMING
    - **Rule:** Effect phases (preparation, release, contact, dissipation) are staggered so they do not all peak at maximum intensity at once; only meaningful releases get the brief brightest accent.
    - **Check:** Plot per-layer intensity/transparency over time from module data; only one layer at peak at the contact frame; the frame after release shows decay.
    - **Source:** `CON/Effect phases and primary shapes.md`; `VFX/Concurrent effects and palette collision.md`

12. **id: B-012** | **category:** TIMING
    - **Rule:** Secondary motion (cape, hair, strap, loose prop) has an explicit settling deadline before the next readable pose and never overshoots through the body or covers the face/opponent.
    - **Check:** Step through direction changes and the final close-up: cape not in front of face, not through chest; residual motion does not reset abruptly on replay.
    - **Source:** `ANIM/Secondary motion with an explicit settling deadline.md`

### ANIM

13. **id: B-013** | **category:** ANIM
    - **Rule:** Each action has a contact ledger listing which foot/hand/prop supports the body and the exact start/end time of each support; the pelvis never travels past the support foot without a step.
    - **Check:** Cutscene data or authoring notes contain the ledger; in Studio side/three-quarter view with ground markers, the supporting foot reference (heel corner) stays fixed in world space over its interval.
    - **Source:** `ANIM/A contact ledger for changing support.md`; `CON/Support contacts and root motion.md`; `AG/Animation and Rigging Specialist.md`

14. **id: B-014** | **category:** ANIM
    - **Rule:** Planted feet never slide: during a support interval the foot's world position drifts by no more than a small measured tolerance, and turns use a visible pivot or a repositioning step.
    - **Check:** Sample foot part world CFrame each frame during planted intervals in Studio (or Blender bake); report max drift. Flag any interval with drift and no step.
    - **Source:** `CON/Support contacts and root motion.md`; `ANIM/A contact ledger for changing support.md` (with PREF 2026-10-16 "planted feet that never slide")

15. **id: B-015** | **category:** ANIM
    - **Rule:** Exactly one system owns travel per action (root displacement in the clip OR scripted CFrame/tween OR a defined split), recorded in a travel sheet pairing time with root and support-foot position.
    - **Check:** In module code, an actor moved by both a root-motion clip and a tween/`PivotTo` at the same time = double travel defect. Root starts moving only when the push-off pose occurs.
    - **Source:** `ANIM/Separating body motion from travel distance.md`; `CON/Support contacts and root motion.md`

16. **id: B-016** | **category:** ANIM
    - **Rule:** Slide/skate is diagnosed by stage (source animation, export, blending, controller/scripted movement) before any fix; fixes target that stage only.
    - **Check:** Review record names the stage where drift first appears (source vs baked vs imported vs runtime capture).
    - **Source:** `CON/Support contacts and root motion.md`; `AG/Animation and Rigging Specialist.md`

17. **id: B-017** | **category:** ANIM
    - **Rule:** A weapon/prop has one motion owner at every beat (held, second hand joins, release, thrown, caught, holstered), and at each handoff the prop occupies the same world position AND orientation on both sides of the transition.
    - **Check:** Step the frame before/at/after each handoff in Studio: no positional or rotational snap of the prop; the releasing hand does not keep dragging it.
    - **Source:** `ANIM/Prop release and handoff without a jump.md`; `CON/Hand and weapon ownership.md`

18. **id: B-018** | **category:** ANIM
    - **Rule:** Two-actor contact is authored around one shared staging origin with explicit offsets, so hand-to-body contacts stay on the receiver when the receiver moves or turns.
    - **Check:** Cutscene data positions both actors relative to one anchor CFrame; at sustained contact frames the attacker's hand is within tolerance of the receiver's contact point; receiver feet do not slide to satisfy the hand.
    - **Source:** `ANIM/Two-actor contact as a shared spatial solve.md`; `ANIM/Scale variants without stretching contact logic.md`

19. **id: B-019** | **category:** ANIM
    - **Rule:** Different hero proportions are validated per variant: no fist through a head, no hovering feet, no reach mismatch hidden by moving the opponent.
    - **Check:** For each hero pairing used, inspect contact frames in Studio at the same camera scale; feet on ground, contacts touching surfaces not penetrating.
    - **Source:** `ANIM/Scale variants without stretching contact logic.md`

20. **id: B-020** | **category:** ANIM
    - **Rule:** Spins preserve their intended turn count and direction; no shortest-path flip or long-way recovery turn, and the rotation is about the intended center.
    - **Check:** Sample root/torso yaw each frame across spins: cumulative angle matches intent; no single-frame yaw jump above ~90 deg; root path does not orbit an unintended point.
    - **Source:** `ANIM/Rotation continuity through turns and spins.md`

21. **id: B-021** | **category:** ANIM
    - **Rule:** Elbows and knees never flip bend direction near full extension.
    - **Check:** Step reach frames in the intended camera and orthographic side/front: elbow stays on one side of its bend plane through the whole reach and in the baked export.
    - **Source:** `ANIM/Preventing elbow and knee pole flips.md`

22. **id: B-022** | **category:** ANIM
    - **Rule:** Blends between an action and locomotion/idle preserve the contact pose (full extension reached before fade-out starts), avoid hovering feet from long crossfades and avoid snaps from too-short ones; upper-body actions key no hip/leg joints.
    - **Check:** In code, `track:Play(fade)`/`Stop(fade)` values reviewed per handoff; fade-out starts after the contact marker. Inspect transitions moving forward, sideways and stationary.
    - **Source:** `ANIM/Blend windows that preserve contact poses.md`

23. **id: B-023** | **category:** ANIM
    - **Rule:** Loops match not only first/last pose but also velocity and direction at the seam, with no duplicated markers at the seam.
    - **Check:** Play 10+ cycles; mark every perceived hitch; compare incoming vs outgoing velocity at the seam keys.
    - **Source:** `ANIM/Loop boundaries beyond matching the first pose.md`

24. **id: B-024** | **category:** ANIM
    - **Rule:** Approved locomotion (Loco190, speedster idles/runs) is never replaced or edited as a side effect of cutscene or attack work.
    - **Check:** Diff locomotion AnimationIds/clips before and after; any change requires an explicit owner request.
    - **Source:** `ANIM/A contact ledger for changing support.md`; `ANIM/Blend windows that preserve contact poses.md`; `ANIM/Loop boundaries beyond matching the first pose.md`; `ANIM/INDEX.md`

25. **id: B-025** | **category:** ANIM
    - **Rule:** Weapon head/tip, each grip and the pelvis are tracked as separate paths; spacing (speed change) is judged separately from path smoothness, and the tip never passes through floor or body between key poses.
    - **Check:** Overlay sampled tip positions in Blender or Studio; check accelerate/contact/settle intervals for penetration and even spacing (even spacing = weightless).
    - **Source:** `CON/Weapon arcs and motion spacing.md`; `CON/Hand and weapon ownership.md`

26. **id: B-026** | **category:** ANIM
    - **Rule:** Key strike direction changes must read in screen space for the shot used; if a tip travels straight at the lens, adjust camera first, and label any pose cheat as shot-specific.
    - **Check:** For each contact shot, project tip positions to the camera; visible screen travel near contact must be non-trivial.
    - **Source:** `ANIM/Comparing world arcs with camera-space arcs.md`

27. **id: B-027** | **category:** ANIM
    - **Rule:** Each hero's action expresses its identity (attitude, source of force, characteristic anticipation and aftermath) and the chosen character version; heroes do not share one generic reveal-charge-attack-pose structure or the same tinted expanding ball.
    - **Check:** Grayscale combat-distance capture with names hidden still communicates fighter type; cutscene structures differ between heroes.
    - **Source:** `CON/Signature motion and power shape.md`; `CON/Character identity and version boundaries.md`; `CINE/Shot timing driven by information rather than duration.md`

28. **id: B-028** | **category:** ANIM
    - **Rule:** R6 work respects rigid-block limits (no bends the rig cannot show), and twitches are diagnosed at their stage (source, export, runtime conflict) before adding smoothing or keys.
    - **Check:** Review record states the stage of each twitch; no fix consists only of extra keys/smoothing without a diagnosis.
    - **Source:** `AG/Animation and Rigging Specialist.md` (r6-reference-first 2026-10-17 block)

### VFX

29. **id: B-029** | **category:** VFX
    - **Rule:** Each effect has a layer ledger where every layer has one job (threat shape, source-target connection, contact, energy body, residue, ornament), an anchor, start/end condition and cancellation owner; no two layers carry the same message.
    - **Check:** Module or cutscene data lists layers with role fields; hide optional layers one at a time in Studio and the action still reads origin, travel and finish.
    - **Source:** `VFX/Assigning one visual responsibility to each effect layer.md`; `AG/VFX Production Specialist.md`

30. **id: B-030** | **category:** VFX
    - **Rule:** Each effect has one primary shape matching its meaning (leading wedge = directional strike, expanding ring = outward event, shell = boundary); secondary sparks/smoke/trails are added only after the primary shape reads at combat distance.
    - **Check:** Frame at peak: the primary shape is identifiable alone; grayscale still distinguishes it from other heroes' effect families.
    - **Source:** `CON/Effect phases and primary shapes.md`; `VFX/Concurrent effects and palette collision.md`

31. **id: B-031** | **category:** VFX
    - **Rule (current, see S1):** Representation is chosen per visual job: world-space particles/flipbooks for accents, dust, motes; Beams for connected power paths; Trails for movement history; meshes for constructs the camera travels around or solid silhouettes. Non-mesh is the default where it suits.
    - **Check:** Layer ledger records carrier, space (world/local) and phase per layer; a cutscene built only from meshes where beams/particles fit, or flat screen stickers without depth, is flagged.
    - **Source:** `CON/Choosing sprites beams trails or meshes.md`; `VFX/INDEX.md`; `AG/VFX Production Specialist.md`

32. **id: B-032** | **category:** VFX
    - **Rule:** Each emitter's space is chosen on purpose: body-following layers (aura) use `LockedToPart`/attachment to the hero; expelled dust and impacts stay in world space where the contact happened; inherited velocity is set deliberately.
    - **Check:** Inspect `LockedToPart` and `VelocityInheritance` per emitter; freeze the hero after release in Studio and confirm remaining particles make sense; dust must not drag along with a dash.
    - **Source:** `VFX/Emission space and inherited motion on moving heroes.md`

33. **id: B-033** | **category:** VFX
    - **Rule:** Beams originate at a recorded emission axis on the hand/device and terminate at a defined target anchor; tangents/CurveSize are set so the beam does not kink or flip when the source rotates; the core path stays stable while optional arcs vary around it.
    - **Check:** Inspect Attachment0/1 parents and CurveSize0/1; rotate source through its range and shorten beam near contact in Studio; no sudden kink; start cap does not cut through the hand.
    - **Source:** `VFX/Beam tangents and moving endpoint stability.md`; `CON/Beam endpoints and power paths.md`

34. **id: B-034** | **category:** VFX
    - **Rule:** Beam texture flow direction and scale stay coherent across lengths (no giant stretched blobs at long range, no frozen look when the target retreats, no seam cycling through the focal point).
    - **Check:** Inspect `TextureMode`, `TextureLength`, `TextureSpeed`; capture at short/medium/long spans with an asymmetric test texture.
    - **Source:** `VFX/Beam texture motion across changing lengths.md`

35. **id: B-035** | **category:** VFX
    - **Rule:** Trail attachments span the actual striking edge (weapon edge or intended ribbon) so the ribbon neither turns edge-on at contact nor cuts through the torso, and the ribbon envelope does not imply a wider sweep than the weapon tip.
    - **Check:** Show attachment markers; step the contact frame from the gameplay and a rotating view; ribbon visible and on the correct side.
    - **Source:** `VFX/Trail attachment frames and ribbon twisting.md`

36. **id: B-036** | **category:** VFX
    - **Rule:** Smoke has an occlusion envelope: it may frame the hit but must thin or open around the contact so the target's torso, hands and direction are readable again quickly; dense smoke between camera and target is avoided.
    - **Check:** In Studio frames after the hit, measure how long the target silhouette is hidden; check from the cutscene camera and a low gameplay camera.
    - **Source:** `VFX/Smoke occlusion envelopes around the contact point.md`; `AG/VFX Production Specialist.md`

37. **id: B-037** | **category:** VFX
    - **Rule:** Effect screen occupancy at the release peak leaves opponent position, attack direction and danger area visible; no layer blocks the screen.
    - **Check:** Freeze the peak frame at the actual camera distance and annotate which body landmarks remain visible; state image size and method if a coverage percentage is quoted.
    - **Source:** `CON/Screen occupancy and combat readability.md`; `CON/Effect phases and primary shapes.md`

38. **id: B-038** | **category:** VFX
    - **Rule:** Concurrent effects stay distinguishable by structure (direction, contour, rhythm) even when colours are similar; stacked additive layers must not merge into one white patch at contact.
    - **Check:** Composite pair test and crowded exchange in Studio; grayscale frame still shows separate origins/endings.
    - **Source:** `VFX/Concurrent effects and palette collision.md`

39. **id: B-039** | **category:** VFX
    - **Rule:** Mesh effects have real thickness for every angle they are seen from (back and grazing views), smooth contours with no facets or open seams, and luminous/texture detail kept separate from silhouette.
    - **Check:** Inspect mesh FX from front, back and grazing angles at cinematic scale with glow reduced; no faceting, no hollow back, no seam.
    - **Source:** `VFX/Mesh effect thickness and material responsibility.md`

40. **id: B-040** | **category:** VFX
    - **Rule:** Flipbook atlases have gutters (no edge bleed), a consistent visual center across frames, an empty/soft first and last frame, and are reviewed at small sizes on dark and bright backgrounds.
    - **Check:** Open atlas: padding around each cell; first/last cells near-transparent; play small on screen in Gotham-dark and Metropolis-bright contexts for seams.
    - **Source:** `VFX/Flipbook gutters and frame-edge contamination.md`; `CON/Choosing sprites beams trails or meshes.md`

41. **id: B-041** | **category:** VFX
    - **Rule:** Sprite/flipbook source images are designed in grayscale first, keep negative space, and avoid visible repetition (no flower patterns from identical smoke sprites).
    - **Check:** View texture alpha/grayscale; peak frame shows varied silhouettes rather than radial copies.
    - **Source:** `CON/Choosing sprites beams trails or meshes.md`

42. **id: B-042** | **category:** VFX
    - **Rule:** Ground rings/cracks are placed from raycast hit position and normal (center and perimeter for large rings), never assumed flat; ambiguous ground falls back to a smaller local contact effect; cracks and craters clear quickly.
    - **Check:** In code, ground FX use `workspace:Raycast` normal for orientation; large rings sample perimeter. Studio frame: no ring half buried in a slope or perched on an awning; crack lifetime short.
    - **Source:** `VFX/Ground effects on slopes and broken surfaces.md`; `VFX/Smoke occlusion envelopes around the contact point.md`

43. **id: B-043** | **category:** VFX
    - **Rule:** Visible aftermath/residue never looks like an active threat: lingering smoke or rings must not imply continued damage, and a halo must not suggest a larger damaging area than gameplay.
    - **Check:** Frames after the active window: residue fades and does not re-expand; decorative halo radius vs actual hit radius compared.
    - **Source:** `VFX/Assigning one visual responsibility to each effect layer.md`; `CON/Effect phases and primary shapes.md`; `CON/Startup threat and recovery as promises.md`

44. **id: B-044** | **category:** VFX
    - **Rule:** Effects never invent outcomes or control: a VFX/cinematic stand-in cannot apply damage, stun or knockdown; only G may stun or knock down.
    - **Check:** grep cutscene and VFX modules for damage/stun/`PlatformStand`/ragdoll calls outside the authoritative G path.
    - **Source:** `CON/Confirmed outcomes and visual feedback.md`; `CON/Startup threat and recovery as promises.md`; `ANIM/Two-actor contact as a shared spatial solve.md`; `CINE/Cinematic interruption with a useful fallback shot.md`

45. **id: B-045** | **category:** VFX
    - **Rule:** Lower quality tiers and flipbook fallbacks keep origin, direction, active phase, ending and footprint with the same timing; embellishment is removed first, never the core cue.
    - **Check:** Compare rich vs reduced captures at identical timing from the target view; core shape present in both; no empty frame at release.
    - **Source:** `VFX/Quality tiers that preserve phase and threat meaning.md`; `VFX/Flipbook fallback that preserves the effect message.md`; `CON/Performance budgets from repeatable scenes.md`

46. **id: B-046** | **category:** VFX
    - **Rule:** First use of an effect is acceptable without a warm cache: essential assets are preloaded or the fallback uses already-available assets, and a late-loading asset cannot spawn after the action ended.
    - **Check:** Code preloads cutscene textures/meshes (`ContentProvider:PreloadAsync`) before start; first-run vs repeat-run capture both show the burst.
    - **Source:** `VFX/Asset readiness and honest visual fallbacks.md`

### LIGHT

47. **id: B-047** | **category:** LIGHT
    - **Rule:** Effects keep their element colour and readable core in both dark (Gotham) and bright (Metropolis) lighting without blinding white bloom; peak frames must not turn red/purple energy into a white mass.
    - **Check:** Capture peak, midlife and tail in both lighting contexts; check `LightEmission`, `Brightness`, `LightInfluence` and Bloom settings; no blown-out white core.
    - **Source:** `VFX/Lighting responses for Gotham and Metropolis effects.md`; `CINE/Local post-processing without leaking into gameplay.md`

48. **id: B-048** | **category:** LIGHT
    - **Rule:** Cinematic grading/post (tint, desaturation, bloom, DoF) has an owner and lifetime, lives in the camera/local scope, and is removed on completion or interruption, restoring the current (not stale) context.
    - **Check:** Code parents cutscene post effects under `Camera` or tags them; cleanup removes only its own instances; after interrupt, Lighting children match baseline.
    - **Source:** `CINE/Local post-processing without leaking into gameplay.md`; `CINE/Depth of field that supports the action hierarchy.md`

49. **id: B-049** | **category:** LIGHT
    - **Rule:** Depth of field only supports already-readable staging: focus is on the beat's subject (eyes, hands, contact), transitions are motivated, and no focus hunting.
    - **Check:** Frame review: at contact both fist and receiver are inside focus range; compare against a sharp baseline.
    - **Source:** `CINE/Depth of field that supports the action hierarchy.md`

### CAMERA

50. **id: B-050** | **category:** CAMERA
    - **Rule:** Screen direction is consistent through an attack exchange; any axis crossing is shown on camera or followed by a re-establishing view.
    - **Check:** Overhead diagram or per-shot left/right labels in cutscene data; pause at every cut and confirm attacker/receiver sides.
    - **Source:** `CINE/Screen direction continuity through an attack exchange.md`; `CON/Shot purpose and spatial continuity.md`; `AG/Cinematography Specialist.md`

51. **id: B-051** | **category:** CAMERA
    - **Rule:** Cuts around a hit neither repeat the strike extension (double hit) nor skip both approach and contact; the receiver never reacts before the strike is seen committing.
    - **Check:** Step frames across each cut near contact: incoming shot continues from the outgoing phase.
    - **Source:** `CINE/Matching action across cuts without hiding the hit.md`

52. **id: B-052** | **category:** CAMERA
    - **Rule:** No white flash, bloom or large effect is used to hide ambiguous geography or a missing contact; the sequence must read with the flash removed.
    - **Check:** Review the contact with flash/VFX disabled; contact and direction still clear.
    - **Source:** `CINE/Matching action across cuts without hiding the hit.md`; `ANIM/Comparing world arcs with camera-space arcs.md`; `ANIM/Preventing elbow and knee pole flips.md`

53. **id: B-053** | **category:** CAMERA
    - **Rule:** Close-ups aim at a shot-specific target (eyes, chest, fist, between actors), not the root, with deliberate headroom and lead room; no forehead cropping from a bobbing root.
    - **Check:** Camera data `lookAt` targets per shot are not `HumanoidRootPart` for close-ups; Studio frames show face bounds inside frame.
    - **Source:** `CINE/Eyeline targets and headroom during moving close-ups.md`

54. **id: B-054** | **category:** CAMERA
    - **Rule:** Critical face, contact and travel direction stay inside an action-safe region accounting for letterbox bars and subtitle area at supported aspect ratios.
    - **Check:** Capture key moments at 16:9 and a narrow mobile ratio with letterbox and subtitles on; striking hand and face visible in all.
    - **Source:** `CINE/Action-safe framing across viewport shapes.md`; `AG/Cinematography Specialist.md`

55. **id: B-055** | **category:** CAMERA
    - **Rule:** Camera paths have swept clearance: no frame edge, near plane or corridor intersects walls, pillars, awnings, capes, limbs or props during the move.
    - **Check:** Sample path densely near turns with multiple edge rays; Studio playback at normal speed shows no geometry clipping; close-ups show no near-plane slice of accessories.
    - **Source:** `CINE/Camera clearance as a swept volume problem.md`; `CINE/Near-plane clipping in costume and weapon close-ups.md`; `CON/Shot purpose and spatial continuity.md`

56. **id: B-056** | **category:** CAMERA
    - **Rule:** Overhead orbits have no unintended roll or flip; position, aim and roll are authored separately.
    - **Check:** Sample camera up-vector each frame through the highest point; no sign flip or sudden roll.
    - **Source:** `CINE/Avoiding unintended roll in overhead camera paths.md`

57. **id: B-057** | **category:** CAMERA
    - **Rule:** Dolly vs FOV change is chosen per beat; position and FOV curves are stored separately, and wide close lenses must not distort hero proportions.
    - **Check:** Camera data has separate `CFrame` and `FieldOfView` keys; compare hero proportions at closest approach.
    - **Source:** `CINE/Choosing a dolly move or a field-of-view change.md`

58. **id: B-058** | **category:** CAMERA
    - **Rule:** Blender cameras transfer as field of view computed from focal length, sensor size, sensor fit and aspect (FOV = 2 atan(sensor/(2f))), converted to Roblox's vertical FOV, including animated lens curves.
    - **Check:** Exporter/cutscene data stores the conversion inputs; landmark positions match between Blender render and Studio frame at the same camera transform.
    - **Source:** `CINE/Matching Blender lenses to Roblox field of view.md`; `AG/Cinematography Specialist.md`

59. **id: B-059** | **category:** CAMERA
    - **Rule:** Large-scale shots keep a stable reference anchor (hero silhouette, horizon, architecture) and one directional cue across scale transitions; wide reveals keep the hero visible.
    - **Check:** Frame review of each scale shift: an anchor of known size is on screen.
    - **Source:** `CINE/Selling large scale with stable spatial anchors.md`

60. **id: B-060** | **category:** CAMERA
    - **Rule:** Attacker and defender positions are established before the most complex move; camera moves are blocked while body motion is simple, and a full orbit is used only if it reveals something.
    - **Check:** First shots of each exchange show both actors and their relation; shot list notes the purpose of every orbit.
    - **Source:** `CON/Shot purpose and spatial continuity.md`

### CLEANUP

61. **id: B-061** | **category:** CLEANUP
    - **Rule:** The cinematic owns the camera through an explicit lease (acquire, update, release) with a generation token; stale cleanup cannot overwrite a newer owner, and release restores normal RMB camera to the current character.
    - **Check:** Code: cutscene stores prior `CameraType`/`CameraSubject`, holds a token, checks token before writing/restoring; after completion and after cancel, `CameraType == Custom` and subject is the current Humanoid.
    - **Source:** `CINE/Camera ownership as a temporary lease.md`; `CON/Camera ownership and safe return.md`; `AG/Cinematography Specialist.md`

62. **id: B-062** | **category:** CLEANUP
    - **Rule:** Every temporary object (particles, beams, lights, sounds, props, stand-in actors, camera callbacks, post effects, letterbox/subtitles) has an owner and is removed on normal end, cancel, target loss, respawn and repeated activation, without removing a newer activation's objects.
    - **Check:** Count descendants in a cutscene folder before and after 5 runs including interrupts; zero residue; cleanup keyed by instance/generation, not by shared name.
    - **Source:** `CON/Temporary objects and interruption cleanup.md`; `VFX/Reusable effect objects need a complete reset contract.md`

63. **id: B-063** | **category:** CLEANUP
    - **Rule:** Interruption has a useful fallback: a short safe shot or immediate return, no long black screen, no invented victory pose, and input/letterbox/subtitles/post restored.
    - **Check:** Remove target before acquisition, during travel, at contact and during return; record final camera, input and UI state each time.
    - **Source:** `CINE/Cinematic interruption with a useful fallback shot.md`; `CON/Camera ownership and safe return.md`

64. **id: B-064** | **category:** CLEANUP
    - **Rule:** Distant or sky stages are verified present on the viewing client before the camera lease is taken; otherwise the fallback runs (no empty skyline or voids).
    - **Check:** Code checks required models/parts exist (and streamed in) before starting; test from several arena positions on first load.
    - **Source:** `CINE/Distant cinematic staging and streamed content.md`; `CON/Camera ownership and safe return.md`

65. **id: B-065** | **category:** CLEANUP
    - **Rule:** Trails have a discontinuity policy: history is cleared (`Trail:Clear()`) on teleport, respawn or cinematic relocation so no ribbon bridges unrelated locations, while intended final arcs are kept.
    - **Check:** grep for `PivotTo`/CFrame jumps of trail-bearing parts; a `Clear()` (or disable/re-enable with cleared history) must precede emission at the new location. Studio frame after relocation: no long streak.
    - **Source:** `VFX/Clearing trail history at discontinuous movement.md`; `VFX/Emission space and inherited motion on moving heroes.md`; `AG/VFX Production Specialist.md`

66. **id: B-066** | **category:** CLEANUP
    - **Rule:** Pooled/reused effect objects fully reset attachments, transforms, colour overrides, scale, enabled states, trails, particles, texture offsets and pending callbacks; old delayed callbacks are rejected by a generation id.
    - **Check:** Alternate owners (red hero then blue hero) and cancel mid-phase, then reuse; compare against a fresh instance.
    - **Source:** `VFX/Reusable effect objects need a complete reset contract.md`

67. **id: B-067** | **category:** CLEANUP
    - **Rule:** Beam endpoints have defined owners and removal events; target loss or cancel removes the beam rather than leaving an orphaned connection.
    - **Check:** Remove target mid-beam in Studio; beam disappears or retargets per the brief; no beam to a nil/old attachment.
    - **Source:** `CON/Beam endpoints and power paths.md`; `VFX/Beam tangents and moving endpoint stability.md`

68. **id: B-068** | **category:** CLEANUP
    - **Rule:** Markers and cues cannot fire twice or after interruption (marker + delayed callback double trigger is a defect).
    - **Check:** Cancel just before and just after each cue; timestamped log shows each cue at most once per activation.
    - **Source:** `ANIM/Animation markers as semantic production cues.md`

### Pipeline (filed under ANIM / CAMERA as noted)

69. **id: B-069** | **category:** ANIM
    - **Rule:** Constrained Blender actions are baked (visual keying) onto the export skeleton, and the baked copy is compared to the constrained source at anticipation, contact and recovery for foot, fist, head and prop.
    - **Check:** Bake record lists sampled interval and disabled constraints; overlay or numeric deviation at the three poses within tolerance.
    - **Source:** `ANIM/Constraint baking without changing the pose.md`; `AG/Animation and Rigging Specialist.md`

70. **id: B-070** | **category:** ANIM
    - **Rule:** Every export pipeline change is verified with a minimal witness scene (neutral pose, one supported step, shoulder rotation, prop attachment, fast extremity) reimported into a clean scene before reviewing hero clips.
    - **Check:** Witness files and recorded dimensions/orientation exist; reimport in clean scene matches.
    - **Source:** `ANIM/A minimal animation round-trip witness scene.md`; `CON/Export contracts and round trip checks.md`

71. **id: B-071** | **category:** ANIM
    - **Rule:** Rig compatibility is a written contract (joint names, hierarchy, rest transforms, local axes, root); mismatches are fixed by an explicit conversion step, not compensating keys.
    - **Check:** Diagnostic one-joint-at-a-time action through the real pipeline; left/right arms behave identically in Studio.
    - **Source:** `ANIM/Rest-pose axes as a rig compatibility contract.md`

72. **id: B-072** | **category:** ANIM
    - **Rule:** Key reduction is judged by spatial error at support points, strike extremities and prop tips (between keys too), with contact boundaries and peak-extension timing protected; the unreduced bake is retained.
    - **Check:** Report max deviation and event-timing difference vs dense bake; peak extension not late.
    - **Source:** `ANIM/Reducing animation keys by contact error.md`

### Evidence and acceptance (applies to all categories)

73. **id: B-073** | **category:** CLEANUP
    - **Rule:** No visual completion claim from code execution, automated QA or a still: motion is accepted only after normal-speed review of the actual exported/runtime candidate plus stepped review of contacts and known failure intervals; unavailable checks are reported as unverified.
    - **Check:** Review record lists normal-speed viewing, stills at contacts, interruption tests and which were not done.
    - **Source:** `AG/VFX Production Specialist.md`; `AG/Animation and Rigging Specialist.md`; `AG/Cinematography Specialist.md`; `CINE/A cinematic validation pass organized by shot intent.md`; `CON/Weapon arcs and motion spacing.md`

74. **id: B-074** | **category:** CLEANUP
    - **Rule:** Visual tasks start from actual opened reference media with a receipt (path, excerpt time, review mode, lesson, adaptation); sampled frames, continuous viewing, downloads and runtime tests are labelled as different evidence levels.
    - **Check:** Handoff includes the receipt; no claim of "watched" for discovery-only or downloaded files.
    - **Source:** `AG/VFX Production Specialist.md`; `AG/Animation and Rigging Specialist.md`; `AG/Cinematography Specialist.md`; `CON/Evidence levels for reference studies.md`

75. **id: B-075** | **category:** CLEANUP
    - **Rule:** Reviews vary the condition most likely to expose each failure (short beam + rotating source, trail reversal + teleport, stacked smoke in front of the target, mesh ring back/grazing view, interrupt per phase, first use) and compare against the approved baseline with one variable changed at a time.
    - **Check:** Review record lists condition, observed result, fix, open limitation per axis.
    - **Source:** `VFX/An effect review matrix that finds different failures.md`; `CON/Controlled comparisons and useful conclusions.md`

76. **id: B-076** | **category:** CLEANUP
    - **Rule:** Defects are reported with first visible frame and responsible layer (choreography, camera, post, VFX, export, runtime), and review is staged: unprocessed animatic first, then effects, then interruption cases.
    - **Check:** Review record has per-defect frame/time and layer fields.
    - **Source:** `CINE/A cinematic validation pass organized by shot intent.md`; `CINE/Screen direction continuity through an attack exchange.md`

77. **id: B-077** | **category:** ANIM
    - **Rule:** Each shot's animation is first reviewed with sound and VFX disabled, so the body action, contact and direction read on their own.
    - **Check:** Review record includes a silent no-VFX pass per contact shot.
    - **Source:** `CON/Anticipation within responsive combat.md`; `ANIM/Preserving snap when smoothing noisy motion.md`; `VFX/Burst timing that survives variable playback speed.md`; `CINE/Choosing a dolly move or a field-of-view change.md`

## Files read

03 VFX/Development Studies/VFX production/ (19): INDEX.md; An effect review matrix that finds different failures.md; Asset readiness and honest visual fallbacks.md; Assigning one visual responsibility to each effect layer.md; Beam tangents and moving endpoint stability.md; Beam texture motion across changing lengths.md; Burst timing that survives variable playback speed.md; Clearing trail history at discontinuous movement.md; Concurrent effects and palette collision.md; Emission space and inherited motion on moving heroes.md; Flipbook fallback that preserves the effect message.md; Flipbook gutters and frame-edge contamination.md; Ground effects on slopes and broken surfaces.md; Lighting responses for Gotham and Metropolis effects.md; Mesh effect thickness and material responsibility.md; Quality tiers that preserve phase and threat meaning.md; Reusable effect objects need a complete reset contract.md; Smoke occlusion envelopes around the contact point.md; Trail attachment frames and ribbon twisting.md

02 R6 Animation/Development Studies/Animation and rigging/ (19): INDEX.md; A contact ledger for changing support.md; A minimal animation round-trip witness scene.md; Animation markers as semantic production cues.md; Blend windows that preserve contact poses.md; Comparing world arcs with camera-space arcs.md; Constraint baking without changing the pose.md; Loop boundaries beyond matching the first pose.md; Preserving snap when smoothing noisy motion.md; Preventing elbow and knee pole flips.md; Prop release and handoff without a jump.md; Reducing animation keys by contact error.md; Rest-pose axes as a rig compatibility contract.md; Retiming an action without moving its meaning.md; Rotation continuity through turns and spins.md; Scale variants without stretching contact logic.md; Secondary motion with an explicit settling deadline.md; Separating body motion from travel distance.md; Two-actor contact as a shared spatial solve.md

01 Cutscenes/Development Studies/Cinematography/ (19): INDEX.md; A cinematic validation pass organized by shot intent.md; Action-safe framing across viewport shapes.md; Avoiding unintended roll in overhead camera paths.md; Camera clearance as a swept volume problem.md; Camera ownership as a temporary lease.md; Choosing a dolly move or a field-of-view change.md; Cinematic interruption with a useful fallback shot.md; Depth of field that supports the action hierarchy.md; Distant cinematic staging and streamed content.md; Eyeline targets and headroom during moving close-ups.md; Local post-processing without leaking into gameplay.md; Matching Blender lenses to Roblox field of view.md; Matching action across cuts without hiding the hit.md; Near-plane clipping in costume and weapon close-ups.md; Sampling camera motion from time instead of frame count.md; Screen direction continuity through an attack exchange.md; Selling large scale with stable spatial anchors.md; Shot timing driven by information rather than duration.md

14 Studio Production/Knowledge/Concepts/ (all 26 matched the grep for VFX/effect/animation/motion/camera/cutscene): Anticipation within responsive combat.md; Arena landmarks routes and visual noise.md; Beam endpoints and power paths.md; Camera ownership and safe return.md; Character identity and version boundaries.md; Choosing sprites beams trails or meshes.md; Confirmed outcomes and visual feedback.md; Controlled comparisons and useful conclusions.md; Effect phases and primary shapes.md; Evidence levels for reference studies.md; Export contracts and round trip checks.md; Hand and weapon ownership.md; Interface state before motion polish.md; Modular kits and playable clearances.md; Performance budgets from repeatable scenes.md; Project constraints and evidence freshness.md; Responsive HUD and input continuity.md; Screen occupancy and combat readability.md; Shot purpose and spatial continuity.md; Signature motion and power shape.md; Silhouette detail and viewing distance.md; Startup threat and recovery as promises.md; Support contacts and root motion.md; Temporary objects and interruption cleanup.md; Texel density and material responsibilities.md; Weapon arcs and motion spacing.md

14 Studio Production/Knowledge/Topics/ (all 12 matched; these are navigation hubs with no standalone rules beyond their one-line summaries): Animation and body mechanics.md; Arena combat and counterplay.md; Character identity and roster research.md; Cutscenes and cinematography.md; Maps and environmental composition.md; Modeling and materials.md; Performance and reliability.md; Production pipeline and constraints.md; Reference study navigator.md; Research evidence and experiments.md; UI and interaction design.md; VFX and readable spectacle.md

14 Studio Production/Agents/ (3): VFX Production Specialist.md; Animation and Rigging Specialist.md; Cinematography Specialist.md

For supersession only, grepped and read the dated lines in 99 Vault Administration/Rules/Owner preferences.md (lines 17-21, 211-215, 241, 251, 336-350).
