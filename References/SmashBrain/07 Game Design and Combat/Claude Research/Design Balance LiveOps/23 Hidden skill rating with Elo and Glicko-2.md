---
title: "Hidden skill rating with Elo and Glicko-2"
tags: [research, design, matchmaking, rating, statistics]
date: 2026-10-25
status: research-complete-implementation-false
---
# Hidden skill rating with Elo and Glicko-2

**Purpose.** Describe how a hidden skill number could feed SMASH's skill bands and matchmaking, before any public ranked mode exists.

## Mechanism
**Glicko-2** (Mark Glickman) gives every player three numbers:
- **rating r** (new players start at 1500 on the classic scale);
- **rating deviation RD** (uncertainty; new players start at 350). A 95% interval is roughly r ± 2 RD, so a 1850 player with RD 50 is very likely between 1750 and 1950;
- **volatility σ** (how erratic results are; a typical start is 0.06).
Games are grouped into rating periods (the paper suggests an average of 10-15 games per player per period works best). After each period, ratings move toward observed results, and RD shrinks for active players and grows for inactive ones (step 6 of the algorithm), so returning players re-calibrate faster. A system constant τ (reasonable range 0.3 to 1.2) limits how fast volatility changes.

Elo is the simpler ancestor: one number, fixed update size. Glicko's RD is what makes it better for players who play rarely or in bursts, which describes most Roblox players.

## Application to Smash Universe
FFA complicates rating because there are six results, not one. A common approximation: treat a six-player round as pairwise results (each player "beat" everyone placed below them and "lost" to everyone above), then apply the rating update with those pairs. Proposed use, hidden only:
- feed **skill bands** for balance reading ([19](19%20Skill%20bands%20before%20win%20rates.md));
- optionally a **matchmaking attribute** ([24](24%20Matchmaking%20signals%20and%20server%20scoring.md));
- tune **bot difficulty** to the human's band ([32](32%20Bot%20difficulty%20through%20tokens%20and%20accuracy.md)).
Exclude bots from humans' rating pairs, or rate bots as fixed opponents. Store r, RD and σ in the profile; never show them until a ranked mode is designed (public ranks change behaviour and invite smurfing).

## Failure checklist
- [ ] Ratings updated per round with a large step, so they swing wildly.
- [ ] Bots counted as rated opponents and inflate everyone.
- [ ] Rating shown publicly before ranked rules exist.
- [ ] New accounts start mid-ladder with low uncertainty.
- [ ] FFA placement treated as a single win or loss.

## Sources
- Mark Glickman, "Example of the Glicko-2 system" (PDF): http://www.glicko.net/glicko/glicko2.pdf. First pages and procedure read (initial values, RD interval, rating periods, τ range, inactivity step).
- Local: [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md), [Leaderboards](../../SMASH%20Systems/Leaderboards.md).

## Evidence limits
The pairwise FFA decomposition is a common practice but not from Glickman's paper; it has known biases (correlated pairs). No rating has been prototyped.

## Next exercise
Write a language-neutral pseudocode spec of the pairwise FFA update with RD floors and a test table of three example rounds, for a future implementation brief.

Related: [Track L index](INDEX.md) · [19 Skill bands](19%20Skill%20bands%20before%20win%20rates.md) · [24 Matchmaking](24%20Matchmaking%20signals%20and%20server%20scoring.md) · [34 Protecting new players](34%20Protecting%20new%20players%20in%20FFA%20lobbies.md)
