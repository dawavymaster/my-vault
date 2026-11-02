---
title: Greybox playtest protocol
tags: [maps, playtest, blockout, qa, research, track-n]
date: 2026-10-25
---
# Greybox playtest protocol

## Purpose
A short, repeatable playtest procedure for a SMASH arena blockout, with written questions and measurable data. Map decisions then rest on observed play rather than on screenshots.

## Mechanism (own words)
**The Level Design Book's playtest procedure** works like a small experiment:
1. **Prepare:** set the scope, the questions to answer, the briefing, the data to collect and how notes are taken.
2. **Brief briefly.**
3. **Observe** without interrupting, and collect stats and heatmaps.
4. **Debrief** with comprehension questions.
5. **Analyse.**

It separates self-playtests (daily), critiques from other developers, and public or blind tests where behaviour matters more than opinions.

**Roblox's greybox chapter question list:**
- Does either side have an advantage?
- Can players orient themselves anywhere on the map?
- Do any areas overwhelm players with choices?
- What's fun, and what's frustrating?
- Does the area produce the intended feeling?
- Can part of the map be bypassed while still achieving the goal?

## Application to Smash Universe
**SMASH blockout playtest card (proposal):**

*Setup*
- Scratch place copy, never the live game.
- 6 fighters: real players where possible, otherwise bots via [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md).
- Three rounds of 3 minutes.
- Mixed heroes: at least one ranged, one heavy, one speedster, one flyer.

*Data to collect (automatable with a debug script in the scratch place)*

| Metric | How | Target (proposal) |
|---|---|---|
| Time to first contact | first damage event after each spawn | 4 to 8 s |
| Engagement heatmap | log fighter positions every 0.5 s and damage events | 2 to 3 hot pockets, no cold half of the map |
| Spawn deaths | damage taken within 3 s of spawn | 0 |
| Camera pops | camera-to-subject distance below 6.5 | under 1 per minute per fighter |
| Stuck events | horizontal speed under 1 for over 1 s while moving | 0 |
| Roof time share | % of time on upper planes | 10 to 25 % (more suggests camping) |

*Debrief questions for humans*
1. Point to where you spawned last. What did you see first?
2. Name the place where most fights happened.
3. Where did you feel unfairly hit?
4. Was any place impossible to reach or leave?
5. Did any area feel empty or pointless?

*Observation notes*
- Write down where people hesitate, look around, or run into walls.

**Rules:**
- Change one or two things per iteration, not everything at once.
- Keep the data from each version so changes can be compared.
- The owner's bot complaint ("sprint and stay active searching for fights") becomes a measurable target: the time-to-contact and cold-zone metrics.

## Failure checklist
- [ ] Playtest done by flying the editor camera.
- [ ] No written questions before the test.
- [ ] Only bots tested; human orientation never checked.
- [ ] Data not saved per version.
- [ ] Testing in the live place, which risks breaking the game.

## Sources (what was read)
- The Level Design Book, [Playtesting](https://book.leveldesignbook.com/process/blockout/playtesting): read the formats, the run procedure and telemetry.
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): the playtest question list.
- Vault: [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md), track F [Playtest protocol](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/21%20Playtest%20protocol.md).

## Evidence limits
- The targets are proposals. No SMASH heatmap tooling exists yet; it would need a debug script, which counts as scoped code work.

## Next exercise
Write a read-only position and damage logger spec (not code yet) and run it on the current Metropolis in a scratch copy, to get baseline numbers.

Related: [17 Layout process from parti to blockout](17%20Layout%20process%20from%20parti%20to%20blockout.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [57 Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md) · [INDEX](INDEX.md)
