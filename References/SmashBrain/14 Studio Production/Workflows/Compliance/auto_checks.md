# Auto checks: spec for an automated checker over baked cutscene data

Date: 2026-10-17. This is the spec for every rule tagged **[AUTO]** in `SmashBrain/14 Studio Production/Workflows/VFX and animation compliance checklist.md` (43 rules). Rule ids (ANIM-01 and so on) refer to that note.

What it is: a plain-python + numpy checker (no Blender) that reads one exported `<Hero>Cine<NNN>.lua` plus an optional sidecar JSON, and reports pass or fail per rule with the worst frames. A pass is necessary, not sufficient. Visual acceptance still needs normal-speed review (checklist PROCESS-05).

Existing checkers referenced below:
- **IN/IM** = `Blender/Invincible279/anim/in_fluid_check.py` and `Blender/IronMan265/anim/im_fluid_check.py`. Their logic is identical, they run on numpy only, and only their event lists differ.
- **SM** = `Superman256/anim/sm_fluid_check.py`. **BN** = `Bane260/anim/bn_fluid_check.py`. Both use Blender mathutils via run.cmd. BN reads the scale column, flags slab Euler flips and uses a 0.45 s beat gap. SM and BN also flag camera roll jumps over 30°.
- **FL** = `Flash254/anim/fluid_check.py` (camera aim steps over 12°).
- **SP** = `Spider255/anim/sp_checks.py`. Per its docstring it covers feet below the floor, lens in city geometry via a set proxy, and identical hit-stop frames.
- **CA** = `CaptainAmerica269/anim/ca_checks.py`. Generator-side: contact gaps, overlap, holds, identical hit-stop frames.

## 1. Input format (as written by the generators)

- `fps=30, frames=N`, `sets={...}`. A set index is 1-based. Each set has its own frame, and positions are only comparable within one set.
- **Actor rows** (`caster`, `target`, and any other track whose rows have 26 or 27 numbers):
  `{set, x,y,z, rx,ry,rz, RootJoint rx,ry,rz, Neck.., Right Shoulder.., Left Shoulder.., Right Hip.., Left Hip.., vis[, scale]}`
  Columns: 0 set · 1-3 HRP position (studs) · 4-6 HRP Euler · 7-9 RootJoint (torso relative to HRP) · 10-12 Neck · 13-15 Right Shoulder · 16-18 Left Shoulder · 19-21 Right Hip · 22-24 Left Hip · 25 vis (0 = hidden) · 26 scale s (optional, default 1; Bane's caster).
- **Camera rows** `{set, px,py,pz, ax,ay,az, vfov, roll}`: lens L, aim point A, vertical FOV in degrees, roll in degrees. Aspect is 16:9, and camera = lookAt(L, A) × Angles(0, 0, rad(roll)).
- **Extra tracks** vary by hero (`head`, `route`, `flight`, `cape`, `eyes`, `venom`, `slab` = `{on, x,y,z, rx,ry,rz}` and so on). Read each track's format from the file's header comment.
- **events** (seconds) take three forms: scalars `name=t`, lists `name={t1,t2,...}`, and interval tables `name={{a=..,b=..},...}` or `{a=..,b=..}` (Flash `dashes`, `circle`, `sprint.windows`). The parser must accept all three.
- **subtitles** come as `{t0,t1,"text"}` (Bane) or `{a=..,b=..,text=..}` (Superman, Flash). Accept both.

## 2. Geometry and derived signals

- `ang(e) = Rx(e0)·Ry(e1)·Rz(e2)`, degrees converted to radians (CFrame.Angles).
- Torso: `R_T = ang(r[4:7])·ang(r[7:10])`, centre `T = r[1:4]`.
- Limb k: `R_k = R_T·ang(joint_k)`, centre `c_k = T + s·(R_T·PIVOT_k + R_k·OFFSET_k)`, using the IN/IM tables: Neck (0,1,0)/(0,.5,0); Right (1,.5,0)/(.5,−.5,0); Left (−1,.5,0)/(−.5,−.5,0); RLeg (1,−1,0)/(−.5,−1,0); LLeg (−1,−1,0)/(.5,−1,0).
- Part half-sizes (× s): Torso (1,1,.5), Head (1,.5,.5), arms and legs (.5,1,.5).
- Witnesses: the 4 leg bottom corners `c + s·R·(±.5,−1,±.5)`; sole centre `c + s·R·(0,−1,0)`; hand point = arm bottom-face centre; knee point = leg centre; prop tip from the prop track plus its declared offset.
- Geodesic step `geo(A,B) = acos((tr(AᵀB) − 1)/2)` in degrees: what the runtime slerp actually plays.
- Yaw and pitch of R: `f = −R[:,2]`, `yaw = atan2(−f_x, −f_z)`, `pitch = asin(f_y)`. Unwrap yaw inside windows.
- Torso uprightness = `R_T[1,1]`.
- Leg axis in torso space: `v = ang(hip)·(0,−1,0)`. Hip roll = `asin(|v_x|)`.
- Signed distance from a point p to a box (R, c, h): `q = |Rᵀ(p−c)| − h`. It is `‖max(q,0)‖` when any component of q is positive, else `max(q)` (negative means inside).
- Ground: the sidecar `ground` gives `{set: y}`. The default is y = 0 for `grounded_sets` (default {1, 2}, as IN/IM assume). Standing root height = ground + 3·s.
- Planted (IN/IM rule): the sidecar `pinned` if present; otherwise the lowest corner is at most ground + 0.06 in frames i−1 and i, and `|R_leg[1,1]| > 0.82`.
- Camera basis: `f = (A−L)/|A−L|`, `r = normalize(f × Y)`, `u = r × f`, then rotate r and u about f by roll. To project P: `d = P−L`, `z = d·f`, `x_ndc = (d·r)/(z·tan(vfov/2)·16/9)`, `y_ndc = (d·u)/(z·tan(vfov/2))`. P is on screen when z > 0, |x| ≤ 1 and |y| ≤ 1. Confirm the roll sign once against a Director; only screen-x tests depend on it.
- **Camera cut** at frame i: the set changes, or i is in the sidecar `cut_frames`, or (with no shot list) the lens step is over 1.5 studs **and** over 4× the median lens step of the 3 frames on each side. The plain 1.5-stud rule in IN/IM marks fast tracking shots as cuts: in the 2026-10-17 probe it flagged 120 cut snaps in Superman's flight, falling to 7 with the median test.
- **Actor discontinuity**: a set change or a vis change.
- **Contact frame** `c = round(t·fps)`.

## 3. Sidecar `<hero>_checks.json` (declarations the data cannot infer)

| Field | Meaning | Needed by |
|---|---|---|
| `pinned`, `cut_frames` | as in IN/IM (generator-recorded plants and shots) | ANIM-05, all camera checks |
| `ground`, `grounded_sets` | ground y per set | ANIM-05 to 07, 09 to 11, CAMERA-01 |
| `strikes` | `{event or list name: {attacker, kind: punch/kick/knee/grapple/beam/prop, limb?}}`. Default attacker = caster | ANIM-12 to 16, TIMING-06, CAMERA-09 |
| `groups` | barrage list names, counted as one action | TIMING-05 |
| `major` | event names that count as major actions | TIMING-05, 06 |
| `holds` | `[{t0, t1, a:"caster.RHand", b:"target.Torso" or "slab"}]` | ANIM-18, ANIM-17 exemptions |
| `dashes`, `airborne`, `time_jumps` | intervals that exempt teleport, hover and cut-continuity checks | ANIM-04, 07, 08 |
| `spins` | `[{t0, t1, actor, travel_deg}]` | ANIM-03 |
| `slowmo`, `holds_ok` | declared slow-motion and deliberate holds | TIMING-04, 07 |
| `match_cuts`, `axis_cross`, `scale_shots` | camera intent | CAMERA-04, 05, 10 |
| `solids` | `[{set, centre, r}]`, for example Superman's Earth r = 1000 | CAMERA-01 |
| `fx_radius` | `{event: studs}`, read from the FX module | VFX-21 |
| `baseline` | path of the approved data (for example `*.pre_fluid`) | ANIM-23 |
| `drift_tol`, `safe` | per-shot overrides | ANIM-05, CAMERA-09 |

The probe showed that automatic attribution misfires: Bane's `absorbHits` are the foe hitting Bane, `heatHit` is a beam, `slabSmash` is a prop strike, and the haymaker was picked up as a knee. Scored contact and kick rules therefore need `strikes`. The automatic striking point is the attacker candidate (hands, feet, knees, prop tip) that closes the most distance over frames c−3 to c and ends within 0.6 studs of the target. Its kind is kick or knee when that point is on a leg.

## 4. Shared exemptions

- **Contact window**: frames c−1 to c+2 for every strike event.
- **Climax window**: frames c to c+H+2, where H is the measured hit-stop length. IN/IM exempt a fixed c to c+8.
- Rows are skipped when vis is 0, and on actor discontinuities.

## 5. Checks

"Existing" means what IN/IM already compute ("other" lists any other checker). Thresholds marked **(owner)** or **(brief)** come from owner lines, CK or CB. Thresholds marked **(vault)** come from audit notes. Thresholds marked **(proposed)** are new numbers chosen to make a vault rule testable: tune them after the first calibration run.

| Rule | Metric | Threshold | Exempt | Existing |
|---|---|---|---|---|
| ANIM-01 joint steps | `geo` step per frame for the HRP (world) and the 6 joint local rotations | > 30° fails (brief); also report > 45° | cuts, contact windows, climax window, vis 0 | **Yes** (`steps_over_30/45`, `hrp_over_30`); also SM, BN, FL. Caveat: cut frames are exempt, see ANIM-08 |
| ANIM-02 jitter | `d(i−1,i) > 8°` and `d(i,i+1) > 8°` and `d(i−1,i+1) < 0.5·min` | 0 (brief) | as ANIM-01 | **Yes** (`jitters`) |
| ANIM-03 Euler and spins | (a) a raw channel in cols 4-24 jumping more than 180° within one set; (b) per run of 3+ frames with HRP yaw step over 10°/frame, the sign must not change mid-run, and the summed signed travel must equal the declared `spins` value ±15° | 0 (brief; spin caveat 2026-10-17) | declared spins for (a) | (a) **Yes** (`euler_flips`); (b) **No** |
| ANIM-04 pops and teleports | (a) root step over 0.25 and over 3× max(neighbour mean, 0.02); (b) root step over 4 studs and over 3× the neighbour mean while visible, same set, not a camera cut. Apply to every R6 track | 0 (vault; A-024 owner 2026-10-16) | cuts, contact windows, `dashes` | (a) **Yes** (`root_pops`); (b) **No**: IN/IM add every jump over 4 studs to `cuts`, so on-screen teleports are excused |
| ANIM-05 slide and drift | per planted frame, horizontal sole-centre step; per plant, max distance from the sole at plant start | step ≤ 0.05 (brief); drift ≤ 0.10 or `drift_tol` (proposed default; C-016 requires a declared value) | unplanted frames | **Yes** (`sliding_frames`, `slide_max`, `plant_drift_over_0_1`). Gaps: the heuristic only covers sets 1-2 with ground y = 0, and there is no scale in IN/IM (BN has it) |
| ANIM-06 below ground | lowest leg corner on visible grounded-set frames, both legs, planted or not | ≥ ground − 0.05 (vault, F-Flash-19) | non-grounded sets | **No** in IN/IM (they compute the corner but only use it for planting); other: SP |
| ANIM-07 hover | runs where root vertical speed < 0.02 studs/frame, `R_T[1,1]` > 0.9, and both legs' lowest corners are between ground + 0.10 and + 1.0 | no run ≥ 6 frames (proposed) | `airborne`, non-grounded sets | **No** |
| ANIM-08 cut continuity | on camera-cut frames with the actor visible in the same set: max joint/HRP step and root step | ≤ 30° and ≤ 1.0 stud (proposed; E-019) | `time_jumps` | **No**: cut frames are exempt in every checker |
| ANIM-09 step lift | per foot transfer (unplanted interval between two plants more than 0.3 studs apart): max rise of the lowest corner above ground | ≥ 0.15 studs (proposed); plus no double-support frame with HRP yaw step > 3°/frame (proposed) | non-grounded sets, `airborne` | **No** |
| ANIM-10 crouch hip roll | crouch frame = root y < ground + 3s − 0.6, `R_T[1,1]` ≥ cos 45°, at least one foot planted; metric = hip roll per leg | ≤ 20° (owner, CK) | none | **No** (no checker computes it) |
| ANIM-11 crouch stance | on crouch runs of 3+ frames: both legs planted; sole separation along the torso's right axis | 0.6-2.0 studs × s (proposed); plus ANIM-05 | none | **No** |
| ANIM-12 kick body rotation | see 6.1 | yaw or pitch range ≥ 15°; ≥ 30° yaw for spinning or roundhouse kicks; support slide < 0.05 studs/frame (owner, CK) | support test skipped for airborne kicks | **No** |
| ANIM-13 kick phases | see 6.2 | strike 3-6 frames, chamber present 4-9 frames before it, 2-frame contact hold, recovery 6-12 frames (owner, CK) | airborne kicks: recovery measured to landing | **No** |
| ANIM-14 strike commitment | for each single punch: max torso world rotation `geo(R_T(c−8), R_T(j))` over j in c−8..c, or the root displacement toward the target | ≥ 8° or ≥ 0.5 studs (proposed) | barrage group hits, grapples, beams | **No** |
| ANIM-15 contact gap | see 6.3: signed distance from the declared striking point to the nearest target part box at c | −0.02 ≤ gap ≤ 0.10 studs × s (vault: F-Flash-16, CB BP271) | `holds` | **No** in IN/IM; other: CA (generator-side, Blender) |
| ANIM-16 reaction timing | see 6.4 | onset ≥ c and ≤ c + H + 2; dot > 0; torso onset ≤ root onset (vault: E-018, F-Flash-12) | none | **No** |
| ANIM-17 clipping | per frame: hand points against the actor's own torso box; the attacker's limb ends and torso corners against the other actor's part boxes | own ≥ −0.20; other ≥ −0.10 (proposed) | `holds`, contact windows | **No** in IN/IM; other: CA (`overlap`) |
| ANIM-18 grip drift | over each declared hold, the distance between point a and point b (b expressed in its local frame at t0) | ≤ 0.10 studs × s (vault: E-009 "constant") | none | **No** |
| ANIM-19 prop handoff | prop-track translation and rotation step at each handoff frame h | step(h) ≤ 2·max(step(h−1), step(h+1)) + 0.05 studs / + 2° (proposed); no Euler jump over 180° | `on` = 0 frames | Partial: BN `slab_flips` only |
| ANIM-20 frozen travel | runs where visible root speed is > 0.5 studs/frame and every joint and HRP step is < 0.5° | no run ≥ 10 frames (proposed) | cuts | **No** (`streak` only reports speed) |
| ANIM-21 tremor | per joint channel, in sliding 15-frame windows whose range is ≤ 8°: count sign reversals of the frame-to-frame delta where \|Δ\| ≥ 0.3° | < 4 per window (proposed; matches F-Superman-13's 9-17 Hz band below the 15 Hz Nyquist limit) | contact windows | **No** (jitter only catches spikes over 8°) |
| ANIM-22 final hold | over [cover − 1.0 s, cover]: caster max joint step, max root step, total joint motion | ≤ 3°/frame, ≤ 0.05 studs/frame, ≥ 1° total (proposed) | none | **No** |
| ANIM-23 timings preserved | each contact and damage event time and `frames` against `baseline` | equal within 1/fps (vault: C-059, F-Bane-24) | events renamed in the sidecar | **No** |
| TIMING-01 length | `frames/fps`; `returnCover` | 39-41 s, or the contract duration ±0.5 s; cover = duration − 0.5 s ±1 frame (owner 2026-10-16, CB) | contract overrides (Flash v254: 32 s) | **No** |
| TIMING-02 single damage | count of `contact` scalars; no other `damage*`/`dmg*` keys; 0 < contact < duration | exactly 1 (brief) | none | Partial (reads `contact`, never validates) |
| TIMING-03 climax hit-stop | H = consecutive frames from c+1 where every joint and HRP step of both actors is < 0.5° and every root step is < 0.01; approach = striking-point speed over c−6..c−1 | H ≤ 2 (brief); no approach frame below 50% of that window's max (proposed); no `slowmo` overlapping [c − 0.5 s, c + 0.1 s] | none | **No** in IN/IM (they exempt c..c+8 without measuring); other: CA, SP report identical hit-stop frames |
| TIMING-04 slow motion | sum of declared `slowmo` interval lengths; overlap with the climax | ≤ 1.0 s total, none in [c − 0.5, c + 0.1] (brief) | none; undeclared slow motion cannot be told apart from slow authored motion, so it is a frame check | **No** |
| TIMING-05 beat spacing | sorted times of `major` events, single strikes and group spans (first to last hit); gaps between consecutive actions | ≥ 0.5 s (brief) | inside one declared group | **Yes** (`beat_gaps_under_0_5`) but with hard-coded per-hero `MAJOR`/`LISTS`, and IN/IM count flurry hits singly (SM excludes flurry pairs; BN uses 0.45). Unify through `major`/`groups` |
| TIMING-06 anticipation, strike, settle | see 6.5 | anticipation ≥ 4 frames; strike 4-8 (barrage 2-3, kick 3-6); settle ≥ 6 frames to the next event (brief) | group hits use the 2-3 rule only | **No** |
| TIMING-07 dead holds | runs where both actors have every joint step < 0.2°, root step < 0.005, and the camera has lens step < 0.005 and aim step < 0.05° | no run ≥ 15 frames (0.5 s) outside `holds_ok` and the final hold (vault: B-006) | `holds_ok`, final 1 s | **No** |
| TIMING-08 subtitles | ordered by t0; t1 > t0; no overlap; t1 ≤ cover | all true; duration ≥ 0.8 s (proposed) | none | **No** |
| CAMERA-01 lens clearance | per frame, same set: signed distance from L to every visible actor part box; L.y − ground on grounded sets; distance to `solids` | ≥ 0.3 studs each (proposed; CB "lens never inside") | none; real set geometry needs the mesh (manifest boxes are useless as blockers, per CB), so it is a frame/code check | **No** in IN/IM; other: SP (set proxy) |
| CAMERA-02 jumps, roll, singularity | inside a shot: aim-direction step; \|Δroll\|; \|f·Y\|; roll in the first shot | ≤ 4°/frame (vault); ≤ 5°/frame (proposed); ≤ 0.985 (≥ 10° from vertical, proposed); \|roll\| ≤ 0.5° (E-108) | cut frames | Partial: aim steps **Yes** (`camera_aim_steps_over_4deg`); roll only in SM/BN (> 30°) |
| CAMERA-03 continuity | lens acceleration `‖L(i+1) − 2L(i) + L(i−1)‖`; fly-through frame = a lens step > 3× both neighbours and > 0.5 studs that is not a cut | ≤ 0.06 outside CAMERA-07 shake windows (vault); 0 fly-throughs (proposed) | cut ±1 | Partial: **Yes** counts `camera_lens_accel_over_0_06`, but without excusing shake windows; no fly-through test |
| CAMERA-04 screen direction | at each cut i with both actors visible in both shots: `sign(x_ndc(target) − x_ndc(caster))` at i−1 and at i | unchanged (vault) | `axis_cross`; \|Δx\| < 0.1 on either side (ambiguous) | **No** |
| CAMERA-05 match cuts | for `match_cuts`: subject NDC position change, and the angle between screen velocities over (i−2 → i−1) and (i → i+1) | ≤ 0.15 NDC and ≤ 45° (proposed; F-Flash-05/06) | none | **No** |
| CAMERA-06 FOV | vfov range; \|Δvfov\| inside a shot; sign changes of Δvfov within 15 frames | 20-90°; ≤ 1.5°/frame; < 2 reversals (proposed) | cut frames | **No** |
| CAMERA-07 shake timing | spike frames = lens acceleration > 0.06 or aim step > 4° inside a shot; each must fall in [c, c+12] of some contact or declared impact; spike run per impact | 0 spikes outside windows; 0 in [c−3, c−1]; 0 in the first shot and the last 1.0 s; run ≤ 12 frames (brief; A-067: decay 0.25-0.4 s). Runtime shake (Flash 8 Hz push) is a code check | cut frames | Partial (counts only, no attribution to events) |
| CAMERA-08 orbits | per shot, azimuth θ of (L − A) about the vertical axis through A, summed as wrapped Δθ; around each contact, \|Δθ\| and the aim yaw step | \|Σ\| ≤ 360° per shot; ≤ 3°/frame over c−3..c+3 (proposed; E-119) | none | **No** |
| CAMERA-09 contact exposure | (a) camera cut within ±3 frames of c; (b) over c−3..c: aim step and lens step; (c) NDC of the striking point and the target torso at c | (a) none (brief); (b) ≤ 2°/frame and ≤ 0.5 studs/frame (proposed); (c) z > 0, \|x\| ≤ 0.9, −0.65 ≤ y ≤ 0.75 (proposed letterbox and subtitle box; override with `safe`) | none | Partial: (a) **Yes** (`contacts_within_3f_of_cut`) |
| CAMERA-10 hero framing | per shot of 15+ frames: caster projected height `h = (y_ndc(head top) − y_ndc(lowest foot))/2` and its on-screen fraction | median h ≥ 0.10 and on screen ≥ 50% of frames, unless the shot is in `scale_shots`; report against the 0.40 guideline (A-076) | `scale_shots` | **No** |
| CAMERA-11 concurrent changes | per frame flags: orbit \|Δθ\| > 1°, \|Δroll\| > 0.5°, \|Δvfov\| > 0.5°, retarget (aim-point speed minus caster speed) > 0.5 studs/frame | no run ≥ 5 frames with ≥ 3 flags (proposed; E-105) | cut frames | **No** |
| VFX-21 burst screen size | per impact event with `fx_radius` r: `d = ‖contact point − L‖`; fraction = `r / (d·tan(vfov/2))` (diameter / frame height) | ≤ 0.60 (vault: F-Flash-28) | events without a declared radius | **No** |

## 6. Detailed algorithms

**6.1 Kick body rotation (ANIM-12).**
1. Kick events are `strikes` entries with kind kick or knee. Without a sidecar, an auto-detected leg striking point marks a kick.
2. The kicking leg is the declared one, or the leg with the larger hip `geo` excursion over W = [c−9, c] (0.3 s). The support leg is the other one.
3. Rotation: `yaw_range = max(ptp(unwrap(yaw(HRP))), ptp(unwrap(yaw(R_T))))` over W, and `pitch_range = ptp(pitch(R_T))` over W. Pass when max(yaw_range, pitch_range) ≥ 15°, or yaw_range ≥ 30° for events named spin, round or heel.
4. Support foot: over W, consider only frames where the support leg is planted in both i−1 and i. The max horizontal sole step there must be < 0.05.
5. If fewer than 3 planted frames exist, the kick is airborne: skip step 4 but keep step 3.
6. "Leg-raise only" flag: kicking-leg hip excursion ≥ 45° while both ranges are < 15°.

**6.2 Kick phases (ANIM-13).**
- Strike start s is the first frame of the contiguous run ending at c where the kicking hip `geo` step is ≥ 8°/frame. Strike length = c − s, required 3-6.
- Chamber: over [s−9, s−4] the kicking hip rotates ≥ 15° in total, or the torso yaw/pitch changes ≥ 8°. In both cases the support leg stays planted, and no other event falls inside [s−4, s).
- Contact hold: the kicking sole centre moves ≤ 0.10 studs/frame over c..c+1.
- Recovery: from c+2 until the kicking leg is planted again, 6-12 frames (0.2-0.4 s), with no joint step over 30° (no snap to idle).

**6.3 Contact gap (ANIM-15).**
- The striking point P is the declared limb end or prop tip (a prop tip needs a `tip` offset for the prop track). Gap = min over the target's 6 part boxes of the signed distance from P, at frame c.
- Also report the deepest penetration over c−2..c+2.
- Bane's caster scale applies to the caster's boxes and points. The target is scale 1.

**6.4 Reaction onset (ANIM-16).**
1. Signals: target torso rotation step `w_i = geo(R_T(i−1), R_T(i))` and root speed `v_i`.
2. Baseline: b_w and b_v = means over [c−10, c−4].
3. Onset = first f in [c−6, c+H+4] with `w_f > max(3°, 2·b_w)` or `v_f > max(0.15, 2·b_v)`.
4. Pass when c ≤ onset ≤ c+H+2, and `dot(p_target(c+H+3) − p_target(c), d) > 0`, where d is the striking-point velocity over [c−2, c] (falling back to the caster-to-target horizontal vector).
5. The torso onset must come no later than the root onset.

**6.5 Anticipation, strike and settle (TIMING-06).**
- Local swing speed: `u_i = ‖(P_i − T_i) − (P_{i−1} − T_{i−1})‖` (striking point relative to the attacker's HRP).
- Strike start s = first frame of the contiguous run ending at c with `u ≥ 0.3·max(u[c−10..c])`. Strike length = c − s.
- Anticipation: over [s−6, s−1], the attacker's torso or striking joint rotates ≥ 5° in total, and no other event falls in [s−4, s). That gives at least 4 frames.
- Settle: the next event (any strike or `major`) comes ≥ c + H + 6.

**6.6 Tremor (ANIM-21).** Evaluate each Euler channel in cols 7-24 per actor. Within a window of 15 frames whose channel range is ≤ 8°, take `δ_i = e_i − e_{i−1}` and count i where `sign(δ_i) ≠ sign(δ_{i−1})` and both \|δ\| ≥ 0.3°. Four or more reversals is a tremor. Report the frames and the joint.

## 7. First probe, 2026-10-17 (read-only, heuristic, not a verdict)

A throwaway numpy probe (scratchpad, not installed) ran the crouch, kick, ground, teleport, cut-snap, contact-gap and hit-stop metrics above, using automatic attribution (caster as attacker) and the median cut test. Numbers flagged ⚠ depend on attribution that the sidecar must confirm.

| Cutscene | Findings |
|---|---|
| Flash254 (city set, ground 0 confirmed: median root y 3.09) | Below ground: caster 214 frames, worst −0.81 studs; many runs inside the baked sprint windows (4.92-7.47 s, 17.9-18.4 s) and the 1.0-4.6 s barrage. Target 57 frames, worst −0.34. Kicks: all 6 leg strikes rotate the body ≥ 15°, but on the planted ones the support foot slides (2.20 s 0.32, 22.53 s 0.31, 23.83 s 0.08 studs/frame) → ANIM-12 fail. Contact gaps ⚠: 30 of 38 hits fall outside [−0.02, +0.10]; most are −0.04 to −0.18 (fist sink), with air hits of +0.2 to +0.5 at 20.9, 23.83, 24.5 and 24.7 s. Pose snaps on camera cuts: caster 6 (frame 668: 104°; frame 689: 107° and 4.3 studs, around the 22.23 s dash). Climax hit-stop 0 frames (allowed). Crouches pass (target max hip roll 18°). |
| Superman256 (sets 1-2) | Flurry 9.63-10.70 s: all 9 hits are air punches, the fist stopping 0.18-0.29 studs short; backfist 12.13 s +0.29. Knee 11.33 s (airborne): yaw 6°, torso pitch 14° → under the 15° whole-body threshold. Below ground: caster 78 frames (worst −0.10), target 45 (−0.19). Cut snaps: 7 per actor, including frame 856 with a 16.2-stud root jump on a cut (declare a time jump or fix it). Hit-stop 2 frames, pass. No crouch frames. |
| Bane260 (sets 1-2, scale applied) | Crouch: caster frame 547 (18.23 s) hip roll 31° > 20° → ANIM-10 fail; target max 7.7°. Below ground: 0. Hit-stop 2 frames, pass. Contact and kick numbers ⚠ are unusable without `strikes`: absorbHits are the foe's hits on Bane, slabSmash is a prop strike, and the haymaker and Backbreaker were attributed to knees. |

## 8. Output

Write `previs/compliance_<label>.json` with `{rule_id: {pass: bool|null, value, threshold, worst: [(frame, t, actor, part, value)...], note}}`, where null means "not computable: missing sidecar field". Also print one line per rule. Keep the IN/IM console summary for continuity. Exit code 1 if any owner-tagged rule fails (ANIM-01, 05, 10, 12, 13, TIMING-01 to 05).

## 9. Built checker and first calibration (2026-10-17)

`Blender/_audit/compliance_check.py` implements every rule above (plain Python 3 + numpy, no Blender): `python -I compliance_check.py <Cine.lua> [checks.json] -o report.md`; `--selftest` runs the synthetic checks. It writes a markdown report (every [AUTO] id PASS/FAIL/NOT RUN, worst values, failure times, the declared strike table, cut cross-checks and what it cannot measure), prints one line per rule and exits 1 when an owner-tagged rule fails. The checks JSONs live in `Blender/_audit/checks/` and declare strikes (attacker, limb, local striking point, target part, kind, react, spin), groups, majors, holds, grapples, props, crouch windows (with `kneel`), airborne and approved sprint/blur windows, ground, solids, scale shots, match cuts, impacts, baseline and contract values. Generator pins and shot lists are read from the generator frames JSON.

Changes from the spec above, made after the first run because the spec metric misfired on real data:
- Camera cuts: the median rule is primary. Generator shot lists include continuous program boundaries (Flash 16.40 and 25.20 have no camera jump; its 11.40 boundary is one frame before the real aim swing at 11.43), so they are only cross-checked. An aim swing over 20 deg and over 4x its neighbour median also counts as a cut. `cut_frames` in a checks JSON overrides.
- ANIM-01/02: steps inside approved sprint windows still count (sprint windows only exempt foot rules), listed after the others.
- ANIM-03 and ANIM-09: yaw is ignored while the look vector is within 30 deg of vertical (lying bodies).
- ANIM-07: standing = lowest foot not moving vertically. The root rises with Bane's scale ramp, so root speed hid his floating feet.
- ANIM-08: a root jump on a cut must also exceed 3x the neighbouring steps (fast flight is continuous); rotations over 30 deg always count.
- ANIM-10: crouch = root more than 0.6 below ground + 3s with the torso within 45 deg of upright (owner wording; no planted-foot condition). ANIM-11 skips declared kneels and sprint/blur windows.
- ANIM-12: the 0.3 s window starts after a blur dash; support = pinned or a bottom corner within 0.06 of the ground; slide = the smallest horizontal move among the 4 bottom corners and the sole centre, so pivoting is allowed; airborne = fewer than 3 planted frames. ANIM-13 recovery snaps are read over at most 12 frames, before the next strike.
- ANIM-16: the early-onset search starts 3 frames after the previous hit on the same body; slams of a held body are declared react:false (frame review).
- ANIM-21: held poses only (sprint/blur windows skipped). Note: 4 reversals per 15 frames is any oscillation above about 4 Hz, not the 9-17 Hz band the table cites.
- TIMING-03: approach = closing speed between the striking point and the struck part; the test is a slow-down inside the strike phase. The "every frame >= 50% of the window max" form flagged the wind-up reversal and normal acceleration.
- CAMERA-05: adds the projected travel direction, because a tracking camera leaves almost no screen velocity. CAMERA-10: projected body length in any orientation (flying and diving bodies).

Validation against known defects: Bane's foe front-kick wind-up measures 48.6 deg/frame at frames 513-514 (17.10-17.13 s), as 04 Characters and Pop Culture/SMASH Roster/Bane.md says (46-49). Bane's pinned slides over 0.03 studs are exactly 25 frames with the same worst frames as the generator's own check (307 L 0.551, 555/556 L 0.27), and the foe's 17 match too. At the rule threshold 0.05 that is 12 + 10. The probe's crouch fault (Bane 18.23 s, hip roll 31 deg) and Superman knee (yaw 6, pitch 14) reproduce. Correction to the probe: Superman frame 856 is not a cut snap; both actors fly 16.15 studs every frame through it.

Reports: [Flash254](reports/Flash254.md) · [Superman256](reports/Superman256.md) · [Bane260](reports/Bane260.md).

