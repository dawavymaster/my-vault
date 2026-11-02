---
title: "Darth Vader Ultimate 324 — C6 Film reference breakdowns"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, references, receipts, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C6 Film reference breakdowns

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [Darth Vader](../../Darth%20Vader.md) · [Rules](../../../../99%20Vault%20Administration/Rules/INDEX.md) · [Owner preferences](../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Reference-first creation and visual acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · precedents [Spider-Man 323 C6](../../Spider-Man%20Ultimate%20323/chapters/C6%20Movie%20reference%20breakdowns.md), [Battle Beast 324 C6](../../Battle%20Beast%20Ultimate%20324/chapters/C6%20Film%20and%20comic%20reference%20breakdowns.md)

**Purpose.** The owner asked for a cutscene "just like his hallway scene", with the chilling aura that comes off Vader in *Rogue One*. This chapter takes that scene (M1) and the five vault references (M2–M6) apart in our own words: what the scene or sample shows, why it produces dread, which staging, timing, light or effect idea "THE HALLWAY" (324) takes, how it is rebuilt for rigid R6 bodies in the v120 corridor with non-mesh effects, where it lands in the brief's beats B0–B7 and shots S00–S12, and what is deliberately left behind. Its main deliverables are §2 (the aura broken into seven mechanisms, each with a measurable translation), §8 (the per-shot reference map) and §9 (checkable review criteria: ignition frame composition, silhouette-to-light ratios, darkness and hue budgets, gesture-to-response delays in frames). The chapter advises; it owns no locked value, moves no event and adds no asset, overlay or text. Numbers it proposes are marked `⟂Cn` for the owning chapter.

**Honest limit, stated once and plainly.** The vault holds no file of *Rogue One*. A search of the whole `RobloxGames` tree for the film title and for the hallway clip id listed in `04 Characters and Pop Culture/Intensive Research/Characters/INDEX.md` (`9Z8mgkqjq90`, recorded there as "search metadata only") found nothing. Everything this chapter says about the film is **memory/description mode**: the lead's description in brief §1.1 plus general recollection of a widely seen scene. No frame, timing, lens or colour value is taken from the film. Where memory is uncertain, the text says so.

## 0. How to read this chapter

- **Authority.** Brief §11 wins. C1 owns lenses and framing, C2 Vader's body and blade, C3 the opponent, troopers, bolts and contacts, C4 effects, light and grade, C5 sound and breath, C7 data, C8 probes. Every number here is the brief's, a chapter's (marked `⟂Cn`), or this chapter's own geometry.
- **Ids.** M1–M6 as in brief §3.6. Receipts are **RC6-01 … RC6-30** (end of chapter). Shots, beats, contacts, events and poses use the brief's names.
- **Clocks.** Cameras, cuts, strobes, audio in real t; bodies in τ. Up to 12.85 τ = t; slow window 13.00–13.70 τ = 12.94 + 0.2·(t − 13.00); 14.10–19.30 τ = t − 0.75; after 19.3667 τ = t − 0.8167 (brief §8.2). A "frame" is 1/60 s.
- **"Taken"** always means an idea of staging, composition, timing or effect construction. Never an image, a line of dialogue, a sound, a costume design or a logo.

### 0.1 The references at a glance

| Id | Source | Evidence level | The idea borrowed | Lands in |
|---|---|---|---|---|
| M1 | *Rogue One* hallway | Memory/description | Darkness, breath before image, ignition as reveal, unbroken advance through fire, ceiling pin, push, the defenders' panic as the measure of power | B1–B7, all shots |
| M2 | Tantive IV corridor (zg7mHDRg5WY), vault Evidence sheets | Sampled frames | Defenders on alternating sides with an open centre lane; narrow red bolts; a dark figure emerging centred through haze; attention lines | S01, S04, S05, S10a, S12 |
| M3 | Vader dossier + Star Wars character dossiers | Written source | Vertically organised body, economical gestures, stable helmet, small head turn before action, cause-then-response Force, composed final stance | C2 constraints; S03, S05–S07, S11, S12 |
| M4 | Six SWTOR *Disorder* studies + Storm/Dragons studies | Sampled frames | Gesture to environmental threat; ownership not by colour; rotating view around a cape; aerial contact as ordered states; ending on a changed relationship; calm body, violent consequence | S06, S07, S08, S09, S11, S12 |
| M5 | Maul contact study; v264 previews, previs and fluidity record | Sampled frames + JSON | Blade-lit face; contact transfers through the body; and what failed in v264 (tube blade, bright set, occluding rail, mesh effects, too many cuts) | S03, D1–D5, K-05, whole cut |
| M6 | Owner-liked clips Owner_02/03; Sukuna, Asta, Wydkendrixk quality bar | Sampled frames | Dark interiors with brief releases and fast clearing; rim-only silhouette frame; stillness before the hit | FX-CATCH, FX-PUSH, FX-STROKE, S02, S11, S12 |

## 1. Evidence, copyright and the owner's rules

### 1.1 Evidence levels used here

| Label | What it is | It can support | It cannot support |
|---|---|---|---|
| **Memory/description** | The lead's description (brief §1.1) and general recollection of the film. No file. | The order of the scene's ideas; broad light and staging character | Any timing, lens, colour value, number of figures, exact shot order or dialogue |
| **Sampled frames** | Vault stills opened in this pass | Composition, pose, light and effect shape at that sample | Motion between samples, contact frames, easing, sound |
| **Written source** | A vault note read in this pass | That the note says it; in-house decisions | What the underlying footage looks like, unless frames were opened |
| **Measured record** | v264 `fluid_before.json` / `fluid_after.json` | The numbers v264's checker reported | Anything about 324 |
| Continuous viewing, audio | **None in this pass.** No video was played; no audio was heard. | — | — |

Rules: no number comes from a source; "observed" and "taken" are kept apart; the opponent is whoever the server picked (brief §3.3).

### 1.2 What was actually opened (2026-10-24)

Every image cited in this chapter was opened in this pass; the receipts table names each file and timestamp. Notes cited as "written source" were read in full unless the receipt says otherwise. Not opened, and therefore cited only as written source: the Owner_01 sheet, the Wydkendrixk sheets, the *Dragons* frames and the v264 previs/preview PNGs other than `fx_sheet.png`, `corridor.png`, `final_overview.png` and `cmp_after_finish.png`.

### 1.3 Copyright and moderation

No dialogue from the film is quoted or paraphrased into a subtitle; the only voice is the existing `HeroVO_DarthVader_*` bank (C5). No still from any source is used in game. Descriptions are short and in our own words. Nothing a player can read contains harm words (brief §1.2.11): this chapter's internal words "defender down", "knocked down" are never on screen.

### 1.4 The owner's rules every borrowed idea passes

No gore, no on-screen killing, no wounds; non-mesh spatial effects for all light and energy; no saber trails or swept sheets; no white flash or heavy bloom; strikes 4–8 frames with real reactions; slow motion only in the one locked window; no dead holds; planted feet never slide; characters do not glow; no uploads. An idea that fails any of these is listed in §10.

## 2. M1 — *Rogue One*: the hallway (memory/description)

### 2.1 The sequence in our own words

In memory, the scene sits at the very end of the film. A small group of rebel soldiers is trapped in a narrow ship corridor, trying to get a data device through a blast door that has jammed a hand's width open. Their side of the corridor goes dark. In the dark there is only the mechanical breathing. A red blade ignites and, for the first time, shows who is there: a tall black figure lit almost entirely by his own weapon. The soldiers fire. He walks toward them without hurrying, turning their bolts aside with short movements of the blade. He lifts one soldier against the ceiling without touching him, throws others into the walls with a gesture, and strikes down the rest as he walks. The soldiers at the door panic, pass the device through the gap, and it escapes on the other side. The scene ends on him in the corridor, having lost nothing but time.

Confidence by item (memory, not viewing):

| Item | Confidence | Note |
|---|---|---|
| Dark corridor, power failing on the defenders' side | High | The core of the owner's request |
| Breathing heard before he is seen | High | The single most remembered feature |
| Ignition as the reveal; red blade as the main light on him | High | |
| Deflections during an unbroken walk | High | |
| One soldier held against the ceiling by the Force | High | |
| A push / throw of several soldiers into the walls | Medium–high | Order relative to the pin uncertain |
| Jammed door with a gap; the device passed through | High | We do not use the device (§2.4) |
| Exact light colours (cold vs red emergency light) | **Low–medium** | Recollection is of a cold, near-colourless dark with the blade as the dominant warm colour; whether red emergency lamps strobe is not remembered reliably. Our red strobes are the brief's choice, not a film fact. |
| Slow motion inside the scene | Low (believed absent) | Our S08 slow window is our addition (§2.4) |
| Shot count, durations, lenses | None | Not used |

### 2.2 What makes the aura: seven mechanisms and their measurable translations

The owner's word is "chilling". Taken apart, the dread in the scene comes from seven things that can each be built and checked. The right column is how we verify them in review; the thresholds are proposals for C4/C1/C8 unless the brief already locks them.

| # | Mechanism (why it chills) | Our construction | Checkable translation (§9 holds the full list) |
|---|---|---|---|
| A1 | **Darkness withholds.** The audience cannot see the threat, so it fills the dark with something worse. | Panels die bank by bank toward the lens (B1); strobes start low; Vader at V0 stays unlit until 4.30 | Dark-pixel share (luma < 0.06) inside the letterbox ≥ 85 % in S02 before 4.30, ≥ 60 % after; Vader not identifiable in any frame before 4.30 (`⟂C4`) |
| A2 | **Sound before image.** The breath arrives first; the body is confirmed later. | breath1 at 2.80; ignition at 4.30 | First breath ≥ 1.40 s (84 frames) before the first visible pixel of Vader; breath never yields to action (QA-AUD-05) |
| A3 | **The weapon reveals the man.** Light comes from his own blade, from below, so he is never "presented"; he is discovered. | S02 ignition at frame centre; S03 mask lit from below | QA-CAM-11 plus: blade the brightest object; mask lit fraction 15–35 % (§9.2) |
| A4 | **Red is the only colour that matters.** Everything else is near-colourless, so the blade owns the image. | Ambient ≤ (20,18,22); desaturating grade; bolts orange-red, sparks orange-yellow, door spill cold | Hue budget: ≥ 85 % of saturated pixels in red 340°–20° in S02, S03, S10b, S12 (§9.3) |
| A5 | **A silhouette, not a character model.** He reads as a shape; detail is denied. | Rim from blade and strobes; dark haze behind him lit red | Body-to-surround luminance ratio ≤ 0.5 in S02, S10b, S12; ≥ 1 continuous lit edge on head or shoulder (§9.2) |
| A6 | **The pace never changes.** Resistance does not alter his walk: that is the inevitability. | Steps every 0.75 s through B3 and B6; deflections layered on the walk | Step times unchanged ±0.05 (brief §8.3) whatever the beat; no step lengthens or pauses for a deflection |
| A7 | **Small cause, large result; the victims measure the power.** A hand rises a few degrees; a body hits the ceiling. The defenders' panic tells us how strong he is. | Pin, push, catch, flick; T1–T5 and the opponent react, flinch and break | Gesture-to-response delays 2–6 frames (§9.4); every trooper reaction ≥ 2 frames after its cause (QA-ANI-18); gesture amplitude ≤ 40° at the shoulder for pin and push (`⟂C2`) |

The dread is built from **restraint**: every added flourish (a spin, a whip pan, a long glow) spends the aura. And the breath works because it is a machine rhythm that reacts to nothing; C5's fixed in 1.2 s / out 1.6 s must not speed up during action.

### 2.3 Beat-by-beat mapping

| Film idea (memory) | Our beat / shot | Real t (τ) | What we keep | What we change |
|---|---|---|---|---|
| Defenders hold a jammed door; corridor goes dark | B1 / S01 | 0.30–3.30 | Defenders' POV looking into the dark; lights failing toward the lens; door crack spill behind them | The failing lights are an ordered bank-by-bank death toward the lens (our device); red strobes take over at 2.50 |
| Breathing in the dark | B1–B2 / S01–S02 | 2.80 → 4.30 | Breath first, no image | Breath is a bank approximation (C5); no new asset |
| Red ignition reveals him | B2 / S02 | 4.30 | Ignition is the reveal; blade is the light | Lens on the axis from the defenders' line; ignition held in the frame's centre third (QA-CAM-11) |
| (No close-up recollected with certainty) | B2 / S03 | 4.90–6.40 | — | Our close mask lit from below with haze and a slow head turn at 5.60 (M3, M5) |
| Defenders fire; he walks and deflects | B3 / S04–S05 | 6.45–10.20 | Unbroken walk; short blade movements; bolts turned aside | Exactly five deflections D1–D5; D3 rebounds into crate C2 and T2 drops behind cover (no hit on a body) |
| Soldier held against the ceiling | B4 / S06 | 10.30–12.20 | The pin by gesture; he walks beneath | T3 is released and falls out of focus behind him (12.20); no strike on the pinned body |
| Soldiers thrown into walls | B4 / S07 | 11.80–12.10 | Palm thrust; bodies to the walls | Distortion wave, low-alpha; T4/T5 lie still in the dark after |
| Soldiers struck down with the blade | — | — | **Not taken** (on-screen killing) | Replaced by the clash and one stroke on the opponent with sparks, no cut-through |
| Device passed through the door gap | — | — | **Not taken** | The opponent becomes "the last defender at the door" and charges instead of fleeing |
| (Not in the film) | B5 / S08 | 12.60–14.10 (τ 12.60–13.35) | — | **Our clash:** the leap stopped dead in mid-air by the raised palm (K-01, hold 3) |
| (Not in the film) | B6 / S09–S10 | 14.10–18.40 (τ 13.35–17.65) | His walk does not hurry | Throw down the hall; the opponent rises to a knee; he walks out of strobing haze |
| End on him in the corridor | B7 / S11–S12 | 18.40–25.00 | Ends on him, still, in the corridor | One heavy stroke (K-05, DamageAt 19.30) with sparks; blade retracts at 22.80; the scene returns to the dark it came from |

### 2.4 What we deliberately change, and why

1. **No on-screen killing, no gore** (owner rule). In the film, defenders die. Ours are knocked behind cover (T2), pinned and dropped (T3), thrown into walls (T4, T5) and lie still in the dark. The blade touches exactly one body, once, at K-05, with orange sparks off armour, guard and floor, and never visibly exits a body (QA-VFX-07). v120's "run-through" beat (04 Characters and Pop Culture/SMASH Roster/Darth Vader.md, v120 beats 9.8–16.0) is the closest thing to the film in our history and is exactly what we drop.
2. **The opponent is the last defender** (brief §3.3, L). The film's emotional engine is people trying to get something past him. Ours is a person standing between him and the door. Charging him is the defender's last act of courage; the catch answers it. This keeps the film's "resistance does not change his pace" while giving the hit player a role they recognise.
3. **The Force catch is our clash.** The owner asked for "something like this iconic clash". The film's hallway has no single duel image; the catch supplies one: leap, slow motion, palm, stop. It is built from M4 (gesture causes; aerial contact as ordered states) rather than from the film.
4. **One slow-motion window.** Believed absent from the film. Kept because the brief locks it and because a frozen leaping body is the image the clash needs to be read; it is 1.05 s and nothing else in the cut slows (owner rule: deliberate and brief).
5. **Red emergency strobes.** A brief choice (§3.5, §4.4) that supports A4. Memory of the film's light is not reliable enough to argue against it; the risk it creates (strobes lighting him before 4.30, strobes out-competing the blade) is controlled by §9.2–9.3 and open questions 1–2.
6. **No re-creation of the shot order.** The beats share the film's ideas, but every lens is derived from our hall geometry (brief §4) and the screen-direction law; the clash, throw, second walk and stroke have no film counterpart. Nobody should be able to lay our cut over the film shot by shot.

## 3. M2 — The Tantive IV corridor (sampled frames)

### 3.1 Observed

- **Defender layout (overview-03, 20.156 s, full frame opened).** About ten defenders in grey on both sides of a narrow white corridor, staggered in depth: kneeling in front, standing behind, alternating left and right. The centre lane is open from the lens to the far doorway (roughly the middle 35–40 % of the frame width, by eye). Everyone aims the same way. The far doorway is a bright rectangle at the vanishing point.
- **Attention before the event (overview sheet, 14.397 s).** A close face looking toward the threat, before anything has happened.
- **Breach and haze (corridor-entry sheet, 28–35 s).** A bright pink-white breach, then the corridor fills with pale haze; white-armoured figures emerge from it, separated from the haze by the dark gaps of their armour.
- **Bolts (corridor-entry sheet, 36–41 s; overview 66.226 s).** Narrow red bolts, short relative to the corridor, readable because they are thin and contrast with pale walls; local pink light on nearby surfaces.
- **The dark figure (overview-13, 77.743 s, full frame opened).** Vader stands in the centre of the corridor in haze, flanked by two troopers, bodies on the floor in the foreground. Measured by eye on the 960-pixel still: his silhouette spans about 56 % of the letterboxed image height and about 16 % of its width, centred horizontally (centre x ≈ 0.54). He is the darkest large shape in a pale frame; the haze behind him is lighter than he is.

### 3.2 Why it works

Geography before the event: the open lane and the shared aim tell the viewer where danger will come from with no effect active. The haze turns the arrival into a reveal. The dark figure works by **value inversion**: he is the one dark mass in a bright set. Our hall is dark, so we must invert the inversion: he stays dark, and the haze and light *behind* him must be the lighter value.

### 3.3 What the game takes, and where

| Observation | Taken as | Lands in |
|---|---|---|
| Alternating defenders, kneel front / stand behind, open centre lane | T1 (kneel, −x, z 32.8) / T2 (kneel, +x, z 27.8) / T4, T5 standing / T3 front; the centre lane x ∈ [−1.5, 1.5] stays clear of defenders in S01 and S04 (`⟂C3`) | S01, S04 |
| Shared attention line | Every defender's head aims down −z in S01; the opponent's head scans (≤ 2° noise) but returns to −z; at 4.30 all heads converge on V0 within 6 frames | S01, S02 cut-in |
| Thin bolts reading by contrast | Bolt core narrow; bolt light local only; bolts must never become the brightest thing in S02–S03 (no bolts exist then) and must stay below the blade's brightness in S04–S05 except the muzzle frame | S04, S05 (`⟂C4`) |
| Dark figure centred through haze | S10a/S10b and S12: Vader centred on the axis, haze behind him lit (strobe red), his body darker than that haze | S10, S12 |
| Silhouette ≈ 56 % of frame height at the mid-distance reveal | A target for S02 after ignition: 45–60 % of the letterboxed height (§9.1) | S02 (`⟂C1`) |

### 3.4 Rebuilding for R6 in a dark hall

The source corridor is bright; ours is near black, so the defenders read as silhouettes rimmed by the door spill, and the crates and the bulkhead at z 17.2 give depth through strobe edges. S02's lens sits in the open lane because that lane is the only place the ignition can be seen from the defenders' line.

### 3.5 Not taken from M2

The pink-white breach blow-out (owner: no white); pale haze filling the frame (it would erase the dark); visible graze/blood-adjacent body staging; the stormtroopers themselves (our defenders are rebel-palette silhouettes, brief §7.5); any frame composition reproduced as such.

## 4. M3 — The Vader dossier and the Star Wars character dossiers (written source)

### 4.1 Vader dossier: identity rules and what they constrain in C2

| Dossier rule (paraphrased) | Constraint for C2 / C1 | Check |
|---|---|---|
| Body vertically organised; gestures economical; no decorative flips or torso wobble | Torso twist ≤ 25° (brief V_PUSH); no root roll except the stroke follow-through; no spins | QA-ANI-03; review "no flourish" |
| Helmet a stable focal shape; small head turns carry attention | Helmet angular speed ≤ 2°/frame outside the 5.60 head turn and 21.40 head rise; head turn amplitude 15–30°, 0.4–0.6 s (`⟂C2`) | Probe on Head rotation |
| Threat from purposeful advance; each action "already decided" | Deflections: the blade arrives at the intercept 2–4 frames **before** the bolt, then holds; never a last-frame snap (§9.4) | D1–D5 phase tables |
| Raised arm must not pass through the cape attachment; saber clears the chest panel | Left-arm pin and catch poses keep the upper arm forward of the shoulder seam; blade never through his own body or cape (QA-ANI-12) | Blade/body clearance probe |
| Dark areas need enough reflected light to reveal form; a silhouette that disappears is not more intimidating | One continuous lit edge on head or shoulder in every shot he is in after 4.30 (A5) | §9.2 |
| Force reveals cause through body language then object response; a small hand movement precedes the response | Gesture-to-response 2–6 frames; no glowing sphere around gestures | §9.4; QA-VFX-01 |
| End on a composed stance, not a victory flourish | V_FINAL: blade low at his right, chest up, head level; no pose change after 21.40 except the head rise and breath | S12 review |

**The stunt-method note, honestly.** Brief §3.6 calls M3 "the Vader research dossier and the *Rogue One* stunt-method interview it cites". The dossier text says an official stunt interview discusses keeping Vader's heavy swings and aggression for *Rogue One*. But the dossier's own source list (and `Source catalog.md` line 813) gives that source as a StarWars.com article whose address names *The Acolyte*'s stunts and fights. Offline, I cannot check which article holds the statement. The "heavy swings" principle is still sound and is already in the brief; it is cited here as **dossier guidance**, not as verified *Rogue One* production evidence (open question 4).

### 4.2 What the other Star Wars dossiers add

They corroborate rather than change values. **Stormtrooper:** bolts leave the muzzle along the aim path, with restrained recoil, and muzzle, bolt, impact and smoke are separate layers (no sparks before the bolt arrives). **Maul** and **Grievous:** a bounded core with a controlled halo keeps a red blade readable; excess bloom fuses it into a band. **Luke:** a deflection meets the bolt at a plausible point and sends it out on a visible direction. **Yoda:** the hand reaches a deliberate stopping point, then the target responds. **Boba Fett:** remove all glow; if the pose still explains the action, the animation is doing its share (the basis of §9.6).

## 5. M4 — The *Disorder* studies and companions (sampled frames)

All *Disorder* frames are 1280-pixel extractions from the official SWTOR cinematic (vault `Media/QgbMAdtp7aE.mp4`, not played). The armoured figure (Malgus) is a dark-side warrior with a cape and a red blade, which is why these studies transfer unusually well.

### 5.1 Connecting a hand gesture to an environmental threat (348–352 s)

**Observed.** 348.000: front view, arm raised, hand clawed above shoulder level; background soft and dark. 349.250 and 351.000: the lens is low, behind and below his shoulder, looking up at the ceiling machinery; his bald head sits in the lower-right third, his raised hand at the right edge; the ceiling mass fills the upper two thirds. By 351.000 fragments are falling through the frame. The gesture, the threatened structure and the consequence are three separate visual states.

**Taken for S06 (the pin, 10.20–11.40).** The up-angle behind the gesturing shoulder is our S06 lens. Composition rule: helmet and raised left hand in the lower 40 % of the frame; T3 and the ceiling in the upper 50 %; the hand-to-T3 line is a clear diagonal that does not cross the helmet; a scale anchor (ceiling rib or light panel remains) visible beside T3. Causal rule from the study: show the gesture state, then the lift beginning in a comprehensible direction, before any ceiling dust fills the view; review with dust disabled first.

**Taken for S07 (the push).** "Return to the affected character while the viewer still remembers the object's direction": T4 and T5 fly along +z, left to right on screen (screen-direction law), and the distortion wave travels the same way.

### 5.2 Separating weapon ownership from weapon colour (326–332 s)

**Observed.** Three bright blades for two fighters (326.000, 327.125); at 329.375 the cape fills the centre and only blade colours remain. Ownership is carried by hands and body continuity, not by colour.

**Taken.** Our scene has one blade and many bolts. Bolts must never be mistaken for a second blade: different hue (orange-red vs blade red), different shape (short streaks that travel vs a fixed rod on a hilt), and the hilt-to-blade connection visible in every deflection frame. The opponent's own weapon (if their costume has one) keeps its costume colour and is never recoloured red. Review test from the study: a flat-colour silhouette pass where a reviewer names the owner of every bright shape in S04, S05 and S08.

### 5.3 Using a rotating view without losing the duel behind a cape (327–330 s)

**Observed.** 329.375: the cape occupies most of the centre; the opponent is reduced to cues. By 330.000 she reappears airborne on the other side. The study warns that occlusion is not an editorial transition and that continuous shake destroys the cues that bridge it.

**Taken for S08 (the slow orbit, 12.60–14.10, clock real).** The orbit stays on the −x half and the opponent never passes behind Vader's cape relative to the lens: at every frame the opponent's torso centre and Vader's palm are both unoccluded from 13.70 onward (the palm enters frame) and the opponent's head is never fully hidden for more than 6 real frames before 13.70. No shake inside S08 until the K-01 pulse. The orbit reveals a new relationship (the palm entering, the red light crossing the face), not motion for its own sake.

### 5.4 Making an aerial exchange resolve into readable contact beats (330.5–331.9 s)

**Observed.** 330.875 (full frame opened): the attacker inverted high on the left; the defender low on the right with crossed blades raised; a localized spray of warm yellow sparks at the meeting point; the stone wall behind stays readable. Contact is a sequence: approach, cue, reconfiguration, separation.

**Taken for the clash frame (14.05, QA-CAM-10).** Our composition is the mirror of 330.875 and follows the screen-direction law: opponent upper-right, suspended; Vader lower-left, palm forward; the blade a red diagonal between them. Differences from the source by design: no sparks at K-01 (there is no physical contact; the fist stays ≥ 1.0 from the blade and ≥ 2.0 from the palm, brief K-01), instead a **dark** ring from the palm (FX-CATCH). The spark colour observed (warm yellow, not red) is the colour we use at K-05 (hue 20°–50°, QA-VFX-07). The study's warning against two identical flashes applies to K-01 vs K-05: K-01 is a dark pulse, K-05 a warm-red flash; they must not look alike.

### 5.5 Ending an action passage with a readable change of power (352–358 s)

**Observed.** 356.500 (full frame opened): wide; the defeated fighter low on the left beneath broken stone; the armoured figure standing on the right, cape hanging, lit from the side; dust settling. The end is a relationship (one high and standing, one low), not a final flash.

**Taken for S11/S12.** S12's final image is a changed relationship: Vader standing, the opponent down at his feet, defenders down at the sides. Test from the study: show a reviewer only the S12 frame at 21.40 and ask what the situation is; then show S11 and ask whether it feels caused. Also: the ending resolves promptly once its information is clear (cover at 24.30 is already locked; nothing after 23.60 adds information except the dark).

### 5.6 Carried objective

We carry no objective (§2.4). One transfer: the opponent's costume weapon is an ownership track (guard at the door, cocked in the leap, raised at 18.60, placed after the collapse); C3 states where it is in every shot.

### 5.7 Companions: calm body, violent consequence

**Storm (X-Men '97, sheet 114–125 s, opened).** At 119–123 s the figure holds an open, composed pose while lightning and cloud rage around her; at 117 s a single diagonal connects sky and ground. Taken for S07: Vader's push is a small, composed palm thrust while the corridor violently answers (bodies, wave, dust). The contrast of a calm body and a large consequence is the dossier's "small gesture, large result" in another form.

**Dragons (written source; frames not opened).** A close-up earns its place only when the threat is in it: S03 keeps the blade in frame, S08 keeps the palm or blade with the opponent's face.

## 6. M5 — Maul contact and the v264 record

### 6.1 Maul performance and weapon contact (sampled frames)

**Observed.** Final sheet 216.8–220.0 s: a red double blade held across the chest lights the face and costume from below and the side; the background is soft haze with small lights. The red light wraps the face; the blade core stays narrow with a controlled halo. Stage sheet 134–174 s: wide stances, supported weapon positions, physical props; the performers' bodies make the weapon's direction obvious.

**Taken.** S03: the mask lit by the blade from below, haze behind, the blade's core narrow (C4 core width) so it does not fuse into a band. For D1–D5 and K-05, the study's contact rules: choose the contact point on the weapon, the incoming direction and the outgoing direction; keep the hands close enough to control leverage; "a small turn of the torso can support a large apparent change at the blade tip"; if the body reacts before the weapons meet, viewers see anticipation of the edit. Finishing order: body mechanics, contact, spacing, camera, then accents; review contact with trails off (we have none) and a plain axis line.

**Not taken.** The double blade; acrobatic spins; any smear.

### 6.2 v264 "Dark Lord": what failed and how 324 avoids it

| v264 fact (source) | Problem | 324 answer |
|---|---|---|
| `fx_sheet.png` (opened): the blade is a capsule mesh with a nested glow shell; spark burst, Force ring and push cone are meshes | The blade read as a tube (04 Characters and Pop Culture/SMASH Roster/Darth Vader.md status); mesh effects now break the 2026-10-17 rule | Blade from Beams + light (brief §1.2.4); no mesh effects (QA-VFX-01). Kept from the sheet: the spark colours were cream to peach, which is the right family for K-05 |
| `final_overview.png` (opened): the reactor set reads mid-grey to white across most shots | No darkness, so no aura; the install fix had to raise ambient because the first set was pitch black | Dark hall with authored light sources (§4.4); dark is not black: lit haze and rims carry form (A5) |
| `final_overview.png`: shot labels run to S36 in 40 s | Many short shots dilute dread; the hallway needs time to let him come | 13 shots in 25 s; the longest held shots are S01 (3.0 s), S10 (2.8 s) and S12 (4.8 s) |
| `cmp_after_finish.png` (opened), frames 938–950: a foreground rail crosses the finishing exchange | The decisive moment was occluded; the fluidity note says the lens was raised above the rail | S11: nothing between the lens and K-05; C1 clearance check includes the crates and bulkhead pillars as occluders, not only collisions |
| `final_overview.png`: two subtitles in the previs are film dialogue | Copyright and brief rule: existing VO only | C5 uses only `HeroVO_DarthVader_*` with exact texts |
| `fluid_before.json` / `fluid_after.json`: caster steps over 30°/frame 102 → 3; root pops 19 → 0; sliding frames → 0; target root pops 4 remained | Twitchy, popping body work before the re-author | QA-ANI-01/05 thresholds from the start; target root pops 0 (the after-file still had 4) |
| 04 Characters and Pop Culture/SMASH Roster/Darth Vader.md: 1-frame blade graze at 33.03; cuts on contacts moved off (9 → 0); 19 shakes → 8 | Unintended contact; cuts landing on hits | Blade may touch only at K-05 (QA-ANI-12); no cut within ±3 frames of D1–D5, K-01, K-05 except the locked cut at 14.10 (2 frames after the K-01 hold ends); shakes only at K-01, K-05 and the push |

## 7. M6 — Owner-liked clips and the quality bar

### 7.1 Owner_02 and Owner_03 (sampled frames)

**Observed.** Owner_02 (0.20–6.24 s): a dark-red, black-cored mass builds around the actor in about 0.4 s (1.01–1.41), extends forward as layered pointed shapes (1.81–2.21), and is gone by 2.62; the second cycle has a white burst at 4.63 and is clear by 5.84. Owner_03 (0.26–8.06 s): a low red and black ring gathers (0.78–1.30), erupts (1.82, white-hot centre), then thin concentric ground rings expand and thin out over about 1.5 s (2.34–3.90) with residual specks.

**Taken (construction only, in our colours).** FX-CATCH at K-01: a ring that is **darker than its surround**, expanding from the palm and thinning in under 1.0 s, with dust lifting off the floor; no white centre. FX-PUSH: concentric low-alpha ripples travelling +z and a floor dust sweep, cleared by about 1.2 s after 11.80. FX-STROKE: a brief warm-red release, then orange-yellow sparks and embers, the bright part ≤ 4 frames, smoke thinning by about 1.5 s. Every effect clears quickly (owner: quick dissipation).

**Not taken.** The white-hot cores (1.82 Owner_03; 4.63 Owner_02); the red ground glow under bodies (it would read as blood at K-05: QA-VFX-07); mesh crescents.

### 7.2 Sukuna and Asta (sampled frames)

**Observed.** `sukuna-05.03s.jpg`: a near-black frame where only red rim highlights describe the figure. `asta-09.50s.jpg`: a single glowing sphere held still on black just before the slash (the note: about 0.3 s of stillness). `asta-02.13s.jpg`: a dark figure whose shape is drawn only by red emissive cracks and eyes.

**Taken.** The rim-only silhouette frame is S02 just before ignition (strobe edges only) and S12 at the last strobe pulse (23.60): the figure exists only as red edges. The stillness before the hit is the top of the wind-up: the blade held overhead with only breath motion for ≥ 9 frames before 19.18 (`⟂C2`), and C5's hush [19.18, 19.30).

**Not taken.** Impact-frame strobes (two-tone silhouettes, alternating frames), white-outs, Dutch tilts, radial zooms, and glowing body cracks (characters must not glow). The playbook's Highlight-based impact frames and `Trail` smears contradict the brief and are excluded (§10).

### 7.3 Wydkendrixk and the playbook (written source)

Taken: motivated camera movement, a quieter reset before the last escalation (our B6 walk), a readable contact frame before atmosphere fills it. The playbook's "hero ≥ 40 % of frame height" is waived only for the withholding and scale shots (open question 7).

## 8. Per-shot reference map (S00–S12)

| Shot | Real t (τ) | Receipts | What to look for in review |
|---|---|---|---|
| S00 Black | 0.00–0.30 | RC6-20 | True black; sting only; no image |
| S01 Last Light | 0.30–3.30 | RC6-01, 05, 06, 07 | Defenders alternate sides, kneel front/stand back, the centre lane open; all aim −z; panels die strictly far → near; the door spill rims the opponent and defenders; Vader **not** identifiable; breath at 2.80 with no image |
| S02 Ignition | 3.30–4.90 | RC6-01, 08, 21 | Before 4.30 only strobe edges, dark share ≥ 85 %; ignition in the centre third; blade grows from the emitter (0.18 s); by 4.40 the silhouette, cape and haze at his feet read; silhouette 45–60 % of letterboxed height; defenders' heads converge on him within 6 frames |
| S03 The Mask | 4.90–6.40 (τ same) | RC6-09, 10, 16 | Mask lit from below by the blade, lit fraction 15–35 %; blade in frame; haze curling off shoulders; head turn at 5.60 small (15–30°) and slow; no other motion of the helmet |
| S04 Fire | 6.40–8.50 | RC6-05, 07, 10, 13 | Bolts from muzzles along aim lines, thin, orange-red, away from lens; each deflection flare at the blade's contact point; he grows in frame step by step with no change of pace; D3 rebound into C2's top edge, T2 drops behind it, sparks on the crate not on T2 |
| S05 Unbroken Stride | 8.50–10.20 | RC6-09, 10, 16 | Lateral, he moves left → right, bolts right → left; D4/D5 wrist-led, elbow near body, blade arrives before the bolt; steps 8.95 and 9.70 land on time; strobes sweep across him |
| S06 The Pin | 10.20–11.40 | RC6-11, 12 | Up-angle behind the left shoulder; hand in lower 40 %, T3 and ceiling upper 50 %; T3 leaves the floor 2–6 frames after the hand starts rising; back flat to the ceiling at 10.55 (K-03); he walks beneath; dust after the lift reads, not before |
| S07 The Push | 11.40–12.60 | RC6-11, 14, 22 | Composed palm, torso twist ≤ 25°; T4/T5 depart 2–6 frames after the palm peak (11.80); flights and wave left → right; wall hits 12.05/12.10; opponent's charge readable in the background at 12.25; T3 drops out of focus 12.20 |
| S08 The Clash | 12.60–14.10 (τ 12.60–13.35) | RC6-01, 13, 15, 22 | Orbit on −x only; opponent's head never hidden > 6 frames; red blade light crosses the opponent's face during 13.00–13.70; palm in frame from 13.70; at 14.05: opponent upper-right, palm and helmet left half, blade diagonal between, nothing occludes the palm (QA-CAM-10); the K-01 pulse is dark, not bright |
| S09 Thrown | 14.10–15.60 (τ 13.35–14.85) | RC6-14, 15 | Strain tremor ≤ 2° and nothing else moving; palm turns, then the body leaves 2–6 frames after the flick (14.65); throw left → right; landing at TL 15.00 then a declared skid |
| S10 Inevitable | 15.60–18.40 (τ 14.85–17.65) | RC6-05, 08, 09, 20 | S10a: opponent rises at 16.20 in the foreground; Vader walks out of haze toward the lens; S10b: frontal, centred, silhouette darker than the lit haze behind, rim on the helmet; steps on 16.05, 16.80, 17.55, 18.30 without change |
| S11 The Stroke | 18.40–20.20 (τ 17.65–19.38) | RC6-10, 13, 17, 18, 21 | Both full bodies; no foreground occluder between lens and K-05; wind-up top held ≥ 9 frames with only breath; stroke 7 frames; contact 19.30 with orange-yellow sparks off guard, chest armour and floor; no red particle on the body; blade never exits the far side; warm-red flash, not white |
| S12 The Hallway | 20.20–25.00 (τ 19.38–24.18) | RC6-05, 08, 14, 20 | Changed relationship reads in one still at 21.40; Vader centred, darker than the lit haze behind; defenders down at the sides, still; blade retracts 22.80–22.95; last strobe at 23.60 shows him as red edges only; then dark share ≥ 80 % until cover |

## 9. Checkable review criteria

All criteria are measured on stills or frame sequences from the shot cameras at 16:9 inside the 10 % letterbox unless stated, with effects on, normal graphics. Luminance is Rec. 709 luma on 0–1. They are proposals for C8 to turn into QA-VIS steps or probes; values owned elsewhere are marked.

### 9.1 The ignition frame (S02, 4.30–4.50)

| Criterion | Pass |
|---|---|
| Blade growth | Length 0 → full in 11 frames (0.18 s) from the emitter outward; no pop of full length on frame 1 (`⟂C2/C4`) |
| Position | Blade centroid inside the centre third horizontally and vertically on every frame 4.30–4.50 (QA-CAM-11) |
| Brightness | The blade core holds the frame's maximum luma from 4.33 to 4.90; nothing else above 0.8 × that value; core colour never above (255, 200, 195) |
| Reveal order | 4.30–4.37: blade only; by 4.40 the helmet edge and one shoulder lit; by 4.50 the full silhouette and the haze at his feet readable |
| Silhouette size | His height 45–60 % of the letterboxed frame height (M2 overview-13 reference ≈ 56 %); horizontally centred within ±0.08 (`⟂C1`) |
| Defenders' response | In the next shot that shows them, or the S02 foreground if visible, the opponent's recoil begins at 4.40 (brief) and every defender head turns to V0 within 6 frames of 4.30, none before 4.32 |
| Darkness | Before 4.30: dark share ≥ 85 %; 4.50–4.90: ≥ 60 % |

### 9.2 Silhouette-to-light ratios

Definitions: **body region** = Vader's projected silhouette mask (from the harness); **surround ring** = pixels within 4 % of frame height outside it; **lit edge** = a run of body-boundary pixels with luma ≥ 0.25 spanning ≥ 15 % of the head or shoulder outline.

| Shot / moment | Body mean ÷ surround mean | Lit edge | Lit fraction of the mask (S03) |
|---|---|---|---|
| S02 at 4.60 | ≤ 0.6 (the blade glow raises the surround near his hand; exclude the blade's own pixels) | ≥ 1 | — |
| S03 at 5.20 and 6.00 | — | ≥ 1 | 15–35 % of the mask area above luma 0.15, lit from below |
| S05 any frame | ≤ 0.8 | ≥ 1 | — |
| S10b at 17.80 | ≤ 0.5 | ≥ 1 | — |
| S12 at 21.40 | ≤ 0.5 | ≥ 1 | — |
| S12 at 23.60 (last strobe) | ≤ 0.5 | ≥ 1, red only | — |

If S10b or S12 fails the ratio, the fix is light behind him (lit haze), not light on him (open question 3).

### 9.3 Darkness and hue budgets

| Window | Dark share (luma < 0.06) | Saturated pixels (S ≥ 0.45, luma ≥ 0.10) with hue in 340°–20° |
|---|---|---|
| S01 after 2.70 | ≥ 55 % (the door spill behind is the exception) | ≥ 70 % (spill is desaturated so it barely counts) |
| S02 4.50–4.90 | ≥ 60 % | ≥ 90 % |
| S03 | ≥ 50 % | ≥ 85 % |
| S04–S05 | ≥ 45 % | ≥ 70 % (bolts are orange-red 10°–25° and are allowed) |
| S08 | ≥ 40 % | ≥ 70 % (opponent costume excluded from the count) |
| S11 19.30–19.37 | — | Sparks hue 20°–50°; zebra ≤ 0.5 % (QA-VFX-06) |
| S12 21.40 | ≥ 60 % | ≥ 85 % |
| S12 23.00–24.30 | ≥ 80 % | ≥ 90 % |

The opponent's own costume colours are excluded from hue budgets (brief §3.3: their costume is kept).

### 9.4 Gesture-to-response delays (frames at 60 fps)

| Cause → response | Cause (real t / τ) | Response window | Note |
|---|---|---|---|
| Head turn → fire opens | 5.60 → 6.45 | 51 frames | "A small head turn precedes action" (dossier); fixed by the brief's events |
| Pin hand starts rising → T3 leaves floor | 10.30 | 10.333–10.400 (2–6 frames) | QA-ANI-18 floor of 2 frames; ceiling 6 so cause and response read as one event |
| T3 leaves floor → back on ceiling | ≤ 10.40 → 10.55 | 9–13 frames | Fast eased arc (brief §7.2) |
| Push palm peak → T4/T5 depart | 11.80 | 11.833–11.900 (2–6 frames) | Same rule |
| Palm reaches catch pose → opponent stopped dead | ≤ 14.017 (τ ≤ 13.317) → 14.05 (τ 13.35) | 2 frames real, palm first | The palm must already be up when the body stops (`⟂C2/C3`); open question 9 |
| Flick → opponent leaves KC | 14.65 (τ 13.90) | 14.683–14.750 (2–6 frames) | |
| Deflection: blade at intercept → bolt arrives | D1 6.95 … D5 9.55 | Blade in place 2–4 frames before; holds through contact | "Already decided" (dossier); outgoing bolt starts on the contact frame (brief D-rows) |
| Bolt impact → wall/crate sparks | per bolt | same frame | Stormtrooper dossier: no sparks before the bolt arrives |
| K-05 contact → opponent reaction | 19.30 | starts at 19.3667 (first frame after the hold) | QA-ANI-18 |
| Stroke wind-up top → stroke start | ≤ 19.03 → 19.18 | hold ≥ 9 frames, breath motion only | Asta stillness; owner: big moves get anticipation |

### 9.5 Pace and economy (the inevitability checks)

- Vader step plants on 6.70, 7.45, 8.20, 8.95, 9.70 and 15.30, 16.05, 16.80, 17.55, 18.30 (±0.05), each held ≥ 3 frames with no slide (K-07). No step is skipped, lengthened or delayed by any deflection or gesture.
- Deflection economy: hilt rotation per deflection ≤ 40°, elbow within 0.8 studs of its walk position, torso twist ≤ 15° (`⟂C2`).
- Pin and push: shoulder elevation change ≤ 40° from V_WALK_LOW; no torso lean beyond 10°.
- The helmet's screen position in S05 and S10b drifts ≤ 3 % of frame width per second relative to the CAM-PRESSURE path (a stable focal shape).
- No more than one deliberate action per 0.25 s on Vader's body (owner: never several actions in a blink): D1/D2 are 21 frames apart, the tightest pair, and pass.

### 9.6 Effects-off review (Boba Fett and *Disorder* tests)

Before any effect is judged, run the full cut with effects off and the blade drawn as a plain line: a reviewer must still name (a) where the danger comes from in S01, (b) each deflection's outgoing direction, (c) what lifts T3 and what throws T4/T5, (d) why the opponent stops in mid-air, (e) who wins in S12. Any "no" is an animation or camera fix, not an effect fix.

## 10. What we deliberately do not take

- **From M1:** on-screen killing, blades through bodies, impalement, dismemberment, blood (owner rule; replaced by knockdowns and one spark contact); the device passed through the door and the escape (no objective in our cut); all dialogue; the shot order or any reconstructed frame.
- **From M2:** the pink-white breach blow-out; pale haze filling the frame (it erases the dark); stormtrooper armour on our defenders (brief §7.5).
- **From M4/M5:** motion blur and smears (no trails or swept sheets, `SaberTrailPolicy133`); multiple or double blades and spins (Vader's economy); collapsing architecture.
- **From M6 and the playbook:** white or white-hot cores and white-outs (bloom threshold ≥ 1.25); impact-frame strobes and Highlight silhouettes, glowing body cracks or eyes (characters must not glow; no comic treatment); Dutch tilts, radial zooms and whip pans (roll ±0.5°, QA-CAM-07); red particles or red ground glow near bodies (reads as blood, QA-VFX-07).
- **From v264:** every mesh effect (blade capsule, rings, push cone, spark mesh), the bright set, the dense cutting, film-quote subtitles.
- **Anywhere:** a second slow-motion window, or a longer one.

## Conflicts and open questions for the lead

1. **Strobes vs withholding.** E3 (z −2) and E4 (z 6) sit within 4–8 studs of V0 (z 2); red strobes from 2.50 would light Vader before the ignition. *Default:* E3 and E4 stay off or ≤ 15 % brightness until 4.30, so only far edges flicker near him (`⟂C4`); QA: Vader not identifiable before 4.30.
2. **The film's light colour is not reliably remembered.** The brief's red strobes are kept (locked choice, supports A4). *Default:* strobes run deep and low-duty so the blade is always the brightest red in S02, S03, S10b and S12 (§9.1, §9.3).
3. **S12 and S10b backdrops are the dark end of the hall.** A dark figure against dark reads as nothing (dossier warning). *Default:* C4 places lit haze behind him (E5/E6 strobe-lit, LightInfluence) so his silhouette is darker than what is behind it (§9.2 ratio ≤ 0.5); C1's backdrop audit confirms per shot.
4. **Stunt-interview citation.** The dossier cites a *Rogue One* stunt statement but its URL names an *Acolyte* article. *Default:* treat "heavy swings" as dossier guidance; no value changes; the ledger owner may correct the dossier later.
5. **Slow motion is our addition** (believed absent in the film). *Default:* keep the locked window; nothing else in the cut slows; the camera is the only fast-moving thing in S08.
6. **Silhouette size at ignition.** M2 suggests ≈ 56 % of frame height for a centred mid-distance reveal; brief lens notes (~30–34°, ~22 studs) give about 50–55 %. *Default:* 45–60 % band, `⟂C1`.
7. **Playbook "hero ≥ 40 % of frame height".** S01, S02 before ignition, S04 and S12 are withholding and scale shots. *Default:* exempt those four; all others comply.
8. **Playbook impact frames and Trail smears** contradict the brief and owner rules. *Default:* excluded; recorded so no later writer reintroduces them from the playbook.
9. **Catch timing.** Brief: palm rises 13.70–14.05; opponent stops at 14.05. For cause to precede response the palm should settle 2 frames earlier. *Default:* palm at its catch pose by 14.017 (τ 13.317), holds; `⟂C2/C3`.
10. **Defenders lying still.** Five still bodies in the final image could read as dead to a young audience. *Default:* each trooper makes one small stir (a hand or head, ≤ 5°) between 20.6 and 23.0, never in the 23.60 strobe frame; the opponent's weak breath stays (brief §7.1) (`⟂C3`).

## Reference receipts

Review modes as in §1.1. All media opened 2026-10-24 unless marked. "Taken" and "not taken" summarise; the sections hold the detail.

| Id | Source | Path; frame or timestamp | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| RC6-01 | *Rogue One* hallway | No file in the vault (search for the title and clip id `9Z8mgkqjq90` empty); brief §1.1 | Memory/description | Darkness, breath first, ignition reveal, unbroken advance, deflections, pin, push, defenders' panic | Killing, the device, dialogue, shot order, light values | No viewing; colours and order partly uncertain |
| RC6-02 | Vault metadata for the hallway clip | `04 Characters and Pop Culture/Intensive Research/Characters/INDEX.md` line 235 | Written source | Confirms no local media | — | Search metadata only |
| RC6-03 | Brief | `00 Master brief.md` §1.1, §3, §5–§8 | Written source | Beats, shots, locks | — | — |
| RC6-04 | Hero note | `04 Characters and Pop Culture/SMASH Roster/Darth Vader.md` (v120 and v264 sections) | Written source | v120 run-through to drop; v264 faults and fluidity numbers | — | Notes, not code |
| RC6-05 | Tantive IV corridor (zg7mHDRg5WY) | `…/Evidence/zg7mHDRg5WY-s7-overview-sheet.jpg` (2.879–89.261 s); full `-overview-03.jpg` (20.156), `-overview-13.jpg` (77.743) | Sampled frames | Alternating defenders, open lane; dark figure centred in haze ≈ 56 % height; bodies at the sides | Stormtroopers, droids, bright set | Fan upload; measurements by eye |
| RC6-06 | Same | `…/zg7mHDRg5WY-s7-corridor-entry-sheet.jpg` (28–43 s) | Sampled frames | Haze reveal; narrow red bolts; local light | Pink-white breach; pale haze fill | 1 s spacing |
| RC6-07 | Corridor study | `Studies/Stormtrooper corridor staging and blaster readability.md` | Written source | Attention lines; muzzle/bolt/impact/smoke layers | — | — |
| RC6-08 | Vader dossier | `04 Characters and Pop Culture/Quality Expansion/Characters/Darth Vader.md` | Written source | §4.1 table | — | Stunt citation mismatch (OQ 4) |
| RC6-09 | Same, "additional study" | same | Written source | Head turn precedes blade; still frame strengthens presence | — | — |
| RC6-10 | Maul dossier | `…/Characters/Darth Maul.md` | Written source | Bounded core, controlled glow; sparks at the true contact | Double blade, spins | — |
| RC6-11 | *Disorder* gesture study | `Action cinematography studies/Frames/00348.000s.jpg`, `00349.250s.jpg`, `00351.000s.jpg` | Sampled frames | Up-angle behind the gesturing shoulder; gesture → structure → consequence | Collapsing architecture | Stills only |
| RC6-12 | Same note | `Disorder - connecting a hand gesture to an environmental threat.md` | Written source | Dust-off review; scale anchor | — | — |
| RC6-13 | *Disorder* ownership | `Frames/00326.000s.jpg`, `00327.125s.jpg` | Sampled frames | Ownership by hands, not colour; bolts never read as blades | Motion blur; three blades | — |
| RC6-14 | *Disorder* ending | `Frames/00356.500s.jpg` | Sampled frames | Ending as a changed relationship | Stone slab; prop | — |
| RC6-15 | *Disorder* rotating view | `Frames/00329.375s.jpg` | Sampled frames | Cape occlusion limits for S08 | Shake through occlusion | — |
| RC6-16 | *Disorder* aerial contact | `Frames/00330.875s.jpg` | Sampled frames | Mirrored clash composition; warm-yellow spark hue | Sparks at K-01 | — |
| RC6-17 | Maul contact study | `Studies/Maul performance and weapon contact.md`; `Evidence/-k5lHp6g77s-s4-final-sheet.jpg` (212–224 s) | Sampled frames + written | Blade-lit face (216.8–220); contact through the torso; finishing order | Double blade | Production feature; no playback |
| RC6-18 | Same | `Evidence/-k5lHp6g77s-s4-stage-sheet.jpg` (134–174 s) | Sampled frames | Supported weapon positions, wide stances | Acrobatics | — |
| RC6-19 | Other Star Wars dossiers | `…/Characters/Stormtrooper.md`, `Luke Skywalker.md`, `General Grievous.md`, `Yoda.md`, `Boba Fett.md` | Written source | §4.2 | — | Text sources only |
| RC6-20 | Sukuna | `01 Cutscenes/References/cutscene-vfx/frames/sukuna/sukuna-05.03s.jpg` | Sampled frame | Rim-only silhouette frame (S02, S12) | Impact frames, white-outs, tilts | — |
| RC6-21 | Asta | `…/asta/asta-09.50s.jpg`, `asta-02.13s.jpg` | Sampled frames | Stillness before the hit; darkness makes every light read | Glowing body cracks | — |
| RC6-22 | Owner clips | `03 VFX/References/vfx-research-20261014/studies/Owner_02_contact_sheet.jpg` (0.20–6.24 s), `Owner_03_contact_sheet.jpg` (0.26–8.06 s) | Sampled frames | Dark-cored rings; brief release; clearing in ≈ 1–1.5 s | White cores; red ground glow | 16 samples each |
| RC6-23 | VFX library | `91 Shared References/Reference Collections/VFX and cinematic research library.md` | Written source | Five-phase effects; low-effects version keeps meaning | Mesh recipes | — |
| RC6-24 | Quality bar | `91 Shared References/Reference Collections/Cutscene and VFX references.md`; `Wydkendrixk cinematic reference.md` | Written source | Contrast, timing contrast, quiet reset, readable contact | Highlight impact frames, Trails, Dutch tilts | Wydkendrixk sheets not opened this pass |
| RC6-25 | Storm | `Character performance studies/Frames/cGRHbwdRjNk-storm-weather-2.jpg` (114–125 s) | Sampled frames | Calm body, violent consequence (S07) | Lightning palette | — |
| RC6-26 | Dragons | `Showcase staging studies/Dragons - placing a weapon and a face in the same dramatic question.md` | Written source | Threat kept in the close-up (S03, S08) | — | Frames not opened |
| RC6-27 | v264 effects | `Blender/Vader264/out/previews/fx_sheet.png`, `corridor.png` | Sampled renders | What failed (mesh tube blade); red-in-dark precedent; spark hue | Every mesh effect | Blender renders |
| RC6-28 | v264 previs | `Blender/Vader264/anim/previs/final_overview.png`, `cmp_after_finish.png` | Sampled renders | Bright set, shot count, rail occlusion, film-quote subtitles as failures | All v264 animation | Previs, not in-game |
| RC6-29 | v264 fluidity | `Blender/Vader264/anim/previs/fluid_before.json`, `fluid_after.json` | Measured record | Thresholds from the start; target root pops to 0 | — | Summaries read, not every row |
| RC6-30 | Causality note | `01 Cutscenes/Directed Production/Direction and Trailers/04 Causality and editorial bridges.md` | Written source | Sound bridge (breath before image); geography anchors (door, bulkhead, crates) | — | — |

## Ledger adoptions

(Filled in reconciliation.)
