---
title: "Reconciling genre knockdown with the G-only rule"
tags: [research, battlegrounds, genre, g-only, knockdown, combat-rules, smash]
date: 2026-10-25
---
# Reconciling genre knockdown with the G-only rule

**Purpose.** Show how SMASH can deliver the genre's "combo payoff" feeling without M1 or X/C/V knockdowns. Read this whenever a design reaches for ragdoll as the reward.

## The tension, in my words
In the genre, knockdown does four jobs at once:
1. **Payoff:** the visible proof you won the exchange.
2. **Combo glue:** a window to land the next move.
3. **Reset:** the push that ends pressure and restarts neutral.
4. **Spectacle:** physics bodies flying into walls, destruction.

SMASH's rule (only G may stun or knock down; X/C/V never knock down; grabs capped at 0.35 s; parry stun 0.35 s; M1 hitstun 0.3 s; Spider-Man X's carry-and-pin is a named exception whose launch is knockback, not knockdown) removes knockdown from everything but G. The task is to deliver jobs 1, 3 and 4 by other means and replace job 2 with something else.

## Substitutes for each job
| Job | Genre tool | SMASH substitute (no control denial beyond caps) |
|---|---|---|
| Payoff | Ragdoll | Strong hit reaction pose + short hitstop + push-back + wall-splat + coloured contact burst; a combo damage counter |
| Combo glue | Ragdoll window | Fast-startup abilities that link inside the 0.3 s hitstun; abilities that pull or slow (slows reduce speed but don't remove control); air pops kept under the 0.35 s cap (owner decision) |
| Reset | 4th-hit knockback into ragdoll | 4th-hit push-back (current), 1.1 s post-combo pause (current) |
| Spectacle | Physics bodies flying, wall combos | Knockback (not knockdown) into destructible walls, debris, finisher poses on KO, G cinematics as the true knockdown showcase |

## Making G the special thing
Because only G knocks down, G should feel like the moment the rules break. That supports SMASH's existing direction: every G is a full cinematic. G knockdowns need clean state rules ([20](20%20Ragdoll%20and%20knockdown%20state%20machine.md)) and an answerable startup ([32](32%20Awakening%20startup%20invulnerability%20and%20cinematics.md)).

## What not to do
- Don't sneak knockdowns in as "long stumbles", "stagger loops" or "air juggles" that take control longer than the caps. They are knockdowns in practice.
- Don't add a ragdoll cancel/evasive system that only exists to escape knockdowns SMASH doesn't have.

## Application to Smash Universe
- Use the table as the review question for every new ability: "Which job does this do, and with which substitute?"
- Ask the owner one clarifying question: are short vertical pops (under 0.35 s of restricted movement) acceptable for X/C/V, like grabs, or are they treated as knockdowns? The answer decides several proposals ([13](13%20M1%20finisher%20variants%20and%20vertical%20intent.md)).

## Failure checklist
- [ ] An X/C/V or M1 effect removes control for more than its cap.
- [ ] A "stagger" can be chained into another stagger.
- [ ] Payoff relies only on damage numbers, with weak reaction animation.
- [ ] G knockdowns lack wake-up protection.

## Sources
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (2026-10-12 G-only, 2026-10-17 caps, 2026-10-24 Spider-Man X exception, 2026-10-25 1.1 s pause)
- JJS Mechanics tab (ragdoll roles): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- Vault: [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md), [A 28 battlegrounds leads](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/28%20Battlegrounds-genre%20conventions%20as%20leads.md)

## Evidence limits
The job analysis is my synthesis; untested.

## Next exercise
Take one Common hero's kit and fill the four-job table for its M1 chain and each ability; any job left empty is the hero's design gap.

Related: [Track G index](INDEX.md) · [61 Adopt](61%20What%20Smash%20Universe%20should%20adopt.md) · [62 Avoid](62%20What%20Smash%20Universe%20should%20avoid.md) · [29 Combo length](29%20Combo%20length%20control.md)
