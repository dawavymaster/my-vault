---
title: "Responsive combat as a conversation between two players"
tags: [research, deep-archive, battlegrounds, combat-design, roblox]
date: 2026-10-14
status: research-proposal
implementation: false
---
# Responsive combat as a conversation between two players

## Evidence boundary and the genre contract

SMASH is being researched as a character arena fighter. Its central product is the exchange between two people: approach, threaten, defend, connect, escape, and reassess. A beautiful ultimate contributes to that product, but it cannot substitute for a legible ordinary punch. This note proposes a way to judge the complete exchange before allocating effort to individual animation polish. Nothing here changes existing combat or authorizes the return of reverted animation work.

For SMASH proposals, only G abilities may stun or knock down. Ordinary visual flinches must remain cosmetic and preserve the defender's controls; they must not create microstun, forced recovery, or a compulsory reaction chain. Source games may use different rules, which remain comparisons rather than permission to copy them. Existing approved knockback and slowdown are outside this edit: this note neither removes them nor expands their behavior.

The official [Jujutsu Shenanigans description](https://www.roblox.com/games/9391468976/Jujutsu-Shenanigans) lists melee combos, four skills, dash with a stun escape use, block, special, sprint, and awakening. [The Strongest Battlegrounds description](https://www.roblox.com/games/10449761463/The-Strongest-Battlegrounds) lists punch, dash, block, run, ultimate mode, and an evasive action while ragdolled. These are verified descriptions read for this research, not measurements of current timings or invulnerability. Their shared verbs establish a useful genre comparison. They do not establish that SMASH should copy either game's rules, move counts, or exact control bindings.

## Write the interaction before the animation

For each proposed move, describe one complete situation in plain language. For example: the attacker commits to a short advancing palm strike; the defender can retreat before commitment, guard the contact from the front, or punish the missed recovery. Then list what the attacker gains if it connects and what the defender gains if it fails. This immediately exposes a common design failure: an ability has a glamorous success sequence but no defined losing case. An attack that always closes distance, rotates toward its target, breaks guard, and cancels its own recovery leaves little space for the other player to participate.

Treat start-up, active threat, and recovery as distinct promises. Start-up tells an opponent what might happen. The active interval determines when the threat can actually connect. Recovery reveals what commitment remains after the hit or miss. These concepts can be implemented in many ways; this is a proposed vocabulary, not a claim about the current scripts. An animator should know which pose conveys each promise. A designer should know which actions remain available in each interval. A programmer should know what authoritative event changes state. When these three people describe different boundaries, apparent animation bugs can actually be rule disagreements.

Responsiveness does not require eliminating anticipation. A short preparatory shoulder motion can begin immediately while the important strike remains punishable. The feeling of responsiveness comes partly from acknowledging the input, partly from predictable commitment, and partly from movement obeying intent. Reducing every preparatory interval to zero can make an attack feel less connected to the hand that initiated it because the body no longer shows how force was generated. The correct question is whether the first visible response arrives promptly and whether its meaning remains consistent.

## Buffering should preserve intent without inventing it

Propose a small, explicit input buffer only where consecutive actions need it. Record the requested action, the valid context, and an expiry policy. A punch pressed near the end of a punch may request a continuation; a dash pressed during an uninterruptible ultimate should not silently launch several seconds later. Context matters more than a universal duration. The same button can reasonably have different acceptance rules while standing, airborne, stunned, or in a menu, but those differences need a visible explanation when they affect control.

Separate holding a button from repeatedly pressing it. If automatic combo continuation is supported, decide whether holding attack is intended behavior, an accessibility option, or a source of accidental commitment. Avoid teaching one behavior in practice mode and another in multiplayer. Test a deliberate single press, a held press, a rapid double press, and a press released during a frame hitch. The outcome should reflect the declared rules rather than incidental callback frequency. These are proposed tests; none has been run on SMASH during this research.

## Dashes, guard, and parries need different jobs

A forward dash can create approach commitment, a side dash can change angle, and a retreat can preserve distance. Their animations may share production assets, but their strategic costs should be considered separately. If every dash grants the same safety while closing any distance, movement can erase the range differences that make characters distinctive. Conversely, turning every dash into a long locked animation can make the fighter feel sluggish. A useful prototype varies steering, interruption, travel, and recovery one at a time while keeping attack rules fixed.

Guard should answer an identifiable class of threat. Define whether facing matters, whether walking while guarding changes protection, what happens against aerial attacks, and whether guard can be raised during recovery. Do not use a shield particle as the only evidence that guarding worked. The defender needs a stable pose and clear confirmation; the attacker needs a distinct blocked response. If a parry is added, specify why it exists alongside guard. A stricter timing requirement should buy a meaningful outcome and expose a meaningful failure. A tiny invisible timing window that works only on one network condition is not a useful demonstration of mastery.

The selected auto-captions of [Bad's JJS guide](https://www.youtube.com/watch?v=jAbDiZBLatA), at 69–228 and 338–440 seconds, discuss combining rolls with directional dashes and using directional feints. This is a firsthand player's explanation, not independent verification of the current game. Its research value is the emphasis on prediction and changing an opponent's expectation. For SMASH, the transferable question is whether movement provides understandable choices. The proposal is not to reproduce that particular roll interaction.

## Combos should communicate where decisions occur

When comparing other fighters, distinguish a guaranteed hitstun continuation from a reset that the defender can answer. That distinction helps interpret their footage; it does not authorize ordinary hitstun in SMASH. Here, ordinary attack sequences must preserve defender control, while any proposed stun or knockdown belongs only to G. The attacker should still distinguish a confirmed hit from a blocked opener instead of following a blind input sequence. Give meaningful boundaries an animation, sound, spacing, or interface cue, then test whether a new player can identify them without reading a frame chart.

Avoid evaluating sequence quality only through maximum damage. Measure whether each person retains meaningful decisions, whether a missed starter can be punished, and whether follow-ups reward positioning or prediction. Other games' escape resources can be studied for how they create choices, but those examples do not propose adding ordinary stun, ragdoll, or a new escape resource to SMASH. Large roster differences make this especially important: a slow bruiser and a speedster should not require identical rhythms, but ordinary hits must not erase the other's ability to act.

## A compact prototype and review packet

Start with two placeholder fighters, one neutral attack, one advancing attack, one guard, and one dash. Use the same arena, camera distance, and input method for each test. Add one mechanic only when the existing exchange is understandable. Ask each player to describe why the last exchange was won or lost. A correct account is stronger evidence of clarity than a vague statement that combat felt exciting. Record cases where the players disagree with each other or with the event log.

The proposed review packet should contain attacker and defender recordings, accepted input times, action transitions, contact outcomes, and short written explanations from both players. Review failed actions as carefully as successful ones. A polished hit cannot compensate for a confusing whiff, a guard that appears late, or an escape that is consumed without visible movement. The next implementation decision should address the most frequent disagreement in that packet. This keeps production focused on actual combat quality rather than accumulating additional moves before the basic exchange is dependable.

## Related

[Battlegrounds study curriculum](Battlegrounds%20combat%20curriculum%20INDEX.md) · [Video candidates and review scopes](../Records/battlegrounds_media_candidates.json) · [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md)

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Anticipation within responsive combat](../../../../14%20Studio%20Production/Knowledge/Concepts/Anticipation%20within%20responsive%20combat.md) — How can an attack feel immediate and still show preparation?
- [Startup threat and recovery as promises](../../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md) — What can each player do when a move succeeds or fails?
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md) — Which event is allowed to say that a hit happened?
- [Project constraints and evidence freshness](../../../../14%20Studio%20Production/Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md) — Which note governs the next production decision?
<!-- /knowledge:concepts -->
