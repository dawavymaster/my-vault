---
title: "Separate a correct hit from an understandable hit"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Separate a correct hit from an understandable hit

## Primary anchor

Kevin Lee’s [2020 VALORANT hit-registration article](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/) separates incorrect outcomes from misleading presentation. It describes how delayed confirmation and moving targets can make a valid result appear wrong. The article body was read; its embedded clips were not viewed. This historical explanation is not evidence that Roblox uses the same implementation.

## Original production experiment

A player saying “that punch missed but damaged me” has supplied a valuable symptom, not a completed diagnosis. There are at least four possibilities: the accepted contact was incorrect; the contact was correct but the visible limb was elsewhere; the effect implied a contact that never occurred; or the player misunderstood which attack caused the result. The repair depends on which explanation survives inspection. Increasing hitbox size or adding a brighter impact can worsen the actual problem.

Build a hypothetical test packet around one arena exchange. Record attacker and defender views, the current source revision, input sequence and a small event timeline containing request, accepted action, contact decision, result and presentation event. Do not assume all clocks share an origin. If the recording cannot align them reliably, label that limitation instead of assigning frame-perfect causality. Use native evidence for the actual game; a web trace cannot resolve a Roblox contact dispute.

Run the review in two passes. In the first, observers see normal-speed footage without logs and explain what they believe happened. Ask concrete questions: who initiated, what connected, which direction was dangerous and when could the defender act again? In the second, compare those accounts with the authoritative result and the authored motion. This separates comprehension from implementation. An explanation that only becomes clear after reading a debug log is insufficient presentation for a normal player.

For SMASH, use a proposed Spider-Man haymaker review without editing the move. The current owner correction demands a high jump and spin into the punch, with whole-body coil and unwind. A low lunge is a reference-fidelity failure even if its contact code works. Conversely, a visually faithful spin does not prove the accepted target or control duration is correct. Retain the move-specific carry exception and latest approved combat values rather than applying an older blanket rule.

## Competing repairs and failure signatures

If the motion fails to show the attack’s actual path, revise the choreography or presentation alignment. If a confirmation effect appears on the wrong spatial relationship, examine event attachment and timing. If the server accepts a target outside the intended contract, investigate the contact decision. These are proposals to discriminate among causes, not instructions to change a live system blindly.

Watch for effects that persist long enough to overlap a later miss, identical feedback for blocked and damaging contacts, camera cuts that conceal the relevant separation, and multiple attackers whose cues are indistinguishable. Also inspect the no-hit case. A player should not hear or see a success cue simply because an animation reached its impact pose. A beautiful miss must still communicate that it missed.

## Acceptance and Claude prompt

Pass the presentation review when observers can identify the outcome and intended response from the delivered experience under the tested conditions. Pass correctness separately when the accepted outcomes match the current contract. A small study supports a bounded conclusion, not a universal percentage of clarity. Report participant experience and ambiguous cases instead of inventing representative player data.

**Prompt:** “Investigate this contact complaint without assuming whether it is logic or presentation. Build competing explanations, inspect both player views and the current event contract, and run a normal-speed comprehension review before revealing debug evidence. Propose the smallest repair supported by the comparison. Report correctness, readability, reference fidelity and untested conditions separately.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Protect character identity with a small set of playable promises](03%20Protect%20character%20identity%20with%20a%20small%20set%20of%20playable%20promises.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)
