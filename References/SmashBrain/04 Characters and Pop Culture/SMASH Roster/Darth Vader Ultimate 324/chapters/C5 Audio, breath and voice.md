---
title: "Darth Vader Ultimate 324 — C5 Audio, breath and voice"
tags: [darth-vader, ultimate, cutscene, phase-b-chapter, audio, breath, saber, voice, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C5 Audio, breath and voice

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [Audio production studies](../../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/INDEX.md) · [Audio Design Specialist](../../../../14%20Studio%20Production/Agents/Audio%20Design%20Specialist.md) · [Hero voice lines](../../../../12%20Audio%20and%20Voice/SMASH%20Production/Hero%20voice%20lines.md) · precedents [Spider-Man 323 C5](../../Spider-Man%20Ultimate%20323/chapters/C5%20Audio%20music%20and%20voice.md), [Battle Beast 324 C5](../../Battle%20Beast%20Ultimate%20324/chapters/C5%20Audio%20music%20and%20voice.md) · [Darth Vader](../../Darth%20Vader.md)

This chapter designs the sound of "THE HALLWAY": darkness, a breath before any image, a red blade that is the loudest clean thing the audience has heard, bolts turned aside without the stride breaking, the Force heard as pressure rather than as a blast, one stroke out of a dry beat, and the breath alone in the dark at the end. The place has no lightsaber and no breathing sound (`B.saber = nil`, `B.vaderBreath = nil`), so both are built here from sounds already in the game: the `CinemaCues264` bank and four Roblox built-in sounds that this place already plays. The chapter owns the `CinemaCues264.Q.Vader324` table (beds, cues, hush, stop, voice), the breath rhythm that C1 and C2 sync to, the voice decision, the mix and the QA-AUD mapping. Nothing is uploaded and no voice line is added.

## 0. Status, sources and conventions

### 0.1 Constraints this chapter meets

- **No uploads** (brief §1.2-3): 35 `Sound135` library clips already in `B`, and 4 Roblox built-in `rbxasset://sounds/` files that live scripts here already play (added to `B` as keys, section 9.2), which the brief allows.
- **Voice only from existing `HeroVO_DarthVader_*` attributes, and only if it earns its place.** The decision is no voice (section 8); one optional line sits behind a gate that ships closed.
- **No harm words** in readable text: by default there is no subtitle at all. **No mid-line comments** in the block (QA-CON-05).

### 0.2 What was read, measured and not done

- **Offline only, no Studio.** The recovery save `RobloxGames/Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` was parsed with `su323anim/tools/rbxl.py` (Python `-I`, scratch `%LOCALAPPDATA%\Temp\claude\vader324\c5\`). Read in full: `CinemaAudio264`, `Sound135`, `HeroVoice200`, the Vader rows of `VoiceLines214`, the sound section of `VaderFX120` and the audio attach of `VaderDirector264`. The `SpiderCombat` attributes were decoded (all six `HeroVO_DarthVader_*` ids exist) and every `rbxasset://sounds/` path in the save was listed (section 9.2). Staged sources read: `Pending323/spider323/src/CinemaCues264.lua` (the `B` literal, `Q.Vader264`, `Q.BattleBeast281`, `Q.Spider323`), `Q_Spider323.lua`, and the audio wiring of `SpiderDirector323` and `SpiderChoreography323`.
- **Measured, not heard:** the six Vader voice files with PyAV (section 8.1). **No listening:** every volume and speed is a proposal until Phase C hears it (`01 Cutscenes/Directed Production/Direction and Trailers/08 Sound direction and honest audio review.md`); clip characters are inferred from keys, `Sound135` sections, earlier tables and v120's use of the built-ins.
- **Other chapters** did not exist yet (the `chapters/` folder was empty): their values are the brief's nominal times, marked ⟂. The save predates voice batch 5 and the 324 kit work; nothing here depends on them.

### 0.3 Conventions

Times are **real seconds** t (0 = `startedAt`), never τ: sound runs on real time (brief §8.1). Where a body or camera chapter needs a time in τ the table gives both columns (up to 12.85 τ = t; after 14.10 τ = t − 0.75; after 19.3667 τ = t − 0.8167). Every cue time and bed edge is on the 60 fps grid; times between hundredths are written as frames (`1160 / 60` = 19.333). Rows that belong to an event are written against the **event names of brief §8.3** (`"ignite"`, `{"D3", -4 / 60}`), so a reconciled event moves its sounds; free foley, the breath (owned here) and the two locked numbers `hush = 19.30` and `stop = 24.60` are numbers. **vol** is `Sound.Volume`, **speed** is `PlaybackSpeed` (pitch and length together). Sounds are named by bank key (`B.hum`). Hand-offs: ⟂C1 lens and cut detail, ⟂C2 Vader's pose and step times, ⟂C3 the opponent's, the troopers' and the bolts' times, ⟂C4 effect times, ⟂C7 director behaviour and the event map, ⟂C8 probes.

## 1. Sound design concept

### 1.1 The idea

The picture's engine is dread becoming inevitability (brief §3.2). The sound's rule is: **the breath is the clock.** It starts before he is seen, runs on a fixed mechanical rhythm (in 1.2 s, out 1.6 s) from 2.80 to the black, and never speeds up, slows or skips. Fire, the Force, the slowed moment, the clash and the stroke all happen inside it; every 2.8 s the audience hears that nothing the defenders do changes his pace. That is the aura in sound: not loudness but indifference.

Around the breath, five sound states:

1. **The lit hall (B0–B1).** A far pressure boom through the hull in the black, a low ship floor, the panels' electrical buzz and a distant alarm. Each dying bank takes a step of the buzz with it (a neon pop and a relay clack, each nearer the lens). The first breath comes 0.10 s after the fifth bank dies, out of a quiet the panels just made.
2. **The dark (B2).** Floor, far alarm, breath. The ignition at 4.30 is the loudest clean event so far; then the hum, which stays and follows his distance from the lens.
3. **The advance (B3–B4).** Thin bright bolts; each deflection a wrist-sized blade move and a short crackling clash. The Force is **pressure**: an inward pull before each gesture, a dense low push, a held tone; no explosion.
4. **The clash (B5).** The world slows; his breath keeps its rhythm and loses only pitch. The leap's rush is cut dead by the catch.
5. **The stroke and the dark (B6–B7).** The breath at its loudest; for the seven frames of the stroke every bed is gone and only the falling blade is heard; then the heaviest stack of the cut; then hum, floor and breath until the blade retracts and the last exhale fades into black.

There is no score and no voice: the breath, the hum and the silence do the music's work (section 8).

### 1.2 The laws (binding on Phase C)

1. **Ids only from `B`** (`Sound135` keys plus the four built-in keys of section 9.2) or an existing VO attribute; the `nil` gaps `B.saber` and `B.vaderBreath` are not referenced (C8's QA-AUD-01).
2. **One owner:** only `CinemaAudio264` makes sound (R-D6).
3. **Real time:** cues, beds, voice and subtitles run on t; slow motion and hit-stops never slow sound; the slowed world is staged copies (section 5).
4. **The breath never yields:** its grid is fixed; the only liberty is the silence before the stroke (section 6.1), which shortens one exhale and moves no onset.
5. **Contact truth:** whoosh on the accelerating motion, transient on the contact frame, tail after (`12 Audio and Voice/Development Studies/Audio/Audio event timing and visual contact.md`). The catch is not a hit and has no hit layer.
6. **Escalation:** `deepBoom` and `sub` play once, on the stroke.
7. **One job per key** (`12 Audio and Voice/Development Studies/Audio/Variation without changing threat meaning.md`): `elecWhoosh` the blade moving, `zap` the blade touching energy or armour, `arc` a bolt on the blade, `laser` a bolt, `sizzle` a hot hit on a surface, `suck` the Force drawing in, `airyHum` the Force holding, `gunGrab` a light circuit switching, `thud` a foot or knee.
8. **Player settings win, interruptions are silence, everything is a proposal until heard.**

### 1.3 What `CinemaAudio264` actually does (read from the save)

| Mechanism | Behaviour | Consequence here |
|---|---|---|
| Attach | participants only; one Folder in SoundService (groups `CinemaSfx264`, `CinemaVoice264`); two-dimensional | distance is level and timbre only |
| `at` forms | number, `"event"`, `{"event", offset}`, `{"listEvent", offset, index}`; a table event resolves to its first element; `each = true` expands a list with a ±4.8 % pitch spread | `steps` by index, C3's bolt lists expanded |
| Cue | one Sound, fired when crossed, skipped if more than 0.25 s late, destroyed on `Ended`; `nil` id dropped | a one-shot cannot be stopped: every sound that must end on a frame is a bed |
| Bed | looped; level `vol · clamp((t − from)/fadeIn) · clamp((to − t)/fadeOut)`; starts from the file's beginning when first audible; `to` capped at `stop` | each breath phase is a bed row: exact envelope, deterministic onset, right level for a late client |
| Hush | bed levels 0 in `[hush − 0.12, hush)`; the bed keeps playing silently and resumes | `hush = 19.30`; the table is silent from 19.15 by itself |
| Stop / voice / teardown | `cfg.stop` (default `"returnCover"`); voice needs `rbxassetid://<digits>`, adds its subtitle, dips sfx to 0.7; `Destroy` removes the folder | `stop = 24.60`; `vo = {}`; interruptions are instant silence |

### 1.4 Requests to the director (⟂C7)

`CinemaAudio264` does not change. These are requests to `VaderDirector324` and the composer copy; most are already true of `SpiderDirector323` and the Battle Beast 324 copy.

| # | Request | Why |
|---|---|---|
| R-D1 | `C.AudioView = { Events = C.EventsReal, Subtitles = C.Subtitles, Duration = 25.0 }`, with **every brief §8.3 name** used in section 12.3 in real seconds (`sting`, `panelsDie1`…`panelsDie5`, `strobesOn`, `ignite`, `headTurn`, `D1`…`D5`, `T2down`, `pinRaise`, `pin`, `step`, `pushWind`, `push`, `T4wall`, `T5wall`, `T3drop`, `oppCharge`, `oppLeap`, `slowOut`, `catch`, `throw`, `oppLand`, `oppRest`, `oppKneel`, `windUp`, `strokeStart`, `oppCollapse`, `headRise`, `deactivate`, `lastStrobe`, `fireOpen`) plus three lists: `steps` (Vader's ten steps, brief order), `boltFire` and `boltImpact` (C3's bolt table: every fire time, every miss's wall impact) | a missing name silently drops its rows; C8's resolution probe catches it (section 11.1) |
| R-D2–R-D5 | `Update` with real t; on the first `Update` drop subtitles that began more than 0.25 s earlier; preload every id of `Cues.Vader324` at module load; the restore at 24.60 leaves the audio, `Destroy` at 25.00 | as 323 and Battle Beast 324 (`12 Audio and Voice/Development Studies/Audio/Cold audio starts and loading priorities.md`) |
| R-D6 | No 324 module creates a Sound; set `Cinematic101Active` for the run so `HeroVoice200` stays silent | one owner; `HeroVoice200.hero()` returns nil while that attribute is set, so no gameplay line can play over the breath |
| R-D7 (optional) | Slow-motion filter: an `EqualizerSoundEffect` under `CinemaSfx264` (inside the audio folder) driven by r = `C.Rate(t)`: `HighGain = −14·(1 − r)/0.8`, `MidGain = −4·(1 − r)/0.8`, `LowGain = 0`, present only in [12.85, 13.90] | Battle Beast 324's R-D8 with our rate map (r falls to 0.2, so the factor is 0.8); a true duller world without assets |
| R-D8 (optional) | Helmet filter: after Attach, create a SoundGroup `VaderBreath324` parented to `CinemaSfx264` and inside the audio folder, give it an `EqualizerSoundEffect` (Low −4, Mid +3, High −9) and an `EchoSoundEffect` (Delay 0.012, Feedback 0.30, WetLevel −9, DryLevel 0), and move every bed Sound whose `SoundId` equals `B.breathAir` or `B.steam` into it | a short comb echo and a band-limited tone make noise read as breath *inside a mask* (section 2.7); nested under the sfx group, so a voice dip still applies; destroyed with the folder |

### 1.5 Clock, holds and cuts

Sound runs on t. The holds freeze bodies, not sound: the catch stack fires on 14.05 (first frame of hold 3) and the stroke stack on 19.30 (hold 4), and both ring across their holds; `C.TauToReal` maps a held τ to the hold's first frame, so the events resolve there whichever clock the spec uses. Only the hum follows the lens shot by shot (section 3.3, 0.05 s overlaps); the floor, the alarm and the breath run straight through every cut, as the dossier advises (his breathing carries continuity across a cut, `04 Characters and Pop Culture/Quality Expansion/Characters/Darth Vader.md`).

## 2. The breath

### 2.1 The problem

There is no breathing asset: `B.vaderBreath = nil` since 2026-10-16 (`99 Vault Administration/History/Open issues.md`), and no new sound may be uploaded. The brief wants a breath that reads as his respirator, on a fixed rhythm, audible from 2.80 to the end, never overlapping a voice line, never masking a contact. It must be built from noise and texture already in the game.

### 2.2 Sources considered

| Source | What it is (inferred) | Verdict |
|---|---|---|
| `rbxasset://sounds/action_falling.ogg` | built-in falling-wind loop: stationary air noise | **The air layer.** v120 (`VaderFX120` line 293) built Vader's breath from it (0.42 in, 0.30 out). Slowed, it is air through a regulator; stationary noise survives staged speeds and bed restarts without a seam. |
| `B.inhale` 9113588357 | `Sound135` "creatures and voices": a recorded inhale | **The inhale's body**, a quiet one-shot at × .80: a lung behind the air |
| `B.steam` 9119624326 | steam hiss | **The exhale valve**: its attack at × .45, held to 0.85 s by a bed window |
| `rbxasset://sounds/clickfast.wav` | built-in click (`EntranceFX132`) | **The regulator click** at each turn, × .55 at .06; deletable |
| `B.drone` | low drone | the floor, and the **fallback** (section 2.6) |
| `B.hissy`, `Sound135` `hiss` | hiss textures | rejected: reads as a creature, not a machine |

### 2.3 Construction of one cycle

Each 2.8 s cycle is five rows, all on real t:

| Layer | Row | Envelope (linear fades of `CinemaAudio264`) | Speed | Level |
|---|---|---|---|---|
| Inhale air | bed `breathAir`, [in, in + 1.20] | fade in 0.55, fade out 0.40: a slow draw that peaks 0.25 s before the turn | 0.42 | vI |
| Inhale body | cue `inhale` at in | the clip's own shape | 0.80 | 0.5 · vI |
| Regulator click | cue `valveClick` at in + 1.20 | — | 0.55 | 0.06 |
| Exhale air | bed `breathAir`, [out, out + 1.60] | fade in 0.22, fade out 1.25: front-loaded, a long falling tail | 0.30 | vE = 1.25 · vI |
| Exhale valve | bed `steam`, [out, out + 0.85] | fade in 0.04, fade out 0.70 | 0.45 | 0.35 · vE |

The inhale ends at zero and the exhale starts from zero, so there is a dip of a few hundredths at the top of every breath, where the click sits: the pause and the valve of a machine. The exhale is louder, lower and longer than the inhale, as v120 had it (0.70 against 0.55) and as the respirator sounds in memory. Each air row is its own Sound and starts its file from the beginning; for stationary noise this is inaudible.

### 2.4 The rhythm grid (locked by this chapter; C1 and C2 sync to it)

Period 2.80 s from `breath1` = 2.80 (brief §8.3). The grid hits `breath1` and the brief's final 22.40 exactly, puts an inhale onset on the head turn (5.60) and the catch (14.00), and puts the last exhale onset on `lastStrobe` (23.60).

| Cycle | Inhale (real) | τ | Exhale (real) | τ | Ends | Shot | What falls inside |
|---|---|---|---|---|---|---|---|
| 1 | 2.80 | 2.80 | 4.00 | 4.00 | 5.60 | S01 → S03 | the first breath from the dark; **ignition 4.30** in the exhale |
| 2 | 5.60 | 5.60 | 6.80 | 6.80 | 8.40 | S03 → S04 | **headTurn 5.60** on the inhale; fireOpen 6.45; D1, D2, D3 in the exhale |
| 3 | 8.40 | 8.40 | 9.60 | 9.60 | 11.20 | S04 → S06 | D4, D5 in the inhale; **pin 10.55** in the exhale |
| 4 | 11.20 | 11.20 | 12.40 | 12.40 | 14.00 | S06 → S08 | push 11.80 in the inhale; the exhale runs through the slow motion (section 5) |
| 5 | 14.00 | 13.30 | 15.20 | 14.45 | 16.80 | S08 → S10a | **catch 14.05** on the inhale; the throw and landing; oppKneel 16.20 |
| 6 | 16.80 | 16.05 | 18.00 | 17.25 | 19.60 | S10 → S11 | the wind-up and **the stroke** in the exhale (cut at 19.15, released 19.30) |
| 7 | 19.60 | 18.78 | 20.80 | 19.98 | 22.40 | S11 → S12 | the collapse; the final image begins |
| 8 | 22.40 | 21.58 | 23.60 | 22.78 | 24.60 | S12 | **deactivate 22.80** in the inhale; the last exhale into black |

C7 publishes these as `spec.events.breathIn = {2.80, 5.60, …, 22.40}` and `breathOut = {4.00, …, 23.60}` (real; converted to τ by `C.Tau` for C2's chest layer, read in real t by C1's breath dolly) ⟂C7. Because C2's chest keys sit at τ(in) and τ(out), the slowed body still reaches each breath key on the frame the sound does.

### 2.5 Level: a slow crescendo, not perspective

The breath is not placed in the room. It does not jump when the lens cuts from 40 studs to 3; it is placed in the audience and grows across the cut (the brief asks for "breathing louder" in S10). Inhale peaks vI: 0.16, 0.19, 0.20, 0.22, 0.24, 0.30, 0.32, 0.34 for cycles 1–8; exhale 1.25 times that (0.20 → 0.425). The first breath is louder than realism would allow from 40 studs away: it is heard anyway, which is the point. Distance is told by the hum (section 3.3).

### 2.6 The fallback: a low pressure pulse

If the listening pass finds that the air layer reads as wind and not as breath, one flag at the top of the block, `VADER324_BREATH_PULSE = true`, swaps the air rows' source to `B.drone` at speeds 0.30 (in), 0.26 (out), 0.18 (slowed) with levels × 1.4, on the same grid and envelopes. The valve hiss, the inhale body and the click stay. The result is a felt swell, in and out, under everything: no longer a literal breath, still the clock. Phase C may also try, before falling back: the inhale air at 0.38–0.46, the exhale at 0.26–0.34 (±10 %), R-D8 on or off, and the valve at ±3 dB. Each attempt is logged.

### 2.7 The helmet (optional R-D8)

A breath through a mask is a short, hollow resonance. R-D8 routes the breath rows through a group with a 12 ms echo (a metallic comb near 83 Hz and its multiples) and a band-limited EQ: engine objects, not assets, destroyed with the audio folder. Roblox's "Beyond the dark" guide makes the same move (an existing recording reshaped by EQ and an effect into an object's voice). Without R-D8 the raw layers still carry the rhythm.

## 3. The saber

### 3.1 Vocabulary

| Job | Sound(s) | Notes |
|---|---|---|
| Ignition | `zap` .70 × .80 (the snap), `unsheath` .55 × .34 (a low metallic ring, v120's ignition), `elecWhoosh` .55 × .60 (the blade extending over 0.18 s), `discharge` .30 × .80 at +0.05 (crackle tail) | v264 used `zap` + `discharge`; v120 `unsheath` .34 + a slowed ping |
| Hum | bed `hum` × .62, level per shot | v264's `hum` at .70, lowered to read heavier |
| Near-blade buzz | bed `saberBuzz` (`electronicpingshort.wav`) × .12, close shots only | v120's hum source; the proximity detail |
| Blade moving | `elecWhoosh`: small and high on a deflection (× 1.30–1.51), slow and low on the wind-up (× .55) and the stroke (× .50) | the hum "whoom" a bed cannot pitch |
| Bolt on blade | `zap` + `arc`, then the bolt leaving (`laser` .14 × 1.55) | section 3.5 |
| Contact with armour | `zap` .90 × .70 + `discharge` .80 × .75 in the stroke stack | section 6.2 |
| Retraction | `suck` .45 × .90 (the closing swell), `unsheath` .32 × .30 (v120's retract), `discharge` .30 × .60 at +1 frame; the hum bed fades to nothing over 22.80–22.95 | section 7 |

A future approved `B.saber` would replace the ignition stack's `unsheath` row and the hum rows (section 9.3).

### 3.2 The ignition (4.30, locked)

Before it: the floor (.10), the far alarm (.05) and the first exhale (from 4.00). At 4.30 snap and ring land on the frame the blade starts to grow (C4's 0.18 s; the QA-CAM-11 frame), the whoom spans the growth, the crackle follows at 4.35, and the hum fades in over exactly 0.18 s, arriving with the full blade. The stack sums to 2.10 vol units over a bed sum of .40: about 14 dB above the world, more than anything before it (sting .55, loudest panel death .72). The opponent's recoil (`cloth` + `thud`, 4.40–4.45) answers 0.10 s after the cause.

### 3.3 The hum and proximity

Two-dimensional sound tells distance by level and timbre. The hum's level is set per shot from C1's nominal lens distance to the blade; the buzz layer, which carries the close detail, plays only when the lens is within about 6 studs.

| Shot | Real t | Lens to blade (nominal, ⟂C1) | Hum vol | Buzz vol |
|---|---|---|---|---|
| S02 | 4.30–4.95 | ~22 | .20 (fades in over 0.18 s) | — |
| S03 | 4.90–6.45 | ~2–3 (the mask, lit from below) | .42 | .10 |
| S04 | 6.40–8.55 | ~15–25 (down the lane) | .16 | — |
| S05 | 8.50–10.25 | ~5 (lateral) | .36 | .08 |
| S06 | 10.20–11.45 | ~3 (behind his shoulder) | .40 | .09 |
| S07 | 11.40–12.65 | ~9 (wide) | .24 | — |
| S08 | 12.60–12.95 / slowed 12.85–13.95 / 13.75–14.15 | 3–6 (orbit) | .32 / .30 × .38 / .34 | — |
| S09 | to 15.65 | ~4 | .34 | .07 |
| S10a | 15.60–17.05 | 12 → 5 (he walks toward the lens) | .16 base + .22 rising over 1.40 s | — |
| S10b | 17.00–18.45 | ~3 (frontal) | .44 | .10 |
| S11 | 18.40–19.15, 19.45–20.25 | ~5 | .38, .34 | .08, .07 |
| S12 | 20.20–22.95 | ~13 | .24, fading over the retraction | — |

S10a's rising row is the one place the hum *moves*: as he comes out of the haze toward the lens, the hum climbs from .16 to .38 over 1.4 s. The S10a/S10b split at 17.00 is C1's; if it moves, the two S10 rows move with it ⟂C1.

### 3.4 Swings

There are no flourishes (the dossier's economy). Each deflection is preceded by a short, high `elecWhoosh` four frames before contact, the wrist-led move of C2's `V_DEFLECT_*`; louder in S05 (.32) than in S04 (.18, far). The wind-up (18.45) gets a slow, low `elecWhoosh` (.34 × .55) as the blade rises overhead, with the cape's `cloth`. The stroke's fall (19.18–19.30) is `heavySwing` .78 × .70 under `elecWhoosh` .62 × .50: the biggest whoom of the cut, starting on `strokeStart` and filling the dry beat (section 6.1). After the contact the blade settles low with a small `elecWhoosh` .22 × .70 at 19.50.

### 3.5 A deflection, frame by frame

| Offset | Sound | Meaning |
|---|---|---|
| −4 frames | `elecWhoosh` × 1.30–1.51 | the wrist turns the blade into the bolt's path |
| 0 (Dn) | `zap` + `arc` | the bolt meets the blade: a crackling, slightly metallic clash |
| +0.05 | `laser` .14 × 1.55 | the bolt leaving in its new direction, higher and quieter than a fresh shot |
| C3's impact time | `sizzle` (via `boltImpact`) | where it lands, if it lands on a wall |

Pitch per deflection keeps one signature and varies the texture: D1 1.10, D2 1.04, D3 0.96 (heavier, because it comes back), D4 1.12, D5 1.06; the clash is .40–.45 in S04 and .55 in S05. D3's rebound hits C2 at K-02 (8.05): `sizzle` .40, `clang` .40 × .90 (the crate), and T2 dropping behind it (`body` .28, `cloth` .14 at +0.05).

## 4. Bolts, the Force, the panels and the world

### 4.1 Bed architecture

| Layer | Key | Rows | Carries |
|---|---|---|---|
| Breath | `breathAir`, `steam` | 26 | section 2 |
| D, floor | `drone` × .40 | 4 | the hull under everything: 0.10–12.95, slowed 12.85–13.95, 13.75–19.15, 19.45–24.60 (fading out over the last 1.4 s) |
| E, hall buzz | `arcing` × .40 | 5 | the lit panels' electricity, a step quieter with each dying bank: .12 → .09 → .065 → .04 → .02 → gone at 2.70 |
| L, alarm | `alarm` × .55 | 1 | far and slow from `strobesOn` (2.50); fades out under the first volley (6.45–7.20) and never returns: once he is visible, nothing warns any more |
| H, hum | `hum` × .62 | 15 | section 3.3 |
| Z, buzz | `saberBuzz` × .12 | 7 | close shots only |
| F, Force holding | `airyHum` | 3 | the pin (10.55–12.20, × .40), the slowed moment (12.85–13.95, × .50), the catch hold (14.05–14.65, × .45) |
| G, push wave | `windBuild` × 1.10 | 1 | 11.80–12.45: the distortion travelling down the hall |
| X, rush | `vortex` | 3 | the leap slowed (12.90–13.95, × .45), its last real-time approach cut dead on the catch (13.75–14.05, × 1.05), the throw's flight (14.65–15.00, × 1.20) |
| S, skid | `sawScrape` × 1.15 | 1 | the declared skid 15.00–15.35 (K-06) |

66 bed rows. At most 9 are audible at once, inside the slow-motion crossfades (12.85–13.00 and 13.75–13.95); 7 for 0.05 s on three cut overlaps (10.20, 15.60, 18.40); at most 6 elsewhere. The summed bed level never exceeds 1.13 vol units (18.22, the loudest exhale under the closest hum).

### 4.2 The panels dying (1.10–2.70)

Each `panelsDieN` is two sounds and one step: a `neonZap` × .80 (the tube giving out) and a `gunGrab` × .50 (a heavy relay clack), while the buzz bed drops a step. The banks die toward the lens, so each is louder than the last (zap .16 → .40, relay .14 → .32). `strobesOn` (2.50) gets its own relay (`gunGrab` .28 × .42): the emergency circuit taking over, one sound for a change of state. The same relay ends the strobes at `lastStrobe` (section 7), so the cut opens and closes on the same mechanism.

### 4.3 Bolts

C3 owns the bolt table. Every fire time arrives as the list event `boltFire` and plays `laser` .32 × 1.25 (`each = true`; the ±4.8 % spread keeps a volley from sounding machine-gunned); every miss's wall impact arrives as `boltImpact` and plays `sizzle` .16 × 1.30. One level serves S04 and S05: perspective is carried by the per-shot hum and deflection levels. With the stand-in volley (12 shots, 4 impacts) 6.70–7.70 is the densest second, 16 starts (323: 15, Battle Beast 324: 16); a larger volley is lowered up to 3 dB, never thinned.

### 4.4 The Force

The dossier's rule, "a small hand movement precedes the object response", is a sound rule too: the Force is heard as an inward pull on the gesture, then the consequence.

| Moment | Real t | Sound |
|---|---|---|
| Pin, raise | `pinRaise` 10.30 | `suck` .40 × .55 (air drawn toward the palm), `cloth` .14 |
| Pin, impact | `pin` 10.55 (K-03) | `body3` .55 × .85, `clang` .45 × .70 (the ceiling plate), `debris` .30 (dust), `cracky` .22 × .80 (the dent) |
| Pin, hold | 10.55–12.20 | `airyHum` .10 × .40 bed: the pressure holding him up |
| Push, wind | `pushWind` 11.55 | `suck` .45 × .70, `cloth` .16 |
| Push | `push` 11.80 | `whooshSlam` .65 × .60, `boomDeep` .55 × .80, `debris` .18 at +0.05, and the `windBuild` wave bed (.32 × 1.10, 0.65 s, fading as it travels) |
| Walls | `T4wall` 12.05 / `T5wall` 12.10 (K-04) | `body3` .45 + `clang` .40 / `body` .42 + `clang` .34: two distinct bodies, 3 frames apart |
| T3 falls | `T3drop` 12.20 | `body` .24, `thud` .20: quiet, behind him, out of focus |
| Catch | `catch` 14.05 (K-01) | section 5.4 |
| Hold | 14.05–14.65 | `airyHum` .16 × .45 bed; one `cloth` .14 strain at 14.30 |
| Throw | `throw` 14.65 | `whooshSlam` .62 × .75 (the flick), `cloth`, the `vortex` flight bed to the landing |
| Landing | `oppLand` 15.00 (K-06) | `body3` .60, `thud` .45, `dirt` .30, the `sawScrape` skid slice to `oppRest` 15.35 |

The troopers' reactions sound at their own events, which C3 places at least 2 frames after the palm's peak; the sounds follow those events, so the order cause → reaction is kept in sound as in picture.

### 4.5 Bodies and foley

Vader's ten steps (K-07) are `thud` × .78, heavy on a metal deck, indexed so their level follows the lens (.14 far in S04 to .42 frontal in S10b); the breath is the clock, the steps its weight. The opponent's charge strides (`oppCharge`, +0.25 ⟂C3), take-off, short leap whoosh, knee (`oppKneel`), guard (18.60) and collapse (`body3` at +27 frames, `thud` at +42, ⟂C3) are foley at their events. The defenders get cloth only; they are never voiced.

## 5. The slow motion (12.85–13.90)

### 5.1 Treatment

Rate 1 → 0.2 over 12.85–13.00, 0.2 to 13.70, back by 13.90 (brief §8.2). As in Battle Beast 324: **real beds out, staged slowed copies in, sound on real t.** The stage factor is about 0.55–0.61: still recognisable, now heavy and far.

| Layer | Real speed | Slowed copy (12.85–13.95) | Crossfades |
|---|---|---|---|
| Floor `drone` | .40 | .22 (vol .08) | real out 12.85–12.95; slowed in 12.85–13.00; slowed out 13.75–13.95; real in 13.75–13.90 |
| Hum | .62 | .38 (vol .30) | the same windows |
| Breath exhale (cycle 4) | .30 | .21 (vol .7 of the real row) to 14.00 | real exhale fades 12.85–13.00 |
| Force tone `airyHum` | — | .50 (vol .18) | the tone inside the held moment |
| Rush `vortex` | — | .45 (vol .10), then real × 1.05 from 13.75, cut dead on the catch | the leaping body's air |

The breath stays on the grid (next inhale 14.00) but its timbre slows with the world: inside the opponent's stretched moment his breath, still on time, has deepened. It is the only place the breath changes, in pitch, never in time.

### 5.2 Optional filter (R-D7)

With R-D7 the sfx group loses up to 14 dB of highs and 4 dB of mids, following the rate, back by 13.90: the bright rush at 13.75–14.05 and the catch come out of a duller world.

### 5.3 What crosses the slow-in

One-shots fired before 12.85 keep real speed, so the take-off and leap whoosh (12.75) are short-tailed and nothing heavy fires in 12.25–12.85. `slowOut` (13.70) plays a `suck` .32 × .50, a reverse-like swell pulling time back toward the catch.

### 5.4 The catch (14.05, K-01)

Not a hit (no `punch`, `cracky` or `deepBoom`): a stop. On the frame the rush bed carrying the last approach is cut dead (`to = "catch"`), a dense low "thoom" fires (`boomDeep` .72 × .55, `softBoom` .45 × .60: the dark ring from the palm) and dust lifts (`dirt` .30). Two frames later the body jerks against the hold (`cloth`) and the Force tone begins. The fifth inhale began 0.05 s earlier: he draws breath as they stop.

## 6. The hush and the stroke

### 6.1 The dry beat (19.15–19.30)

Every bed ends by 19.15 (0.03 s fade): hum, buzz, floor and the cycle-6 exhale, shortened by 0.45 s with no onset moved. The table is silent over [19.15, 19.30) by itself; `hush = 19.30` (a number, so it cannot fail to resolve) repeats it for QA-AUD-03. One sound remains: the blade falling (`heavySwing` + `elecWhoosh` on `strokeStart`, frame 1151). After a breath every 2.8 s for 16 seconds, for the length of the stroke there is none. A quiet gap before the release needs a reason (`08 Sound direction and honest audio review.md`): here, the one thing that never stopped has stopped.

### 6.2 The stroke stack (19.30, K-05 = DamageAt)

| Real t | Frame | Sound |
|---|---|---|
| 19.30 | 1158 | `zap` .90 × .70 (the blade on armour), `discharge` .80 × .75 (the crackle of contact), `deepBoom` .95 × .95, `sub` .75 × .80 (the only time either plays), `cracky2` .55 × .90 (the guard giving) |
| 19.333 | 1160 | `sizzle` .40 × .80 (hot sparks off the chest and guard), `clang` .25 × .60 (the tip's sparks off the floor) |
| 19.30–19.60 | | the cycle-6 exhale released at a quarter of its level: the breath pushed out by the effort, under the stack |
| 19.367 | 1162 | `cloth` on `oppCollapse` |
| 19.45 | | hum (.34, fading in over 0.25 s), buzz, floor return |
| 19.50 | | `elecWhoosh` .22 × .70: the blade settling low |
| 19.817 / 20.067 | +27 / +42 frames | `body3` .45, `thud` .30: the body on the deck, settling |
| 19.60 | | the next inhale, on the grid |

The stack sums to 3.95 vol units over silence. The material is armour and light, not flesh: the stack is electrical and metallic, and nothing in it is wet (brief §1.2-2).

### 6.3 The ladder

| Moment | Layers | Low end | Approach | Peak (sum) |
|---|---|---|---|---|
| Ignition 4.30 | 4 | none | out of the breath and the dark | 2.10 |
| Deflection (S05) | 3 | none | under the volley | 1.27 |
| Push 11.80 | 3 + bed | `boomDeep` | out of an inward pull | 1.70 |
| Catch 14.05 | 3 | `boomDeep` (lower) | out of the slowed world | 1.47 |
| **Stroke 19.30** | **7** | **`deepBoom` + `sub`** | **out of silence** | **3.95** |

On a phone speaker that loses `sub`, the stroke still wins through `zap`, `discharge`, `cracky2` and the silence before it (`12 Audio and Voice/Development Studies/Audio/Mono speaker cue recognition.md`).

## 7. The dark ending (20.20–25.00)

The final image is stripped to the hum (.24, wide), the floor (fading out to 24.60), the breath at its loudest, and a head movement (`cloth` on `headRise`).

- **22.80, `deactivate` (locked).** A closing swell (`suck` .45 × .90), v120's low ring (`unsheath` .32 × .30) and a crackle (`discharge`, +1 frame), while the hum falls to nothing over 22.80–22.95 with the blade (C4's 0.15 s). It sits inside the eighth inhale: he breathes in as the light goes out.
- **23.60, `lastStrobe`.** The relay that switched the strobes on at 2.50 clacks once more (`gunGrab` .22 × .42), and the last exhale begins on the same frame.
- **23.60–24.60, the last exhale.** Its 0.95 s fade reaches silence exactly at 24.60, when the cover is black: the last sound is his breath going into the dark.
- **24.60–25.00.** Silence while the picture fades up to gameplay (`stop = 24.60`; `Destroy` at 25.00 finds nothing playing).

## 8. Voice

### 8.1 What exists (read and measured)

All six lines exist in the save as `ReplicatedStorage.SpiderCombat` attributes; texts from `VoiceLines214.TEXT`; files measured with PyAV (speech = 10 ms RMS within 30 dB of the loudest frame).

| Attribute | Id | Text (exact) | Length | Speech | Speech RMS |
|---|---|---|---|---|---|
| `HeroVO_DarthVader_Spawn` | 79165123836030 | This battle will be quick work. | 2.273 | 0.06–2.17 | −17.4 dBFS |
| `HeroVO_DarthVader_Spawn_2` | 135237741120394 | I sense a disturbance in the Force. I sense defiance. | 4.676 | 0.09–4.49 (pause 2.33–2.84) | −20.3 |
| `HeroVO_DarthVader_Hit` | 78083120753972 | A fortunate strike, nothing more. | 2.769 | 0.13–2.50 | −16.9 |
| `HeroVO_DarthVader_Kill` | 119643668482339 | Your resistance achieved nothing, your sacrifice was for no cause, and you wasted my time. | 7.967 | 0.10–7.71 | −18.1 |
| `HeroVO_DarthVader_Ability1` | 137956950156612 | Feel the power of the dark side. | 3.004 | 0.16–2.82 | −17.4 |
| `HeroVO_DarthVader_Ability2` | 128032676697679 | There is no safe distance from me. | 2.847 | 0.06–2.70 | −15.9 |

`Q.Vader264`'s comment ("no Vader recording exists") is out of date; the lines arrived in batch 4 (2026-10-21). Their export names carry the ElevenLabs `ivc` tag (`Blender/HeroVO321/manifest.json`). The owner has decided to keep the live clips and to allow reuse of existing ids (brief §2; 323 reconciliation O-1); this chapter does not reopen that decision and adds nothing.

### 8.2 The decision: no voice

`vo = {}` by default. Four reasons, in order of weight:

1. **The reference is wordless.** The owner asked for "his hallway scene"; in it (memory mode) he says nothing. A line would make the cut about Vader talking; the request is about Vader arriving.
2. **The breath cannot share time with a line.** The rhythm is continuous from 2.80 to 24.60 and QA-AUD-05 forbids overlap; every line (2.27–7.97 s) is longer than a breath phase, so any line must replace breathing, the one thing that never yields.
3. **The candidates miss their moments.** `Spawn_2` (4.68 s) in B2 would cover the ignition and the reveal with words. `Ability1` at the catch would fill the slow motion and the hold, emptied on purpose, and turn the iconic silent image into a quip (it is also his X bark in gameplay). Spawn, Hit and Kill are gameplay barks; Kill is 8 s.
4. **A caption is visual weight** over the clash frame or the final image, and text for moderation to read.

### 8.3 The optional line (gate closed)

If the owner wants one line, the table already holds it behind `local VADER324_VO = false`. Set to `true`, it plays `HeroVO_DarthVader_Ability2`, "There is no safe distance from me.", at **15.20**, during the walk after the throw, while the opponent tries to rise: the one moment where words add meaning (the throw put distance between them; he answers it) without covering a contact. It replaces exactly one breath cycle: the fifth exhale (15.20) and the sixth inhale (16.80) are removed (their rows use `V324NOVO`, which returns `nil` when the gate is open), the line fills 15.20–18.00 (speech 15.26–17.90; caption window 2.80 s), and the breath resumes on the grid with the sixth exhale at 18.00. The grid does not shift: he speaks instead of breathing once, as a masked speaker would. Volume .40 brings the speech to about −24 dBFS RMS, the level 323 and Battle Beast 324 used. The steps at 15.30–17.55 dip to 0.7 under it. Opening the gate is the owner's call, not Phase C's.

### 8.4 Subtitles

None with the gate closed. With it open: the exact text "There is no safe distance from me.", plain white, bottom centre inside the letterbox as `SpiderDirector323` draws it, no speaker label, shown only while the line plays (15.20–18.00, real clock), pruned for late clients (R-D3), hidden by `Subtitles = false`. No other text appears in the cut.

## 9. The bank

### 9.1 The 39 sources used

Jobs are given in sections 1.2 (law 7), 2.3, 3.1 and 4.1; this is the id list QA-AUD-01 checks.

| Group | Keys and ids |
|---|---|
| Breath | `steam` 9119624326, `inhale` 9113588357, + `breathAir`, `valveClick` (added) |
| Saber | `hum` 9120117052, `zap` 9114277402, `discharge` 9114235462, `elecWhoosh` 9114254204, `arc` 9113150065, `heavySwing` 9120729337, + `saberBuzz`, `unsheath` (added) |
| Bolts | `laser` 9116229183, `sizzle` 9119165650 |
| Stroke only | `deepBoom` 1837830192, `sub` 9126009638, `cracky2` 9113963111 |
| Force and air | `boomDeep` 9125401226, `softBoom` 9119377942, `suck` 9126081142, `airyHum` 9125357797, `whooshSlam` 9120734895, `windBuild` 9120768619, `vortex` 9120748924, `whoosh` 9120718279 |
| Bodies and foley | `body` 9113508184, `body3` 9113493002, `thud` 9116487604, `clang` 9116540869, `cracky` 9113963953, `debris` 9118675389, `dirt` 9118678952, `cloth` 9125715131, `sawScrape` 9125894431 |
| The ship | `drone` 9114316079, `arcing` 9114236661, `neonZap` 9117072217, `gunGrab` 9114703775, `alarm` 9113083397 |

### 9.2 The four added keys

Every `rbxasset://sounds/` path in the save was listed: 16 paths, played by live scripts such as `VaderFX120` (`action_falling.ogg`, `electronicpingshort.wav`, `unsheath.wav`, `swordslash.wav`, `swordlunge.wav`, `impact_explosion_03.mp3`, `action_jump_land.mp3`), `EntranceFX132` (`clickfast.wav`, `glassbreak.wav`, `metal.ogg`, …) and dozens of other scripts. These are files Roblox ships with the client: not uploads, not moderated assets, always available. Four are added to `B` as keys (section 12.2) so the table stays "bank keys only". `swordslash.wav` and `swordlunge.wav` were considered for swings and rejected: they read as a steel sword, which a lightsaber is not.

### 9.3 Named gaps

`B.saber` and `B.vaderBreath` stay `nil` and, per C8's QA-AUD-01, no row references them. If a true asset is ever approved (a Roblox library clip picked in Studio's Toolbox and added to `B` with a provenance comment, or an original recording uploaded only with the owner's approval), it replaces the hum rows (saber) or the `breathAir` rows (breath) at the same times, and the other approximation layers are lowered or removed. Never a recording from the films, never a clone of a performer's breath.

## 10. Mix

### 10.1 Target levels per layer

The volumes are starting values; the listening pass sets them to meet the intended column (the stroke stack = 0 dB reference, since there is no voice).

| Layer | Table vol | Intended |
|---|---|---|
| Stroke stack | .95 / .90 / .80 / .75 / .55, +.40/.25 | 0 dB peak, the loudest moment |
| Ignition stack | .70 / .55 / .55 / .30 | −3 to −4 dB |
| Push, catch, pin, walls, landing | .40–.72 per layer | −5 to −9 dB |
| Deflection clashes | .40–.55 | −8 to −10 dB |
| Bolt fire | .32 per shot | −10 dB, bright and short |
| Breath (exhale peaks) | .20 → .425 | −16 dB rising to −10 dB; always audible, never over a contact |
| Hum | .16–.44 | −12 to −18 dB by distance |
| Steps | .14–.42 | −12 to −22 dB |
| Floor, buzz, alarm | .02–.12 | −20 dB or quieter |
| Force tone, slowed copies | .08–.30 | −14 to −20 dB, duller |

### 10.2 Ducking and masking

With the gate closed there is no duck: nothing in the cut needs to be understood over something else. The breath's job is never to mask a contact, so its peaks (the first 0.25 s of each exhale) were checked against the contacts: the ignition falls 0.30 s after an exhale onset (the exhale already decaying), the pin 0.95 s, the stroke after the exhale has been cut. The catch falls 0.05 s after an inhale onset, while the inhale is still near zero. No other SoundGroup and no player volume is touched (`12 Audio and Voice/Development Studies/Audio/Ducking with explicit ownership.md`); R-D7 and R-D8 are timbre changes owned by the audio folder, not ducks.

### 10.3 Density

148 one-shot starts in 25 s (146 with the gate open); the densest second is 6.70–7.70 with 16 at the stand-in volley size. At most 9 beds audible (inside the slow-motion crossfades), 6 outside them and the cut overlaps. Live Sounds: the 66 bed Sounds exist from Attach (silent until their window), plus the one-shots alive at once; each one-shot is destroyed on `Ended`.

### 10.4 Late joiners, settings, interruptions

A late director (`UltimateClient101` can wait up to 3 s for streaming) hears every bed, the breath included, at its correct level at once; one-shots more than 0.25 s behind are skipped. Device mute and Roblox volume are never read or overridden; `VoiceLines = false`, `ReducedFlashes`, `CameraShake` and low graphics do not change the audio. `Destroy` (stop, respawn, error, the watchdog at 25 + 4) removes the folder and the R-D7/R-D8 effects at once (QA-LIF-02/03 at 2.0, 4.31, 13.2, 14.07, 19.31, 23.0). The minimal fallback scene attaches the same table on the same clock; if its event map is empty, only the numeric rows play (the breath, the stroke stack, the hush), which is still a breath in the dark and one stroke at 19.30.

## 11. QA-AUD mapping and the listening pass

### 11.1 Probes (⟂C8)

| Test | For this table |
|---|---|
| **QA-AUD-01** | every non-nil id is a `B` value: a `Sound135` id of section 9.1 or one of the 4 `rbxasset://sounds/` keys; gate open adds `HeroVO_DarthVader_Ability2` (`rbxassetid://128032676697679`); `saber`, `vaderBreath` not referenced; no other id |
| **QA-AUD-02** | gate closed: no 324 caption. Open: one, exact text, [15.20, 18.00], real clock; a start at 15.6 s shows none |
| **QA-AUD-03** | summed bed level 0 in [19.18, 19.30) at 240 Hz without the built-in hush (offline: 0 over [19.15, 19.30)) |
| **QA-AUD-04** | each of the 148 one-shots within one frame of its time (one render step at 30 and 144 Hz) |
| **QA-AUD-05** | gate open: no breath row or breath cue inside [15.20, 18.00) (offline: true) |
| Event resolution (new) | `#M.build(C.AudioView.Events, cfg.cues)` equals the expanded starts; all 66 beds resolve; a missing name fails the probe |
| Breath grid (new) | inhale starts 2.80 + 2.8k (k = 0…7) within a frame; C1 and C2 read the same list |
| R-D7 / R-D8 (if built) | the EQ exists only in [12.85, 13.90] and follows `C.Rate`; the breath group holds only breath beds; both gone after an interrupt at 13.2 |

### 11.2 The listening pass (Phase C)

On headphones and a small speaker at ordinary volume, in the Edit harness, logging every change in `06 Build log.md` (before, after, device, reason), keeping untested suggestions apart from findings (`12 Audio and Voice/Development Studies/Audio/Audio review evidence and listening notes.md`). Allowed without asking: volumes ±6 dB per row, speeds ±10 %, a same-family key swap, splitting a bed row, deleting the click or the buzz layer, switching the breath fallback. Not allowed: moving a locked time or the breath grid, an id outside the bank, an upload, opening the voice gate. In order:

1. **The breath**, picture off: a breath, and a machine's? If not, `VADER324_BREATH_PULSE = true`. Does `inhale` × .80 overrun the 1.2 s inhale (then × .95)?
2. **The ignition**: the loudest clean event so far; `unsheath` × .34 rings low rather than scrapes.
3. **The hum and buzz**: `hum` × .62 reads as a blade; if `electronicpingshort.wav` × .12 pulses audibly, delete the Z rows.
4. **The dry beat**: 19.15–19.30 empty but for the falling blade; the stroke the loudest moment on the small speaker.
5. **The slow motion**: the copies glide, not jump; `drone` × .22 rumbles (else × .25).
6. **The ending**: the last exhale fades into the black.

## 12. The complete `Q.Vader324` table

### 12.1 Where it goes

In `RS.SpiderCombat.CinemaCues264`, after backing it up as `ServerStorage.UltimateBackups.CinemaCues264_pre324y` (brief §9.1), as **exact-string insertions into the live source as read at install time** (Battle Beast 324 edits the same script):

1. Inside the `B` literal, immediately before its closing `}` (after whatever its last line is at install time: the 323 gap line, or Battle Beast 324's `score324…` line if that cut was installed first), insert the four lines of section 12.2.
2. Insert the block of section 12.3 immediately before the final `return Q`.
3. Re-read, compile-check, and run section 12.4's checks on the installed source.

The director attaches it as C7 specifies: `pcall(function() CinemaAudio264.Attach(self, C.AudioView, CinemaCues264.Vader324) end)`.

### 12.2 The `B` lines

```lua
	-- 324V (Darth Vader Ultimate 324, chapter C5): Roblox built-in sounds already played in this place (VaderFX120, EntranceFX132)
	breathAir = "rbxasset://sounds/action_falling.ogg", saberBuzz = "rbxasset://sounds/electronicpingshort.wav",
	unsheath = "rbxasset://sounds/unsheath.wav", valveClick = "rbxasset://sounds/clickfast.wav",
```

### 12.3 The block

66 bed rows, 134 cue rows (148 one-shot starts at the stand-in list sizes), 1 voice row behind the gate; no row references a `nil` gap. Every comment is on its own line. It is the file validated in section 12.4, unchanged.

```lua
-- 324V: Darth Vader T ultimate "THE HALLWAY" (SmashBrain/04 Characters and Pop Culture/SMASH Roster/Darth Vader Ultimate 324, chapter C5).
-- Ids: B keys only (Sound135 copies plus four Roblox built-in rbxasset sounds); nothing uploaded.
-- REAL seconds (t, never tau) on the 60 fps grid; names are brief section 8.3 events read from C.AudioView.Events.
-- B.saber and B.vaderBreath are nil gaps and are not referenced: the blade and the breath are approximations (C5 sections 2, 3).
-- Beds are silent from 19.15 to 19.30 by the table itself; hush = 19.30 guards [19.18, 19.30). stop = restore (24.60).
-- Voice gate (C5 section 5): false = no voice and no subtitle (the default). true plays Ability2 across one breath cycle (15.20-18.00).
local VADER324_VO = false
-- Breath fallback (C5 section 2.6): true replaces the air layer with a low pressure pulse on the same rhythm.
local VADER324_BREATH_PULSE = false
local V324BR = VADER324_BREATH_PULSE and B.drone or B.breathAir
local V324BRIN = VADER324_BREATH_PULSE and .30 or .42
local V324BROUT = VADER324_BREATH_PULSE and .26 or .30
local V324BRSLOW = VADER324_BREATH_PULSE and .18 or .21
local V324BRV = VADER324_BREATH_PULSE and 1.4 or 1
local function V324NOVO(sound)
	if VADER324_VO then return nil end
	return sound
end
Q.Vader324 = { hush = 19.30, stop = 24.60,
	beds = {
		-- BREATH (C5 section 2): fixed rhythm on real t, inhale 1.2 s, exhale 1.6 s, period 2.8 s from breath1 (2.80)
		-- V324BR/BRIN/BROUT/BRV switch the whole rhythm to the documented fallback pulse (C5 section 2.6)
		-- cycle 1: inhale 2.80-4.00
		{ V324BR, .16 * V324BRV, V324BRIN, 2.80, 4.00, .55, .4 },
		-- cycle 1: exhale 4.00-5.60
		{ V324BR, .2 * V324BRV, V324BROUT, 4.00, 5.60, .22, 1.25 },
		{ B.steam, .07, .45, 4.00, 4.85, .04, .7 },
		-- cycle 2: inhale 5.60-6.80
		{ V324BR, .19 * V324BRV, V324BRIN, 5.60, 6.80, .55, .4 },
		-- cycle 2: exhale 6.80-8.40
		{ V324BR, .237 * V324BRV, V324BROUT, 6.80, 8.40, .22, 1.25 },
		{ B.steam, .083, .45, 6.80, 7.65, .04, .7 },
		-- cycle 3: inhale 8.40-9.60
		{ V324BR, .2 * V324BRV, V324BRIN, 8.40, 9.60, .55, .4 },
		-- cycle 3: exhale 9.60-11.20
		{ V324BR, .25 * V324BRV, V324BROUT, 9.60, 11.20, .22, 1.25 },
		{ B.steam, .087, .45, 9.60, 10.45, .04, .7 },
		-- cycle 4: inhale 11.20-12.40
		{ V324BR, .22 * V324BRV, V324BRIN, 11.20, 12.40, .55, .4 },
		-- cycle 4: exhale 12.40-14.00 through the slow motion: real speed, then the slowed copy (sound on real t)
		{ V324BR, .275 * V324BRV, V324BROUT, 12.40, 13.00, .22, .15 },
		{ V324BR, .193 * V324BRV, V324BRSLOW, 12.85, 14.00, .15, .95 },
		{ B.steam, .096, .45, 12.40, 13.25, .04, .7 },
		-- cycle 5: inhale 14.00-15.20
		{ V324BR, .24 * V324BRV, V324BRIN, 14.00, 15.20, .55, .4 },
		-- cycle 5: exhale 15.20-16.80 (replaced by the optional line)
		{ V324NOVO(V324BR), .3 * V324BRV, V324BROUT, 15.20, 16.80, .22, 1.25 },
		{ V324NOVO(B.steam), .105, .45, 15.20, 16.05, .04, .7 },
		-- cycle 6: inhale 16.80-18.00
		{ V324NOVO(V324BR), .3 * V324BRV, V324BRIN, 16.80, 18.00, .55, .4 },
		-- cycle 6: exhale 18.00-19.60; ends at 19.15 for the hush, released after the stroke
		{ V324BR, .375 * V324BRV, V324BROUT, 18.00, 19.15, .22, .93 },
		{ V324BR, .094 * V324BRV, V324BROUT, 19.30, 19.60, .03, .3 },
		{ B.steam, .131, .45, 18.00, 18.85, .04, .7 },
		-- cycle 7: inhale 19.60-20.80
		{ V324BR, .32 * V324BRV, V324BRIN, 19.60, 20.80, .55, .4 },
		-- cycle 7: exhale 20.80-22.40
		{ V324BR, .4 * V324BRV, V324BROUT, 20.80, 22.40, .22, 1.25 },
		{ B.steam, .14, .45, 20.80, 21.65, .04, .7 },
		-- cycle 8: inhale 22.40-23.60
		{ V324BR, .34 * V324BRV, V324BRIN, 22.40, 23.60, .55, .4 },
		-- cycle 8: the last exhale 23.60 into the black (stop = 24.60)
		{ V324BR, .425 * V324BRV, V324BROUT, 23.60, 24.60, .22, .95 },
		{ B.steam, .149, .45, 23.60, 24.45, .04, .7 },
		-- D: ship floor (drone): the hull, under everything; slowed copy in the slow motion
		{ B.drone, .1, .4, 0.10, 12.95, 1.2, .1 },
		{ B.drone, .08, .22, 12.85, 13.95, .15, .2 },
		{ B.drone, .1, .4, 13.75, 19.15, .15, .05 },
		{ B.drone, .1, .4, 19.45, 24.60, .6, 1.4 },
		-- E: the lit hall's electrical buzz (arcing), one step quieter with each bank that dies; gone after panelsDie5
		{ B.arcing, .12, .4, 0.30, "panelsDie1", .6, .03 },
		{ B.arcing, .09, .4, "panelsDie1", "panelsDie2", .03, .03 },
		{ B.arcing, .065, .4, "panelsDie2", "panelsDie3", .03, .03 },
		{ B.arcing, .04, .4, "panelsDie3", "panelsDie4", .03, .03 },
		{ B.arcing, .02, .4, "panelsDie4", "panelsDie5", .03, .03 },
		-- L: a far alarm from the emergency circuit; fades under the first volley
		{ B.alarm, .05, .55, "strobesOn", { "fireOpen", .75 }, .4, .75 },
		-- H: saber hum (hum), level by camera distance per shot; on with the ignition, off with the retraction
		-- S02 far, grows with the blade (0.18 s)
		{ B.hum, .2, .62, "ignite", 4.95, .18, .05 },
		-- S03 the mask
		{ B.hum, .42, .62, 4.90, 6.45, .05, .05 },
		-- S04 far down the lane
		{ B.hum, .16, .62, 6.40, 8.55, .05, .05 },
		-- S05 lateral, close
		{ B.hum, .36, .62, 8.50, 10.25, .05, .05 },
		-- S06 behind his shoulder
		{ B.hum, .4, .62, 10.20, 11.45, .05, .05 },
		-- S07 wide
		{ B.hum, .24, .62, 11.40, 12.65, .05, .05 },
		-- S08 before the slow-in
		{ B.hum, .32, .62, 12.60, 12.95, .05, .1 },
		-- S08 slow motion: the hum slowed (k = 0.61)
		{ B.hum, .3, .38, 12.85, 13.95, .15, .2 },
		-- S08 real time again, S09
		{ B.hum, .34, .62, 13.75, 15.65, .15, .05 },
		-- S10a base (C1 owns the 17.00 split)
		{ B.hum, .16, .62, 15.60, 17.05, .05, .05 },
		-- S10a growth: he walks out of the haze toward the lens
		{ B.hum, .22, .62, 15.60, 17.05, 1.4, .05 },
		-- S10b frontal, close
		{ B.hum, .44, .62, 17.00, 18.45, .05, .05 },
		-- S11 to the hush
		{ B.hum, .38, .62, 18.40, 19.15, .05, .03 },
		-- S11 after the stroke
		{ B.hum, .34, .62, 19.45, 20.25, .25, .05 },
		-- S12 wide; falls to nothing over the retraction
		{ B.hum, .24, .62, 20.20, { "deactivate", .15 }, .05, .15 },
		-- Z: the near-blade buzz (v120 hum source), close shots only
		{ B.saberBuzz, .1, .12, 4.90, 6.45, .05, .05 },
		{ B.saberBuzz, .08, .12, 8.50, 10.25, .05, .05 },
		{ B.saberBuzz, .09, .12, 10.20, 11.45, .05, .05 },
		{ B.saberBuzz, .07, .12, 14.10, 15.65, .05, .05 },
		{ B.saberBuzz, .1, .12, 17.00, 18.45, .05, .05 },
		{ B.saberBuzz, .08, .12, 18.40, 19.15, .05, .03 },
		{ B.saberBuzz, .07, .12, 19.45, 20.25, .25, .05 },
		-- F: the Force holding (airyHum): the pin, the slowed moment, the catch
		{ B.airyHum, .1, .4, "pin", "T3drop", .1, .08 },
		{ B.airyHum, .18, .5, 12.85, 13.95, .15, .2 },
		{ B.airyHum, .16, .45, "catch", "throw", .03, .05 },
		-- G: the push wave down the hall (windBuild)
		{ B.windBuild, .32, 1.1, "push", { "push", .65 }, .03, .55 },
		-- X: rush (vortex): the leap slowed, its last real-time approach cut dead by the catch, the throw
		{ B.vortex, .1, .45, 12.90, 13.95, .15, .25 },
		{ B.vortex, .16, 1.05, 13.75, "catch", .15, .02 },
		{ B.vortex, .18, 1.2, "throw", "oppLand", .03, .03 },
		-- S: the declared skid on the deck (sawScrape slice)
		{ B.sawScrape, .2, 1.15, "oppLand", "oppRest", .02, .12 },
	},
	cues = {
		-- B0 black: a far pressure through the hull
		{ "sting", B.boomDeep, .4, .45 },
		{ "sting", B.clang, .15, .35 },
		-- B1 the defenders hold the door
		{ 0.45, B.cloth, .12, 1 },
		{ 1.60, B.cloth, .1, 1.1 },
		-- bank 1 dies (nearer the lens each time)
		{ "panelsDie1", B.neonZap, .16, .8 },
		{ "panelsDie1", B.gunGrab, .14, .5 },
		{ "panelsDie2", B.neonZap, .2, .8 },
		{ "panelsDie2", B.gunGrab, .17, .5 },
		{ "panelsDie3", B.neonZap, .26, .8 },
		{ "panelsDie3", B.gunGrab, .21, .5 },
		{ "panelsDie4", B.neonZap, .32, .8 },
		{ "panelsDie4", B.gunGrab, .26, .5 },
		{ "panelsDie5", B.neonZap, .4, .8 },
		{ "panelsDie5", B.gunGrab, .32, .5 },
		-- the emergency circuit takes over
		{ "strobesOn", B.gunGrab, .28, .42 },
		{ 3.00, B.cloth, .1, 1.2 },
		-- B2 IGNITION: snap, ring, extension, crackle
		{ "ignite", B.zap, .7, .8 },
		{ "ignite", B.unsheath, .55, .34 },
		{ "ignite", B.elecWhoosh, .55, .6 },
		{ { "ignite", .05 }, B.discharge, .3, .8 },
		-- the opponent recoils half a step
		{ 4.40, B.cloth, .18, 1.1 },
		{ 4.45, B.thud, .16, 1.4 },
		{ "headTurn", B.cloth, .1, .75 },
		-- B3 the volley: every bolt C3 fires (list event)
		{ "boltFire", B.laser, .32, 1.25, each = true },
		{ "boltImpact", B.sizzle, .16, 1.3, each = true },
		-- his steps (K-07): far in S04, close in S05
		{ { "steps", 0, 1 }, B.thud, .14, .78 },
		{ { "steps", 0, 2 }, B.thud, .15, .78 },
		{ { "steps", 0, 3 }, B.thud, .16, .78 },
		{ { "steps", 0, 4 }, B.thud, .3, .78 },
		{ { "steps", 0, 5 }, B.thud, .32, .78 },
		-- the second walk: S09, S10a toward the lens, S10b
		{ { "steps", 0, 6 }, B.thud, .3, .78 },
		{ { "steps", 0, 7 }, B.thud, .22, .78 },
		{ { "steps", 0, 8 }, B.thud, .3, .78 },
		{ { "steps", 0, 9 }, B.thud, .4, .78 },
		{ { "steps", 0, 10 }, B.thud, .42, .78 },
		-- D1: wrist move, clash, the bolt leaving
		{ { "D1", -4 / 60 }, B.elecWhoosh, .18, 1.49 },
		{ "D1", B.zap, .4, 1.1 },
		{ "D1", B.arc, .3, 1.04 },
		{ { "D1", .05 }, B.laser, .14, 1.55 },
		-- D2: wrist move, clash, the bolt leaving
		{ { "D2", -4 / 60 }, B.elecWhoosh, .18, 1.4 },
		{ "D2", B.zap, .4, 1.04 },
		{ "D2", B.arc, .3, .99 },
		{ { "D2", .05 }, B.laser, .14, 1.55 },
		-- D3: wrist move, clash, the bolt leaving
		{ { "D3", -4 / 60 }, B.elecWhoosh, .2, 1.3 },
		{ "D3", B.zap, .45, .96 },
		{ "D3", B.arc, .34, .91 },
		{ { "D3", .05 }, B.laser, .14, 1.55 },
		-- K-02 the rebound hits C2; T2 drops behind it
		{ "T2down", B.sizzle, .4, 1 },
		{ "T2down", B.clang, .4, .9 },
		{ "T2down", B.body, .28, .95 },
		{ { "T2down", .05 }, B.cloth, .14, 1.1 },
		-- D4: wrist move, clash, the bolt leaving
		{ { "D4", -4 / 60 }, B.elecWhoosh, .32, 1.51 },
		{ "D4", B.zap, .55, 1.12 },
		{ "D4", B.arc, .4, 1.06 },
		{ { "D4", .05 }, B.laser, .14, 1.55 },
		-- D5: wrist move, clash, the bolt leaving
		{ { "D5", -4 / 60 }, B.elecWhoosh, .32, 1.43 },
		{ "D5", B.zap, .55, 1.06 },
		{ "D5", B.arc, .4, 1.01 },
		{ { "D5", .05 }, B.laser, .14, 1.55 },
		-- B4 the pin
		{ "pinRaise", B.suck, .4, .55 },
		{ "pinRaise", B.cloth, .14, .8 },
		{ "pin", B.body3, .55, .85 },
		{ "pin", B.clang, .45, .7 },
		{ "pin", B.debris, .3, 1 },
		{ "pin", B.cracky, .22, .8 },
		{ "step", B.thud, .34, .78 },
		-- the push
		{ "pushWind", B.suck, .45, .7 },
		{ "pushWind", B.cloth, .16, .9 },
		{ "push", B.whooshSlam, .65, .6 },
		{ "push", B.boomDeep, .55, .8 },
		{ { "push", .05 }, B.debris, .18, 1.1 },
		{ "T4wall", B.body3, .45, .9 },
		{ "T4wall", B.clang, .4, .8 },
		{ "T5wall", B.body, .42, .95 },
		{ "T5wall", B.clang, .34, .75 },
		-- T3 falls behind him, out of focus
		{ "T3drop", B.body, .24, .9 },
		{ "T3drop", B.thud, .2, .85 },
		-- B5 the charge, the leap, the catch
		{ "oppCharge", B.thud, .26, 1.35 },
		{ { "oppCharge", .25 }, B.thud, .28, 1.3 },
		{ "oppLeap", B.thud, .22, 1.2 },
		{ "oppLeap", B.whoosh, .45, .9 },
		{ "oppLeap", B.cloth, .22, 1 },
		{ "slowOut", B.suck, .32, .5 },
		{ "catch", B.boomDeep, .72, .55 },
		{ "catch", B.softBoom, .45, .6 },
		{ "catch", B.dirt, .3, .85 },
		{ { "catch", 2 / 60 }, B.cloth, .2, .8 },
		-- B6 the hold, the throw, the landing
		{ 14.30, B.cloth, .14, .9 },
		{ "throw", B.whooshSlam, .62, .75 },
		{ "throw", B.cloth, .18, .9 },
		{ "oppLand", B.body3, .6, .9 },
		{ "oppLand", B.thud, .45, .8 },
		{ "oppLand", B.dirt, .3, 1 },
		{ "oppRest", B.cloth, .14, .9 },
		{ "oppKneel", B.thud, .2, 1.3 },
		{ "oppKneel", B.cloth, .18, 1 },
		{ { "oppKneel", .4 }, B.cloth, .14, .9 },
		-- B7 the wind-up, the dry beat, THE STROKE (K-05 = DamageAt)
		{ "windUp", B.elecWhoosh, .34, .55 },
		{ "windUp", B.cloth, .26, .8 },
		{ 18.60, B.cloth, .16, 1.1 },
		{ "strokeStart", B.heavySwing, .78, .7 },
		{ "strokeStart", B.elecWhoosh, .62, .5 },
		{ 19.30, B.zap, .9, .7 },
		{ 19.30, B.discharge, .8, .75 },
		{ 19.30, B.deepBoom, .95, .95 },
		{ 19.30, B.sub, .75, .8 },
		{ 19.30, B.cracky2, .55, .9 },
		{ 1160 / 60, B.sizzle, .4, .8 },
		{ 1160 / 60, B.clang, .25, .6 },
		{ "oppCollapse", B.cloth, .24, .9 },
		{ 19.50, B.elecWhoosh, .22, .7 },
		{ { "oppCollapse", .45 }, B.body3, .45, .85 },
		{ { "oppCollapse", .7 }, B.thud, .3, .8 },
		-- S12 the final image
		{ "headRise", B.cloth, .08, .8 },
		{ "deactivate", B.suck, .45, .9 },
		{ "deactivate", B.unsheath, .32, .3 },
		{ { "deactivate", 1 / 60 }, B.discharge, .3, .6 },
		{ "lastStrobe", B.gunGrab, .22, .42 },
		-- breath: the inhale body and the regulator click at each exhale
		{ 2.80, B.inhale, .08, .8 },
		{ 4.00, B.valveClick, .06, .55 },
		{ 5.60, B.inhale, .095, .8 },
		{ 6.80, B.valveClick, .06, .55 },
		{ 8.40, B.inhale, .1, .8 },
		{ 9.60, B.valveClick, .06, .55 },
		{ 11.20, B.inhale, .11, .8 },
		{ 12.40, B.valveClick, .06, .55 },
		{ 14.00, B.inhale, .12, .8 },
		{ 15.20, V324NOVO(B.valveClick), .06, .55 },
		{ 16.80, V324NOVO(B.inhale), .15, .8 },
		{ 18.00, B.valveClick, .06, .55 },
		{ 19.60, B.inhale, .16, .8 },
		{ 20.80, B.valveClick, .06, .55 },
		{ 22.40, B.inhale, .17, .8 },
		{ 23.60, B.valveClick, .06, .55 },
	},
	-- vo {at, attribute, exact subtitle, window = one breath cycle (file 2.85 s, speech 0.06-2.70), volume}
	vo = VADER324_VO and {
		{ 15.20, "HeroVO_DarthVader_Ability2", "There is no safe distance from me.", 2.80, .40 },
	} or {},
}
```

### 12.4 Verified offline

The block was generated and checked by `%LOCALAPPDATA%\Temp\claude\vader324\c5\gen.py` (Python `-I`):

- **Parses:** the staged `CinemaCues264.lua` with section 12.2 and this block inserted parses in StyLua 2.5.2.
- **Ids:** every key resolves to the staged `B` (35 `Sound135` keys) or the 4 added keys; no gap key and no other id.
- **Grid, hush, voice:** every time, offset and bed edge is a whole 60 fps frame; summed bed level 0 over [19.15, 19.30) at 240 Hz without the built-in hush; with the gate open no breath row overlaps [15.20, 18.00).
- **Density:** 148 starts (146 gate open), densest second 16, peak bed sum 1.13. No mid-line comments.
- **Not verified:** any sound; the clip lengths of `inhale` and `steam`; live `CinemaAudio264` behaviour; C3's real bolt list.

### 12.5 Phase C steps (build order step 4, brief §9.9)

1. Back up `CinemaCues264` as `UltimateBackups/CinemaCues264_pre324y`.
2. Insert section 12.2 inside `B`, then section 12.3 before `return Q`; leave both flags `false`.
3. Confirm `VaderDirector324` attaches `Vader324` through `C.AudioView` with the R-D1 names and lists, and implements R-D3…R-D6 (R-D7/R-D8 if C7 adopted them).
4. In the harness, run 0 → 25 with audio on: no `CinemaAudio264` warning; QA-AUD-01…05 and the resolution probe pass; every id reports loaded (a library clip can be withdrawn; a missing one is logged, never replaced by an upload).
5. The listening pass (section 11.2), every change logged.
6. Never save or publish; remind the owner: Ctrl+S, then Publish.

## Conflicts and open questions for the lead

1. **The final breaths (brief §8.3: 20.60, 22.40).** A fixed 2.8 s rhythm from 2.80 puts inhales at 19.60 and 22.40 and an exhale at 20.80; 20.60 is not on it (20.80 is +0.20, outside F±0.10). *Default: the grid; `breathFinal` = {20.80 exhale, 22.40 inhale}; C1's S12 breath dolly and C2's chest use section 2.4.*
2. **Voice.** *Default: none (`vo = {}`, `VADER324_VO = false`): the hallway is wordless and the breath cannot share time with a line (section 8.2). The optional `Ability2` at 15.20 replaces one cycle without moving the grid; opening it is the owner's decision.*
3. **Built-in sounds in `B` and QA-AUD-01.** The brief allows `rbxasset://` built-ins; QA-AUD-01 says "ids in the bank". *Default: the four built-in keys are bank keys; QA-AUD-01 accepts `rbxasset://sounds/` values of `B` and still rejects any other `rbxassetid`.*
4. **The breath "never yields" vs the hush.** The cycle-6 exhale is cut 0.45 s early so the table is silent from 19.15 and released at a quarter level after the contact. *Default: as written; no onset moves.*
5. **`hush` and `stop`.** C7 §8.4 writes `hush = "stroke", stop = "restore"`; this table uses the numbers 19.30 and 24.60 (the same locked times). *Default: numbers, which cannot fail to resolve; C7's insertion text takes the table as written.*
6. **List events from C3/C7** (`steps`, `boltFire`, `boltImpact`). A missing list drops the volley silently. *Default: C7 publishes them in real seconds; C8's resolution probe fails the build if they are absent.*
7. **R-D7 (slow-motion EQ) and R-D8 (helmet filter)** are director additions. *Default: both on if C7 accepts them (each about ten lines, owned by the audio folder); without them the staged copies and raw layers stand.*
8. **The hum's per-shot levels assume C1's nominal lens distances and the S10a/S10b split at 17.00.** *Default: reconciliation moves the H and Z rows with C1's cut times and rescales levels only if a lens distance changes by more than 2×.*
9. **Unheard sources** (`action_falling.ogg` as breath, `electronicpingshort.wav` as buzz, `alarm` × .55). *Default: the listening pass applies section 11.2's allowances and the breath fallback; the alarm row is deleted if it reads as a game UI alert.*
10. **C4, C8 and the breath track.** C4 §3.4 assumes final breaths at 20.60 and 22.40 as exhales and asks for `C.Breath(t)`; C8 §6.16 expects breath cues tagged `breath` with a length and widens VO windows by 0.10 s. *Default: C7 builds `C.Breath(t)` from section 2.4's `breathIn`/`breathOut` lists; breath rows are identified by key (`breathAir`, `steam`, `inhale`, `valveClick`), no tag field; with the gate closed QA-AUD-05 passes trivially, and if the owner opens it, the inhale before and the exhale after the line are trimmed by 0.10 s at reconciliation.*

## Reference receipts

| # | Source | Mode | Taken | Not taken / limitation |
|---|---|---|---|---|
| R1 | M1, *Rogue One* (2016), the hallway | memory (no file in the vault) | breath before image; the blade as the reveal; no dialogue; pace unchanged under fire | any recorded sound, score, shot order, the killing |
| R2 | `VaderFX120` (recovery save), lines 77–304, 671–686 | code read | the breath from `action_falling.ogg` (0.42 in / 0.30 out, louder exhale); hum from `electronicpingshort.wav` × .12; `unsheath.wav` × .34 / × .30 | its 4.0 s period; `swordslash`/`swordlunge`; never heard |
| R3 | `CinemaCues264.lua` `Q.Vader264` (line 288) | code read | `hum` as hum, `zap`/`discharge` ignition, `suck` pulls, `whooshSlam` + `boomDeep` push | the reactor-duel cues |
| R4 | `CinemaAudio264`, `Sound135`, `HeroVoice200`, `VoiceLines214` | code read | section 1.3; the bank; `Cinematic101Active` mutes gameplay lines; exact texts | the save, not the live place |
| R5 | `Blender/HeroVO321/upload/VO_DarthVader_*.mp3`, `manifest.json` | measured (PyAV) | section 8.1; the `ivc` provenance | no listening |
| R6 | Battle Beast 324 C5 §1.3–1.4, §4, §11 | read | the slow-motion treatment, optional EQ, event-name rows, resolution probe | its music plan and pulse |
| R7 | Spider-Man 323 C5, `05 Build sheet.md` B9, `06 Build log.md` | read | bed windows for silences, table-only QA-AUD-03, early preload, no mid-line comments | — |
| R8 | `04 Characters and Pop Culture/Quality Expansion/Characters/Darth Vader.md` lines 27, 29, 34 | read | a restrained mechanical breath in an empty corridor; breathing under impacts; breath across cuts | the suggested original line |
| R9 | `…/Direction and Trailers/08 Sound direction and honest audio review.md` | read | a job per sound; a quiet gap with a reason; proposals until heard | its author heard nothing either |
| R10 | `90 Research Archive/Campaigns/Deep Archive/Studies/AN09 Sound and visual accents as one action language.md` | read | separate accents per phase; a line has a place in the action or none | — |
| R11 | Roblox docs `beyond-the-dark/sound-design.md`, `the-mystery-of-duvall-drive/design-dark-soundscapes.md`, `EchoSoundEffect.md`, `EqualizerSoundEffect.md` | read | reshaping an existing recording with EQ and an effect (R-D8); a stable 2D bed; property ranges | volumetric emitters; imported, untested |
| R12 | `12 Audio and Voice/Development Studies/Audio/` (18 notes), `14 Studio Production/Agents/Audio Design Specialist.md`, `…/Subtitle lanes and audio independence.md` | read | sections 1.2, 10, 11 | guidance, not tested behaviour |
| R13 | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Studies/Stormtrooper corridor staging and blaster readability.md` lines 27–43 | read | muzzle, bolt, impact, aftermath as separate phases | the study did not examine audio |

## Ledger adoptions

To be filled in reconciliation: every ledger entry naming C5, adopted (where) or rejected (why).
