---
title: Roster switching and transferable combat language
date: 2026-10-24
tags: [smash, studio-methods, roster, learning, semantics]
type: applied-study
source_mode: primary-article-and-report-text
implementation: false
---

# Roster switching and transferable combat language

Professional context comes from [Capcom's 2023 Street Fighter 6 development account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) and [Riot's learning guide for 2XKO](https://2xko.riotgames.com/en-us/news/announcements/how-to-learn-2xko/). Their factual summaries appear once in [Sources](SOURCES.md). This study proposes a SMASH roster-learning method; it does not copy either game's control scheme or claim that accessibility choices guarantee commercial success.

A large roster has two competing needs. Players want a new hero to feel different, yet they need some prior learning to remain useful. The team should decide which information is universal and which belongs to a hero. Universal language might cover readiness, valid targets, danger warnings, rejected requests, and recognizable recovery. Hero-specific language might cover reach, mobility style, projectile behavior, or the way a powerful move commits. Do not make a universal concept visually different merely to increase character variety.

Build a transfer table with three columns: retained knowledge, deliberately changed expectation, and explicit teaching needed. Use actual released heroes separately from researched candidates. A character database is not proof that a character exists in the current 60-character release roster. For each proposed move, name what a player familiar with another hero would reasonably assume. Then determine whether that assumption is correct, safely wrong, or dangerously wrong. A dangerous mismatch deserves a visible cue, concise instruction, or a redesigned interaction.

For example, a player switching from Hulk to Iron Man might understand ability readiness and input commitment but misunderstand engagement distance. A close-range body motion and a long-range beam should not share a misleading contact cue just because both occupy an ability slot. Conversely, the fact that one uses a mechanical emitter and the other uses physical force does not justify opposite meanings for a cooldown border. Preserve the approved UI styling and input labels. The proposed learning layer should explain differing play patterns within that established system.

Create a three-minute comparison exercise on paper before implementing it. First ask the player to identify the intended range of one move without being told its damage. Next present a short encounter where the familiar habit fails in a recoverable way. Finally offer a chance to apply the new expectation immediately. These durations are a proposed authoring constraint, not a researched optimum. The useful observation is whether the player can explain the new relationship and choose an action, not whether they memorize a paragraph of lore.

Character understanding also requires separation between fantasy and mechanics. A superhero's fictional power does not automatically permit an unanswerable gameplay ability. Record a fantasy sentence, a playable strength, a designed limitation, and a recognizable presentation motif. A candidate such as Larfleeze can be studied without entering the live roster. Its production packet should say which lessons are hypothetical. Claude must not transform reference abundance into an undocumented roster change or assume that every canonical feat belongs in one moveset.

Failure signatures include players treating every slot as the same functional category when the game does not support that expectation; players failing to notice a new target restriction; and players choosing a hero only to discover its basic interaction is unavailable on their input device. Another failure is excessive uniformity: every hero approaches, stuns, launches, and retreats through identical timing with a different color. Diagnose whether confusion comes from inconsistent language or whether sameness comes from insufficient mechanical contrast. The remedies point in opposite directions.

Pass when a reviewer can identify at least one useful transferred skill and one meaningful new decision for each hero comparison. Fail if the only difference is damage or visual scale, or if the new hero silently invalidates essential interface meanings. Test explanations with players who know one hero but not the other; expert roster testers are useful for different questions. Record the sample honestly. An observation from two sessions is a lead for iteration, not proof that the entire audience understands the roster.

**Claude production prompt:** Compare these two confirmed roster heroes. Preserve shared interface meanings and identify deliberate differences in range, commitment, mobility, and target rules. Produce a transfer table and one short learning encounter. Mark candidate-only ideas. Do not erase character identity to simplify onboarding, and do not invent controls or live abilities that have not been inspected.

## Related

- [Decision drills](05%20Practice%20drills%20that%20teach%20diagnosis.md) converts the comparison into practice.
- [Hero trials](12%20Hero%20trials%20and%20fair%20exploration.md) lets players explore before commitment.
- [First-pass roster contracts](../../../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/01%20Roster%20opportunity%20and%20identity%20contracts.md) defines the larger identity brief.
- [Index](INDEX.md)
