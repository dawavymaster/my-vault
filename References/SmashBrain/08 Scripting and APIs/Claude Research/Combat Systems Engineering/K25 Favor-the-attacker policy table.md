---
title: K25 Favor-the-attacker policy table
tags: [research, combat, networking, fairness, design]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K25 Favor-the-attacker policy table

**Purpose:** decide, move type by move type, whose screen wins when attacker and defender disagree. Without a written policy each kit makes a different silent choice.

## Mechanism

Rewind favors the attacker; judging on the present favors the defender. Shooters usually favor the shooter within a cap because missing a shot you saw land feels worse than being hit just behind cover. For defense actions the reverse holds: a parry or dodge that worked on the defender's screen but not on the server feels like a robbery. The policy must also cap ping so the worst connection does not set the rules for everyone.

## Policy for Smash Universe (proposal)

| Interaction | Favors | Rewind | Reason |
|---|---|---|---|
| M1 contact | Attacker within cap | Yes, capped 0.25 s | Fast strings must connect when they visually land |
| X/C/V melee and dash strikes | Attacker within cap | Yes | Same as M1 |
| Projectiles | Attacker within cap | Small (test target positions about one interpolation delay back) | Fast bolts otherwise miss visibly |
| AoE around the caster | Present | No | The caster's position is authoritative; victims see the telegraph |
| Grabs / pulls (0.35 s cap) | Present + must be in range now | No | A grab that teleports a victim from where they used to be looks broken |
| Parry | Defender, via early intent | No rewind; accept the parry if the block intent arrived at the server within the window measured on server time | Defense needs consistency; encourage early timing |
| Block (hold) | Present | No | Holding is continuous; server state wins |
| Dodge / dash i-frames | Defender within cap | Server checks iframes at the rewound attack time too | Avoid "I dashed through it on my screen" losses |
| G ultimate trigger hit | Present | No | Starts a long cinematic; must be undeniably real |

Ping cap: above about 250 ms one-way-plus-interpolation, stop extending rewind; the high-ping player must lead their attacks.

## Application

Write the chosen column into move data (`rewind = true/false`) so code cannot drift from the policy. Review with the owner: this is a feel decision, not only engineering.

## Failure checklist
- Rewinding grabs.
- Rewinding the attack but checking i-frames only at present time (attacker always wins dodge disputes).
- No ping cap.

## Sources
- [Gambetta: Lag compensation](https://www.gabrielgambetta.com/lag-compensation.html) (read; trade-off reasoning).
- [Riot VALORANT netcode](https://www.riotgames.com/en/news/peeking-valorants-netcode) (read; rewind cap).
- [SnapNet part 3](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/) (read).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): 0.35 s grab cap, G-only knockdown.

## Evidence limits
Policy is a proposal; no playtest data.

## Next exercise
Run the same dash-through-M1 scenario at Wired and 3G, with i-frames checked at present versus rewound time, and ask the owner which outcome feels right.

Related: [K Combat Systems Engineering](INDEX.md) · [K22 Server rewind for melee](K22%20Server%20rewind%20for%20melee.md) · [K40 Invincibility and armor on the server](K40%20Invincibility%20and%20armor%20on%20the%20server.md) · [Simultaneous attacks and trade expectations](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Simultaneous%20attacks%20and%20trade%20expectations.md)
