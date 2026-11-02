---
title: Practice drills that teach diagnosis
date: 2026-10-24
tags: [smash, studio-methods, onboarding, practice, learning]
type: applied-study
source_mode: primary-article-text
implementation: false
---

# Practice drills that teach diagnosis

Read [Riot's How To Learn 2XKO](https://2xko.riotgames.com/en-us/news/announcements/how-to-learn-2xko/) for the professional learning context summarized in [Sources](SOURCES.md). The drills here are original proposals for SMASH. They are not tested lessons and do not imply that a tutorial completion badge proves combat understanding. The target is a player who repeats an action without recognizing why it succeeds or fails.

Name one decision before building a drill. Useful questions include whether to close distance, whether a missed attack leaves an opening, whether cover blocks a projectile, and whether an opponent is still committed. A drill called advanced combat is too broad to diagnose. A drill called recognize the end of this specific recovery can produce observable evidence. The learner should make a meaningful choice, see its consequence, and retry with a hypothesis. Repeating an input sequence on an immobile dummy measures something different.

Separate recognition, selection, and execution. A player may correctly notice a whiff but select an attack that cannot reach. Another may choose the right response but press it before the character can act. A third may execute perfectly while following a memorized cue that never occurs in real matches. Record these as distinct outcomes. The practice response should explain the relevant relationship rather than assign a vague failure score. Do not show a timing warning when the real problem was distance.

For a hypothetical punch-punish lesson, start with one opponent action and one valid response. Show the starting distance clearly. Once the learner can identify the opening, vary the distance while keeping the opponent's animation the same. Finally mix a safe feint or a different ending so the learner must choose whether to act. Each stage changes one demand. This progression is a proposed teaching design, not an assertion about established SMASH mechanics. Use the actual inspected move before turning it into a live lesson.

Design the feedback around what the player could know. A simple statement such as the response began outside its useful range can be accompanied by a small replay comparison or a practice-only spacing marker. Avoid flooding the player with internal state names, server timestamps, and unexplained frame counts. An optional advanced panel can expose those details for interested players. The approved combat UI remains intact; a training overlay should be scoped to training and should not quietly redesign Theme089 or enlarge protected ability labels.

Transfer is the critical gate. After the drill, remove the instructional marker and offer a short ordinary encounter with the same decision in a different location. Ask the player what they were watching for before offering a hint. Observe whether the lesson changes their behavior, not merely whether they can repeat its wording. If transfer fails, revise the cue or exercise. Do not automatically add more text. The original task may have trained attention to a flashing tutorial arrow rather than to the opponent's body and recovery.

Practice also needs a respectful exit. Let the learner retry, change hero, inspect the relevant move, or return to ordinary play without losing unrelated progress. Do not lock essential defensive knowledge behind a long checklist. Offer optional depth for players who enjoy deliberate practice. A complete novice and an experienced fighter player may need different starting explanations, but both need honest rules. Any simplified input proposal must be reviewed for equal action semantics and compatibility with the game's current input contract.

Failure signatures include perfect tutorial performance followed by no match transfer, repeated wrong-range choices, success only when timing is highlighted, and players skipping explanations because the drill resets too slowly. The review passes when a learner can state a useful rule, demonstrate it without the teaching aid, and recognize at least one exception. It fails when a lesson rewards memorized button presses while claiming to teach judgment. Small participant numbers remain qualitative evidence; do not invent learning gains or percentages.

**Claude production prompt:** Design one diagnosis-focused drill for this inspected move. Split recognition, action choice, and execution. Specify the minimum feedback for each failure and a transfer encounter without tutorial aids. Preserve current controls and movement. Give the evidence needed before calling the lesson effective, and mark all proposed outcomes untested until observed.

## Related

- [Roster transfer](04%20Roster%20switching%20and%20transferable%20combat%20language.md) identifies what must be learned.
- [Loss review](06%20Loss%20review%20and%20respectful%20retry.md) routes confusion into a relevant drill.
- [Scenario coverage](13%20Playtest%20coverage%20and%20risk%20selection.md) selects meaningful test situations.
- [Index](INDEX.md)
