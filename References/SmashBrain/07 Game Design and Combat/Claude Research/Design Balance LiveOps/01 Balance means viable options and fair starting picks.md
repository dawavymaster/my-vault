---
title: "Balance means viable options and fair starting picks"
tags: [research, design, balance, fighting-game, roster]
date: 2026-10-25
status: research-complete-implementation-false
---
# Balance means viable options and fair starting picks

**Purpose.** Give every later balance note one shared definition, so a "make it balanced" request turns into checks someone can run rather than taste.

## Mechanism
Sirlin splits balance into two separate tests:
- **Viable options during play.** At every level of play, more than one action should be worth taking. A single dominant move that beats everything, with no counter, shrinks the game even if the roster is large. A thousand options that all do the same thing still count as one option.
- **Fairness of locked-in starting choices.** Anything chosen before the match starts and impossible to change (a fighting-game character) must give equally skilled players a roughly equal chance. Things picked up during play (an FPS weapon spawn) do not need to be equal to each other; they only need to be worth choosing in some situation.

He places games on a spectrum from symmetric (chess) to asymmetric (Guilty Gear). The more asymmetric the starting choices, and the more of them there are, the more work fairness takes. Depth is related but separate: choices should depend on what the opponent is doing, so the game is not a solitary optimisation puzzle.

## Application to Smash Universe
SMASH sits at the far asymmetric end: about 60 released heroes ([Public release](../../SMASH%20Systems/Public%20release.md)) and around 140 in the full roster, each with M1, X/C/V, Q and G, chosen before the round and locked for it. Both tests apply:
- *Viable options*: inside one hero, M1 string, block, parry, Q dash and each X/C/V must all have a moment where they are the right call. If one ability is correct at every range, that hero's play degenerates into spamming it, however good it looks.
- *Fairness*: in six-slot FFA, a hero is "fair" if its average placement and KO share stay inside a band across skill levels (see [18](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md)). [Arena AI](../../SMASH%20Systems/Arena%20AI.md) bots play the same kits, so a hero the bots win with every round is an early warning.
- Rarity colours (Common to Mythical) are a **collection** layer. They must not become a power layer, or fairness fails by design; see [29](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md).
- Current control rules (G-only knockdown, 0.3 s M1 hitstun, 0.35 s parry and grab caps, 1.1 s post-combo pause, from [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)) are global failsafes that protect both tests. Keep them when tuning heroes.

## Failure checklist
- [ ] One move makes up most of a hero's hits (custom-event share above about 60%, see [22](22%20Balance%20telemetry%20with%20AnalyticsService.md)).
- [ ] A move nobody uses after the first week (chaff).
- [ ] Balance talk is about "feel" only, with no per-hero placement data.
- [ ] Locked-in choices are treated like in-round pickups ("some heroes are just weak").
- [ ] Rarity or price predicts results.
- [ ] A fix removes options rather than adding counters.

## Sources
- Sirlin, *Balancing Multiplayer Games* Part 1 (definitions, symmetric/asymmetric spectrum): https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions and Part 2 (viable options, dominant moves): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options. Both read in full.
- Ian Schreiber, *Game Balance Concepts* Level 1: https://gamebalanceconcepts.wordpress.com/2010/07/07/level-1-intro-to-game-balance/ (downloaded; framing only).
- Local: [Public release](../../SMASH%20Systems/Public%20release.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
The definitions come from one experienced designer of 1v1 games. Six-player FFA adds third-party effects Sirlin does not cover; [07](07%20Local%20versus%20global%20balance%20in%20FFA.md) handles that. No SMASH data has been measured.

## Next exercise
Take three released heroes (one Common, one Legendary, one Mythical). For each move write one sentence saying when it is the right choice. Any move without a sentence is a viable-options defect to raise with the owner.

Related: [Track L index](INDEX.md) · [02 Frame advantage](02%20Frame%20advantage%20as%20a%20design%20lever.md) · [09 Tier lists](09%20Why%20tier%20lists%20form%20and%20how%20to%20manage%20them.md) · [Skill depth without control denial](../../Development%20Studies/Game%20design/Skill%20depth%20without%20control%20denial.md)
