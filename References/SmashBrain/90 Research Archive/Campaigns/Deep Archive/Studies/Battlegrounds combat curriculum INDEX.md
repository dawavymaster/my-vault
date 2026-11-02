---
title: "Battlegrounds combat curriculum"
tags: [research, deep-archive, battlegrounds, curriculum, roblox]
date: 2026-10-14
status: research-only
implementation: false
---
# Battlegrounds combat curriculum

SMASH is a character arena fighter. This lane concentrates on the repeated exchange between players: movement, attack commitment, defense, readable contact, escape, and recovery. Its purpose is to connect cinematic ambition to the ordinary combat that players repeat. A reference collection is useful only if it helps answer a concrete design or production question.

## Four connected studies

| Study | Body words |
| --- | ---: |
| [BG01 — Responsive combat as a conversation between two players](BG01%20Responsive%20combat%20as%20a%20conversation%20between%20two%20players.md) | 1,283 |
| [BG02 — Ability readability and camera feedback in a crowded arena](BG02%20Ability%20readability%20and%20camera%20feedback%20in%20a%20crowded%20arena.md) | 1,342 |
| [BG03 — Destructible arenas and fair multiplayer presentation](BG03%20Destructible%20arenas%20and%20fair%20multiplayer%20presentation.md) | 1,424 |
| [BG04 — Teaching skill and measuring battlegrounds game feel](BG04%20Teaching%20skill%20and%20measuring%20battlegrounds%20game%20feel.md) | 1,526 |

The four studies contain 5,575 body words, excluding frontmatter, headings, Related links, and URL targets; link labels are retained. They are original analytical proposals supported by narrow source checks. No gameplay test, game balance result, code integration, or completed animation improvement is claimed.

Read BG01 first to define the exchange, then BG02 to decide how that exchange communicates. BG03 examines whether players can agree on its outcomes under multiplayer conditions. BG04 asks whether a new player can learn the exchange and whether repeated play remains satisfying. This order prevents camera effects, networking work, and interface work from pursuing unrelated definitions of success.

## Ten new video candidates

The [machine-readable video queue](../Records/battlegrounds_media_candidates.json) contains ten distinct videos totaling 70 minutes 34 seconds. Every title, channel, upload date, duration, description, and available chapter list was checked with public metadata. None overlaps the 180 earlier archive IDs used for deduplication. Full footage was not reviewed in this lane. Root-managed download and visual study records may establish additional evidence later; a download alone does not upgrade the review level.

The first six candidates are compact creator showcases: four Tze productions, a KJ update trailer published by theholygrail75, and a RIVALS Ranked trailer published by Nosniy. Tze's January 2024 JJS clip is explicitly prerelease. His Temari parry example points to Rogue Demon, and his Sandevistan showcase is a separate Cyberpunk-inspired prototype. Neither establishes the corresponding mechanic in JJS. The KJ video's title labels it official; exact production roles beyond its publishing channel were not independently confirmed. The RIVALS description credits Bluay for animation and CampyFire for sound.

Two JJS player guides offer firsthand tactical teaching rather than developer documentation. Selected auto-caption windows were read for Bad's movement and faking guide. Paraxa's chapter metadata was read, but caption retrieval returned a rate limit. Neither guide has been validated against the current live game. Their value is in identifying questions worth studying about defensive choices, expectation, and movement branches.

The remaining two videos are deliberately marked critical technical reviews. Ludius introduces spatial queries but selected captions show client-supplied target and damage entering server damage logic. VuukStudios demonstrates a beginner combat assembly while using deprecated BodyVelocity and imprecise replacement advice. These should not be treated as production-ready systems. The curriculum uses them to practice comparing tutorial code against current official documentation. No package, model, or script from these creators was imported.

The [root-reviewed showcase observations](Battlegrounds%20showcase%20visual%20observations.md) add a separately documented sampled visual review of the six short clips. Their review scope is recorded there; the original candidate records preserve their earlier discovery-only scope.

## Evidence ladder

A verified game description establishes what its publisher says, not exact timings or current balance. Video metadata establishes provenance and likely subject matter, not what every frame contains. Selected captions establish what the speaker explains in the inspected windows, subject to transcription errors. A contact sheet establishes what appears in sampled frames, not continuous motion or full sound design. Live controlled play and instrumentation are needed to evaluate responsiveness and fairness. Keep those evidence levels separate in future notes.

The [caption evidence directory](../Records/battleground_caption_evidence) retains public caption records and the selected windows used here. The note prose paraphrases only small relevant portions; transcripts are not substituted for original analysis. The [study manifest](../Records/battleground_study_manifest.json) records source URLs and word counts. The [validation record](../Records/battleground_curriculum_validation.json) checks local links, manifest counts, and duplicate text runs.

## Suggested small production assignment

After implementation is separately authorized, choose one existing hero and a small arena. Define one neutral attack, one approach, one defense, and one escape. Prepare attacker and defender recordings plus an accepted-event log. Ask players to explain why each exchange succeeded or failed. Improve the most frequent misunderstanding before adding more moves. This is a proposed assignment, not a test already conducted.

Use the videos to answer specific questions: Can the source and direction of a large attack remain visible? Does the victim's pose explain the contact? Does the camera return to a useful orientation? Is a defensive response visible to both participants? Does destruction change navigable space consistently? A visually impressive reference that cannot answer the selected question may remain inspiration, but should not dictate the implementation.

Preserve the project's approved locomotion baseline and the recorded reversion of the unwanted animation experiment. Research notes are not permission to reintroduce it. The archive adds knowledge and review material; it makes no claim that new code has been installed or that the live game has been improved.

## UI production companion

[Combat UI production and Figma handoff](Combat%20UI%20production%20and%20Figma%20handoff.md) connects four official Figma videos to the approved Inked Steel and Theme089 rules. It adds a proposed ability-card component and handoff exercise, with exact evidence limits and a separate video queue.

## Related

[Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [Battleground video queue](../Records/battlegrounds_media_candidates.json) · [Study manifest](../Records/battleground_study_manifest.json)
