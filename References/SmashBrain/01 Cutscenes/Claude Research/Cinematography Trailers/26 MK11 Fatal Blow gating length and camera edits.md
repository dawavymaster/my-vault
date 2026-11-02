---
title: "MK11 Fatal Blow gating length and camera edits"
tags: [research, cinematography, super-move, mortal-kombat, design, claude-campaign, track-j]
date: 2026-10-25
---

# MK11 Fatal Blow gating length and camera edits

**Purpose:** learn from Mortal Kombat 11's Fatal Blows how a long cinematic super is *gated* in gameplay and how its camera edits hide staging. This is relevant because SMASH ultimates are long cinematics inside a multiplayer arena.

## Mechanism (own words)

**Gating (design):** Wikipedia's MK11 summary says Fatal Blows are special attacks similar to the earlier X-ray moves. They become available only when the player's health drops below 30%, and can be used once per match. They deal heavy damage but, unlike X-rays, don't show bones. Krushing Blows are a separate critical-hit variant of normal moves. The comeback gating makes the cinematic a dramatic moment rather than a routine one. One reviewer lead criticised Fatal Blows as free to use with "egregiously long" animations that slow the pace of battle. Long cinematics have a pacing cost even in a 1v1 game.

**Length and editing:** EventHubs, covering a PC mod that locks the camera to a fixed side view, reports that Fatal Blows run about **10 seconds** and lean on **fast camera edits with zooms and shifts**. In the fixed view, some characters visibly **teleport or shift position mid-animation**, and these jumps are always covered by standard editing in the real camera. Some moves look worse without the edits, some just as good, and Liu Kang's fire dragon looks even better. 80.lv's article on the same side-angle footage adds that the game's **lighting changes and flashes during camera cuts** to keep attention on the intended angles.

**Cost:** GoNintendo relays Ed Boon calling the slow-motion fatality work "very painful" but worth it (lead).

## Application to Smash Universe
1. **Gating:** SMASH ultimates charge from confirmed server damage (UltimateCharge172, award interval 120). That's already a gate. MK's lesson is that the *cinematic length must earn its interruption*: a 40-second cutscene in a free-for-all removes the hero and target from play. SMASH already excludes targets in a cinematic (`CinematicUntil`). Keep the camera spectacle worth the wait, and give other players a clear world-space signal.
2. **Cheating is normal.** Authoring per-shot positions (teleports between cuts) is a AAA practice. Plan it explicitly in a cheat ledger (note 29).
3. **Lighting changes on cuts** help direct attention and hide seams. SMASH's CineSet132 owns lighting on remote sets, so use deliberate light changes per shot rather than one flat setup.
4. **Test the "fixed camera" view in QA.** Render the cutscene from a locked side camera, so you can see whether any un-hidden teleport, overlap or interpenetration shows through a cut.

## Failure checklist
- [ ] Teleports that are visible because the cut lands one frame late.
- [ ] Lighting identical across every shot, so seams are noticed.
- [ ] Cinematic length not justified by escalation (a viewer and player boredom risk).
- [ ] No QA view from outside the authored cameras.

## Sources (what was read)
- Wikipedia "Mortal Kombat 11" (Fatal Blow and Krushing Blow rules, from page text): https://en.wikipedia.org/wiki/Mortal_Kombat_11 (secondary).
- EventHubs, "Fatal Blows from a fixed camera angle…" (2019): https://www.eventhubs.com/news/2019/may/13/fatal-blows-fixed-camera-angle-mortal-kombat-11-look-considerably-different-still-pretty-awesome (press, summarising a fan mod video).
- 80.lv, "Exploring MK11's Fatal Blows from side angle": https://80.lv/articles/exploring-mk11s-fatal-blows-from-side-angle (press).
- GoNintendo on slow-motion fatalities (lead): https://gonintendo.com/stories/326935-mortal-kombat-11-s-slow-mo-fatality-moments-were-very-painful-t
- A reviewer criticism surfaced in search results (Destructoid preview mirror), noted as a lead only.

## Evidence limits
No MK11 footage was watched. Reports describe a fan video. NetherRealm's camera tools and practices are not documented here.

## Next exercise
Render one SMASH ultimate from a fixed side camera and list every visible teleport. Decide which ones the real cut must hide.

Related: [Cheating to camera](29%20Cheating%20to%20camera%20teleports%20and%20scale%20cheats.md) · [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) · [INDEX](INDEX.md)
