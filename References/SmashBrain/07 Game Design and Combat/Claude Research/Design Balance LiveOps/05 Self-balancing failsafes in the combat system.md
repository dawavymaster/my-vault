---
title: "Self-balancing failsafes in the combat system"
tags: [research, design, balance, combo, failsafe]
date: 2026-10-25
status: research-complete-implementation-false
---
# Self-balancing failsafes in the combat system

**Purpose.** Prefer global rules that cap abuse for every hero at once over chasing each broken combo hero by hero. With 60 to 140 heroes this is the only approach that scales.

## Mechanism
Sirlin credits Guilty Gear's survival as a wildly diverse roster to failsafes that work without the designers knowing the exact exploit:
- **Guard meter**: hitstun shrinks as a combo continues.
- **Progressive gravity**: juggled characters fall faster with each hit.
- **Push-away blocking**: the defender can force space.
- **Burst**: an escape available about once per round.

Cousins elsewhere:
- **Damage scaling** reduces each later hit in a combo down to a floor (Infil glossary).
- **Stale moves** in Smash Bros. weaken an attack each time it lands repeatedly, recovering as other moves are used, to push players across the whole moveset (SmashWiki).

Their value is protection against problems nobody has found yet.

## Application to Smash Universe
SMASH already has several failsafes. Name them so nobody removes them while tuning one hero:
- 1.1 s pause after a full M1 string (owner 2026-10-25).
- No endless lock when attackers alternate (owner 2026-10-17).
- Pull/grab freeze cap 0.35 s; parry stun 0.35 s; M1 hitstun 0.3 s.
- Only G knocks down or stuns for long (owner 2026-10-12).
- 2.5 s spawn protection ([Match flow](../../SMASH%20Systems/Match%20flow.md)).

Candidate additions, proposals only:
1. **Per-victim stun budget**: the total stun a target can receive inside a rolling 2 s window, shared across all attackers. Solves FFA dogpiles without touching kits.
2. **Combo damage scaling** after the 4th consecutive hit from any source, with a floor around 50%.
3. **Light ability staling**: the same ability landing on the same target within a few seconds deals slightly less, so ability spam is not optimal.
4. **Escape after a damage burst**: a short push-away after a large run of unanswered damage (a Burst analogue). It must stay a push, never a knockdown, to respect G-only knockdown.

Each changes feel, so each needs an owner decision.

## Failure checklist
- [ ] A hero-specific fix is written for something a global cap already covers.
- [ ] A failsafe is invisible, so players think damage is random (show scaling through smaller hit numbers or a lower hit-sound pitch).
- [ ] Failsafes stack so hard that combos feel weak for everyone.
- [ ] A cinematic or grab bypasses the shared stun budget.
- [ ] Bots are exempt from failsafes.

## Sources
- Sirlin, Part 3: Fairness (self-balancing forces, Guilty Gear): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness. Read in full.
- SmashWiki, Stale Moves: https://www.ssbwiki.com/Stale-move_negation (overview and purpose read).
- Infil glossary, Damage Scaling and Burst: https://glossary.infil.net/
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Match flow](../../SMASH%20Systems/Match%20flow.md).

## Evidence limits
The four proposals are original. None has been prototyped or played. Smash's exact staling numbers differ by game and were not copied.

## Next exercise
Write the per-victim stun budget as a one-page spec (window, cap, which sources count, what the UI shows) for owner review.

Related: [Track L index](INDEX.md) · [14 Combo length](14%20Combo%20length%20hitstun%20and%20escape%20in%20FFA.md) · [07 FFA local vs global](07%20Local%20versus%20global%20balance%20in%20FFA.md) · [Track A 25 Combo strings](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md)
