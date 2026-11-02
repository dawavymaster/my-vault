---
title: "Bot difficulty through tokens and accuracy"
tags: [research, design, ai, bots, difficulty]
date: 2026-10-25
status: research-complete-implementation-false
---
# Bot difficulty through tokens and accuracy

**Purpose.** Tune SMASH arena bots so they feel active and believable (owner: sprint, hunt fights, sometimes parry) while keeping damage spikes fair, especially for new players.

## Mechanism
Sergio Ocio Barriales (Game AI Pro 3, ch. 33) on difficulty in multi-enemy combat:
- Simply lowering AI damage needs heavy tuning and still allows several enemies to hit at once (the "one-hit-kill syndrome").
- **Token systems**: only an AI holding a token may perform the gated action. With one token, only one enemy shoots at a time. Pure turn-taking looks fake when an enemy in a perfect spot waits.
- **Dynamic accuracy control**: AIs may attack freely, but only token holders can actually *hit*; others miss believably. A global timer sets the delay between allowed hits, computed as a base delay multiplied by rule multipliers. Example rules: closer distance shortens the delay (halved under 5 m, unchanged beyond 15 m); a crouching or covered player doubles it; a player facing away doubles it (more forgiving); a player running away gets more delay than one charging in.
- Deliberate misses must look intentional (near-misses, hitting cover), not like broken aim.

## Application to Smash Universe
[Arena AI](../../SMASH%20Systems/Arena%20AI.md) bots already have five personalities with aggression, reaction delay and aim error, anti-dogpile scoring, and imperfect reactions. Adapting the token idea to melee FFA:
- **Hit tokens per human target**: at most one bot may land damage on a given human in a short window (for example 0.6 s); other bots nearby attack but whiff, feint or reposition. Prevents two bots chaining a new player.
- **Delay multipliers** suited to SMASH:
  - human is a new player (band 0-1 days or few rounds): x1.5;
  - human just respawned (within spawn protection plus 3 s): x2;
  - human is the round leader: x0.8 (bots pressure leaders, a mild comeback effect);
  - human is mid-combo on another target: x1 (do not punish engagement too hard).
- **Parry timing**: express the owner's "sometimes parries" as a parry probability that scales with bot personality and the human's band, plus a reaction delay of at least 0.2 s so it reads as a read, not a reflex.
- Bots never take hit tokens from each other in bot-only rounds, so spectating stays lively.

## Failure checklist
- [ ] Two or more bots damage the same new player within a second.
- [ ] Bots stand idle "waiting their turn" in obvious positions.
- [ ] Bot parries happen on the first frame of every attack.
- [ ] Difficulty changes are visible as sudden stat jumps.
- [ ] Bots exempt from the same caps and failsafes as players.

## Sources
- Sergio Ocio Barriales, "Using Your Combat AI Accuracy to Balance Difficulty", Game AI Pro 3, ch. 33 (free chapter PDF): http://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter33_Using_Your_Combat_AI_Accuracy_to_Balance_Difficulty.pdf. Sections 33.1-33.4 read.
- Local: [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Training AI](../../SMASH%20Systems/Training%20AI.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (arena AI pace), [Bot participation as a player contract](../../Development%20Studies/Game%20design/Bot%20participation%20as%20a%20player%20contract.md).

## Evidence limits
The chapter targets cover shooters; translation to melee FFA and every multiplier value here are proposals. The chapter's own copyright terms forbid redistributing the PDF, so it is linked, not copied.

## Next exercise
Write the hit-token rules as a spec for the bot brain (window, multipliers, which actions count as "landing damage"), for a future authorised implementation with a two-client test.

Related: [Track L index](INDEX.md) · [33 Rubber-banding](33%20Rubber-banding%20and%20adaptive%20difficulty.md) · [34 Protecting new players](34%20Protecting%20new%20players%20in%20FFA%20lobbies.md) · [04 Yomi layers](04%20Yomi%20layers%20and%20counters%20for%20every%20threat.md)
