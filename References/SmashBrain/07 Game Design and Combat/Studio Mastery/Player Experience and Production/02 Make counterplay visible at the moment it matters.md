---
title: "Make counterplay visible at the moment it matters"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Make counterplay visible at the moment it matters

## Primary anchor

Riot Scruffy’s [2021 counterplay discussion](https://www.leagueoflegends.com/en-gb/news/dev/quick-gameplay-thoughts-may-14/) distinguishes tactical responses from broader strategic weaknesses. It argues for understandable responses and warns that excessive counterplay can make a kit unreliable. The whole article was read. Its examples concern League, so the following arena-fighter procedure is an original adaptation rather than a copied balance prescription.

## Original production experiment

Write a response map for one move before judging its spectacle. For each meaningful phase, state what the opponent can perceive, what choice remains, what input or position enables that choice and what the cost of a wrong decision is. A response that exists only in source code is not useful counterplay if the player cannot recognize when to use it. Equally, making every phase trivially interruptible can destroy the attacker’s identity.

Use a hypothetical heavy ground attack. Before commitment, the defender might reposition. During a readable preparation, they may choose to evade or challenge according to the approved system. After a miss, recovery might create an opportunity. These are design possibilities to test, not assumed current SMASH mechanics. The response map must be derived from the actual move contract before implementation. Do not invent a universal parry or immunity just to fill a checklist.

Create three test conditions: a novice sees the move without instruction, the same player receives a short explanation, and an experienced player faces varied timing. If explanation dramatically changes success, distinguish a communication problem from a physically demanding response. If neither group can act despite recognizing the tell, examine available time, movement constraints and view conditions. If experts always neutralize the move with little risk, the response may be too strong or the attack too predictable.

Observe choices, not only wins. A defender who deliberately gives ground has exercised agency even if they did not counterattack. A player who survives by accidental movement has not necessarily learned the move. Ask what they noticed and expected, then compare that explanation with the recording. Avoid coaching during the trial unless the condition explicitly calls for instruction.

## SMASH application and constraints

The current 1.1-second post-M1 recovery is a project approval, not a number this research can freely rebalance. Treat it as an existing boundary to understand. Similarly, the Spider-Man haymaker has a scoped carry exception; general grab guidance does not erase it. A candidate review can reveal a problem and propose a separate change, but it cannot silently rewrite approved timing to make the test easier.

Build a matchup coverage table around common defensive capabilities rather than only favorite heroes. Include close-range and ranged opponents, different screen positions and multi-attacker pressure. A move may appear fair in a clean duel while becoming unreadable when another effect obscures its preparation. The goal is a reasonable opportunity to understand and respond, not identical outcomes in every matchup.

## Failure signatures and acceptance

Fail on a response requiring an unavailable ability, a tell hidden by the attacker’s own effects, or a recovery window whose visual pose suggests continued danger after the threat ended. Also fail on “counterplay” that amounts to never interacting with the character. Record the tradeoff when a signature strength intentionally demands preparation rather than a last-moment reaction.

Pass a bounded trial when observers can describe at least one intended response and the tested system lets them attempt it with a meaningful consequence. Do not certify balance from a few matches. The artifact should be a response map, test conditions, observed misunderstandings and next experiment.

**Prompt:** “Map this move’s perceivable phases and opponent choices. Preserve current project approvals. Test whether failures come from comprehension, execution demand or unavailable options. Show the attacker’s intended strength alongside the defender’s realistic response, and propose changes only where evidence identifies a defect.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Protect character identity with a small set of playable promises](03%20Protect%20character%20identity%20with%20a%20small%20set%20of%20playable%20promises.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md)
