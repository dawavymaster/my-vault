---
title: K15 Hitbox library survey
tags: [research, combat, hitbox, libraries, tools]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K15 Hitbox library survey

**Purpose:** what the common Roblox hitbox and combat libraries do, and whether any should replace Smash's own code.

## Survey

| Library | Technique (as documented) | Trust model | Evidence read | Verdict for Smash |
|---|---|---|---|---|
| RaycastHitbox 4 (Swordphin) | Attachments on a weapon trail rays between frames | Runs where created | Repo README only points to a DevForum thread; community posts say accurate for weapons but needs per-weapon attachment setup and loses precision on very fast animations | No: Smash fists are R6 limbs, and a math cone already works |
| ShapecastHitbox (TeamSwordphin) | "Shapecast-centric" successor to RaycastHitbox | Unknown | README is a stub ("Installation: To do"); source not inspected | No: unverified |
| ClientCast v2 (Pyseph) | Rays, spheres or a part's own shape swept from last frame; `Hit` once per target per activation; server can hand casting to a player's client | Client computes hits; server checks the player, part existence and NaN, but the README says it cannot judge plausibility and shows a distance plus ping check | Read full README | Useful pattern reference; do not hand hit authority to clients for PvP without [K21](K21%20Client-reported%20hits%20with%20server%20validation.md) checks |
| Muchacho Hitbox | Simple box hitboxes, little setup | Unknown | Community thread only (lead) | No |
| WCS (wad4444) | roblox-ts combat framework: skills with server hooks, status effects, movesets, replication | Server-side hooks | DevForum announcement read; docs not read | No: migrating 300 heroes is out of scope; borrow the status-effect idea |
| Arch | Hierarchical state machine library | n/a | Search result summary only | No |

## Mechanism worth borrowing
- From ClientCast: activation-scoped dedupe, "hit characters stop blocking", teleport skip, debug drawing of sweeps in red and hits in green, and an explicit grace period for late client hits after Stop.
- From WCS: status effects as objects with start/end that adjust humanoid values, instead of scattered attribute writes.

## Application to Smash Universe

Keep in-house hit code. It is already server-authoritative and costume-proof. Adding a library means a new dependency the owner cannot maintain, and C (tools track) found plugin and package provenance issues on Roblox. Port specific ideas into `CombatAssist088` instead.

## Failure checklist
- Installing a Creator Store "hitbox module" copy of unknown origin (code-free sanitizing policy applies to scripts too).
- Adopting client-side hitboxes without server plausibility checks.
- Mixing two hitbox systems with different dedupe rules on one hero.

## Sources
- [ClientCast README](https://github.com/PysephWasntAvailable/ClientCast) (read).
- [raycastHitboxRbxl README](https://github.com/TeamSwordphin/raycastHitboxRbxl) (read; points to DevForum thread 374482, not opened).
- [ShapecastHitbox README](https://github.com/TeamSwordphin/ShapecastHitbox) (read; stub).
- [DevForum: What hitbox system is the best?](https://devforum.roblox.com/t/what-hitbox-system-is-the-best/2694514) (community lead, read via summary).
- [WCS announcement](https://devforum.roblox.com/t/25-wcs-a-combat-system-framework/2843521) (read via summary); repo https://github.com/wad4444/WCS not opened.

## Evidence limits
No library was installed or run. ShapecastHitbox and WCS sources were not inspected.

## Next exercise
If a library is ever proposed, pin a commit, read its server-side validation code, and run it in a throwaway place against the [K64](K64%20Combat%20exploit%20checklist.md) exploit list first.

Related: [K Combat Systems Engineering](INDEX.md) · [K12 Swept melee hitboxes](K12%20Swept%20melee%20hitboxes.md) · [K34 Networking library survey](K34%20Networking%20library%20survey.md) · [C Tools Plugins Integrations](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/INDEX.md)
