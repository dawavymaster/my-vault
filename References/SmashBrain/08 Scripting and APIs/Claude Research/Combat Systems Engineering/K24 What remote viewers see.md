---
title: K24 What remote viewers see
tags: [research, combat, networking, interpolation]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K24 What remote viewers see

**Purpose:** explain why the attacker, the victim and a bystander each see a different fight, and the "attacker's advantage" that follows. Needed to judge any hit complaint fairly.

## Mechanism

Each client shows its own character in the present (it owns and simulates it) and shows other characters slightly in the past, smoothly moving between received updates. Gambetta calls this entity interpolation: real positions only, about one update interval behind; the price is that every player sees a slightly different world, and aiming at a moving target means aiming at where it was. Dead reckoning (extrapolating forward) is the alternative, but it fails for characters that change direction instantly, as brawler fighters do.

Riot's peeker's advantage analysis applies directly: whoever starts an action is seen by the other side only after a trip through the server plus buffering on both ends. In a brawler that means the **attacker** sees the victim late (so needs rewind to hit what they saw), and the **victim** sees the wind-up late (so has less time to react than the move's startup suggests).

In Roblox's default model, characters are owned by their players, so each client's own movement replicates up and then out to others; Roblox's server authority beta notes that other players' humanoids, without input forwarding, are not extrapolated and render slightly in the past.

## Application to Smash Universe

- The victim's reaction window is startup minus (attacker one-way delay + server step + victim one-way delay + buffering). Moves meant to be reacted to (G wind-ups, telegraphed X/C/V) need startup well above typical RTT; [K19](K19%20Latency%20budget%20for%20an%20M1.md) shows the arithmetic.
- Do not "fix" the attacker's view by extrapolating remote fighters; it causes overshoot on every direction change. Use server rewind instead ([K22](K22%20Server%20rewind%20for%20melee.md)).
- Visible feedback on the victim must come from server results, not from the attacker's predicted animation, otherwise the victim can see a punch that later "misses".
- Cutscene G ultimates freeze both participants on the server, which removes this problem for the cinematic itself; the trigger hit still has it.

## Failure checklist
- Judging a hitbox from the attacker's recording alone.
- Tuning reaction-based defense (parry) with zero latency.
- Extrapolating remote characters to reduce perceived lag.

## Sources
- [Gambetta: Entity interpolation](https://www.gabrielgambetta.com/entity-interpolation.html) (read).
- [Riot: Peeking into VALORANT's netcode](https://www.riotgames.com/en/news/peeking-valorants-netcode) (read).
- [Server authority techniques: predicting other player inputs](https://create.roblox.com/docs/projects/server-authority/techniques) (read).
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership) (read).

## Evidence limits
The size of Roblox's default interpolation buffer for characters is not documented in pages read.

## Next exercise
In a two-client test, put a part on the server at a fighter's server position each frame and record how far behind it the other client's rendered fighter is while sprinting.

Related: [K Combat Systems Engineering](INDEX.md) · [K25 Favor-the-attacker policy table](K25%20Favor-the-attacker%20policy%20table.md) · [Remote fighter interpolation without changing move timing](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Remote%20fighter%20interpolation%20without%20changing%20move%20timing.md)
