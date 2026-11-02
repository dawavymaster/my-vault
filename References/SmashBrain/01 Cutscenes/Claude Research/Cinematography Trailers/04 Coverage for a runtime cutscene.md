---
title: "Coverage for a runtime cutscene"
tags: [research, cinematography, coverage, editing, claude-campaign, track-j]
date: 2026-10-25
---

# Coverage for a runtime cutscene

**Purpose:** adapt the film idea of "coverage" (shooting a scene from several setups so the editor has choices) to Roblox, where every camera is free and the cutscene plays live.

## Mechanism (own words)

On a film set, coverage normally means:
1. a **master**, a wide take of the whole action;
2. **singles or over-the-shoulders** on each character;
3. **inserts**, close details such as a hand, a ring or a weapon;
4. **reactions and cutaways**, someone watching or a consequence in the environment.

Editors build the scene by moving between these setups. StudioBinder's fight-scene article says to plan camera positions *with* the choreography and capture many angles so the editor has options. Their *Mission: Impossible – Fallout* breakdown counts 31 cuts in a 42-second fight. That is about 1.35 s per shot, built around power shifts (low angle when a fighter is losing, eye level when they take control).

In Roblox, extra camera setups cost nothing to "shoot", because the scene is deterministic. That changes the workflow:
- **Previs coverage.** Author the action once as a continuous performance. Then render it from a master plus 3 to 6 candidate cameras, export the captures and edit them like footage before deciding the final cut list.
- **The final file only contains the chosen cuts.** There's no need to animate the hidden parts. "Cheat to camera" is allowed (note 29).

## Application to Smash Universe

A coverage plan per beat (copy into the shot list):

| Beat | Master | Singles | Insert | Reaction/consequence |
|---|---|---|---|---|
| Activation | WS on the fight line | MCU hero, low | ECU of power source (claws, ring, eye) | victim flinch MS |
| Connect | FS side-on | — | ECU contact point | cracks or debris insert |
| Exchange | WS orbit | MS hero OTS victim | — | victim body flies (receiver note) |
| Finisher | XWS for scale | CU hero | ECU fist or weapon at contact | WS aftermath |
| Return | WS gameplay angle | — | — | — |

Rules:
- Every beat needs at least one shot where **both** bodies are visible. Without it, causality breaks (Studio Mastery note 06).
- Inserts are where VFX can be the subject. Elsewhere VFX must not hide the body (owner: nothing blocks the screen).
- Pick reaction shots that show the cost: a crater, a bent lamppost, the victim's landing.

## Failure checklist
- [ ] Only singles, with no master, so the viewer never learns where anyone stands.
- [ ] Only a master, so it's flat and scale is never sold.
- [ ] Inserts of VFX with no body, so it reads as "particles show".
- [ ] No reaction shot, so hits seem to have no consequence.
- [ ] A camera chosen that sees through an unbuilt part of the set (check backgrounds in every candidate).

## Sources (what was read)
- StudioBinder "How to shoot dynamic fight scenes": camera placement with choreography; *M:I Fallout* 42 s / 31 cuts; low-to-eye-level power shift; tug-of-war structure: https://www.studiobinder.com/blog/how-to-shoot-dynamic-fight-scenes-that-keeps-audience-attention/ (secondary, educational).
- StudioBinder "Film coverage" and "Shot reverse shot / cutaways": https://www.studiobinder.com/blog/film-coverage/, https://www.studiobinder.com/blog/shot-reverse-shot-cutaways-coverage/ (secondary).

## Evidence limits
The cut count and power-shift reading are StudioBinder's analysis, not checked against the film here. Multi-camera previs in Roblox is proposed and untested.

## Next exercise
For one beat of a SMASH cutscene, render four candidate cameras over the same 3-second action, edit two different cuts and ask the owner which reads better.

Related: [Axis and screen direction](03%20The%20axis%20and%20screen%20direction%20in%20a%201v1%20arena%20fight.md) · [Two actor causality](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/06%20Two%20actor%20causality%20before%20impact%20spectacle.md) · [Cheating to camera](29%20Cheating%20to%20camera%20teleports%20and%20scale%20cheats.md) · [INDEX](INDEX.md)
