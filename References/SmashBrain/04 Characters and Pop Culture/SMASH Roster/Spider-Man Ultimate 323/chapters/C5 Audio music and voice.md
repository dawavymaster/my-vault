---
title: "Spider-Man Ultimate 323 — C5 Audio, music cues and voice"
tags: [spider-man, ultimate, cutscene, phase-b-chapter, audio, music, voice, update-323]
date: 2026-10-22
status: phase-b-chapter
implementation: false
---

# C5 Audio, music cues and voice

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [Audio production studies](../../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/INDEX.md) · [Audio Design Specialist](../../../../14%20Studio%20Production/Agents/Audio%20Design%20Specialist.md) · [Hero voice lines](../../../../12%20Audio%20and%20Voice/SMASH%20Production/Hero%20voice%20lines.md) · [Hero record](../../Spider-Man.md)

This chapter designs the sound of "The Last Train" so that every visible event is heard on its frame, the train carries the bed from the first second to the stop, the two climaxes get their silences and the owner's lines land where they mean something, using only sounds already in the place. It owns the `Q.Spider323` table that `CinemaAudio264` plays (cues, beds, hush, stop, voice rows), the voice provenance gate, the two VO attributes, the music plan (a named gap with a stand-in) and the mix. It changes only `CinemaCues264` and relies on five director behaviours (section 1.3), two of which C7 already specifies.

## 0. Status, sources and conventions

### 0.1 The new constraint

After the brief was written, the owner's account was banned (2026-10-22), very likely for uploaded voice-clone audio. The lead's rule: zero new uploads; only sound ids already in the game; never a voice clone or an imitation of a real actor; anything needing new audio is optional, with a royalty-free or original alternative. This chapter meets it:

- All **35 sounds** the cut plays are Roblox audio-library clips already in the game's bank `Sound135` ("public, usable in any experience", its header says) and in its copy `B` inside `CinemaCues264`. None was uploaded by the owner.
- The two VO attributes the brief adds point at ids that already exist as `SoundService.SpiderSounds197.SP_DLG_01_Rooftop` and `SP_DLG_04_HeadsUp`. Writing an attribute is not an upload.
- Everything that would need new audio (heartbeat, breath, far city, a true brake squeal, the score) is a **named gap** (`nil`, silence) with a time and level waiting, and an optional route in sections 2.3, 5.5 and 6.6.

One finding changes the voice plan: the five dialogue files carry Eleven Labs content credentials marking them as AI-generated speech, and nothing records whether the voice is a clone of a real person. Section 5.1 therefore puts the lines behind a **voice gate**, closed by default.

### 0.2 What was read, measured and not done

- **Offline only, no Studio.** The recovery save `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` was parsed with `rbxl.py` (Python `-I`): 92,069 instances, 6,149 scripts, **64 Sound instances** (section 2.4). Read in full: `CinemaAudio264` (7,216 B), `Sound135` (5,362 B), `CinemaCues264` (82,137 B), `SpiderDirector319` (16,095 B), the start/stop/render loop of `UltimateClient101`, the settings page of `MenuArcade310`. `SpiderWebs316`, `SpiderFX319U` and `SpiderStage319` create no Sound; `CinematicActors104` deletes Sounds from the doubles. The attributes of `RS.SpiderCombat` were decoded.
- **Measured, not heard:** the five dialogue files (PyAV: length, speech window, level, content credentials) and the audio envelopes of the reference videos (receipts R4–R6).
- **Not done: no listening.** Every volume and speed is a proposal until Phase C hears it (section 7.6), as `01 Cutscenes/Directed Production/Direction and Trailers/08 Sound direction and honest audio review.md` requires.
- **Other chapters.** C2, C3 and C4 did not exist when this was written; their values use the brief's nominal value, marked ⟂. C6 and C7 appeared during the work and were read; this table follows C7's clock map and end timing (section 1.4, conflicts 9–11).

### 0.3 Conventions

Times are real seconds (0 = `startedAt`) on the 60 fps grid: a multiple of 0.05, or `n/60` (frame n) where the brief's time falls between frames (the spin whoosh at 10.24 becomes `614/60` = 10.233). **vol** is `Sound.Volume`; **speed** is `PlaybackSpeed` (pitch and length together). Sounds are named by bank key (`B.zip`); ids are in section 2.1. Hand-offs: ⟂C2 Spider-Man's timing, ⟂C3 the target's plants, ⟂C4 web stick/taut times and spark bursts, ⟂C7 director behaviour, ⟂C8 probes. A moved event moves its cue rows (section 4.18).

## 1. Audio law for this cut

### 1.1 The laws (binding on Phase C)

1. **Ids only from `B` (= `Sound135`) or the owner's VO attributes.** Nothing uploaded, nothing invented (brief §11.4, QA-AUD-01).
2. **`nil` is a named gap** and plays silence; the row stays so a future approved asset has its place.
3. **One owner.** `CinemaAudio264` is the only sound source in the cut; the 323 FX, stage and composer modules create no Sound (`12 Audio and Voice/Development Studies/Audio/Routing ownership and duplicate playback.md`).
4. **Real time.** Cues, beds, voice and subtitles run on t; the hit-stop holds freeze bodies, not sound (brief §8.2).
5. **Crossing.** A one-shot fires once, when crossed; more than 0.25 s late, it is skipped.
6. **Beds are state.** A bed's level is a function of t, so late clients hear the right level, and a bed is the only sound that can end on a frame: every timed scrape is a bed window.
7. **Two silences.** Beds are silent from 0.12 s before the finisher (17.00) and the stop (24.95).
8. **Voice** only from attributes; no attribute, no voice and no subtitle; captions are the owner's exact text, plain white; effects dip to 0.7 under a line.
9. **Contact truth.** Whoosh on the accelerating motion, transient on the contact frame, tail after; a miss never gets a contact sound (C-09, C-19) (`12 Audio and Voice/Development Studies/Audio/Audio event timing and visual contact.md`).
10. **Player settings win.** No other SoundGroup or volume is touched; `Subtitles = false` hides captions only; muted players keep captions (`12 Audio and Voice/Development Studies/Audio/Player volume settings and safe defaults.md`).
11. **An interruption is silence**: `Destroy` removes the whole audio folder at once (`12 Audio and Voice/Development Studies/Audio/Loop lifecycle and cancellation.md`).
12. **Proposals until heard.**

### 1.2 What `CinemaAudio264` actually does

| Mechanism | Behaviour (read from the save) | Consequence here |
|---|---|---|
| Attach | Participants only; wraps the director's `Update`/`Destroy`; one Folder in SoundService with groups `CinemaSfx264` and `CinemaVoice264` | spectators hear nothing; beds and one-shots share the sfx group |
| Clock | steps on the `t` passed to `Update` = `RealToAuthored(now − startedAt)` = `clamp(t, 0, 28.5)` | audio is on real time |
| Cue | `{at, id, vol, speed}`; fires when crossed; skipped if > 0.25 s late (`LATE`); one Sound per cue, destroyed on `Ended` or after 12 s; `nil` id dropped | a one-shot cannot be cut short |
| Bed | `{id, vol, speed, from, to, fadeIn, fadeOut}`, looped; level `vol · clamp((t−from)/fadeIn) · clamp((to−t)/fadeOut)`; plays from the file's start when first audible, stops at `to`; `to` capped at `stop` | linear fades, fixed speed: pitch moves are staged rows (section 3.3) |
| Hush | one event; bed levels forced to 0 for `[hush − 0.12, hush)`; beds then snap back | one per table; sections 3.6–3.7 use bed windows instead, with `hush = "contact"` as a guard |
| Stop | `cfg.stop or "returnCover"` | set to 28.3 so the last beds fade with C7's fade to black (28.00–28.30); `returnCover` would cut them at 28.00 |
| Voice | `{at, attribute, text, seconds, vol}`; attribute must match `^rbxassetid://%d+$`; adds subtitle `[at, at + seconds]` at Attach; sfx group set to 0.7 (`VO_DIP`) instantly while any line is in its window | captions last the file length; the dip is a 3.1 dB step |
| Preload | async `PreloadAsync` of all ids at Attach | the 0.05 sting may be late on a cold client |
| Teardown | `Destroy` or an error in `step` destroys the folder | interruptions are instant silence |
| Routing | everything parented to SoundService | two-dimensional: no position, no pan; distance is shown by level only |

### 1.3 Limits and five requests to the director

`CinemaAudio264` does not change (brief §9.1). Its limits are met in the table where possible; the rest are requests to `SpiderDirector323` (⟂C7).

| # | Limit | Answer |
|---|---|---|
| L1 | one hush, beds snap back | every bed ends before each silence; new rows start after it |
| L2 | one-shots cannot be stopped | timed sounds are bed windows; no long slowed one-shots in S06 |
| L3 | the voice dip is an instant step | moderate bed levels, so the step reads as room for the line |
| D1 | captions are added at Attach even for lines the LATE rule skips | on the first `Update`, remove `C.Subtitles` rows starting more than 0.25 s before that t (QA-AUD-02) |
| D2 | `SpiderDirector319` compared captions with the warped clock | compare with real t (brief §8.2); already in C7 §3.1 |
| D3 | audio dies with `Destroy` | the restore must leave the audio folder; already met by C7 §5.7 (restore at 28.30, `Destroy` at 28.50) |
| D4 | preload starts at Attach | preload the 35 ids when the director module loads (C7's preload covers meshes only) |
| D5 | any module could add a Sound | `SpiderFX323U`, `SpiderStage323` and the composer create none |

### 1.4 Clock, holds and cuts

Outside the hold catch-ups τ = t, so a cue written at a contact time lands on the contact frame. Inside them the picture lags τ by up to 0.033 s (the 2-frame holds) and 0.05 s (the 3-frame hold at 17.00; C7 conflict K5). Where that lag exceeds a frame, the row sits at the time the picture shows the event, the value C7's `C.EventsReal` gives: the thrown whoosh (`782/60`), the roof-edge scrape (`790/60`–`802/60`), the flight whoosh (17.15) and his landing (`1040/60`). Elsewhere the lead is under one frame, below what the ear can place. Cuts change the picture, not the world: while the camera rides the train, rumble and riding air run straight through the cuts as one row (a sound bridge, `01 Cutscenes/Directed Production/Direction and Trailers/04 Causality and editorial bridges.md`); only cuts that move the listener into the city change bed levels, with 0.05–0.10 s crossfades on the cut.

## 2. The bank

### 2.1 The 35 sounds

Character is inferred from the key, its `Sound135` section and earlier cue tables; none was heard.

| Key | Id | Section | Character | Role in 323 |
|---|---|---|---|---|
| `drone` | 9114316079 | magic and energy | low drone ("low rumble building through the stare") | **train rumble**, layer R |
| `windBuild` | 9120768619 | elements | wind loop (about twenty earlier city winds) | **air**, layer W |
| `vortex` | 9120748924 | elements | rushing swirl | **rush**, layer X |
| `servo` | 9118421080 | machines | motor whir (Doc Ock arms) | **motor whine**, layer M (brief S11a) |
| `sawScrape` | 9125894431 | machines | metal scrape ("metal grinding") | **brake screech**, layer K; timed scrapes |
| `airyHum` | 9125357797 | elements | airy hum | slowed world (brief S06); end stand-in |
| `shimmer` | 9116420641 | magic and energy | high shimmer | **spider-sense motif**: 0.05, 8.017 |
| `steam` | 9119624326 | machines | steam hiss | the release, 25.00 |
| `arcing`, `discharge` | 9114236661, 9114235462 | elements | electric arcing, discharge | the broken cab, 17.60–17.62, 19.15 |
| `zip` | 9120999970 | movement | web launch | lines that carry a body: W-A, W-P, W-V, W-Y1/2, W-Z |
| `zip2` | 9120995435 | movement | lighter launch | shots that do not: W-N1, the ten stitch strands |
| `goo`, `gooSmall` | 9120651927, 9114447546 | odds and ends | splat, small splat | stick on a surface; stick on the enemy |
| `rope`, `ropeSlide` | 9118714980, 9118718610 | machines | rope creak, rope run | taut, yank, strain; slack at 25.30 |
| `whipSwish` | 9120669139 | hits | whip crack | a strand snapping; web V springing back |
| `whoosh`, `heavySwing`, `swishThin`, `whooshSlam` | 9120718279, 9120729337, 9119713371, 9120734895 | movement | body whoosh, heavy swing, thin swish, whoosh into slam | leaps, releases, spin; the hammer; small limbs; the uppercut launch |
| `cloth` | 9125715131 | movement | cloth rustle | moves without contact |
| `punch`, `punch2`, `punch3` | 9119061271, 9119062559, 9119062052 | hits | light, medium, heavy punch | the blow ladder (section 2.2) |
| `body`, `body3` | 9113508184, 9113493002 | hits | body impact, heavier | heel kick; hammer, nose slam |
| `cracky`, `cracky2` | 9113963953, 9113963111 | hits | crack, big crack | guard break; the finisher |
| `deepBoom`, `sub` | 1837830192, 9126009638 | ground and booms | deep boom (older library range), sub hit | the finisher only |
| `thud` | 9116487604 | hits | dull impact | every landing and footstep; the stop |
| `dirt`, `debris` | 9118678952, 9118675389 | ground | grit, falling debris | under landings; the nose slam |
| `clang` | 9116540869 | hits | metal clang | the stomp, the nose slam, the lurch, the surges |

### 2.2 One job per key

Each key keeps one meaning for the whole cut, so the ear learns the vocabulary in Act I and reads Act III unaided (`12 Audio and Voice/Development Studies/Audio/Variation without changing threat meaning.md`). `zip` is a line that carries him, `zip2` a shot that does not; `goo` sticks to a surface, `gooSmall` to the enemy; `rope` takes load, `whipSwish` breaks. Blows climb a ladder: blocked hits `punch`/`punch2` at .60/.65; the guard break adds `cracky`; launches and heavy hits use `punch3`; only the finisher adds `cracky2`, `deepBoom` and `sub`. The enemy's hammer is `punch3` pitched lower (.85) than any of his blows, a heavier hand (`12 Audio and Voice/Development Studies/Audio/Material response sound families.md`). Feet are always `thud`, speed giving the weight (1.8–2.1 quick steps on metal, 1.0 a landing, 0.7 the stop). `shimmer` is heard twice only: the sting in the dark (speed 1.30) and the sense ripple (0.90, slower because time has slowed).

### 2.3 Named gaps

`heartbeat` and `exhale` already exist as gaps; the rest are added to `B` in one documentation line (section 8.1). Optional routes need no upload (a Roblox library clip a person picks in Studio's Toolbox and adds to `B` with a provenance comment, the way `Sound135` was built) or an original recording uploaded later, only with the owner's approval and an account in good standing.

| Key | Rows | Would be | Now | Optional route |
|---|---|---|---|---|
| `heartbeat` | 8.20, 8.70 | two slow beats in the slow motion (brief: do not invent one) | hum and ripple carry S06 | library heartbeat |
| `exhale` | 25.70 | his one slow breath | silence | library breath, or the owner's own breath; never a voice clone |
| `cityDistant` | bed 25.20–28.30 | far traffic | the after-stop air | library city ambience |
| `brakeSqueal` | (alternative) | a true wheel squeal for layer K | `sawScrape` staged | library squeal in the same rows |
| `score323*` (7 keys) | section 6.3 | the score | the beds (section 6.5) | section 6.6 |

`B.engine` (an existing gap) would be the true motor; `servo` stands in.

### 2.4 Every Sound instance in the save

| Where | Count | Ids | Used |
|---|---|---|---|
| `Workspace.TrainingGrounds.WaterFX322.*` | 8 | 9116496316, 9120549346, 9120550276, 9120550180, 9120549337, 9120510269, 9126179016, 9126181980 | no |
| `PortalFX322` whooshes (Training Grounds, lobby, a backup) | 3 | 9116411685 (= `magicSwoosh`) | no |
| `SoundService.SpiderSounds197.Bed1`–`6` | 6 | 9125357797 (= `airyHum`), 9120117052 (= `hum`), `rbxasset://sounds/action_falling.ogg` ×2, `rbxasset://sounds/unsheath.wav` ×2 | `airyHum` via the bank |
| `SoundService.SpiderSounds197.SP_DLG_01`–`05` | 5 | 77175360359742, 133574956084492, 91369491316884, 111000855586601, 97881580293658 | via the gated attributes |
| `RS.SpiderCombat.UltimateAudio101` | 2 | 1835333323, 123959992194031 | no |
| `ServerStorage.JokerVO323` | 40 | the Joker's voice lines | no |

Ids also live in code: `Sound135` (187 clips, 123 copied into `B` beside 25 named gaps) and the attributes (207 `HeroVO_*`, 8 `SpiderVO_*`, 2 shop sounds). QA-AUD-01 narrows the cut to `Sound135` plus the VO attributes, so the built-in `rbxasset://` sounds are not used (open question 10).

## 3. The train: bed architecture

### 3.1 Principles

The train is the bed (brief §3.5), with four voices in story order: **mass** (R, rumble), **motion** (W and X, air), **machine** (M, the motor whine once the cab breaks) and **friction** (K, the brake screech). H, an airy hum, replaces the world in the slow motion and stands in for the score at the end.

- **Perspective follows the camera.** Riding shots (5.10–18.25, 19.90–22.25) get the close rumble and the riding wind; city shots (S01–S03, S11b, S12a, S14b, S14c, S15, S16) get levels that follow distance and the camera's own motion.
- **Speed follows the train**, in stages (section 3.3).
- **Riding cuts do not change the world** (section 1.4; `12 Audio and Voice/Development Studies/Audio/Environmental transitions without mix jumps.md`).
- **Silences are earned** by the bed's constancy.

### 3.2 The layers

| Layer | Key | Rows | Carries |
|---|---|---|---|
| R | `drone` | 14 | approach, far below, passing beneath, growing, riding cruise, slowed, riding fight, close (S08b), return after the hit, runaway, pass-by swell, three braking stages |
| W | `windBuild` | 16 | open air, altitude, the fall (three stages), the swing, riding, slowed, the hang, runaway, braking, after the stop |
| X | `vortex` | 4 | dive and swing, the hang, runaway, the S12a pass-by |
| M | `servo` | 8 | four rising stages, four falling |
| K | `sawScrape` | 4 | 21.80 onward, pitch falling, cut dead for the stop |
| H | `airyHum` | 2 | 7.95–9.05; the end stand-in |
| slices | `sawScrape` | 5 | landing skid (C-04), body over the roof edge, two toe brushes (⟂C4), the target's skid (C-27) |
| gaps | `cityDistant`, `score323Pulse`, `score323Fight` | 3 | silent |

At most seven beds are audible at once (22.29 s).

### 3.3 Speed into pitch, in stages

A bed's speed is fixed, so the train's speed is staged: rows at fixed speeds overlap their neighbours by 0.25–0.35 s with linear crossfades, heard as a glide in 10–14 % steps. Whine speed ≈ 0.70 + 0.55 · (v − 18)/36 (0.98 at the cruise 36, 1.25 at the runaway peak 54).

| Time | v (brief §4.4) | R speed | M stage (speed, vol) | K stage (speed, vol) |
|---|---|---|---|---|
| 0.10–7.95 | 36 | 0.40–0.45 | — | — |
| 7.95–9.05 | 3.6 | 0.25 | — | — |
| 9.05–16.867 | 36 | 0.45 (+0.52 in S08b) | — | — |
| 17.60–19.10 | 36 → 54 | 0.55 | 0.85 (.14) → 0.98 (.17) → 1.12 (.20) → 1.25 (.22) | — |
| 19.10–20.60 | 54 | 0.55 (+0.60 swell) | 1.25 (.22) | — |
| 20.60–22.20 | 54 → 47 | 0.48 | 1.14 (.20) | 1.10 (.25) from 21.80 |
| 22.20–22.90 | 47 → 30 | 0.40 | 0.95 (.16) | 1.00 (.45) |
| 22.90–23.65 | 33 → 18 | 0.40 | 0.90 (.14), entered in 0.05 s for the surge | 0.90 (.40) |
| 23.65–24.817 | 18 → 0 | 0.32 | 0.72 (.10), gone by 24.70 | 0.80 (.50), cut at 24.817 |

If `servo` loops as a pulsing whir rather than a whine, swap the eight M rows to `B.charge` ("charge whine" in earlier tables) at the same values.

### 3.4 Levels over time

Summed bed level per layer, computed from the table (vol units, before the voice dip).

| t | R | W | X | M | K | H | The ear gets |
|---|---|---|---|---|---|---|---|
| 1.25 | .19 | .10 | | | | | a train racing toward us |
| 2.25 | .12 | .20 | | | | | high up; the train far below |
| 3.25 | .12 | .22 | | | | | it passes beneath the fall |
| 3.75 | .03 | .21 | | | | | out of the swan, wind alone |
| 4.75 | .25 | .22 | .16 | | | | the swing; the train growing |
| 5.75 | .30 | .16 | | | | | riding |
| 8.25 | .07 | .03 | | | | .25 | the slowed world |
| 13.75 | .44 | .30 | .16 | | | | hanging off the side |
| 17.25 | .08 | .04 | | | | | easing back after the hit |
| 19.25 | .47 | .22 | .32 | .22 | | | runaway, the pass-by |
| 22.75 | .26 | .18 | | .16 | .45 | | full strain |
| 24.75 | .22 | .12 | | | .50 | | 0.07 s before the silence |
| 25.75 | | .07 | | | | | air returning |
| 27.75 | | .12 | | | | .10 | the line, the final image |
| 28.25 | | .02 | | | | .02 | fading to black with the picture |

### 3.5 The slow-motion swap (7.95–9.05)

The brief asks for every bed ducked to 20 % and low-passed in feel, `airyHum` at .25 and speed .6, a hard whoosh at 9.05. The riding rumble and air fade out over 7.85–7.95 while the train eases from 36 to 3.6; slowed copies of the same beds fade in over 7.95–8.05 at about 20 % and half speed (`drone` 0.25, `windBuild` 0.40): lower, slower, duller. Over them `airyHum` is the tone inside his head, and at 8.017 the sting returns slowed (`shimmer` .35 × 0.90). At 9.02 the slowed layers vanish in 0.03 s; at 9.05 the hard `whoosh` (.60 × 0.80) is the fist passing (C-09, 9.10) and the real beds return in 0.05 s.

### 3.6 The finisher silence (16.867–17.55)

Every bed through the fight ends at `1012/60` (16.867, one frame before 16.88), so beds are silent through [16.88, 17.00] whatever the events table holds; `hush = "contact"` repeats it. Only the spring whoosh's tail remains: 0.133 s of dry air. At 17.00 the stack fires (`punch3` 1.00 × 0.85, `cracky2` .80, `deepBoom` .80, `sub` .60 × 0.80). The world does not snap back: rumble and air restart at 17.15 and fade in over 0.40 s, so the hit's tail owns 17.00–17.15 and the train is back by 17.55 for the lurch.

### 3.7 The stop and the silence (24.817–25.20)

Every bed ends at `1489/60` (24.817, one frame before `hushStop` 24.83) with a 0.03 s fade: screech, rumble and air cut dead. The whine is gone by 24.70; the last strain creak is at 24.55 so its tail clears. Then only the stop (`thud` .70 × 0.70, 24.95) and the release (`steam` .35, 25.00). The air returns from 25.20 over a full second. The train never rumbles again: a stopped machine is silent, and that silence is the payoff of the bed.

### 3.8 After the stop

From 25.20 a low open-air wind (`windBuild` .12 × 0.55) with the far-city gap; from 26.05 the stand-in pad (`airyHum` .10 × 0.85) rising over 1.2 s. Both fade over 28.00–28.30 with C7's fade to black (black and restore at 28.30, gameplay view back by 28.50); `stop = 28.3` keeps them from being cut at 28.00, and `Destroy` at 28.50 removes the folder after everything is silent.

## 4. Cue sheet per beat

The cue sheet is the `cues` list of section 8.2: 168 rows grouped under `-- B0` … `-- B16`, each with time, key, volume, speed and a comment naming the event, contact or web it serves. It is the validated file, so this section gives the intent per beat rather than repeating the rows. Under a voice line, effects play at 0.7 when the gate is open.

**B0 Cold open (0.00–0.30).** Black, sound only: the spider-sense sting (`shimmer` .50 × 1.30, 0.05) and the approach rumble from 0.10. If readiness holds the black to 1.00 s (brief S00), the audio does not wait; S00's information is delivered by ear.

**B1 The train (0.30–1.70).** No one-shots: the long lens sees the train from 120–170 studs, too far for detail sounds. Rumble rising to 1.65; open air from 0.30.

**B2 The hero (1.70–2.60).** The cut moves the listener 200 studs up: rumble down to a third, wind doubled. The head snap (1.85) and the rise (2.20) are cloth; the hand leaving the stone (C-01, 2.25) is a little grit.

**B3 The leap (2.60–4.20).** Grit under the push-off (C-02/C-03, 2.65), a low slow `whoosh` for the commitment (2.70). The rumble swells as the train passes beneath and is gone for the swan hold (3.30–3.60): the wind alone, as the brief asks. The tuck (3.60) and the frame righting (3.85, brief whoosh) bring the air back.

**B4 The arrival (4.20–5.35).** Web A in full grammar: launch (`zip`), a distant splat (`goo` .18), load (`rope`), the bottom of the arc and the release (`whoosh`), the tuck flip, the landing (`thud` + `dirt`, brief) and the skid as a 0.15 s slice (5.10–5.25).

**B5 The standoff (5.35–8.00).** The quiet before the fight. The target's turn is cloth and two soft pivot plants (⟂C3); the two steps at 6.60 and 6.95 are `thud` .25 × 1.8 (brief). The lunge is a cloth wind-up (7.30) and a short `swishThin` (7.75), short so it cannot ring into the slow motion; its foot plants at 7.85.

**B6 The sense (8.00–9.25).** Section 3.5. The two heartbeat rows are named gaps.

**B7 The exchange (9.25–12.75).** Each blow has its accelerating limb sound before contact and its transient on the contact frame (C-10 9.40, C-11 9.70, C-12 10.40, C-13 11.25). The ladder tells the story: two light blocked punches, the heel kick breaking the guard (an added `cracky`), the uppercut launching (`punch3` + `whooshSlam`). Web P is a body stick (`gooSmall`) and a yank (`rope` plus a small `whoosh` for the lurch). The spin whoosh is `614/60`, the cross swish `575/60`, the uppercut swish `668/60` (⟂C2).

**B8 The reversal (12.75–14.55).** The hammer: `heavySwing`, then `punch3` lower than any of his blows, and `body3`. His body over the roof edge is a 0.2 s scrape slice (brief 13.15–13.35, placed at 13.17–13.37 where the catch-up shows it); his hand catching the edge (C-16) a small `thud` × 1.5. In S08b wind and rumble come up hard and the target's steps to the edge (C-17, C-18) sit on top; two toe brushes on the undercarriage are tiny bright scrapes (⟂C4).

**B9 The vault (14.55–15.95).** Web V: launch, far splat on the west wall (`878/60`), load. The stomp hits empty metal (`clang` with no body sound, a miss) on the word "up" when the gate is open, so it stays at .40. Two quick wall steps (C-20), the release (`whoosh` for him, `whipSwish` for the line springing back), the back-tuck, the landing behind the enemy.

**B10 The finisher (15.95–17.55).** The densest second (fifteen starts in 16.05–17.05): twin lines (`zip` 16.05 and `965/60`), the chest stick, the yank, two running steps against the target's two stagger steps (⟂C3), the spring. Then the silence and the hit (section 3.6), the flight whoosh, his three-point landing, and the slam on the nose roof (`clang`, `debris`, `body3`, then the skid slice).

**B11 The runaway (17.55–19.10).** The cab arcs (17.60), a deep `clang` × 0.55 sells the cars pitching, the cab shorts (`discharge`, `1057/60`), and the whine climbs in four stages. DLG_03 at 18.45 over the reveal (gate open).

**B12 The run (19.10–20.65).** In the crossing wide the listener stands in the open: the pass-by roar and rumble swell carry the train across; the tiny running figure gets no footsteps. In S12b: a run step, web Z (launch, stick on the nose edge, the pull, the zip), the pin shot (`zip2` `1207/60`, then a big `goo` at `1210/60`, ⟂C4), the landing on the front edge (C-29) and the brace against the windshield (C-30).

**B13 The stitch (20.65–22.25).** Eight shots alternating every 0.2 s (brief), each a three-part figure: the shot (`zip2`), the splat five frames later (`goo` .22, quiet: the walls are 14–20 studs away), and the line going taut 21 frames after the stick (`rope`; the brief allows 0.3–0.4 s, ⟂C4 solves the exact moments). Right-arm shots are pitched lower than left and both climb (1.40 → 1.70), so the alternation is audible without stereo. The screech enters at 21.80 with the sparks.

**B14 The stop (22.25–25.25).** The strain is a rope rhythm about every 0.2 s: the last two tauts, then creaks at .25 (close, S14a), .15 (far, S14b) and .22 (close, S14c), each at a slightly different speed. Each snap is `whipSwish` then a low `clang` for the train's surge; each re-fire repeats the stitch figure. The silence and the stop: section 3.7.

**B15 The edge (25.25–26.55).** Nothing loud (brief): the strands going slack (`ropeSlide` low and slow), the arms dropping, the slump, the cocoon wrapping the target (a soft low `goo`), the breath gap, the look back and straightening under DLG_05.

**B16 The web (26.55–28.50).** Only the salute (27.40); then air and pad fade with the picture.

### 4.18 Coverage: every contact and every web

| Id | Time | Sound(s) | Follows |
|---|---|---|---|
| C-01 | release 2.25 | `dirt` | ⟂C2 |
| C-02, C-03 | 2.65, 2.70 | `dirt`, `whoosh` | stepOff (F±0.05) |
| C-04 | 5.10–5.30 | `thud` + `dirt`, skid slice | land (F±0.1) |
| C-05..C-08 | 5.55, 5.85, 6.60, 6.95 | `thud` ×4 | ⟂C3; steps (F±0.05) |
| C-09 | 9.10 | `whoosh` 9.05, no contact sound | L |
| C-10, C-11 | 9.40, 9.70 | `punch`, `punch2` | L |
| C-12 | 10.40 | `punch3` + `body` + `cracky` | L |
| C-13 | 11.25 | `punch3` + `whooshSlam` | L |
| C-14 | 12.95 | `punch3` × 0.85 + `body3` | L |
| C-15..C-18 | 13.25, 13.30, 13.75, 14.05 | `thud` ×4 | ⟂C3; edgeCatch (L) |
| C-19 | 14.75 | `clang`, no body | L |
| C-20 | 14.80, 14.90 | `thud` ×2 | F±0.03 |
| C-21..C-24 | 15.60–16.60 | `thud` ×5, `whoosh` 16.60 | F±0.05; ⟂C3 |
| **C-25** | **17.00** | `punch3` + `cracky2` + `deepBoom` + `sub`, after the silence | L |
| C-26 | 17.30 (drawn 17.333) | `thud` + `dirt` at `1040/60` | F±0.05 |
| C-27 | 17.50–17.65 | `clang` + `debris` + `body3`, skid slice | L |
| C-28, C-29 | 19.95, 20.30 | `thud` 19.90 + `zip`; `thud` | F±0.05 |
| C-30 | 20.60; slide 22.30 | `thud`; `dirt` | L |
| C-31 | 25.30–26.30 | `cloth` ×3 | L |
| W-A | 4.25 / 4.35 / 4.40 / 4.90 | `zip`, `goo`, `rope`, `whoosh` | F±0.1 (solver) |
| W-P | 10.70 / 10.75 / 10.85 | `zip`, `gooSmall`, `rope` + `whoosh` | L |
| W-V | 14.55 / 14.633 / 14.70 / 15.20 | `zip`, `goo`, `rope`, `whoosh` + `whipSwish` | L; stick ⟂C4 |
| W-Y1, W-Y2 | 16.05, 16.083 / 16.10 / 16.20 | `zip` ×2, `gooSmall`, `rope` + `whoosh` | L |
| W-Z | 19.95 / 20.00 / 20.05 | `zip`, `goo` + `rope`, `whoosh` | F±0.05; ⟂C4 |
| W-N1 | 20.117 / 20.167 | `zip2`, `goo` | F±0.03; ⟂C4 |
| W-S1..W-S8 | 20.70 … 22.10 | `zip2`, `goo` +5 frames, `rope` +26 frames | L; ⟂C4 |
| W-S9, W-S10 | 23.00, 23.75 | the same figure | L; ⟂C4 |
| snaps | 22.90, 23.65 | `whipSwish` + `clang` | L |
| cocoon | 25.60 | `goo` .22 × 0.75 | L |

### 4.19 Rows that follow chapter 4's effect times

Chapter 4 owns when webs stick and go taut and when sparks burst. These rows sit on the brief's nominal values; in reconciliation each moves by the same amount as its effect, keeping its key and volume.

| Rows | Nominal | Linked effect (⟂C4) |
|---|---|---|
| `goo` 4.35, `878/60`, 20.00, `1210/60`, the eight stitch sticks, `1385/60`, `1430/60` | brief stick times; stitch fire + 5 frames | splats of W-A, W-V, W-Z, W-N1, W-S1…S10 |
| `rope` at `1268/60` … `1352/60`, `1406/60`, `1451/60` | stick + 21 frames | taut moments solved from the train profile |
| slices 13.65–13.75 and 14.15–14.25 | brief "two short bursts" | toe sparks under the car (S08b) |
| `arcing` 17.60 and 19.15, `discharge` `1057/60` | brief | cab bursts and the trickle |
| layer K from 21.80 | brief | brake sparks under the nose |
| `clang` 22.95, 23.70 | snap + 0.05 | the surges (train profile §4.4, locked) |
| `goo` 25.60 | brief | `W.cocoon` |

## 5. The voices

### 5.1 The voice provenance gate

**What the files are.** Each dialogue file (`Blender/Spider197/audio/SP_DLG_0*.mp3`, the same files as `12 Audio and Voice/References/spider197-audio/`, uploaded 2026-10-11 as the ids in `Blender/Spider197/AUDIO_IDS.md`) carries a C2PA content-credential manifest in its ID3 tag: claim generator "ElevenLabs", author "Eleven Labs Inc.", action `c2pa.created` with digital source type `trainedAlgorithmicMedia`, signed with a certificate issued to Eleven Labs Inc. The five gameplay lines (`SP_VO_*`, the `SpiderVO_Spawn/Kill/WebSlam/WebTornado/KnockedDown` attributes) carry the same. They are AI-generated speech the owner made, not microphone recordings; the brief (§2, Appendix A), the comments of `Q.Spider316/319` and `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md` call them "the owner's own recorded lines".

**What is not known.** The credential does not name the voice, and the takes were renamed before reaching the job folder, so their original export names (which carry the voice category) are not preserved. For comparison, every export name in `Blender/HeroVO321/manifest.json` (the 2026-10-21 batch, uploaded the day before the ban) carries the tag `ivc`, ElevenLabs' abbreviation for an instant voice clone. Whether the Spider-Man voice is a stock or designed voice or a clone of a real person cannot be settled from the files.

**The decision.** "Use the owner's existing lines" and "never a voice clone" only agree if this voice is not a clone, and this chapter cannot establish that. So:

- The table carries all five lines at the brief's placements inside a gate: `vo = SPIDER323_VO and { … } or {}`, with `local SPIDER323_VO = false`.
- **Default: closed.** Phase C ships it closed and does **not** add `SpiderVO_DLG01/04`.
- **To open it,** the lead asks the owner: "Was the Spider-Man voice in the five dialogue lines made from a recording of a real person's voice (for example an actor), or with a stock or designed ElevenLabs voice?" Only on "stock or designed", and only if the owner still wants it, Phase C sets the flag to `true` and runs section 8.3. Still zero uploads.
- **If "cloned" or unknown,** it stays closed. The live game already plays DLG02/03/05 (319, 316) and the `SpiderVO_*` gameplay lines; that is outside this chapter, but the lead should put the same question over them (conflict 1).

No shot's "Information" line (brief §6) depends on dialogue; the lines add character, not story, so the cut is complete with the gate closed.

### 5.2 The five files, measured

PyAV, 44.1 kHz mono. "Speech" is where the 10 ms RMS is within 30 dB of the loudest frame. Volumes bring the four spoken lines within 1 dB of −24 dBFS RMS and keep the shout about 2 dB hotter.

| Key | Subtitle (exact) | Length | Speech | RMS | vol | Result | Tail |
|---|---|---|---|---|---|---|---|
| DLG_01 | Rooftop fight? Real original. | 2.691 | 0.10–2.36 | −22.2 | .85 | −23.6 | 0.33 |
| DLG_02 | Little too slow! | 2.038 | 0.10–1.68 | −24.1 | 1.00 | −24.1 | 0.36 |
| DLG_04 | Heads up! | 0.914 | 0.09–0.58 | −19.2 | .75 | −21.7 | 0.33 |
| DLG_03 | Got a plan. Mostly. | 1.881 | 0.05–1.71 | −23.3 | .90 | −24.2 | 0.17 |
| DLG_05 | That should hold. Nice view, though. | 2.351 | 0.12–2.11 | −24.5 | 1.00 | −24.5 | 0.24 |

Lengths confirm the brief. Each caption lasts the file length, so it stays 0.17–0.36 s after the last word: a reading hold that still satisfies "only while a line plays" (QA-AUD-02). Reading rates are 1.5–2.6 words per second.

### 5.3 Line by line (when the gate is open)

**DLG_01 "Rooftop fight? Real original." 5.30–7.99, speech 5.40–7.66.** He has just landed behind the enemy on a moving train and mocks the cliché while the enemy turns to face him. The speech ends before the lunge (7.75) and the slowed world (7.95): the joke is finished when the danger starts. Under it: the target's turn, plants and steps, the wrist flick, the lunge wind-up, all at 0.7.

**DLG_02 "Little too slow!" 9.15–11.19, speech 9.25–10.83.** It lands the instant real time returns after the slip (C-09, 9.10), so the near miss is its setup, and he says it while counter-attacking. The jab (9.40, .60 → .42 effective) and cross (9.70) fall inside the words, the heel stack in the last word; the speech ends just before the yank (10.85). Speech is mid-range and the punches are short transients; the listening pass confirms both read.

**DLG_04 "Heads up!" 14.60–15.51, speech 14.69–15.18.** An ironic warning as he fires the line that flings him over the enemy; the stomp lands on empty metal on "up", kept at .40 (.28 effective) so the word stays clear. The release whoosh (15.20) follows the words. Two words in 0.91 s, with a 0.33 s tail, read comfortably.

**DLG_03 "Got a plan. Mostly." 18.45–20.33, speech 18.50–20.16.** Said over the reveal of the end of the line, so the audience sees the problem while he names his answer; "Mostly." lands in the crossing wide as the tiny figure runs for the front. This is the loudest bed under any line (runaway rumble, air, rush, whine, the pass-by); if the line is masked, the listening pass may lower the overlapping M and X rows by up to 3 dB inside 18.45–20.33.

**DLG_05 "That should hold. Nice view, though." 26.05–28.40, speech 26.17–28.16.** The release after the stop: he looks back at the cocoon on the first sentence (26.10–26.50, ⟂C2) and turns to the city on the second (about 27.20). Under it only cloth, the after-stop air and the pad. The last word (28.16) ends inside the fade to black (28.00–28.30); the caption goes with the letterbox at 28.30 (C7); the file's silent tail ends at 28.40, before `Destroy` at 28.50.

### 5.4 Subtitles in 323

The owner's exact text, plain white Montserrat SemiBold with a light stroke as `SpiderDirector319` draws it; no speaker label, no box. Shown only while its line plays (window = file length, added only when the attribute exists), compared with real t (D2), pruned for late clients (D1), 0.08 s fades. `Subtitles = false` (Settings → AUDIO → VOICE SUBTITLES) hides them and keeps the voice; a muted player still sees them. No other text appears (QA-VFX-01).

### 5.5 If the gate stays closed; optional original voices

Closed, the cut plays complete: no voice, no caption, no dip, and no hole in the mix, because nothing waits on a line. Quips cannot be text alone: a caption without its voice breaks "captions are words actually played" and reads like the caption boxes the owner removed in 317.

Optional, each needing an upload only after the account is in good standing and the owner approves: (1) the owner records the five lines in his own natural voice, with no voice changer imitating anyone; (2) a friend records them with consent; (3) a stock or designed synthetic voice, lowest priority until the ban's reason is known; (4) no voice, the default. Never a clone of an actor, an imitation of a film performance, or film dialogue.

## 6. Music plan (named gap)

### 6.1 Why a gap

The place has no score for any ultimate; `B` holds effects only, and earlier tables mark music as gaps (`B.calliope = nil`). The only music ids in the place are rejected: the pack-reveal fanfare (`PackRevealSound192`, default `1836280076`, "Ode to Joy (APM licensed)" in `DailyShop192`) would tie the ultimate to a shop jingle, and `EntranceFX132`'s elevator music is a comic gag. The score is therefore specified here and stood in for by the beds.

### 6.2 Shape and sync points

Working title **323M "The Last Train"**: about 28.3 s (0.05–28.30), through-composed, orchestral hybrid (low strings and synth pulse, brass for the hero, taiko and toms, risers, a warm string chord). No vocals or lyrics. Described by mood, tempo and instrumentation only; nothing existing is copied.

| Section | Time | Feel, tempo | Instrumentation | Hits |
|---|---|---|---|---|
| A Approach | 0.05–2.60 | suspense, pulse about 121.5 BPM | high string cluster on the sting, then a low ostinato with the train | 0.05 with the `shimmer` |
| B Leap | 2.60–4.20 | suspended, no pulse | one held high note; near silence 3.30–3.60 | drops at 2.70 |
| C Arrival | 4.20–5.35 | the hero motif | short rising brass figure; one tom | 4.25 web, 5.10 landing |
| D Standoff | 5.35–7.95 | tension, 121.5 BPM | low strings, muted percussion, rising | — |
| E Sense | 7.95–9.05 | time stops | a pad and a swell | in at 7.95, resolving at 9.05 |
| F Exchange | 9.05–16.867 | driving, about 120.75 BPM | taiko, toms, staccato strings | falling figure 12.95; rising 14.55–15.60; riser to 16.867, then out |
| G Hit | 17.00 | one stab | full orchestra, low drums | 17.00, ring out by 17.55 |
| H Runaway | 17.60–24.817 | accelerando to 20.60 (to about 140 BPM), ritardando with the braking | rising ostinato, low brass swells | 17.60 start; accents 22.90, 23.65; out at 24.817 |
| I The web | 24.95–28.30 | silence through the stop; a warm major resolve | strings, a soft brass statement of the motif | in at 26.05 under the line; last chord 27.40; fade 28.00–28.30 |

At 121.5 BPM from 0.05, 7.95 is the downbeat of bar 5 (16 beats = 7.90 s); at 120.75 BPM from 9.05, so is 17.00. These two points are the contract; the composer owns the rest of the tempo map.

### 6.3 Stems and how they plug in

`CinemaAudio264` plays loops as beds (late clients get them at the right level; each restarts its file when it becomes audible) and phrases as one-shots (skipped if 0.25 s late). Each stem already has a gap row in the table:

| Gap key | Kind | Row | Delivery |
|---|---|---|---|
| `score323Pulse` | bed | 0.30–7.95, .22 | seamless 4-bar loop, 121.5 BPM |
| `score323Hero` | one-shot | 4.20, .30 | motif with the landing hit, ≤ 1.3 s |
| `score323Sense` | one-shot | 7.95, .25 | pad and swell, exactly 1.10 s |
| `score323Fight` | bed | 9.05–16.867, .24 | 8-bar loop, 120.75 BPM |
| `score323Hit` | one-shot | 17.00, .40 | stab and ring, ≤ 0.6 s |
| `score323Runaway` | one-shot | 17.60, .32 | 7.2 s, silent by 24.80 |
| `score323Resolve` | one-shot | 26.05, .22 | ≤ 2.25 s, silent by 28.30 |

### 6.4 Loudness against the beds

The train stays the bed. Music sits about 3 dB under the beds in Act I and 4 dB under in the fight (never over a contact transient), level with them in the runaway, up to 2 dB over in the strain (22.25–24.817, where it carries the emotion) and about 3 dB over the after-stop air. Under every line it stays at least 6 dB below the voice. The stab sits with the finisher stack, below `punch3`.

### 6.5 The stand-in until a score exists

The cut is finished without a score; the beds already do the music's jobs. The riding rumble and air are the pulse; the whine's four rising stages are the accelerando and its four falling stages the ritardando; screech and rope rhythm carry the strain; the two silences are the strongest musical moments the cut has; `shimmer` at 0.05 and 8.017 is the motif. The one row that exists only as a stand-in is the end pad (`airyHum` .10 × 0.85 under DLG_05); delete it when `score323Resolve` exists.

### 6.6 Where a score could come from (optional, nothing now)

1. **The Roblox licensed music library** (Creator Store, Audio, Music: tracks Roblox distributes for any experience, the pack-reveal route). No upload. Once Studio is back a person picks a track in the Toolbox, checks it plays in the experience and adds the id to `B` with a provenance comment. Without stems it plays as one one-shot from 0.05, and late clients miss it.
2. **An original composition** delivered as the stems above; needs an upload, so only with the owner's approval and an account in good standing.

Never music from the referenced films or games, an unlicensed track, an AI-cloned voice in a track, or lyrics.

## 7. Mix

### 7.1 Target levels per layer

The table's volumes are starting values. Only the voice files were measured, so the listening pass sets volumes to meet the "intended" column, not the reverse.

| Layer | Table vol | Intended, against the voice at 0 dB |
|---|---|---|
| Voice (gate open) | .75–1.00 | 0 dB, always intelligible |
| Finisher stack | 1.00 / .80 / .80 / .60 | about 0 dB peak, the loudest moment |
| Other contacts | .55–.90 | −2 to −6 dB peaks |
| Web fires | .42–.55 | −6 to −8 dB |
| Sticks, tauts | `goo` .18–.40, `rope` .15–.60 | −10 to −14 dB, quieter with distance |
| Footsteps, cloth | .12–.30 | −14 to −20 dB |
| Riding beds (R + W) | about .46 | −10 to −12 dB |
| Runaway beds | up to .97 summed | −6 to −8 dB |
| Screech | .25–.50 | −6 to −10 dB |
| Slowed world, after-stop air, pad | .03–.25 | −16 dB or quieter |

### 7.2 Hushes, dip and end fade

QA-AUD-03 requires beds silent in [16.88, 17.00] and [24.83, 24.95]; computed from the table, the summed bed level is exactly 0 in both without counting the built-in hush (section 8.4). The voice dip (0.7, instant) applies only while a line plays: never with the gate closed; with it open, in 5.30–7.99, 9.15–11.19, 14.60–15.51, 18.45–20.33 and 26.05–28.40, none of which holds the finisher or the stop. At the end the picture fades to black over 28.00–28.30 and C7 restores at 28.30; the air and pad fade over the same 0.30 s; DLG_05's speech ends at 28.16 and its file at 28.40; the restore leaves the audio, and `Destroy` at 28.50 finds everything silent.

### 7.3 Late joiners and cold clients

Only the two participants hear the cut, but either director can start late (`UltimateClient101.start` waits up to 3 s for `AssetStreaming310` on a just-equipped hero; `Start` may arrive late). One-shots more than 0.25 s behind are skipped: a client starting at 2.0 s misses the sting, plays the head snap 0.15 s late and hears the rest on time. Beds arrive at their correct level at once. A line more than 0.25 s late is skipped and, with D1, so is its caption; the dip still runs through that line's window (at most 2.69 s at 0.7). On a first-ever play the Attach preload is too late for the 0.05 sting; D4 moves it to director load (`12 Audio and Voice/Development Studies/Audio/Cold audio starts and loading priorities.md`). The 35 ids are library clips shared with other cuts, so many are already cached.

### 7.4 Player settings and mute

| Setting | Effect |
|---|---|
| Roblox volume or device mute | silence; never read or overridden; captions still show (gate open) |
| `Subtitles = false` | no captions; the voice plays |
| `VoiceLines = false` | no effect: it covers spawn, ability, hit and KO lines, and no cutscene consults it |
| `ReducedFlashes`, `CameraShake`, `HitFlash`, low graphics | visual only; audio unchanged |

### 7.5 Interruptions and teardown

`Destroy` (server `Stop`, respawn, actor removed, render error, the watchdog at `END + 4`) destroys the folder: every sound stops at once, nothing remains in SoundService and no later cue can fire (QA-LIF-02, QA-LIF-03). An error inside the audio step kills only the audio, with one warning.

### 7.6 The listening pass (Phase C)

When Studio is back, Phase C listens to the whole cut in the Edit harness on headphones and a small speaker at ordinary volume, gate closed (and open only if the owner opened it). Allowed without asking: volumes ±6 dB per row, speeds ±10 %, a swap to another `B` key of the same family (`servo` → `charge`), splitting a bed row to lower part of it under a line. Not allowed: moving an L time, an id outside the bank, opening the gate, adding a score. Each change goes in `build log.md` with before, after, device and reason; untested suggestions stay apart from findings (`12 Audio and Voice/Development Studies/Audio/Audio review evidence and listening notes.md`). Listen for: seamless rumble loops; a whine that reads as a motor; scrape slices that are not empty at their start (a slow file attack would empty a 0.15 s slice); two truly empty silences; an unclipped finisher that is the loudest moment; the audible L/R pitch alternation in the stitch.

### 7.7 QA mapping (⟂C8)

| Test | For this table |
|---|---|
| QA-AUD-01 | every non-nil id resolves to a `B` key whose id is in `Sound135.Bank` (35 keys), or to `SpiderVO_DLG01`…`05` with the gate open; gap keys must be `nil` |
| QA-AUD-02 | gate closed: no 323 captions. Open: five, text and window as section 5.2, real clock; a start at 6.0 s shows no DLG_01 caption (D1) |
| QA-AUD-03 | summed bed level 0 in both windows, sampled at ≥ 240 Hz |
| QA-LIF-02/03 | no `CinemaAudio264` folder after teardown; no Sound playing one frame after `Destroy` at 3.0, 12.0, 17.02, 24.0 |

## 8. The complete `Q.Spider323` table

### 8.1 Where it goes

In `RS.SpiderCombat.CinemaCues264`, after backing it up as `ServerStorage.UltimateBackups.CinemaCues264_pre323s`:

1. Inside the `B` literal, after its last line (`glass = nil, engine = nil, …`), add this documentation line (the keys are `nil`; nothing changes at run time):

```lua
	-- 323 named gaps (Spider-Man Ultimate 323 chapter C5): no approved id in the place yet; nil plays silence
	cityDistant = nil, brakeSqueal = nil, score323Pulse = nil, score323Fight = nil, score323Hero = nil, score323Sense = nil, score323Hit = nil, score323Runaway = nil, score323Resolve = nil,
```

2. Insert the block of section 8.2 immediately before the final `return Q`.

The director attaches it as C7 §5 specifies: `pcall(CinemaAudio264.Attach, self, C.AudioView, CinemaCues264.Spider323)`, where `C.AudioView` carries the real-time event map, `C.Subtitles` and the duration.

### 8.2 The block

The table holds 56 bed rows (53 sounding, 3 named gaps), 168 cue rows (160 sounding, 8 named gaps) and 5 voice rows behind the gate. It is the file validated in section 8.4, unchanged.

```lua
-- 323: Spider-Man T ultimate "The Last Train" (SmashBrain/04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323, chapter C5). Sound135 ids only;
-- nil = named gap (silence); nothing uploaded. REAL seconds on the 60 fps grid (n/60 = frame n). Beds end one frame before
-- 16.88 and 24.83 (the two silences); hush = "contact" guards the first. Pitch moves are staged bed rows. Rows the
-- hold catch-ups delay by more than a frame sit where the picture shows them (C7 C.EventsReal).
-- Voice gate (C5 section 5.1): the DLG files are Eleven Labs AI speech. true ONLY after the owner confirms the voice is not
-- a clone of a real person; then add SpiderVO_DLG01/04 (C5 section 8.3). false = no voice, no subtitles.
local SPIDER323_VO = false
Q.Spider323 = { hush = "contact", stop = 28.3, -- C7: black at 28.30, restore at 28.30
	beds = {
		-- R: rumble (drone): level follows the camera, speed follows the train
		{ B.drone, .26, .42, 0.10, 1.75, 1.60, .10 }, -- S00-S01 approaching the long lens
		{ B.drone, .12, .40, 1.65, 2.65, .10, .10 }, -- S02 far below the perch
		{ B.drone, .20, .45, 2.60, 3.30, .35, .08 }, -- S03 passing beneath; out for the swan hold
		{ B.drone, .30, .45, 3.60, 5.15, 1.40, .10 }, -- S03-S04 growing as he nears it
		{ B.drone, .30, .45, 5.05, 7.95, .10, .10 }, -- riding, cruise 36
		{ B.drone, .07, .25, 7.95, 9.05, .10, .03 }, -- S06 slow motion: about 20 %, pitched down
		{ B.drone, .30, .45, 9.05, 1012 / 60, .05, .06 }, -- riding; out before the finisher
		{ B.drone, .14, .52, 13.40, 14.55, .06, .08 }, -- S08b close (adds to the row above)
		{ B.drone, .30, .45, 17.15, 17.75, .40, .15 }, -- back after the hit
		{ B.drone, .36, .55, 17.60, 20.75, .30, .15 }, -- runaway, 54
		{ B.drone, .18, .60, 19.10, 19.90, .25, .25 }, -- S12a pass-by swell (adds)
		{ B.drone, .30, .48, 20.60, 22.35, .15, .10 }, -- braking 54 to 47
		{ B.drone, .26, .40, 22.25, 23.75, .10, .10 }, -- braking 47 to 18
		{ B.drone, .22, .32, 23.65, 1489 / 60, .10, .03 }, -- braking 18 to 0; out for the stop
		-- W: air (windBuild)
		{ B.windBuild, .10, .55, 0.30, 1.75, .60, .10 }, -- S01 open air at 66 studs
		{ B.windBuild, .20, .60, 1.65, 2.65, .10, .10 }, -- S02 wind high up
		{ B.windBuild, .22, .80, 2.60, 3.35, .25, .08 }, -- S03 the fall
		{ B.windBuild, .16, .70, 3.30, 3.65, .03, .05 }, -- S03 the swan hold: the wind alone
		{ B.windBuild, .26, 1.00, 3.55, 4.25, .25, .08 }, -- S03 head-down dive
		{ B.windBuild, .22, .95, 4.20, 5.15, .05, .10 }, -- S04 the swing
		{ B.windBuild, .16, .70, 5.05, 7.95, .10, .10 }, -- riding air
		{ B.windBuild, .03, .40, 7.95, 9.05, .10, .03 }, -- S06 slowed
		{ B.windBuild, .16, .70, 9.05, 13.45, .05, .08 }, -- riding air
		{ B.windBuild, .30, .95, 13.35, 14.60, .06, .08 }, -- S08b the wind loud
		{ B.windBuild, .16, .70, 14.50, 1012 / 60, .06, .06 }, -- riding air; out before the finisher
		{ B.windBuild, .16, .70, 17.15, 17.75, .40, .15 }, -- back after the hit
		{ B.windBuild, .22, .90, 17.60, 20.75, .25, .15 }, -- runaway air
		{ B.windBuild, .18, .80, 20.60, 23.10, .15, .10 }, -- braking
		{ B.windBuild, .12, .60, 23.00, 1489 / 60, .10, .03 }, -- braking; out for the stop
		{ B.windBuild, .12, .55, 25.20, 28.30, 1.00, .30 }, -- S15-S16 after the stop; fades with the picture
		-- X: rush (vortex)
		{ B.vortex, .16, 1.15, 3.80, 4.95, .30, .15 }, -- the dive and the swing at speed
		{ B.vortex, .16, 1.20, 13.35, 14.60, .08, .08 }, -- S08b the hang
		{ B.vortex, .16, 1.30, 17.70, 20.75, .60, .20 }, -- runaway
		{ B.vortex, .22, .85, 19.10, 19.90, .20, .40 }, -- S12a the pass-by roar
		-- M: motor whine (servo), staged up then down
		{ B.servo, .14, .85, 17.60, 18.15, .08, .25 },
		{ B.servo, .17, .98, 17.90, 18.60, .25, .25 },
		{ B.servo, .20, 1.12, 18.35, 19.05, .25, .25 },
		{ B.servo, .22, 1.25, 18.80, 20.75, .25, .20 }, -- 54 studs/s plateau
		{ B.servo, .20, 1.14, 20.55, 22.30, .20, .20 }, -- the first strands take load
		{ B.servo, .16, .95, 22.10, 22.95, .20, .10 }, -- full strain
		{ B.servo, .14, .90, 22.90, 23.70, .05, .15 }, -- the surge after L1 snaps
		{ B.servo, .10, .72, 23.55, 24.70, .15, .40 }, -- dying under the screech
		-- K: brake screech (sawScrape), pitch falling with the speed
		{ B.sawScrape, .25, 1.10, 21.80, 22.30, .30, .05 }, -- S13 sparks begin under the nose
		{ B.sawScrape, .45, 1.00, 22.25, 23.10, .05, .08 }, -- S14a
		{ B.sawScrape, .40, .90, 23.05, 23.75, .05, .08 }, -- S14b
		{ B.sawScrape, .50, .80, 23.70, 1489 / 60, .05, .03 }, -- S14c, cut dead for the stop
		-- H: hum (airyHum)
		{ B.airyHum, .25, .60, 7.95, 9.05, .10, .03 }, -- S06 the muffled world (brief)
		{ B.airyHum, .10, .85, 26.05, 28.30, 1.20, .30 }, -- score stand-in; remove when 323M exists
		-- slices: timed scrapes (a one-shot cannot be stopped on time)
		{ B.sawScrape, .20, 1.60, 5.10, 5.25, .02, .05 }, -- C-04 the landing skid
		{ B.sawScrape, .30, 1.40, 790 / 60, 802 / 60, .02, .05 }, -- S08a his body over the roof edge (13.17-13.37)
		{ B.sawScrape, .12, 2.20, 13.65, 13.75, .01, .03 }, -- S08b toes brush the undercarriage
		{ B.sawScrape, .12, 2.20, 14.15, 14.25, .01, .03 }, -- S08b second brush
		{ B.sawScrape, .30, 1.20, 17.50, 17.65, .01, .06 }, -- C-27 the target's skid on the nose roof
		-- named gaps (C5 sections 2.3, 6)
		{ B.cityDistant, .12, 1, 25.20, 28.30, 1.50, .30 },
		{ B.score323Pulse, .22, 1, 0.30, 7.95, .60, .10 },
		{ B.score323Fight, .24, 1, 9.05, 1012 / 60, .05, .06 },
	},
	cues = {
		-- B0 cold open
		{ 0.05, B.shimmer, .50, 1.30 }, -- the spider-sense sting
		-- B2 the hero
		{ 1.85, B.cloth, .12, 1.40 }, -- head snaps down to the train
		{ 2.20, B.cloth, .25, 1.10 }, -- rise into LAUNCH_COIL
		{ 2.25, B.dirt, .12, 1.60 }, -- C-01 the right hand leaves the capstone
		-- B3 the leap
		{ 2.65, B.dirt, .22, 1.30 }, -- C-02 / C-03 push-off grit
		{ 2.70, B.whoosh, .50, .75 }, -- the leap
		{ 3.60, B.cloth, .20, 1.20 }, -- out of the swan: the tuck begins
		{ 3.85, B.whoosh, .45, .70 }, -- the frame rights
		{ 4.20, B.score323Hero, .30, 1 }, -- named gap
		-- B4 the arrival
		{ 4.25, B.zip, .55, 1.50 }, -- W-A fire
		{ 4.35, B.goo, .18, 1.10 }, -- W-A sticks on the far facade
		{ 4.40, B.rope, .45, 1.00 }, -- W-A taut
		{ 4.60, B.whoosh, .30, 1.15 }, -- the bottom of the arc
		{ 4.90, B.whoosh, .45, 1.20 }, -- W-A release
		{ 4.95, B.cloth, .22, 1.30 }, -- the tuck flip
		{ 5.10, B.thud, .55, 1.00 }, -- C-04 the landing
		{ 5.10, B.dirt, .35, 1.00 },
		-- B5 the standoff
		{ 5.40, B.cloth, .22, 1.00 }, -- the target turns
		{ 5.55, B.thud, .16, 1.90 }, -- C-05 pivot plant
		{ 5.85, B.thud, .16, 1.90 }, -- C-06 pivot plant
		{ 6.20, B.cloth, .12, 1.40 }, -- the wrist flick
		{ 6.60, B.thud, .25, 1.80 }, -- C-07 step on metal
		{ 6.95, B.thud, .25, 1.80 }, -- C-08 step on metal
		{ 7.30, B.cloth, .20, .90 }, -- the lunge wind-up
		{ 7.75, B.swishThin, .35, .85 }, -- the lunge launches
		{ 7.85, B.thud, .22, 1.60 }, -- the lunge foot plants
		-- B6 the sense
		{ 7.95, B.score323Sense, .25, 1 }, -- named gap
		{ 481 / 60, B.shimmer, .35, .90 }, -- sense ripple: the sting, slowed (8.017)
		{ 8.20, B.heartbeat, .40, 1 }, -- named gap
		{ 8.70, B.heartbeat, .40, 1 }, -- named gap
		{ 9.05, B.whoosh, .60, .80 }, -- real time; C-09 the fist passes 9.10
		-- B7 the exchange
		{ 9.25, B.cloth, .15, 1.20 }, -- guard up
		{ 9.30, B.swishThin, .25, 1.30 }, -- the jab extends
		{ 9.40, B.punch, .60, 1.10 }, -- C-10 jab on the guard
		{ 575 / 60, B.swishThin, .25, 1.20 }, -- the cross extends (9.583)
		{ 9.70, B.punch2, .65, 1.00 }, -- C-11 cross on the guard
		{ 9.95, B.cloth, .20, .95 }, -- heel anticipation
		{ 614 / 60, B.whoosh, .45, 1.30 }, -- the spin (10.233)
		{ 10.40, B.punch3, .85, 1.05 }, -- C-12 heel on the guard
		{ 10.40, B.body, .55, 1.10 },
		{ 10.40, B.cracky, .30, 1.20 }, -- the guard breaks
		{ 10.70, B.zip, .50, 1.40 }, -- W-P fire
		{ 10.75, B.gooSmall, .30, 1.20 }, -- W-P sticks on the chest
		{ 10.85, B.rope, .50, 1.05 }, -- W-P yank
		{ 10.85, B.whoosh, .25, 1.30 }, -- the target lurches in
		{ 10.95, B.cloth, .20, 1.00 }, -- anticipation crouch
		{ 11.00, B.thud, .18, 1.80 }, -- the target's stumble step
		{ 668 / 60, B.swishThin, .30, .95 }, -- the uppercut rises (11.133)
		{ 11.25, B.punch3, .90, .90 }, -- C-13 the uppercut
		{ 11.25, B.whooshSlam, .45, 1.10 }, -- the launch
		{ 11.55, B.cloth, .25, 1.10 }, -- he coils low
		{ 11.80, B.swishThin, .18, .75 }, -- target turns over at the apex
		{ 12.40, B.cloth, .18, .90 }, -- HAMMER_RAISE
		-- B8 the reversal
		{ 12.80, B.heavySwing, .55, 1.00 }, -- the hammer comes down
		{ 12.95, B.punch3, .90, .85 }, -- C-14 the enemy's blow (lower)
		{ 12.95, B.body3, .65, .95 },
		{ 782 / 60, B.whoosh, .25, .90 }, -- thrown east over the edge (13.033)
		{ 13.25, B.thud, .45, 1.00 }, -- C-15 the target lands
		{ 13.30, B.thud, .30, 1.50 }, -- C-16 his hand catches the edge
		{ 13.75, B.thud, .25, 1.80 }, -- C-17 step to the edge
		{ 13.90, B.cloth, .15, 1.30 }, -- right hand reaches, misses
		{ 14.05, B.thud, .25, 1.80 }, -- C-18 step to the edge
		{ 14.20, B.cloth, .18, .90 }, -- the stomp wind-up
		{ 14.30, B.cloth, .15, 1.20 }, -- right arm back to fire
		-- B9 the vault
		{ 14.55, B.zip, .55, 1.35 }, -- W-V fire
		{ 878 / 60, B.goo, .18, 1.05 }, -- W-V sticks on the west wall (14.633)
		{ 14.70, B.rope, .55, .95 }, -- W-V taut
		{ 883 / 60, B.cloth, .18, 1.20 }, -- he lets go of the edge (14.717)
		{ 14.75, B.clang, .40, 1.00 }, -- C-19 the stomp hits empty metal
		{ 14.80, B.thud, .20, 2.00 }, -- C-20 wall step
		{ 14.85, B.thud, .16, 1.70 }, -- the target stumbles
		{ 14.90, B.thud, .20, 2.10 }, -- C-20 wall step
		{ 15.20, B.whoosh, .45, 1.10 }, -- W-V release
		{ 15.20, B.whipSwish, .30, 1.10 }, -- the line whips back to the wall
		{ 15.25, B.cloth, .20, 1.30 }, -- the back-tuck
		{ 15.60, B.thud, .50, 1.00 }, -- C-21 lands behind the enemy
		{ 15.60, B.dirt, .20, 1.10 },
		{ 15.80, B.thud, .16, 1.90 }, -- the target pivots
		-- B10 the finisher
		{ 16.05, B.zip, .50, 1.30 }, -- W-Y1
		{ 965 / 60, B.zip, .50, 1.45 }, -- W-Y2 (16.083)
		{ 16.10, B.gooSmall, .35, 1.15 }, -- both stick on the chest
		{ 16.20, B.rope, .60, 1.00 }, -- the yank
		{ 16.20, B.whoosh, .35, 1.20 }, -- the target is jerked forward
		{ 16.30, B.cloth, .30, 1.30 }, -- the run
		{ 16.30, B.thud, .20, 1.90 }, -- C-22 right foot
		{ 16.35, B.thud, .16, 1.60 }, -- the target's stagger step
		{ 16.45, B.thud, .20, 2.00 }, -- C-23 left foot
		{ 16.50, B.thud, .16, 1.60 }, -- the target's stagger step
		{ 16.60, B.whoosh, .50, .90 }, -- C-24 the spring
		{ 17.00, B.punch3, 1.00, .85 }, -- C-25 DAMAGE
		{ 17.00, B.cracky2, .80, .90 },
		{ 17.00, B.deepBoom, .80, 1.00 },
		{ 17.00, B.sub, .60, .80 },
		{ 17.00, B.score323Hit, .40, 1 }, -- named gap
		{ 17.15, B.whoosh, .30, .85 }, -- the target flies toward the nose
		{ 1040 / 60, B.thud, .40, 1.10 }, -- C-26 he lands (17.333)
		{ 1040 / 60, B.dirt, .18, 1.10 },
		{ 17.50, B.clang, .55, .90 }, -- C-27 the slam on the nose roof
		{ 17.50, B.debris, .45, 1.00 },
		{ 17.50, B.body3, .35, .90 },
		-- B11 the runaway
		{ 17.60, B.arcing, .50, .90 }, -- the cab seams spark
		{ 17.60, B.clang, .35, .55 }, -- the lurch: the cars pitch
		{ 17.60, B.score323Runaway, .32, 1 }, -- named gap
		{ 1057 / 60, B.discharge, .45, 1.00 }, -- (17.617)
		{ 17.95, B.cloth, .12, 1.20 }, -- he looks forward
		-- B12 the run
		{ 19.15, B.arcing, .30, 1.00 }, -- sparks trailing from the cab (S12a)
		{ 19.90, B.thud, .22, 1.90 }, -- a run step on the Nose car
		{ 19.95, B.zip, .55, 1.30 }, -- W-Z fire (C-28)
		{ 20.00, B.goo, .30, 1.20 }, -- W-Z sticks on the nose edge
		{ 20.00, B.rope, .40, 1.15 }, -- the line takes him
		{ 20.05, B.whoosh, .35, 1.25 }, -- the zip over the roof
		{ 1207 / 60, B.zip2, .45, 1.60 }, -- W-N1 the pin shot (20.117)
		{ 1210 / 60, B.goo, .40, 1.00 }, -- the pin splat on the chest (20.167)
		{ 20.30, B.thud, .50, 1.00 }, -- C-29 lands on the front edge
		{ 20.40, B.cloth, .22, 1.10 }, -- drops over the edge
		{ 20.60, B.thud, .35, .85 }, -- C-30 braced, back to the glass
		-- B13 the stitch: fire (zip2), stick +5 frames (goo), taut +21 more (rope); R lower, L higher
		{ 20.70, B.zip2, .42, 1.40 }, -- R1 (W-S1)
		{ 1247 / 60, B.goo, .22, 1.15 },
		{ 20.90, B.zip2, .42, 1.55 }, -- L1 (W-S2)
		{ 1259 / 60, B.goo, .22, 1.25 },
		{ 21.10, B.zip2, .42, 1.45 }, -- R2 (W-S3)
		{ 1268 / 60, B.rope, .30, .95 }, -- R1 taut
		{ 1271 / 60, B.goo, .22, 1.15 },
		{ 21.30, B.zip2, .42, 1.60 }, -- L2 (W-S4)
		{ 1280 / 60, B.rope, .30, .98 }, -- L1 taut
		{ 1283 / 60, B.goo, .22, 1.25 },
		{ 21.50, B.zip2, .42, 1.50 }, -- R3 (W-S5)
		{ 1292 / 60, B.rope, .30, 1.00 }, -- R2 taut
		{ 1295 / 60, B.goo, .22, 1.15 },
		{ 21.70, B.zip2, .42, 1.65 }, -- L3 (W-S6)
		{ 1304 / 60, B.rope, .30, 1.03 }, -- L2 taut
		{ 1307 / 60, B.goo, .22, 1.25 },
		{ 21.90, B.zip2, .42, 1.55 }, -- R4 (W-S7)
		{ 1316 / 60, B.rope, .30, 1.05 }, -- R3 taut
		{ 1319 / 60, B.goo, .22, 1.15 },
		{ 22.10, B.zip2, .42, 1.70 }, -- L4 (W-S8)
		{ 1328 / 60, B.rope, .30, 1.08 }, -- L3 taut
		{ 1331 / 60, B.goo, .22, 1.25 },
		-- B14 the stop: the rope rhythm continues about every 0.2 s
		{ 22.30, B.dirt, .22, .90 }, -- C-30 the feet start to slide
		{ 1340 / 60, B.rope, .30, 1.10 }, -- R4 taut (22.333)
		{ 1352 / 60, B.rope, .30, 1.12 }, -- L4 taut (22.533)
		{ 22.70, B.rope, .25, .80 }, -- strain
		{ 22.90, B.whipSwish, .45, 1.00 }, -- L1 snaps
		{ 22.90, B.cloth, .25, 1.20 }, -- his left arm flies back
		{ 22.95, B.clang, .22, .65 }, -- the surge
		{ 23.00, B.zip2, .45, 1.50 }, -- L5 re-fire (W-S9)
		{ 1385 / 60, B.goo, .22, 1.20 }, -- L5 sticks (23.083)
		{ 23.20, B.rope, .15, .84 }, -- strain (S14b, far)
		{ 1406 / 60, B.rope, .30, 1.05 }, -- L5 taut (23.433)
		{ 23.65, B.whipSwish, .40, 1.05 }, -- R1 snaps
		{ 23.70, B.clang, .18, .65 }, -- the second surge
		{ 23.75, B.zip2, .42, 1.45 }, -- R5 re-fire (W-S10)
		{ 1430 / 60, B.goo, .20, 1.20 }, -- R5 sticks (23.833)
		{ 23.95, B.rope, .15, .82 }, -- strain
		{ 1451 / 60, B.rope, .30, 1.00 }, -- R5 taut, eight strands (24.183)
		{ 24.35, B.rope, .22, .78 }, -- strain, close again (S14c)
		{ 24.55, B.rope, .22, .84 }, -- last strain
		{ 24.95, B.thud, .70, .70 }, -- the stop
		{ 25.00, B.steam, .35, 1.00 }, -- the release
		-- B15 the edge
		{ 25.30, B.ropeSlide, .20, .70 }, -- the strands lose tension
		{ 25.30, B.cloth, .25, .90 }, -- his arms drop
		{ 25.50, B.cloth, .15, .80 }, -- the slump
		{ 25.60, B.goo, .22, .75 }, -- the cocoon wraps the target
		{ 25.70, B.exhale, .30, 1 }, -- named gap: one breath
		{ 26.05, B.score323Resolve, .22, 1 }, -- named gap
		{ 26.10, B.cloth, .15, 1.00 }, -- he looks back at the cocoon
		{ 26.30, B.cloth, .18, .95 }, -- he straightens
		-- B16 the web
		{ 27.40, B.cloth, .15, 1.20 }, -- the salute
	},
	-- vo {at, attribute, exact subtitle, file length = subtitle window, volume}
	vo = SPIDER323_VO and {
		{ 5.30, "SpiderVO_DLG01", "Rooftop fight? Real original.", 2.69, .85 },
		{ 9.15, "SpiderVO_DLG02", "Little too slow!", 2.04, 1.00 },
		{ 14.60, "SpiderVO_DLG04", "Heads up!", 0.91, .75 },
		{ 18.45, "SpiderVO_DLG03", "Got a plan. Mostly.", 1.88, .90 },
		{ 26.05, "SpiderVO_DLG05", "That should hold. Nice view, though.", 2.35, 1.00 },
	} or {},
}
```

### 8.3 The attribute lines (only when the gate opens)

Run once in the command bar, in Edit mode, after the owner's "stock or designed" answer and `SPIDER323_VO = true`. Both ids already exist in the place; nothing is uploaded. Log before and after values; DLG02/03/05 already exist.

```lua
local SC = game:GetService("ReplicatedStorage"):WaitForChild("SpiderCombat")
SC:SetAttribute("SpiderVO_DLG01", "rbxassetid://77175360359742")
SC:SetAttribute("SpiderVO_DLG04", "rbxassetid://111000855586601")
```

### 8.4 Verified offline

- **Parses:** the saved `CinemaCues264` with the gap line and this block inserted parses in StyLua 2.5.2.
- **Ids:** every `B.<key>` used was resolved against the saved `B` literal: 35 keys, all with `Sound135` ids; 10 gap keys, all `nil`. No other id appears.
- **Grid:** every cue time and bed edge is a whole 60 fps frame.
- **Silences:** summed bed level exactly 0 in [16.88, 17.00] and [24.83, 24.95] (480 samples each, built-in hush not counted).
- **Density:** at most 15 one-shot starts in any second (16.05–17.05) and 7 audible beds (22.29 s); a few dozen live Sounds at most.
- **Not verified:** how anything sounds, and run-time behaviour inside a live `CinemaAudio264`.

### 8.5 Phase C steps (build order step 7)

1. Back up `CinemaCues264` as `UltimateBackups/CinemaCues264_pre323s`.
2. Add the gap line inside `B`; paste the block before `return Q`; leave `SPIDER323_VO = false`.
3. Confirm `SpiderDirector323` attaches `Spider323` through `C.AudioView` and implements D1, D4 and D5 (D2 and D3 are already in C7).
4. In the harness, run 0 → 28.5 with audio on: no `CinemaAudio264` warning; QA-AUD-01…03 pass; every one of the 35 ids reports loaded (the reopened place must still match the save, and a library clip can be withdrawn).
5. The listening pass (section 7.6), every change logged.
6. Only if the owner opens the gate: set the flag, run section 8.3, rerun QA-AUD-02 with voice and listen to the five lines in place.
7. Never save or publish; remind the owner: Ctrl+S, then Publish.

## Open questions for the lead

1. **Voice gate.** Is the Spider-Man voice a clone of a real person? *Default: unknown, so closed; `SpiderVO_DLG01/04` not added.*
2. **Live uses of the same files** (319/316 lines, `SpiderVO_*` gameplay lines). *Default: untouched by 323; the lead asks the same question.*
3. **Two silences with one `hush`.** *Default: bed windows end a frame early; `hush = "contact"` kept as a guard; `CinemaAudio264` unchanged.*
4. **D1** (late-client captions) is not yet in C7. *Default: C7's director adds it; without it QA-AUD-02 fails for late clients when the gate is open.*
5. **D4** (early audio preload): C7 preloads meshes only. *Default: add the 35 ids at director module load.*
6. **Table form against C7's expectation** (`stop = "returnCover"`, VO by `dlg01…05`, cues by event name through `C.EventsReal`). *Default: keep this table's numbers: they resolve to the same times, the four catch-up rows already use the drawn times, and a missing event name cannot silently drop a row.*
7. **`servo` as the whine.** *Default: keep it; swap the eight M rows to `charge` if it loops as a pulse.*
8. **Unheard ids.** *Default: the listening pass adjusts within section 7.6 and logs every change.*
9. **The score.** *Default: named gap, beds stand in; a later track from the Roblox licensed library or an original commission; never film music or lyrics.*
10. **Built-in `rbxasset://` sounds** are in the game but not in `Sound135`. *Default: unused, to keep QA-AUD-01 as written.*

## Conflicts

1. **"Owner's own recordings" is inaccurate.** Brief §2 and Appendix A, the 316/319 cue comments, `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md` and C6 call the lines owner recordings; the files carry Eleven Labs credentials (`trainedAlgorithmicMedia`). Handled by the gate; the record needs correcting.
2. **The lead's two instructions conflict if the voice is a clone.** Default: gate closed until the owner answers.
3. **Brief §9.1 adds `SpiderVO_DLG01/04`;** this chapter defers both until the gate opens.
4. **Brief times between frames** (9.59, 10.24, 11.13, the 14.63 stick, 14.72, 16.09, 17.62, 20.12, the +0.08 s stitch sticks, the 0.12 s hush lead) are written as the nearest frame; C2, C4 and C7 own the final frames.
5. **QA-AUD-02 against `CinemaAudio264` for late clients:** it captions lines its LATE rule skips; fixed by D1 (⟂C7).
6. **Subtitle clock:** 319 used the warped clock; brief §8.2 requires real t; D2, which C7 §3.1 already specifies.
7. **One `hush` field, two silences:** met by bed windows, a deviation in mechanism, not outcome.
8. **Stitch taut times are C4's** (not yet written); the table uses stick + 21 frames (0.35 s, inside the brief's 0.3–0.4 s); reconciliation moves the `rope` rows if C4 differs.
9. **C7 §9 adds `SpiderVO_DLG01/04` unconditionally** ("set only if absent"); the gate defers them.
10. **C7 expects `stop = "returnCover"`, VO placed by `dlg01…05` and the stop silence as beds ending at `hushStop` with a 0.01 s fade.** This table uses `stop = 28.3` (so the last beds fade with C7's own 28.00–28.30 fade instead of ending at 28.00), the same locked VO times as numbers, and beds ending one frame before `hushStop`, because a bed ending exactly at 24.833 is still audible at 24.83, where the QA-AUD-03 window starts.
11. **The brief's restore at ≥ 28.15 became 28.30 in C7** (its conflict K4); section 7.2 follows C7.

## Ledger adoptions

To be added in the reconciliation pass (02 §6): every ledger entry naming C5, adopted (where) or rejected (why). No ledger existed when this chapter was written.

## Reference receipts

| # | Source | Time or file | Mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1 | M2, *Spider-Man 2* (2004), the train stop | — | memory | a stop's sound arc: a building screech, lines letting go one by one, sudden quiet, exhaustion in near silence | music, dialogue, any recorded sound | no footage or audio in the vault |
| R2 | M4, *The Amazing Spider-Man 2* (2014), the Times Square slowed moment | — | memory | slowed time as a muffled, lowered world with one clear tone, then a hard return | the score, dialogue | memory |
| R3 | M1, *Spider-Man 2* (2004), the elevated-train fight | — | memory | wind and rumble as the constant floor, louder when he is thrown off the side | the soundtrack | memory |
| R4 | Marvel Rivals trailer, `04 Characters and Pop Culture/Directed Production/Character Direction/Media/sP5IMuE_wCM.mp4` | 14.8–16.9, 18.3–20.8, 25.8–27.3 s | audio envelope measured (50 ms), not listened | short 8–10 dB dips of 0.10–0.15 s before accents (about 19.05 and 25.85 s): support for a dry beat | any sound; the mix includes music, so a dip may be an edit | measurement only |
| R5 | Owner quality-bar videos, `01 Cutscenes/References/cutscene-vfx/videos/` (nine) | whole files | envelope measured, not listened | two have silent tracks; the two short anime-style cutscenes are dense, loud mixes (median about −7 and −6 dB) with no deep pre-impact silences found | nothing | crude detector |
| R6 | `Blender/Spider197/audio/SP_DLG_0*.mp3` | whole files | measured (PyAV) and C2PA manifests read | section 5.2's lengths, speech windows, volumes; section 5.1's provenance | no listening | voice source unknown |
| R7 | `Blender/HeroVO321/manifest.json` | 37 rows | read | the `ivc` tag on 2026-10-21 exports | — | not Spider-Man files |
| R8 | `CinemaAudio264`, `CinemaCues264`, `Sound135`, `SpiderDirector319`, `UltimateClient101`, `MenuArcade310`, `DailyShop192` (recovery save) | named modules and functions | code read, offline | sections 1.2, 1.3, 6.1, 7 | — | the save, not the live place; Phase C re-checks |
| R9 | Derek Lieu on trailer sound, via `01 Cutscenes/Directed Production/Direction and Trailers/08 Sound direction and honest audio review.md` | — | vault summary of a first-person account | give each sound a job; leave space around important sounds; world sound apart from editorial accents | — | the note says no audio was reviewed |
| R10 | `12 Audio and Voice/Development Studies/Audio/` (18 notes, index), `14 Studio Production/Agents/Audio Design Specialist.md`, `01 Cutscenes/Production Guides/Cinematic master prompt.md` §10, `12 Audio and Voice/SMASH Production/Hero voice lines.md`, `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md` | — | read | the laws, the review method, the line history | — | guidance, not tested SMASH behaviour |
| R11 | `Blender/Spider197/SHARED.md`, `BRIEF_owner.txt`, `FX/FX_MANIFEST.md` | dialogue table, voice rules, 197 sound plan | read | exact subtitle texts and lengths; the 197 brief's request for an original performance with no imitation of a particular actor (kept in 5.5) | the 197 ducking of other SoundGroups (`CinemaAudio264` deliberately never touches them) | — |
| R12 | `chapters/C7 Technical implementation and data.md` §3.1, §3.3, §5.6–5.7, §9; `chapters/C6 Movie reference breakdowns.md` | — | read | the real-time event map and catch-up rates, the end fade and restore, the attach form; C6's audio hand-offs (all consistent) | — | read while both were being finalised |
