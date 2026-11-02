---
title: "Perceived power versus measured power"
tags: [research, design, balance, perception, feedback]
date: 2026-10-25
status: research-complete-implementation-false
---
# Perceived power versus measured power

**Purpose.** Handle the gap between how strong a hero feels and how strong it measures, because players' complaints follow feeling, and feeling also matters for fun.

## Mechanism
Several studios describe the same gap:
- **Sirlin's Tafari (Kongai)** looked overpowering to new testers for a year while experts kept rating him middle tier. Making something feel stronger than it is can be a success, but feedback about it must be read carefully. He also reports Pardo's advice not to "balance the fun out": tools should feel powerful while being fair.
- **Overwatch Director's Take**: balance is not only win rate. The team weighs pick rate, skill tier, region, platform and how frustrating a hero feels; one tank with a higher win rate drew fewer complaints than another with a lower rate because the second felt less fair to play against.
- **Heroes of the Storm devs** (reported by Blizzard Watch): a hero can feel overpowered on Reddit while winning less than expected, so pure number tuning is not enough.
- **Ed Boon (Mortal Kombat)**, via EventHubs: when someone does well with a character, the first reaction is "overpowered"; let the metagame settle before reacting.

## Application to Smash Universe
Frustration sources specific to SMASH:
- Losing control: grabs, pulls, stuns. Already capped (0.35 s, 0.3 s) and G-only knockdown.
- Unreadable hits: big VFX hiding the hitbox, off-screen projectiles. Owner rules already push readable, non-blocking effects.
- Speedsters' afterimages making position unclear.
- Cinematic downtime as a victim.

Process:
1. Keep two columns per hero: **measured** (placement, KO share) and **felt** (complaint count, tier poll, post-round "who felt unfair?" vote).
2. If felt is high and measured is normal, fix *readability or control loss*, not damage.
3. If measured is high and felt is low, nerf numbers quietly; players may not notice.
4. Wait at least a week after a new hero or patch before acting on feel alone (Boon's settle rule), except for bugs.

## Failure checklist
- [ ] A complained-about hero is nerfed in damage when the real issue is an unreadable effect.
- [ ] Patches react to the first weekend of a new hero.
- [ ] A strong but unexciting hero is left alone because nobody complains, and quietly tops results.
- [ ] Feedback channels only capture the loudest players.
- [ ] VFX "improvements" make a fair move feel unfair.

## Sources
- Sirlin, Part 3: Fairness (Tafari illusion; Pardo on not balancing the fun out): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness. Read in full.
- Overwatch, Director's Take on tanks and balance: https://overwatch.blizzard.com/en-us/news/24107495 (read via summary).
- Blizzard Watch, Heroes of the Storm devs on balance: https://blizzardwatch.com/2018/05/16/heroes-storm-devs-explain-make-balance-changes (read via summary).
- EventHubs, Ed Boon on balance perception: https://eventhubs.com/news/2018/sep/12/somebody-will-play-and-will-do-really-well-character-and-first-thing-everyone-says-ah-overpowered-ed-boon-talks-balance-and-more (news report; lead).

## Evidence limits
The studio sources were read through summaries of the pages, not line by line. The post-round "felt unfair" vote is a proposal.

## Next exercise
Design a one-tap post-round question ("Which hero felt unfair this round?" with the five heroes you met) and decide where its counts would be logged.

Related: [Track L index](INDEX.md) · [09 Tier lists](09%20Why%20tier%20lists%20form%20and%20how%20to%20manage%20them.md) · [68 Feedback into decisions](68%20Turning%20player%20feedback%20into%20decisions.md) · [Separate a correct hit from an understandable hit](../../Studio%20Mastery/Player%20Experience%20and%20Production/01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md)
