---
title: "Battle Beast Ultimate 324 — C5 Audio, music and voice"
tags: [battle-beast, thragg, ultimate, cutscene, phase-b-chapter, audio, music, voice, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C5 Audio, music and voice

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [Audio production studies](../../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/INDEX.md) · [Audio Design Specialist](../../../../14%20Studio%20Production/Agents/Audio%20Design%20Specialist.md) · [Hero voice lines](../../../../12%20Audio%20and%20Voice/SMASH%20Production/Hero%20voice%20lines.md) · precedent [Spider-Man 323 C5](../../Spider-Man%20Ultimate%20323/chapters/C5%20Audio%20music%20and%20voice.md) · [Battle Beast](../../Battle%20Beast.md) · [Thragg](../../Thragg.md)

This chapter designs the sound of "WORTHY ADVERSARY" so that the clash is heard the way the owner described it: two heroes approaching, time stretching as they close, then "their huge boom" and Battle Beast's win. It owns the `CinemaCues264.Q.Beast324` table that `CinemaAudio264` plays (beds, cues, hush, stop, voice rows), its Thragg variant `Q.Beast324Thragg`, the one key added to the bank, the music plan (a named gap with a stand-in), the slow-motion treatment, the mix and the QA-AUD mapping. Every sound is already in the place. Nothing is uploaded.

## 0. Status, sources and conventions

### 0.1 Constraints this chapter meets

- **No uploads**, voice included. All 36 sounds are Roblox audio-library clips in the shared bank `Sound135` ("public, usable in any experience"). 35 are already keys of `B`; the 36th, `whomp` (9126088815), is a `Sound135` clip the place already plays (`Q.Sukuna314`, the kit's `BB.slam`) and is added to `B` as a key (section 12.1).
- **Voice only from existing attributes, no new clones**: `HeroVO_BattleBeast_Ability2` (batch 4, in the save) and, for a Thragg target, `HeroVO_Thragg_Kill_2` (batch 5, newer than the save; Phase C confirms, section 8.6).
- **Moderation-safe, plain white subtitles** only while a real line plays (owner rules 2026-10-11 and 2026-10-12; brief §1.2-8, -12); one attribute key contains "Kill" (conflict 4).
- **No mid-line comments** in the pasted block (323 build log; QA-CON-05).

### 0.2 What was read, measured and not done

- **Offline only, no Studio.** The recovery save `RobloxGames/Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` was parsed with `su323anim/tools/rbxl.py` (Python `-I`, scratch `%LOCALAPPDATA%\Temp\claude\bb324\c5`): `CinemaAudio264`, `Sound135` and `VoiceLines214` read in full; the kit's `Cues135F` (`BB.*`) and `Pack135F` in part; the `ReplicatedStorage.SpiderCombat` attributes decoded (207 `HeroVO_*`, 41 heroes). Staged sources read: `Pending323/spider323/src/CinemaCues264.lua` (the installed 323 version, with `Q.BattleBeast281`, `Q.Invincible279`, `Q.Sukuna314`), `Q_Spider323.lua`, and the audio code of `SpiderDirector323.lua` and `SpiderChoreography323.lua`.
- **Measured, not heard:** the Battle Beast and Thragg voice files with PyAV (section 8.4). **No listening:** every volume and speed is a proposal until Phase C hears it (`01 Cutscenes/Directed Production/Direction and Trailers/08 Sound direction and honest audio review.md`). The library clips' lengths are unknown offline, which matters for two tails (sections 5.5, 6.3).
- **Other chapters** did not exist yet: their times use the brief's nominal values, marked ⟂ (section 7.1).

### 0.3 Conventions

Times are **real seconds** t (0 = `startedAt`), never τ: sound runs on real time (brief §8.1). Every cue time and bed edge sits on the 60 fps grid (a multiple of 0.05 or `n/60`); the validator in section 12.3 checks it against the brief's event table. Rows are written against the **event names of brief §8.3** (`"land1"`, `{"clash", -.15}`) wherever a row belongs to an event, so a reconciled event moves its sounds with it; free foley with no event of its own is written as a number. **vol** is `Sound.Volume`, **speed** is `PlaybackSpeed` (pitch and length together). Sounds are named by bank key (`B.roarBig`). Hand-offs: ⟂C1 lens and cut detail, ⟂C2 Battle Beast's plant and pose times, ⟂C3 the foe's times, ⟂C4 effect times, ⟂C7 director behaviour and the event map, ⟂C8 probes.

## 1. Sound design concept

### 1.1 The idea in one paragraph

The cut is built like the brief's picture: **approach, convergence, suspension, release, consequence**. The sound follows the same five states. *Approach* is wind and heat over an empty arena, two separate rushes (his vault, the foe's dive) and Battle Beast's weight on the sand. *Convergence* (S03) brings both rushes and a rising low pressure into one wide frame and ends on the launch. *Suspension* (S04) replaces the world with its own slowed shadow: the same wind and rush at less than half speed, a low tone and three slow heartbeats, the last one landing on the splash composition. *Release* is two contacts 0.30 s apart: a bright, wide **BOOM** when fist meets fist (9.00), the air blown away, one dry beat with only the haymaker's whoosh in it, then a deeper, heavier **BAM** on the damage frame (9.30). *Consequence* is the dust dome, the crash, his landing, three steps, a near-silent inhale and the roar as the second peak, then wind in the mane and one line.

### 1.2 The laws (binding on Phase C)

1. **Ids only from `B` (= `Sound135`) or existing VO attributes** (QA-AUD-01); `nil` is a named gap that plays silence.
2. **One owner.** `CinemaAudio264` is the only sound source; `BeastFX324`, `BeastStage324` and the composer create no Sound; `CinematicActors104` strips Sounds from the doubles (`12 Audio and Voice/Development Studies/Audio/Routing ownership and duplicate playback.md`).
3. **Real time.** Cues, beds, voice and subtitles run on t. Slow motion and holds slow or freeze bodies, never sound; the slowed world is designed (section 4).
4. **Crossing and state.** A one-shot fires once when crossed (skipped if more than 0.25 s late); a bed's level is a function of t, and only a bed can end on a frame.
5. **Contact truth.** Whoosh on the accelerating motion, transient on the contact frame, tail after (`12 Audio and Voice/Development Studies/Audio/Audio event timing and visual contact.md`). The damage stack sits exactly on `blow` (9.30).
6. **Escalation by contrast.** The second hit is lower, deeper and wider and comes out of silence; beds are silent 9.05–9.50, containing QA-AUD-03's [9.18, 9.30).
7. **Voice only from attributes**: no attribute, no voice and no subtitle; captions are the exact text, plain white; effects dip to 0.7 under a line.
8. **Player settings win, interruptions are silence** (`12 Audio and Voice/Development Studies/Audio/Player volume settings and safe defaults.md`, `Loop lifecycle and cancellation.md`); and everything is a proposal until heard.

### 1.3 What `CinemaAudio264` actually does (read from the save)

| Mechanism | Behaviour | Consequence here |
|---|---|---|
| Attach | participants only; wraps `Update`/`Destroy`; one Folder in SoundService (groups `CinemaSfx264`, `CinemaVoice264`); two-dimensional | spectators hear nothing; distance is level and speed only |
| Clock | steps on the `t` passed to `Update` | the director passes **real t** (it does in 323) |
| `at` forms | number, `"event"`, `{"event", offset}`, `{"listEvent", offset, index}`; a table event resolves to its first element | range events (`apexHold`, `splashFrame`, `rise2`) resolve to their start |
| Cue / each | `{at, id, vol, speed}`, one Sound each, destroyed on `Ended` or after 12 s; `each = true` expands a list event with a ±4.8 % pitch spread | a one-shot cannot be cut short (section 4.6) |
| Bed | `{id, vol, speed, from, to, fadeIn, fadeOut}`, looped; level `vol · clamp((t−from)/fadeIn) · clamp((to−t)/fadeOut)`; `from`/`to` may be events; `to` capped at `stop` | fixed speed: pitch moves are staged rows (section 4.3) |
| Hush | bed levels forced to 0 in `[hush − 0.12, hush)` | `hush = "blow"`: [9.18, 9.30) |
| Stop | `cfg.stop` (default `"returnCover"`), else `C.Duration` | `stop = "restore"` (17.80) |
| Voice | `{at, attribute, text, seconds, vol}`; needs `rbxassetid://<digits>`; adds the subtitle `[at, at + seconds]`; sfx at 0.7 inside the window | a missing attribute drops voice and caption; the dip is 3.1 dB |
| Preload / teardown | `PreloadAsync` at Attach; `Destroy` or a step error destroys the folder | the director preloads earlier (R-D4); interrupts are instant silence |

### 1.4 Requests to the director (⟂C7)

`CinemaAudio264` does not change (it is not in brief §9.1's modify list). Its limits are met in the table; the rest are requests to `BeastDirector324`, most of them already true of `SpiderDirector323` and kept by the copy.

| # | Request | Why | 323 status |
|---|---|---|---|
| R-D1 | Attach with `C.AudioView` whose `Events` holds **every brief §8.3 event name in real seconds**, plus the list events `steps` (K-09…K-11) and `sprintPlants` (K-03 plants inside S03, 4.40–5.85), and `Duration = 18.0` | rows resolve by name; a missing name silently drops a row | 323 builds `C.EventsReal` from `spec.events` with `C.TauToReal`; the copy keeps that and adds the names |
| R-D2 | Call `Update` with real t | sound runs on real time | yes (`_update(t)`, then `C.Tau(t)`) |
| R-D3 | On the first `Update`, drop `C.Subtitles` rows that began more than 0.25 s earlier | a late client must not see a caption for a line it does not hear (QA-AUD-02) | yes |
| R-D4 | Preload the cue ids and both VO ids at module load; the preload reads `Cues.Beast324` and `Cues.Beast324Thragg` | cold start of the 0.05 sting (`12 Audio and Voice/Development Studies/Audio/Cold audio starts and loading priorities.md`) | yes, for `Spider323`; key names change |
| R-D5 | Attach `Cues.Beast324Thragg` when `target:GetAttribute("Hero") == "Thragg"`, else `Cues.Beast324` | the foe's line plays only when the foe is Thragg (brief §3.3) | new, one line |
| R-D6 | Restore under black at 17.80 must not destroy the audio; `Destroy` at 18.00 | the settle beds and the line's tail end at 17.80 and 17.73 | yes (restore and destroy are separate) |
| R-D7 | No other 324 module creates a Sound | one owner (law 3) | yes for the 323 copies |
| R-D8 (optional) | During the slow motion, give `CinemaSfx264` an `EqualizerSoundEffect` that follows the rate: `HighGain = −14·(1 − r)/0.9`, `MidGain = −4·(1 − r)/0.9`, `LowGain = 0`, where r = `C.Rate(t)`; parent it inside the `CinemaAudio264` folder so teardown removes it; remove it at 8.75 | a true "muffled world" without new assets (section 4.5) | new; default **on** if C7 accepts it, otherwise the staged copies carry the effect alone |

### 1.5 Clock, holds and cuts

Sound belongs with the picture's edit, so it runs on t (brief §8.1). At rate 0.1 a literal slowdown would drop every sound 3.3 octaves and stretch a punch tenfold, so the table swaps in designed slowed copies (section 4). The holds freeze bodies, not sound: the clash fires on 9.00, the first frame of the 3-frame hold, and the rush beds fade across that hold (the shock blowing the air away while the fists stay locked); the damage stack fires on 9.30 and rings over the frozen 4-frame hold. `C.TauToReal` maps a held τ to the hold's first frame, so `clash` and `blow` are 9.00 and 9.30 whichever clock the spec stores events in. Cuts move the listener only where the camera moves far: S01→S02 (floor to sky) and S02→S03 swap the wind's perspective with a 0.05 s crossfade; elsewhere the wind runs through cuts as one row (`12 Audio and Voice/Development Studies/Audio/Environmental transitions without mix jumps.md`).

## 2. The bank

### 2.1 The 36 sounds

Character is inferred from the key, its `Sound135` section and the earlier tables that use it; none was heard.

| Key | Id | Job in 324 (one job per key) |
|---|---|---|
| `windBuild` | 9120768619 | **the air**: arena, high wind, dust dome, roar wind, settle; slowed in S04 |
| `vortex` | 9120748924 | **the rush** of a body at speed: vault, dive, launch, closing; slowed in S04 |
| `jet` | 9126010351 | **the dive scream** (as `Q.Invincible279`'s descent); slowed in S04 |
| `drone` | 9114316079 | **low pressure**: S03's build, the slowed floor, the dome's rumble |
| `airyHum` | 9125357797 | the tone inside the slow motion; the end stand-in |
| `growl` | 9125467833 | **Battle Beast's motif**: sting, head snap, load, stretched growl, exertion, rumble |
| `dragonStep` | 9114166777 | **his feet** (281 `walkIn`, the kit's `BB.pounce`) |
| `deepBoom` | 1837830192 | **his weight into the world**: landing 1 and the blow |
| `sub` | 9126009638 | the blow only |
| `punch3` | 9119062052 | fist contact: K-05 × 1.00, K-06 × .80 |
| `cracky` / `cracky2` | 9113963953 / 9113963111 | the knuckle crack of K-05 / the bigger crack of K-06 |
| `body3` | 9113493002 | fist into chest, K-06 |
| `sonicBoom` | 9119382258 | **the shock rings**: K-05 × 1.05, K-06 × .72 |
| `boomDeep` | 9125401226 | ground and air pressure that is not his weight: launch, K-05's short boom, crash, roar onset |
| `sledge` | 9125672128 | the mace head into the sand (the kit's `BB.slam`) |
| `clang` | 9116540869 | the mace haft settling as he lets go |
| `heavySwing` | 9120729337 | his big arcs: the wall turnover, the haymaker |
| `whooshSlam` | 9120734895 | launches: the dive commit, his launch |
| `whoosh` | 9120718279 | passes: the drop, the foe at the lens, the closing fists, the streak, his drop into S07 |
| `cloth` | 9125715131 | costume and mane moves |
| `dirt`, `debris`, `rock` | 9118678952, 9118675389, 9118631255 | sand under bodies; sand rain and stones (slowed for the hanging rocks); torn rock and rubble |
| `quakeDebris`, `statue`, `avalanche` | 9114221443, 9119599338, 9113219816 | the crash; the column splitting; the dust dome |
| `body` | 9113508184 | the foe's back on the crater floor |
| `thud` + `whomp` | 9116487604 + 9126088815 | the slow-motion pulse (`thud` also under landing 2; `whomp` is the **added key**) |
| `suck` | 9126081142 | time pulling back (8.40) |
| `inhale` | 9113588357 | the inhale (the kit's `BB.roarWind`) |
| `roarBig`, `tiger`, `roar`, `synthRoar` | 9116292530, 9120039247, 9116302309, 9119819862 | the roar: the kit's pair, then 281's body and sub layers |

### 2.2 The vocabulary

Each key keeps one meaning for the whole 18 s, so the ear learns it in B1 and reads B5–B8 unaided (`12 Audio and Voice/Development Studies/Audio/Variation without changing threat meaning.md`). **His weight** is always `dragonStep`, pitched by mass (0.75 landings, 0.90 rim steps, 1.00–1.05 running); landing 1 adds `deepBoom`, and only the blow reuses it, so the blow is heard as the same force through a body. **The air** is `windBuild`, `vortex` and `jet`; their S04 copies are the same sounds stretched. **The voice** is `growl`: in black (0.05), at the rival (2.25), in the load (5.85), stretched (8.10), with the haymaker (9.10), after landing (11.55); the roar is its full statement, built on the in-game Lion's Roar pair, so a player who knows his C hears his C. `punch3`, `sonicBoom`, `cracky`/`cracky2` and `sub` are used only by the two hits.

### 2.3 The one added key

`whomp = id(9126088815)` is added to `B` (section 12.1). It is a `Sound135` clip already played in this place by `Q.Sukuna314`'s heartbeat (as a local) and by the kit's `BB.slam`, so QA-AUD-01 accepts it either way. `grounder` and `dino` were considered and not added (`quakeDebris` carries the crash; `dino` is Doomsday's roar).

### 2.4 Named gaps

| Key | Row | Now | Optional route |
|---|---|---|---|
| `heartbeat` (existing) | none | the `thud` + `whomp` pulse (section 4.4) | a library heartbeat added to `B` with a provenance comment |
| `exhale` (existing) | 14.35 | silence under the roar's tail | a library breath; never a voice clone |
| `score324Pulse`, `score324Slow` (new) | beds 0.30–6.40, 6.45–8.60 | the beds, `airyHum` | section 9 |
| `score324Hit`, `score324Resolve` (new) | 9.30, 14.60 | the stack, `airyHum` .07 | section 9 |

### 2.5 What the 281 table and the kit give

`Q.BattleBeast281` (2026-10-17, unfinished) gives the roar stack (`roarBig` 1 × .85, `roar` .75 × .8, `tiger` +0.05 .6 × .85, `synthRoar` .45 × .6, `boomDeep` .5 × .8), the roar wind (`windBuild` .45 × 1.1), the desert wind, `dragonStep` feet, `inhale`, and `quakeDebris` + `rock` + `debris` craters. Not taken: the mace drag, the three-blow ladder, the rage surge. The kit (`Cues135F`) gives the in-game Lion's Roar, `roarBig` 1.2 × .75 plus `tiger` .9 × .70 after an `inhale`; the ultimate keeps those two pitches (section 6.1). The kit's `BB.slam` gives `sledge` for the mace landing.

## 3. Bed architecture

### 3.1 Layers

| Layer | Key | Rows | Carries |
|---|---|---|---|
| W | `windBuild` | 12 | arena floor (S01, S03, S07–S08), high wind (S02), the closing (S05), dust dome (S06), dust past the lens (S07), roar wind (S08b), the settle (S09); mid and slow copies |
| X | `vortex` | 8 | his vault (S01), the dive (S02, S03), his launch, the closing (S05); mid and slow copies |
| J | `jet` | 7 | the dive scream in two speed stages (S02), at distance (S03), the closing (S05); mid and slow copies |
| D | `drone` | 4 | S03's pressure, the mid and slow floor, the dust dome's rumble |
| H | `airyHum` | 2 | the slow-motion tone; the end stand-in |
| gaps | `score324Pulse`, `score324Slow` | 2 | silent |

35 bed rows (33 sounding, 2 named gaps). At most 10 are audible at once, for 0.05 s inside the slow-in crossfade (6.45–6.50, where the real, middle and slow stages and the hum overlap) and 8 inside the slow-out; elsewhere at most 7 (6.20–6.40, just after the launch). All are quiet rows; the summed level never exceeds .71 (at 6.45, inside the same crossfade; section 3.3).

### 3.2 Perspective per shot

`CinemaAudio264` is two-dimensional, so the camera's distance is told by level and speed (`12 Audio and Voice/Development Studies/Audio/Spatial warnings and listener perspective.md`).

| Shot | Listener | Beds |
|---|---|---|
| S00–S01 | black, then low on the arena floor | open air (.14 × .55); his fall's rush growing, cut on the landing |
| S02 | high in the sky by the foe | thinner, faster wind (.22 × .80); the dive's rush and two-stage scream from `diveCommit` |
| S03 | behind his shoulder, pulling wide | floor wind; the dive at distance; pressure building; his rush from the launch |
| S04 | worm's-eye orbit | the slowed world (section 4) |
| S05 | perpendicular, medium-wide | both rushes at full speed, blown away by the clash; nothing until 9.50 |
| S06–S07 | wide; then low | dust dome (.40 × 1.05) and rumble; arena air and a gust as dust rolls past the lens |
| S08 | inside the crater; frontal-low | quiet air, out for the inhale; the roar wind |
| S09 | low and wide | the mane wind and a faint pad, fading with the cover |

### 3.3 Levels over time

Summed bed level from the table at the nominal event times (vol units, before the voice dip), as the validator printed it (section 12.3).

| t | Sum | The ear gets |
|---|---|---|
| 1.00 | .28 | wind and the rush of his fall |
| 2.00 | .14 | open air: his weight is the event |
| 3.00 | .22 | the apex: high wind only |
| 4.20 | .52 | the dive at full scream |
| 6.30 | .64 | just after the launch: the loudest real-time bed moment |
| 6.55 | .53 | the slow-in crossfade (peak .71 at 6.45) |
| 7.50 | .60 | the slowed world, the hum the loudest layer |
| 8.90 | .52 | the full-speed closing |
| 9.05–9.50 | 0 | the dry beat and the blow's tail |
| 9.80 | .58 | the dust dome |
| 12.50 | .12 | aftermath, his steps |
| 13.15 | 0 | the inhale |
| 13.60 | .42 | the roar wind |
| 17.00 | .20 | the final image (× 0.7 under the line) |
| 17.79 | .006 | black |

## 4. The slow motion (6.40–8.75)

### 4.1 The problem

The picture slows from rate 1 to 0.1 over 6.40–6.60, holds 0.1 for 1.90 s and returns over 8.50–8.75 (brief §8.2). Real-time beds would keep roaring over a frozen sky, and a literally slowed sound would be unrecognisable. The plan's treatment is designed: **real beds out, slowed low copies in, a pulse, sound on real t.** The suspension must feel long and heavy and also load the release, so the 9.00 BOOM lands like a door blown open ("a quiet gap before the release … should have a reason", `08 Sound direction and honest audio review.md`).

### 4.2 Speed factors

`PlaybackSpeed` makes a sound lower and slower together; "duller" needs filtering (R-D8, optional). Each bed's real speed is multiplied by a stage factor k:

| Stage | Window | k | Why |
|---|---|---|---|
| middle (slow-in) | 6.40–6.60 | about 0.72 | half an octave down: the tape slowing, heard as a glide |
| slow | 6.50–8.65 | about 0.45 | an octave down: still wind and rush, now heavy and far; k = 0.1 would be sub-audible mud |
| middle (slow-out) | 8.55–8.75 | about 0.72 | the tape spinning back up |

Speeds: `windBuild` .55 → .40 → .25 (S05 .75); `vortex` 1.40 → .95 → .60 (S05 1.40); `jet` 1.10 → .75 → .45 (S05 1.25); `drone` .45 → .32 → .20. 323 used about half speed at the same rate (`drone` .25 against .45); this slow motion is longer (1.90 s at full slow against 1.10 s) and is the centrepiece, so it goes a little deeper. If the slow `drone` (× .20) flutters rather than rumbles, raise it to .25.

### 4.3 The stages, row by row

- **Slow-in.** The real wind, rush, scream and pressure rows fade 6.40–6.50; the middle stage enters 6.40–6.45 and leaves 6.50–6.60; the slow stage enters 6.50–6.60 and is full on `slowFull`. One downward glide over 0.20 s, the picture's ramp.
- **Hold.** The slow stage plays 6.60–8.50 (wind .08, rush .10, scream .06, floor .16), 3–8 dB under the S03 beds, with `airyHum` .20 × .60 over it (6.45–8.60), the loudest bed in S04: the world has receded behind something internal.
- **Slow-out.** The slow stage fades 8.50–8.65; the middle stage plays 8.55–8.75; the S05 rows enter 8.70–8.75 at the closing speeds. One upward glide over 0.25 s ending on the cut at `realtime` (8.75).

### 4.4 The pulse

Three slow beats built like `Q.Sukuna314`'s heartbeat, the only heartbeat construction in the place: `thud` × .50 (lub) with `whomp` × .50 under it, a softer `thud` × .45 0.20 s later (dub).

| Beat | Lub / dub | Tied to | Interval |
|---|---|---|---|
| 1 | 6.65 / 6.85 | `slowFull` + .05: the slow motion has arrived | — |
| 2 | 7.55 / 7.75 | `slowFull` + .95: mid-arc (⟂C1) | 0.90 |
| 3 | 8.25 / 8.45 | `splashFrame` + .15: **the splash composition** (C2's `BB_RISE_PUNCH`, real ≈ 8.25) | 0.70 |

The interval shortens, so the suspension tightens toward the release; the third and loudest beat (.60) lands on the frame the cut is built for (QA-CAM-10). Around it: `whomp` .35 × .45 on `slowIn` (the drop into slowed time) and `debris` .18 × .45 at 6.45 (the launch's torn rocks heard again at less than half speed: the comic's hanging debris told by the sound that tore it out); `growl` .28 × .40 on `splashFrame` (his motif stretched under the composition, the only voice-like sound in S04); `suck` .40 × .60 at 8.40 (a reverse swell pulling time back into the snap).

### 4.5 The optional filter (R-D8)

If C7 accepts R-D8, the director parents one `EqualizerSoundEffect` under `CinemaSfx264` (inside the audio folder, so `Destroy` removes it) and drives `HighGain = −14·(1 − r)/0.9`, `MidGain = −4·(1 − r)/0.9` from r = `C.Rate(t)`, following the picture's ramps, and removes it at 8.75. It is an engine object, not an asset. It also dulls the pulse and growl, which is wanted, and makes the bright unfiltered rush at 8.75 the clearest contrast in the cut. Without it the staged copies still carry the effect.

### 4.6 What crosses the slow-in

One-shots fired before 6.40 keep playing at real speed into the slow motion (they cannot be stopped). The launch at 6.20 is therefore built from short-tailed layers only (`whooshSlam`, `rock`, `dirt`, `boomDeep`, `debris` at 6.30) and avoids `quakeDebris` and `avalanche`. What remains at 6.40 decays under the downward glide: the last real sound dying as time stretches. The listening pass checks no launch tail is still loud at 6.70.

## 5. The two hits (8.75–9.55)

### 5.1 One escalating stack

The owner's words are "resuming into their huge boom where battle beast wins"; the brief turns that into "boom … BAM": two contacts 0.30 s apart, the second one decides (brief §3.2). Heard as one phrase, they must climb. A second hit that is merely as loud as the first reads as a repeat; one that is louder in the same register reads as a bigger repeat. This one climbs four ways at once:

| Axis | K-05 clash (9.00) | K-06 blow (9.30) |
|---|---|---|
| Register | bright and wide: `punch3` × 1.00, `cracky` × 1.00, `sonicBoom` × 1.05, `boomDeep` × 1.15 (a short, higher boom) | lower and deeper: `punch3` × .80, `cracky2` × .85, `sonicBoom` × .72, `deepBoom` × .80, `sub` × .60 |
| Layers | 4 | 6 (adds the chest, `body3` .70 × .80, and `sub`) |
| Low end | kept free: no `deepBoom`, no `sub` | `deepBoom` 1.00 and `sub` .90: the only time both play |
| Approach | out of a full-speed rush (beds at .52) | out of **silence** (beds at 0 from 9.05) |
| Peak (sum of vol) | 2.75 | 5.05 |
| Meaning | two forces meet (no damage; brief §8.3) | one force wins (`DamageAt`) |

The clash keeps its low end empty so the blow owns it; the space between them is emptied by the clash itself.

### 5.2 Anatomy, frame by frame

| Real t | Frame | Picture | Sound |
|---|---|---|---|
| 8.70–8.75 | 522–525 | slow-out ends | S05 rush beds enter (0.05 s) |
| 8.85 | 531 | the fists closing | `whoosh` .50 × .95 (accelerating motion, 9 frames before contact) |
| **9.00** | **540** | **K-05**, hold 3 starts, flash 1, shock ring | `punch3` .85, `cracky` .75, `sonicBoom` .65, `boomDeep` .50; the rush beds begin a 0.05 s fade |
| 9.05 | 543 | hold ends; the foe's arm is driven back | beds at 0: the air is gone |
| 9.10 | 546 | his right arm whips through | `growl` .40 × .75: the animal edge of the exertion |
| 9.15 | 549 | the haymaker accelerating | `heavySwing` .60 × .60 (9 frames before contact) |
| 9.18–9.30 | 551–557 | the fist travels | QA-AUD-03 window: beds 0 (also forced by `hush = "blow"`) |
| **9.30** | **558** | **K-06 = DamageAt**, hold 4 starts, flash 2 | `punch3` 1.00 × .80, `cracky2` .85 × .85, `deepBoom` 1.00 × .80, `sub` .90 × .60, `body3` .70 × .80, `sonicBoom` .60 × .72; `score324Hit` (gap) |
| 9.30–9.367 | 558–561 | hold 4: frozen | the stack's onset rings over the frozen frame |
| 9.37–9.50 | 562–570 | the foe launched down along −z | only the blow's tail |
| 9.50 | 570 | — | the arena rumble returns (`drone` .18 × .40) |
| 9.55 | 573 | cut S06, wide | the dust dome (`windBuild` .40 × 1.05) |

### 5.3 The dry beat

QA-AUD-03 requires the beds silent in [9.18, 9.30). This table leaves **no bed from 9.05 to 9.50**: the clash's shock ring blows out the rush within the 3-frame hold, where the picture freezes. What remains is what matters: the clash's tail, a snarl, the whoosh of the second arm; then the BAM arrives into silence ("leave silence or reduced ambience before the largest strike", `04 Characters and Pop Culture/Quality Expansion/Characters/Battle Beast.md`). `hush = "blow"` stays as a guard. The beat is 0.30 s because the clash creates it; the picture adds no pause, so the owner's "boom boom bam" pace (2026-10-13) is kept.

### 5.4 Why the clash still sounds huge

The owner calls the meeting of the fists "their huge boom", so the clash is not small: it is the loudest sound so far (sum 2.75 against landing 1's 2.55) and the first `sonicBoom`. What it lacks is the sub-bass. Low frequencies carry weight and decision; leaving them to the blow keeps "boom" and "BAM" two different words (`12 Audio and Voice/Development Studies/Audio/Impact tails and overlapping frequency space.md`).

### 5.5 Risk: the clash tail in the beat

The clash's `sonicBoom` and `boomDeep` tails (unknown length) ring into 9.05–9.30. If the beat sounds full rather than dry: `boomDeep` at 9.00 to .35 or speed 1.30 first, then `sonicBoom` to .50. The blow is never lowered to compensate.

## 6. The roar and the settle (11.75–18.00)

### 6.1 The second peak

The roar is the cut's second peak and Battle Beast's signature (Lion's Roar, his C). It has to be big without competing with the blow, and recognisable as his.

| Layer | Row | Source of the value |
|---|---|---|
| main | `roarBig` 1.00 × .75 | the kit's `BB.roar` pitch (.75) |
| animal | `tiger` .75 × .70 at +0.05 | the kit's `BB.roar` pitch (.70); 281's +0.05 offset |
| body | `roar` .55 × .80 | 281 (`roar` .75 × .8), lowered so the kit pair leads |
| sub-growl | `synthRoar` .30 × .55 | 281 (.45 × .6), lowered |
| chest onset | `boomDeep` .45 × .80 | 281 (.5 × .8) |
| sand pushed out | `dirt` .35 × .70 at +0.10, `debris` .30 × .80 at +0.25 | FX-ROAR (⟂C4) |
| roar wind | bed `windBuild` .42 × 1.10 from `roar` to `roarEnd` + .35, fade in .08, out .45 | 281 (.45 × 1.1) |

Summed one-shot volume 3.70 (plus the bed at .42): above the clash, below the blow. The roar lasts far longer than any hit, so it is perceived as louder than its peak volume suggests; that is why it sits under the blow on paper.

### 6.2 Earning it: the inhale

The roar gets its own small silence: the arena air fades out 12.80–13.05 and nothing replaces it until 13.30, leaving the inhale (`inhale` .55 × .60, the kit's `BB.roarWind`) and a chest-lift cloth alone. After S08a's quiet walk to the rim, the roar comes out of the quietest stretch since the black. The bed ends on `"inhale"` by name, so it follows that event (F±0.05).

### 6.3 The roar's tail and the line

`roarBig` at 0.75 plays 1.33 times its (unknown) file length. If the file is about 2 s, the roar rings to about 15.9, under the line's first words (from 14.99) at the 0.7 dip. The listening pass checks it; fix order: lower `roar` and `synthRoar` first, then move the line by up to 0.15 s (`{"roarEnd", .60}` with a 3.00 s window so it still ends by 17.80); never shorten the kit pair.

### 6.4 After the roar: the settle

- `roarEnd` (14.20): the arms settle (`cloth` .15); 14.35 `exhale` (gap).
- From 14.30: the mane wind, `windBuild` .13 × .50 over 1.0 s, the S01 air slower and softer: the place is unchanged, the fight is over. From 15.00: `airyHum` .07 × .85, the score stand-in.
- `foeStir` (15.50): `cloth` .12 and `dirt` .10 × 1.20: the foe is alive, beaten, not destroyed (no gore). 16.20: his head turns to the sun (`cloth` .10, ⟂C2).
- The line 14.65–17.73 (section 8.5), with the settle at about .09 effective under the dip.
- 17.50–17.80: both beds fade with the cover (`stop = "restore"`); black and restore at 17.80; `Destroy` at 18.00 finds everything silent.

## 7. Cue sheet per beat

The cue sheet is the `cues` list of section 12.2: 90 rows (87 sounding, 3 named gaps), expanding to 94 one-shot starts (`each` rows over the sprint plants and the three rim steps). Sections 4–6 give B4–B9's intent; this section covers the rest and the coverage.

| Beat | Window | What is heard (rows not described elsewhere) |
|---|---|---|
| B0 | 0.00–0.30 | `sting`: `growl` .45 × .60, the motif in the dark; the arena wind fades up from the same frame. If readiness holds the black (up to 1.00 s), the audio does not wait. |
| B1 | 0.30–2.60 | his vault's rush (`vortex` × .90) grows 0.30–1.43; `heavySwing` at the crest − .10 and a mane `cloth`; `whoosh` as the drop arrives (1.28). **K-01** (`land1`, ⟂C2): the rush is cut to the frame; `dragonStep` .75 × .75, `sledge` .60 × .70 (the mace head into the sand), `deepBoom` .65 × .90, `dirt` .55; the skid (+.05) and sand rain (+.15). Sum 2.55: his mass established, under both hits. `maceRelease`: `clang` .18 × .55, the haft settling as his hand opens (he fights bare-fisted, brief §7.4). `headSnap`: `growl` .35 × .75: he has seen his rival, and the cut is motivated by ear. |
| B2 | 2.60–4.40 | the listener jumps 90 studs up: high wind only through `apexHold` (the foe's authority is silence); a head-turn cloth at 2.80; `tipOver` cloth. `diveCommit`: `whooshSlam` .55 × .70 and the dive beds (rush and a two-stage scream rising with his speed, as `Q.Invincible279`'s descent). 4.25: `whoosh` as the foe passes the lens (4.30, ⟂C1/C3). Thragg table: his line (section 8.5). |
| B3 | 4.40–6.60 | floor wind; the dive carried across the cut at distance; the `drone` pressure building over 1.5 s. **K-03** `sprintPlants`: `dragonStep` .30 × 1.05 each (⟂C2 list; nominal 4.50, 4.85, 5.20, 5.50). **K-04** `load`: `growl` .45 × .60 (strain), `cloth`, `dirt`. `launch` (L): `whooshSlam` .70 × .60, `rock` .55, `dirt` .55, `boomDeep` .40, `debris` +.10, and his own rush bed; short tails only (section 4.6). |
| B4 | 6.60–8.75 | section 4 |
| B5 | 8.75–9.55 | section 5 |
| B6 | 9.55–10.55 | the blow's tail carries the cut; `drone` rumble from 9.50 and the dust dome from 9.55 (`windBuild` .40 × 1.05, `avalanche` .50 × .70 at 9.60); the column splits at 9.85 (`statue` .60, `debris` .40, ⟂C4); the foe's streak (`whoosh`, `crash` − .30). **K-07** `crash`: `quakeDebris` .70, `boomDeep` .70, `body` .50 (the foe's back on the crater floor), `rock` .45; rubble settling at +.60 and +1.20. Sum 2.35: the blow's consequence, not a new decision. |
| B7 | 10.55–11.75 | arena air back; `whoosh` as he drops into frame. **K-08** `land2`: `dragonStep` .65 × .75, `thud` .55, `dirt` .50, `debris` +.10, and a 0.70 s gust bed as the dust rolls past the low lens. Lighter than landing 1 (no `deepBoom`, no `sledge`): he lands after the decision. `rise2`: cloth, a foot setting (+.25), a satisfied growl (+.35). |
| B8 | 11.75–14.60 | S08a listens from inside the crater: sand trickling in (11.85) under the quiet arena air. **K-09…K-11** `steps`: `dragonStep` .50 × .90 and `dirt` .15 on each, with the each-row pitch spread. Then the inhale and the roar (section 6). |
| B9 | 14.60–18.00 | section 6.4 and the line (section 8.5) |

### 7.1 Coverage: every contact and every event

| Id / event | Real t | Sound(s) | Lock / owner |
|---|---|---|---|
| sting | 0.05 | `growl`; W bed from here | L |
| vaultCrest | 0.55 | `heavySwing` −0.10, `cloth` | F±0.10, ⟂C2 |
| **K-01** land1 | 1.43 (86/60) | `dragonStep`, `sledge`, `deepBoom`, `dirt`; skid `dirt`; `debris`; X bed cut | F±0.08, ⟂C2 |
| rise / maceRelease / headSnap | 1.75 / 1.80 / 2.25 | `cloth` / `clang` / `growl` + `cloth` | F, ⟂C2 |
| K-02a | 1.70–2.60 | none (planted, silent) | — |
| apexHold / tipOver / diveCommit | 2.60 / 3.00 / 3.40 | `cloth` +0.20 / `cloth` / `whooshSlam` + X, J beds | F±0.10, ⟂C3 |
| foe passes the lens | 4.30 | `whoosh` 4.25 | ⟂C1/C3 |
| **K-03** | 4.40–5.85 | `dragonStep` each (`sprintPlants`) | ⟂C2 |
| **K-04** load / launch | 5.85 / 6.20 | `growl`, `cloth`, `dirt` / launch stack + X bed | F±0.05 / L |
| slowIn / slowFull | 6.40 / 6.60 | `whomp`, slowed `debris`; stages | L |
| splashFrame | 8.10 (+0.15 = 8.25) | stretched `growl`; beat 3 | F±0.10, ⟂C1/C2 |
| slowOut / realtime | 8.50 / 8.75 | `suck` −0.10; glide up; S05 beds | L |
| **K-05** clash | 9.00 | `whoosh` −0.15; `punch3`, `cracky`, `sonicBoom`, `boomDeep`; beds out | L |
| **K-06** blow = DamageAt | 9.30 | `growl` 9.10, `heavySwing` 9.15; the six-layer stack; hush | L |
| pillar crack | 9.85 | `statue`, `debris` | ⟂C4 |
| **K-07** crash / crater | 10.20 | `whoosh` −0.30; `quakeDebris`, `boomDeep`, `body`, `rock`; settling | F±0.10, ⟂C3 |
| **K-08** land2 | 10.70 | `whoosh` −0.10; `dragonStep`, `thud`, `dirt`, `debris`; gust bed | F±0.05, ⟂C2 |
| rise2 | 11.20 | `cloth`; `dragonStep` +0.25; `growl` +0.35 | F±0.10 |
| **K-09…K-11** steps | 11.95, 12.45, 12.95 | `dragonStep` + `dirt` each | F±0.05, ⟂C2 |
| inhale / **roar** / roarEnd | 13.05 / 13.30 / 14.20 | `inhale`, `cloth` / roar stack + bed / `cloth`, `exhale` gap | F / L / F±0.10 |
| **K-12** | 13.05–18.00 | none (braced, silent) | — |
| foeStir | 15.50 | `cloth`, `dirt` | F±0.30, ⟂C3 |
| returnCover / restore / end | 17.50 / 17.80 / 18.00 | beds fade 17.50–17.80; `stop = "restore"`; `Destroy` at 18.00 | L |

**Rows that follow other chapters' times.** Every row written against an F event moves with it automatically. Five rows are numbers because the brief has no event for them; reconciliation moves them with their owner's value: 4.25 (the foe passing the lens, ⟂C1/C3), 9.60 (the dust dome, ⟂C4), 9.85 ×2 (the column split, ⟂C4), 16.20 (his head turn, ⟂C2). If C4 publishes a `pillarCrack` event and C2 a `sunTurn` event, those rows switch to the names.

## 8. The voices

### 8.1 The finding

The brief (§2), `99 Vault Administration/History/Open issues.md` (2026-10-17: "no Battle Beast voice recordings (captions text-only)") and the `Q.BattleBeast281` comment say Battle Beast has no voice. That is no longer true.

**Battle Beast:** batch 4 (2026-10-21; `12 Audio and Voice/SMASH Production/Hero voice lines.md`, `Blender/HeroVO321/`) added five lines. The offline save (2026-10-22 21:45) holds them as `ReplicatedStorage.SpiderCombat` attributes, with their subtitle text in `VoiceLines214`:

| Attribute | Id | Text (exact) |
|---|---|---|
| `HeroVO_BattleBeast_Spawn` | 86258489285110 | So many warriors. At long last, my dream has been fulfilled. |
| `HeroVO_BattleBeast_Hit` | 130328165859121 | Yes! At last, a reason to fight! I will savor your strength. |
| `HeroVO_BattleBeast_Kill` | 134934965913934 | This is a shame. You serve no fight! |
| `HeroVO_BattleBeast_Ability1` | 88803446510371 | Raise your guard. Let us test it. |
| `HeroVO_BattleBeast_Ability2` | 123520031142024 | I was promised a true fight. |

**Thragg:** batch 5 (2026-10-24; `Blender/HeroVO324/manifest.json`, uploads `V324_66`–`V324_72`) added five lines after the save was made, so **no `HeroVO_Thragg_*` attribute is in the save**. Its wiring script `wire324f.lua` sets `Spawn`, `Hit`, `Kill` and `Kill_2`; `Ability1` ("You will yield.") was re-recorded after `V324_69` never appeared, and its new id 73945366047855 is not in the script, so that attribute may not exist. Phase C re-checks (section 8.6). No ultimate table uses either hero's lines yet.

### 8.2 Provenance

Both batches are ElevenLabs takes whose export names carry the tag `ivc` (instant voice clone), with voices named "Battle Beast" and "thragg". This is the situation 323 found for Spider-Man (323 C5 §5.1), and the owner's decision is recorded: "Keep the existing voice lines as they are" (323 `04 Reconciliation.md` O-1, R-61). The lead's rule here is the same: reusing ids already in the game is fine; no new clips, no new clones. The cut plays two clips already live, uploads nothing, and keeps a gate (`local BEAST324_VO = true`) that turns both off with no other change; closed, the cut is complete, because no line carries information the picture does not.

### 8.3 Choosing the line

The plan asks for the line "in a clear window (S08/S09)". S08a is 1.30 s and holds three steps; S08b is the inhale and the roar. The only clear window is **S09 after the roar, 14.60 to the cover at 17.50 (black at 17.80)**, about 3.2 s.

| Line | File / speech | Fits? |
|---|---|---|
| Spawn | 6.53 / 0.36–6.38 | no: twice the window |
| Hit | 6.43 / 0.13–6.17 | no, though its text fits the theme best |
| Kill | 4.13 / 0.31–3.83 | no: too long, and it calls the foe unworthy ("WORTHY ADVERSARY"); its key also contains "Kill" |
| Ability1 | 3.71 / 0.23–3.44 | only by starting at 14.09, inside the roar |
| **Ability2 "I was promised a true fight."** | **3.08 / 0.34–2.83** | **yes: 14.65–17.73** |

Said on the rim over the beaten foe while it lifts its head, it is his character in one line: he came for a worthy fight, he has had one, and he is already looking for the next. It is also the line the game plays for his C, Lion's Roar (`HeroVoice200` slot C = Ability2), so the roar and the words belong together. A disappointed reading is possible; the respectful roar and the foe's stir steer it the other way, and the listening pass confirms (open question 2).

### 8.4 The files, measured

PyAV on the uploaded copies (`upload/`), mono mixdown; speech = 10 ms RMS within 30 dB of the loudest frame.

| File | Length | Speech | RMS | Peak |
|---|---|---|---|---|
| **VO_BattleBeast_Ability2** | 3.082 | 0.34–2.83 (one phrase) | −20.6 dBFS | −5.4 |
| VO_BattleBeast_Ability1 / Hit / Kill / Spawn | 3.709 / 6.426 / 4.127 / 6.531 | 0.23–3.44 / 0.13–6.17 / 0.31–3.83 / 0.36–6.38 | −20.8 / −22.5 / −21.4 / −20.6 | −5.4 to −6.7 |
| **VO_Thragg_Kill_2** | 1.802 | 0.08–1.55 (one phrase) | −14.5 | −1.8 |
| VO_Thragg_Ability1 | 1.959 | 0.06–1.45, a breath at 1.64–1.71 | −13.7 | −1.1 |
| VO_Thragg_Spawn / Hit / Kill | 2.769 / 4.206 / 4.362 | 0.08–2.54 / 0.08–3.99 / 0.10–4.08 | −15.2 to −15.8 | −1.4 to −1.5 |

The manifests agree on the lengths. Volumes bring both lines near 323's dialogue target of about −24 dBFS RMS: Battle Beast **.70** (−23.7), Thragg **.35** (−23.6). The Thragg batch is 6 dB hotter; uncorrected, Thragg would be twice as loud.

### 8.5 Placement

**Battle Beast (both tables):** `{ {"roarEnd", .45}, "HeroVO_BattleBeast_Ability2", "I was promised a true fight.", 3.08, .70 }`. It starts at 14.65, 0.05 s after the cut to S09; speech runs 14.99–17.48 and the file ends at 17.73, before the restore at 17.80. The first word comes 0.79 s after the roar's mouth closes ("a finishing remark can follow the consequence", `90 Research Archive/Campaigns/Deep Archive/Studies/AN09 Sound and visual accents as one action language.md`). The foe's stir falls inside the words, the last word ends as the cover begins, and under it are only the settle beds and three small cloth and pebble cues. Six words in 2.49 s.

**Thragg (only in `Q.Beast324Thragg`):** `{ {"apexHold", .10}, "HeroVO_Thragg_Kill_2", "You were never a rival.", 1.70, .35 }`. It starts at 2.70 and speech runs 2.78–4.25; the 1.70 s window ends the caption on the cut at 4.40 while the file's last 0.10 s of silence plays. Spoken from the apex during the hold and tip-over, it answers Battle Beast's in-game title, "THRAGG'S RIVAL", a second before Thragg dives into the fight that proves it wrong. The dive commit (3.40) falls inside the line at 0.7; if "rival" is masked by the scream, lower the two S02 `jet` rows by up to 3 dB. If `Kill_2` is absent and `Ability1` exists, use `{ {"apexHold", .05}, "HeroVO_Thragg_Ability1", "You will yield.", 1.75, .30 }` (−24.2 dBFS). If neither exists, the row plays nothing and adds no caption.

**Why only for a Thragg target.** The opponent is the actual target (brief §3.3); any other hero speaking Thragg's words in his voice would be wrong for the player who was hit. The director picks the table (R-D5); both tables share every bed and cue row, so the line is the only difference.

### 8.6 Phase C voice checks (the save predates batch 5)

1. In Edit, read `ReplicatedStorage.SpiderCombat`: `HeroVO_BattleBeast_Ability2` = `rbxassetid://123520031142024`; record `HeroVO_Thragg_Kill_2` (expected `rbxassetid://119281729683734`) and `HeroVO_Thragg_Ability1` (expected `rbxassetid://73945366047855`, or absent).
2. Confirm the texts against `VoiceLines214.TEXT` (QA-AUD-02).
3. Confirm no id is moderated (the 2026-10-22 audit, `Pending323/moderation/README.md`, found 16 Blocked assets and no sounds; batch 5 is newer).
4. Apply the Thragg fallback if needed. Write no attribute: this cut needs none.

### 8.7 Subtitles

The exact text, plain white, as `SpiderDirector323` draws it (bottom centre inside the letterbox, light stroke, no speaker label, no box), only while its line plays: the row's window, real clock, pruned for late clients (R-D3). `Subtitles = false` hides them and keeps the voice; with the gate closed or the attribute missing there is no caption. No other text appears in the cut.

## 9. Music plan (named gap)

### 9.1 Why a gap

The place has no score for any ultimate; `B` holds effects only, and earlier tables mark music as gaps. The only music in the place is a licensed shop jingle and an elevator-music gag (323 C5 §6.1), both wrong here. The score is specified, given gap rows, and stood in for by the beds.

### 9.2 Shape and sync points

Working title **324M "Worthy Adversary"**, 0.05–17.80, through-composed: low strings and brass, taiko and low toms, a desert colour (low drone, frame drum, solo horn); no vocals or lyrics; described by mood and instrumentation only, nothing existing copied. A Arrival (0.05–2.60, weight, about 100 BPM, a horn call on the head snap); B Rival (2.60–4.40, suspended, a high string cluster); C Collision (4.40–6.40, accelerating to about 120 BPM, toms building to the launch); D Suspension (6.40–8.60, one held low chord, soft timpani doubling the three beats); E Release (out for the clash and the blow, one stab on 9.30); F Consequence (9.55–13.05, low brass swells); silence for the inhale and the roar; G Worthy (14.60–17.80, strings and the horn call restated, fading with the cover). The contract points: the first downbeat on `land1` and the stab on `blow`.

### 9.3 Stems and how they plug in

| Gap key | Kind | Row | Delivery |
|---|---|---|---|
| `score324Pulse` | bed | 0.30–6.40, .20 | sections A–C, seamless |
| `score324Slow` | bed | 6.45–8.60, .18 | section D, seamless |
| `score324Hit` | one-shot | `blow`, .40 | one stab, ≤ 0.6 s |
| `score324Resolve` | one-shot | 14.60, .22 | section G, ≤ 3.2 s, silent by 17.80 |

When it exists it sits about 4 dB under the beds in A–C, never over a contact transient, out for the roar, and at least 6 dB under the line.

### 9.4 The stand-in until a score exists

The cut is finished without a score: the scream's two stages are the accelerando, the hum and pulse are section D, the two silences are the strongest musical moments, the growl is the motif, and `airyHum` .07 is the resolve (delete it when `score324Resolve` exists).

### 9.5 Where a score could come from (optional, nothing now)

Either a track from the Roblox licensed music library (picked in Studio's Toolbox and added to `B` with a provenance comment; no upload), or an original composition delivered as the stems above (an upload, so only with the owner's approval and an account in good standing). Never music from the Invincible series or any film or game, an unlicensed track, an AI-cloned voice in a track, or lyrics.

## 10. Mix

### 10.1 Target levels per layer

The table's volumes are starting values; only the voice files were measured. The listening pass sets volumes to meet the "intended" column.

| Layer | Table vol | Intended (the line = 0 dB) |
|---|---|---|
| K-06 blow stack | 1.00 / .85 / 1.00 / .90 / .70 / .60 | the loudest moment, about +3 dB peak |
| Roar stack | 1.00 / .75 / .55 / .30 / .45 | about +1 dB, the longest |
| K-05 clash stack | .85 / .75 / .65 / .50 | about −1 dB |
| Landings, crash, launch | .40–.75 per layer | −2 to −6 dB |
| Whooshes, swings, growls | .28–.70 | −6 to −12 dB, always under a contact |
| Pulse | .30–.60 | −8 to −10 dB, felt more than heard |
| Steps, cloth, pebbles | .10–.50 | −12 to −22 dB |
| Real beds; slowed beds and hum | sums .14–.64; .60 | −10 to −16 dB; −12 dB and duller |
| Settle under the line | .13 + .07, × 0.7 | −20 dB or quieter |
| Voice | .70 (Battle Beast), .35 (Thragg) | 0 dB, always intelligible |

### 10.2 Ducking

The only duck is `CinemaAudio264`'s own: sfx at 0.7 while a line plays (14.65–17.73; 2.70–4.40 in the Thragg table), an instant 3.1 dB step over quiet beds. No other SoundGroup and no player volume is touched (`12 Audio and Voice/Development Studies/Audio/Ducking with explicit ownership.md`). R-D8 is a timbre change owned by the same folder, not a duck.

### 10.3 Density

94 one-shot starts in 18 s; the densest second is 9.00–10.00 with 16 (323's densest had 15), each with a job in sections 5.2 and 7. At most 10 beds audible (0.05 s inside the slow-in), otherwise 7. Live Sounds: 33 beds plus the one-shots alive at once (each destroyed on `Ended`, at most 12 s).

### 10.4 Late joiners and cold clients

A director can start late (`UltimateClient101` waits up to 3 s for streaming). A client starting at 2.0 misses the sting and landing and hears the rest on time; one starting at 9.10 hears silence, then the blow. Beds arrive at the right level at once. A line more than 0.25 s late is skipped and, with R-D3, so is its caption. R-D4 moves the preload to module load so a first-ever play hears the sting (`12 Audio and Voice/Development Studies/Audio/Cold audio starts and loading priorities.md`).

### 10.5 Player settings and mute

Device mute or Roblox volume: silence, never read or overridden, captions still shown. `Subtitles = false`: no captions, voice plays. `VoiceLines = false`: no effect (it covers gameplay lines). `ReducedFlashes`, `CameraShake`, `HitFlash`, low graphics: audio unchanged.

### 10.6 Interruptions, fallback and teardown

`Destroy` (server `Stop`, respawn, actor removed, render error, the watchdog at 18 + 4) destroys the folder at once, including the R-D8 equalizer; no later cue fires (QA-LIF-02/03 at 1.0, 6.5, 8.99, 9.31, 13.0). An error inside the audio step kills only the audio, with one warning. The minimal fallback scene (brief §9.7) attaches the same table, so the blow's stack still lands with the server's damage at 9.30 (open question 9).

## 11. QA-AUD mapping and the listening pass

### 11.1 Probes (⟂C8)

| Test | For this table |
|---|---|
| **QA-AUD-01** ids | every non-nil id resolves to a `B` key whose id is in `Sound135.Bank` (36 keys; `whomp` added), or to `HeroVO_BattleBeast_Ability2` / `HeroVO_Thragg_Kill_2` (or `_Ability1`) read from the attributes; gap keys (`score324*`, `exhale`) are `nil`; no other `rbxassetid` in the block |
| **QA-AUD-02** captions | one 324 caption in `Beast324`, two in `Beast324Thragg`, each the exact `VoiceLines214` text; windows [14.65, 17.73] and [2.70, 4.40]; added only when the attribute exists; real clock; a start at 15.0 s shows no Battle Beast caption (R-D3) |
| **QA-AUD-03** hush | summed bed level 0 in [9.18, 9.30), sampled at ≥ 240 Hz, without counting the built-in hush (computed offline: 0; also 0 over [9.05, 9.50)) |
| **QA-AUD-04** one-shots | each cue starts within one frame of its time at 60 fps (within one render step at 30 and 144 Hz); the probe logs `t − c.t` at each start for the 94 starts |
| Event resolution (new) | `#M.build(C.AudioView.Events, cfg.cues)` equals the expanded sounding starts (94 at the nominal lists); every bed row resolves (33); `stop` resolves to 17.80, `hush` to 9.30. A missing name fails the probe instead of silently dropping a row |
| R-D8 (if built) | the equalizer exists only in [6.40, 8.75]; HighGain equals −14·(1 − r)/0.9 within 0.5 dB; absent after an interrupt at 6.5 |
| QA-LIF-02/03 | no `CinemaAudio264` folder after teardown; no Sound playing one frame after `Destroy` at 1.0, 6.5, 8.99, 9.31, 13.0 |

### 11.2 The listening pass (Phase C)

Phase C listens to the whole cut in the Edit harness on headphones and a small speaker at ordinary volume, with a non-Thragg and a Thragg target, and logs every change in `06 Build log.md` (before, after, device, reason), keeping untested suggestions apart from findings (`12 Audio and Voice/Development Studies/Audio/Audio review evidence and listening notes.md`, `Mono speaker cue recognition.md`). Allowed without asking: volumes ±6 dB per row, speeds ±10 %, a same-family key swap, splitting a bed row under a line. Not allowed: moving an L time, an id outside the bank, an upload, a score. In order:

1. **The beat**: is 9.05–9.30 dry, with the haymaker clear (section 5.5)?
2. **The ladder**: is the blow clearly bigger than the clash on the small speaker too, which loses `sub`? It must still win through `cracky2`, `body3` and the silence.
3. **The slow motion**: do the glides read as time, the beats as a heartbeat, the third on the splash frame; does `drone` × .20 rumble or flutter?
4. **The roar's tail** against the line (section 6.3), and launch tails into the slow motion (section 4.6).
5. **The lines**: intelligible; Battle Beast's tone respectful (open question 2); Thragg's "rival" over the scream.
6. **Loops**: no seams, especially in the slowed copies, whose loop points stretch.

## 12. The complete `Q.Beast324` table

### 12.1 Where it goes

In `RS.SpiderCombat.CinemaCues264`, after backing it up as `ServerStorage.UltimateBackups.CinemaCues264_pre324v` (brief §9.1):

1. Inside the `B` literal, after its last line (the 323 named-gap line ending `score323Resolve = nil,`), add these four lines. One is a `Sound135` id already played in the place; the rest are `nil` gaps that play silence.

```lua
	-- 324 (Battle Beast Ultimate 324, chapter C5): a Sound135 clip already played by Q.Sukuna314 and the kit's BB.slam
	whomp = id(9126088815),
	-- 324 named gaps: no approved id in the place yet; nil plays silence (nothing uploaded)
	score324Pulse = nil, score324Slow = nil, score324Hit = nil, score324Resolve = nil,
```

2. Insert the block of section 12.2 immediately before the final `return Q`.

The director attaches it as C7 specifies: `pcall(function() CinemaAudio264.Attach(self, C.AudioView, isThragg and Cues.Beast324Thragg or Cues.Beast324) end)`, where `isThragg = target:GetAttribute("Hero") == "Thragg"` and `C.AudioView = { Events = C.EventsReal, Subtitles = C.Subtitles, Duration = 18.0 }` (R-D1, R-D5).

### 12.2 The block

35 bed rows (33 sounding, 2 named gaps), 90 cue rows (87 sounding, 3 named gaps; 94 one-shot starts at the nominal lists), 1 voice row (2 in the Thragg table). Every comment is on its own line. It is the file validated in section 12.3, unchanged.

```lua
-- 324: Battle Beast T ultimate "WORTHY ADVERSARY" (SmashBrain/04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324, chapter C5).
-- Sound135 ids only (B plus the one Sound135 key added for 324); nil = named gap (silence); nothing uploaded.
-- REAL seconds (t, not tau) on the 60 fps grid. Event names are brief section 8.3 names, read from C.AudioView.Events
-- (real t). Slow motion 6.40-8.75: real beds out, staged slowed copies (k = 0.45), a pulse, real beds back by 8.75.
-- Beds end by 9.05 (the clash blows the air away) and return at 9.50: beds are silent in [9.18, 9.30); hush = "blow" guards it.
-- Voice gate (C5 section 8): the lines are owner-made ElevenLabs takes already in the place (batch 4, batch 5). false = no voice, no subtitles.
local BEAST324_VO = true
-- stop = restore under black (17.80); the last beds fade with the cover (17.50-17.80)
Q.Beast324 = { hush = "blow", stop = "restore",
	beds = {
		-- W: arena wind (windBuild); level follows the camera
		-- S00-S01 the arena floor; out on the cut to the sky
		{ B.windBuild, .14, .55, "sting", 2.65, .60, .05 },
		-- S02 high wind at the apex
		{ B.windBuild, .22, .80, 2.60, 4.45, .05, .05 },
		-- S03 the arena floor again; out with the slow-in
		{ B.windBuild, .14, .55, 4.40, 6.50, .05, .10 },
		-- X: rush (vortex) and J: dive scream (jet)
		-- S01 his vault rushing at the lens; cut dead on the landing
		{ B.vortex, .18, .90, 0.30, "land1", .90, .03 },
		-- S02 the dive, accelerating
		{ B.vortex, .14, 1.30, "diveCommit", 4.45, .60, .05 },
		{ B.jet, .10, .85, "diveCommit", { "diveCommit", .55 }, .40, .25 },
		{ B.jet, .16, 1.05, { "diveCommit", .35 }, 4.45, .25, .05 },
		-- S03 the dive seen wide (a sound bridge over the cut, lower)
		{ B.vortex, .10, 1.40, 4.40, 6.50, .05, .10 },
		{ B.jet, .10, 1.10, 4.40, 6.50, .05, .10 },
		-- S03 his own rush after the launch
		{ B.vortex, .14, 1.15, "launch", 6.50, .03, .10 },
		-- D: pressure (drone) building toward the launch
		{ B.drone, .16, .45, 4.40, 6.50, 1.50, .10 },
		-- slow-in, middle stage (k = 0.72): the tape slowing
		{ B.windBuild, .08, .40, 6.40, 6.60, .05, .10 },
		{ B.vortex, .10, .95, 6.40, 6.60, .05, .10 },
		{ B.jet, .07, .75, 6.40, 6.60, .05, .10 },
		{ B.drone, .14, .32, 6.40, 6.60, .05, .10 },
		-- S04 slow motion (rate 0.1): the same beds at k = 0.45 of their real speed
		{ B.windBuild, .08, .25, 6.50, 8.65, .10, .15 },
		{ B.vortex, .10, .60, 6.50, 8.65, .10, .15 },
		{ B.jet, .06, .45, 6.50, 8.65, .10, .15 },
		{ B.drone, .16, .20, 6.50, 8.65, .10, .15 },
		-- the tone inside the stretched moment
		{ B.airyHum, .20, .60, 6.45, 8.60, .15, .10 },
		-- slow-out, middle stage (k = 0.72): the tape spinning back up
		{ B.windBuild, .09, .40, 8.55, 8.75, .05, .05 },
		{ B.vortex, .12, .95, 8.55, 8.75, .05, .05 },
		{ B.jet, .09, .75, 8.55, 8.75, .05, .05 },
		-- S05 real time: the closing rush; the clash blows it away during the 3-frame hold
		{ B.vortex, .22, 1.40, 8.70, 9.05, .05, .05 },
		{ B.jet, .18, 1.25, 8.70, 9.05, .05, .05 },
		{ B.windBuild, .12, .75, 8.70, 9.05, .05, .05 },
		-- (nothing from 9.05 to 9.50: the clash tail, the haymaker and the blow own it)
		-- S06 the dust dome rolling over the ruins, and the arena-wide rumble under it
		{ B.windBuild, .40, 1.05, 9.55, 10.60, .15, .35 },
		{ B.drone, .18, .40, 9.50, 10.70, .10, .35 },
		-- S07-S08 the arena air after the boom; down for the inhale
		{ B.windBuild, .12, .55, 10.55, "inhale", .40, .25 },
		-- S07 the landing dust rolls past the lens
		{ B.windBuild, .22, .90, "land2", { "land2", .70 }, .05, .40 },
		-- S08b the roar wind: sand pushed outward along the ground (281)
		{ B.windBuild, .42, 1.10, "roar", { "roarEnd", .35 }, .08, .45 },
		-- S09 the mane in the wind; fades with the cover (to = stop)
		{ B.windBuild, .13, .50, { "roarEnd", .10 }, nil, 1.00, .30 },
		-- score stand-in; delete when score324Resolve exists
		{ B.airyHum, .07, .85, 15.00, nil, 1.20, .30 },
		-- named gaps (C5 section 6)
		{ B.score324Pulse, .20, 1, 0.30, 6.40, .60, .10 },
		{ B.score324Slow, .18, 1, 6.45, 8.60, .15, .10 },
	},
	cues = {
		-- B0 black: the beast in the dark
		{ "sting", B.growl, .45, .60 },
		-- B1 over the wall
		-- his mass turns over the arcade top (0.45)
		{ { "vaultCrest", -.10 }, B.heavySwing, .40, .55 },
		-- mane and harness snap at the crest
		{ "vaultCrest", B.cloth, .22, .70 },
		-- the drop arriving at the lens (1.28)
		{ { "land1", -.15 }, B.whoosh, .35, .70 },
		-- K-01 the three-point landing on his feet and the mace head
		{ "land1", B.dragonStep, .75, .75 },
		{ "land1", B.sledge, .60, .70 },
		{ "land1", B.deepBoom, .65, .90 },
		{ "land1", B.dirt, .55, .85 },
		-- the declared skid (1.48)
		{ { "land1", .05 }, B.dirt, .22, 1.25 },
		-- sand rain from the burst (1.58)
		{ { "land1", .15 }, B.debris, .30, .90 },
		{ "rise", B.cloth, .22, .80 },
		-- the hand opens; the haft settles in the sand
		{ "maceRelease", B.clang, .18, .55 },
		-- he sees his rival
		{ "headSnap", B.growl, .35, .75 },
		{ "headSnap", B.cloth, .12, 1.10 },
		-- B2 out of the sun
		-- the head turns toward Battle Beast (2.80)
		{ { "apexHold", .20 }, B.cloth, .10, .90 },
		{ "tipOver", B.cloth, .20, .70 },
		-- the dive commits
		{ "diveCommit", B.whooshSlam, .55, .70 },
		-- the foe passes the lens (4.30, C1/C3)
		{ 4.25, B.whoosh, .50, .80 },
		-- B3 collision course
		-- K-03 sprint plants inside S03 (list event, C2)
		{ "sprintPlants", B.dragonStep, .30, 1.05, each = true },
		-- K-04 the crouch-load: strain, cloth, feet digging in
		{ "load", B.growl, .45, .60 },
		{ "load", B.cloth, .25, .70 },
		{ "load", B.dirt, .20, 1.00 },
		-- the launch tears rocks out of the sand (short tails only: the slow-in is 0.20 s away)
		{ "launch", B.whooshSlam, .70, .60 },
		{ "launch", B.rock, .55, .80 },
		{ "launch", B.dirt, .55, .90 },
		{ "launch", B.boomDeep, .40, 1.00 },
		{ { "launch", .10 }, B.debris, .30, 1.00 },
		-- B4 the splash (slow motion)
		-- the drop into slowed time
		{ "slowIn", B.whomp, .35, .45 },
		-- the torn rocks hang (the launch debris, slowed)
		{ { "slowIn", .05 }, B.debris, .18, .45 },
		-- pulse 1 (6.65, 6.85)
		{ { "slowFull", .05 }, B.thud, .55, .50 },
		{ { "slowFull", .05 }, B.whomp, .30, .50 },
		{ { "slowFull", .25 }, B.thud, .32, .45 },
		-- pulse 2 (7.55, 7.75)
		{ { "slowFull", .95 }, B.thud, .55, .50 },
		{ { "slowFull", .95 }, B.whomp, .30, .50 },
		{ { "slowFull", 1.15 }, B.thud, .32, .45 },
		-- the beast's growl, stretched (8.10)
		{ "splashFrame", B.growl, .28, .40 },
		-- pulse 3 on the splash composition (8.25, 8.45)
		{ { "splashFrame", .15 }, B.thud, .60, .50 },
		{ { "splashFrame", .15 }, B.whomp, .35, .50 },
		{ { "splashFrame", .35 }, B.thud, .35, .45 },
		-- time pulls back (8.40)
		{ { "slowOut", -.10 }, B.suck, .40, .60 },
		-- B5 clash
		-- the fists closing (8.85)
		{ { "clash", -.15 }, B.whoosh, .50, .95 },
		-- K-05 fist meets fist: BOOM (bright and wide; the low end is saved for 9.30)
		{ "clash", B.punch3, .85, 1.00 },
		{ "clash", B.cracky, .75, 1.00 },
		{ "clash", B.sonicBoom, .65, 1.05 },
		{ "clash", B.boomDeep, .50, 1.15 },
		-- exertion as his right arm whips through (9.10)
		{ { "clash", .10 }, B.growl, .40, .75 },
		-- the haymaker (9.15)
		{ { "blow", -.15 }, B.heavySwing, .60, .60 },
		-- K-06 DAMAGE: BAM (deeper, lower, more layers, after the dry beat)
		{ "blow", B.punch3, 1.00, .80 },
		{ "blow", B.cracky2, .85, .85 },
		{ "blow", B.deepBoom, 1.00, .80 },
		{ "blow", B.sub, .90, .60 },
		{ "blow", B.body3, .70, .80 },
		{ "blow", B.sonicBoom, .60, .72 },
		-- named gap
		{ "blow", B.score324Hit, .40, 1 },
		-- B6 the boom
		-- the dust dome rolls over the ruins
		{ 9.60, B.avalanche, .50, .70 },
		-- the cracked column splits (C4)
		{ 9.85, B.statue, .60, .85 },
		{ 9.85, B.debris, .40, .90 },
		-- the foe streaks down (9.90)
		{ { "crash", -.30 }, B.whoosh, .45, .65 },
		-- K-07 the crash and the crater
		{ "crash", B.quakeDebris, .70, .80 },
		{ "crash", B.boomDeep, .70, .85 },
		{ "crash", B.body, .50, .75 },
		{ "crash", B.rock, .45, .85 },
		-- rubble settling (10.80, 11.40)
		{ { "crash", .60 }, B.debris, .35, .80 },
		{ { "crash", 1.20 }, B.rock, .20, .90 },
		-- B7 landing
		-- dropping into frame (10.60)
		{ { "land2", -.10 }, B.whoosh, .30, .75 },
		-- K-08 the feral three-point landing
		{ "land2", B.dragonStep, .65, .75 },
		{ "land2", B.thud, .55, .70 },
		{ "land2", B.dirt, .50, .90 },
		{ { "land2", .10 }, B.debris, .22, 1.00 },
		{ "rise2", B.cloth, .22, .80 },
		-- a foot sets as he stands (11.45)
		{ { "rise2", .25 }, B.dragonStep, .28, 1.00 },
		-- a satisfied rumble (11.55)
		{ { "rise2", .35 }, B.growl, .30, .65 },
		-- B8 the roar
		-- sand trickling into the crater (S08a listens from inside it)
		{ 11.85, B.debris, .18, .70 },
		-- K-09..K-11 three planted steps on the rim
		{ "steps", B.dragonStep, .50, .90, each = true },
		{ "steps", B.dirt, .15, 1.10, each = true },
		-- the inhale: the kit's Lion's Roar wind-up
		{ "inhale", B.inhale, .55, .60 },
		{ "inhale", B.cloth, .20, .75 },
		-- the roar: the kit's Lion's Roar pair (roarBig .75, tiger .70) plus the 281 support layers
		{ "roar", B.roarBig, 1.00, .75 },
		{ { "roar", .05 }, B.tiger, .75, .70 },
		{ "roar", B.roar, .55, .80 },
		{ "roar", B.synthRoar, .30, .55 },
		{ "roar", B.boomDeep, .45, .80 },
		-- the pressure pushes sand and pebbles outward (13.40, 13.55)
		{ { "roar", .10 }, B.dirt, .35, .70 },
		{ { "roar", .25 }, B.debris, .30, .80 },
		-- arms settle
		{ "roarEnd", B.cloth, .15, .80 },
		-- named gap: one breath out (14.35)
		{ { "roarEnd", .15 }, B.exhale, .30, 1 },
		-- B9 worthy
		-- named gap (14.60)
		{ { "roarEnd", .40 }, B.score324Resolve, .22, 1 },
		-- the beaten foe lifts its head
		{ "foeStir", B.cloth, .12, .80 },
		{ "foeStir", B.dirt, .10, 1.20 },
		-- his head turns toward the sun (C2)
		{ 16.20, B.cloth, .10, .90 },
	},
	-- vo {at, attribute, exact subtitle, subtitle window, volume}
	vo = BEAST324_VO and {
		-- S09 (14.65-17.73), speech 14.99-17.48
		{ { "roarEnd", .45 }, "HeroVO_BattleBeast_Ability2", "I was promised a true fight.", 3.08, .70 },
	} or {},
}
-- When the target is Thragg: the same table plus his line at the apex (BeastDirector324 picks this key, C7)
do
	local T = {}
	for k, v in Q.Beast324 do
		T[k] = v
	end
	T.vo = BEAST324_VO and {
		-- S02 (2.70-4.40), speech 2.78-4.25; the subtitle leaves on the cut
		{ { "apexHold", .10 }, "HeroVO_Thragg_Kill_2", "You were never a rival.", 1.70, .35 },
		{ { "roarEnd", .45 }, "HeroVO_BattleBeast_Ability2", "I was promised a true fight.", 3.08, .70 },
	} or {}
	Q.Beast324Thragg = T
end
```

### 12.3 Verified offline

The block was checked with a script (`%LOCALAPPDATA%\Temp\claude\bb324\c5\validate.py`, Python `-I`) that re-implements `CinemaAudio264`'s `evTime`, `build` and bed-level formula and resolves every row against the brief's §8.3 event times (land1 on its grid frame 86/60; `steps` = 11.95, 12.45, 12.95; `sprintPlants` = 4.50, 4.85, 5.20, 5.50 nominal):

- **Parses:** the block, with a stub `B` and `Q`, parses in StyLua 2.5.2 (`stylua` reports only formatting differences, the same as the installed file's style).
- **Ids:** every `B.<key>` resolves against the staged `CinemaCues264` `B` literal plus `whomp`: 36 keys, 36 ids, each in `Sound135.Bank`; 5 gap keys used (`score324Pulse`, `score324Slow`, `score324Hit`, `score324Resolve`, `exhale`), all `nil`. No other id appears. The two VO ids are read from attributes, not written in the block.
- **Grid:** every cue time and bed edge is a whole 60 fps frame. The only off-grid value found was the brief's own 1.43 for `land1` (between frames 85 and 86); the rows follow the event, so the frame C2/C7 choose is the frame the landing is heard (conflict 6).
- **Silence:** summed bed level exactly 0 in [9.18, 9.30) without the built-in hush (480 samples), and 0 over [9.05, 9.50).
- **Counts:** 35 bed rows (33 sounding), 90 cue rows (3 gaps), 94 one-shot starts, 1 voice row (2 in the Thragg table).
- **Density:** at most 16 one-shot starts in any second (9.00–10.00) and 10 audible beds (6.45–6.50); the summed bed level peaks at .71 (6.45).
- **Not verified:** how anything sounds, the library clips' lengths and loop seams, and run-time behaviour inside a live `CinemaAudio264`.

### 12.4 Phase C steps (build order step 4, brief §9.9)

1. Back up `CinemaCues264` as `UltimateBackups/CinemaCues264_pre324v`.
2. Add the four lines inside `B` (section 12.1); paste the block before `return Q`; leave `BEAST324_VO = true` unless the lead says otherwise.
3. Confirm `BeastDirector324` meets R-D1…R-D7 (and R-D8 if adopted): the real-t event map with every name used here, `Update` on real t, the late-caption pruning, the module-load preload of both tables, the Thragg switch, restore before destroy.
4. Run the voice checks of section 8.6; apply the Thragg fallback if needed. Write no attribute.
5. In the harness, run 0 → 18.0 with audio on, once per table: no `CinemaAudio264` warning; QA-AUD-01…04 and the event-resolution probe pass; every one of the 36 ids and both VO ids reports loaded (a library clip can be withdrawn, and the place must still match the save).
6. The listening pass (section 11.2), every change logged.
7. Never save or publish; remind the owner: **Ctrl+S, then Publish.**

## Conflicts and open questions for the lead

1. **Battle Beast has voice lines now** (batch 4, 2026-10-21), against brief §2, `99 Vault Administration/History/Open issues.md` (2026-10-17) and the `Q.BattleBeast281` comment. *Default: use `HeroVO_BattleBeast_Ability2` in S09; reconciliation corrects the records.*
2. **"I was promised a true fight."** may read as disappointment rather than respect. *Default: keep it (the respectful roar and the foe's stir steer it); if rejected, no Battle Beast line, since no other line fits S09.*
3. **Both batches are ElevenLabs `ivc` takes.** *Default: play them, per the owner's 323 decision O-1 and the lead's "reusing ids already in the game is fine"; `BEAST324_VO = false` turns both off.*
4. **`HeroVO_Thragg_Kill_2` contains "Kill"** (owner rule 1.2-12: no such words "in subtitles or names"). The subtitle is clean and the key is an existing attribute only read here. *Default: use it; if the lead reads the rule as covering script strings, use `HeroVO_Thragg_Ability1` ("You will yield.") if it exists.*
5. **The Thragg line needs a table switch in the director** (R-D5). *Default: as specified; any other target gets the identical cut without it.*
6. **The brief's 1.43 (`land1`) is between frames.** *Default: rows follow the event; C2/C7 choose 86/60 or 85/60.*
7. **The mace fallback** (palm landing, mace hidden). *Default: if it ships, delete the `maceRelease` `clang` row; `sledge` stays as the heavy palm.*
8. **R-D8 slow-motion equalizer** is a director addition. *Default: on if C7 accepts; the design works without it.*
9. **The fallback scene attaches the same table** (the pulse plays over a fixed shot). *Default: yes; the 9.30 stack sells the server's damage.*
10. **Unheard ids and lengths** (the roar and clash tails, slowed loop seams). *Default: the listening pass adjusts within section 11.2; the fix orders of sections 5.5 and 6.3 apply.*

## Reference receipts

| # | Source | Mode | Taken | Not taken / limitation |
|---|---|---|---|---|
| R1 | M1, the comic splash (the lead's words, brief §1.1) | description | the clash as one image: suspension, then "their huge boom" | blood, comic captions; no file |
| R2 | `CinemaAudio264`, `Sound135`, `VoiceLines214`, `Cues135F`, `Pack135F` and the `SpiderCombat` attributes in `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` | code read and attributes decoded offline | engine semantics (§1.3); the bank; the five Battle Beast ids and texts; the kit's Lion's Roar pitches, `inhale`, `sledge`, `whomp` | the save predates batch 5 |
| R3 | `Pending323/spider323/src/CinemaCues264.lua` (`B`, `Q.BattleBeast281`, `Q.Invincible279`, `Q.Sukuna314`, `Q.Spider323`) | code read | 281's roar stack and wind; 279's dive; 314's heartbeat; row syntax and own-line comments | 281's mace drag and blow ladder |
| R4 | `Blender/HeroVO321/` and `Blender/HeroVO324/` (`upload/*.mp3`, manifests, `transcripts.json`, `wire324f.lua`) | measured (PyAV), read; not listened | lengths, speech windows, levels; `ivc` names; which Thragg attributes are wired | upload copies, not the Roblox assets |
| R5 | 323 `chapters/C5`, `04 Reconciliation.md` (O-1, O-2, R-61), `05 Build sheet.md` B9, `06 Build log.md`; `SpiderDirector323.lua`, `SpiderChoreography323.lua` | read | the laws, director requests, staged pitch, the −24 dBFS dialogue target, the voice decision, QA-AUD format | train-specific beds |
| R6 | `12 Audio and Voice/Development Studies/Audio/` (18 notes and index), `14 Studio Production/Agents/Audio Design Specialist.md`, `11 UI and UX/Development Studies/UI and accessibility/Subtitle lanes and audio independence.md` | read in full | contact truth, one owner, loop lifecycle, explicit ducking, tails and frequency space, cold starts, mono review, honest notes | guidance, not tested SMASH behaviour |
| R7 | `01 Cutscenes/Directed Production/Direction and Trailers/08 Sound direction and honest audio review.md`; `90 Research Archive/Campaigns/Deep Archive/Studies/AN09 Sound and visual accents as one action language.md`; `01 Cutscenes/Cinematic Atlas/Cutscene direction/A shared beat contract for camera animation audio and VFX.md` | read in full | a job per sound; event-relative timing; a reasoned silence before the release; a remark after the consequence | no audio was reviewed in them |
| R8 | `04 Characters and Pop Culture/Quality Expansion/Characters/Battle Beast.md`; `12 Audio and Voice/SMASH Production/Hero voice lines.md`; `12 Audio and Voice/SMASH Production/Voice lines remaining 25 draft.md`; `04 Characters and Pop Culture/SMASH Roster/Battle Beast.md`; `99 Vault Administration/History/Open issues.md` | read | silence before the largest strike; an animal edge in exertion; which lines exist and their delivery; the 2026-10-17 gaps | the drafts' unrecorded lines |
| R9 | `06 Maps and Worlds/SMASH Maps/Batcave/07 …` §10; `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/…/Sound.md` and `Reference Video Library/Game Audio.md`; `Pending323/moderation/README.md` | read | `PlaybackSpeed` moves speed and pitch together; named-request ducking (not needed); no sound was Blocked on 2026-10-22 | videos not watched |

## Ledger adoptions

To be added in the reconciliation pass (02 §6): every ledger entry naming C5, adopted (where) or rejected (why). No ledger existed when this chapter was written.
