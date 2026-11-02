---
title: K67 Bots on the shared combat API
tags: [research, combat, ai, testing, architecture]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K67 Bots on the shared combat API

**Purpose:** make Training AI, owner-spawned NPCs, survival zombies and test bots use exactly the same combat entry point and state as players, so bots are fair, tests are meaningful, and rules apply everywhere.

## Mechanism

When AI calls internal functions directly (apply damage, set stun) it skips cooldowns, rate limits, parry windows and control budgets, and its behavior drifts from players'. The robust pattern: the AI produces **intents** in the same shape as player intents and submits them through the same admission function; it reads the same **state resolver** to decide what to do; it perceives only what a player could (positions, visible states), optionally with reaction delay to feel human.

## Application to Smash Universe

- The code map says `AdminNPC155` routes attacks through `Combat.Action`, and `BotProfiles155` holds ability ranges: good. Extend this to every bot path (`CityTrainingAI`, `Survival153` bosses where they use hero kits).
- Bots should read `actionState` ([K35](K35%20Combat%20state%20machine%20reference.md)) to know when a target is in recovery (punish) or blocking (grab or wait), and the cancel table ([K39](K39%20Cancel%20windows%20and%20action%20priority.md)) to chain hit-confirms.
- A bot reaction delay (for example 0.18 to 0.3 s plus noise from a seeded `Random`) keeps Training AI beatable and reproducible in tests.
- The same bot driver powers the automated harness ([K61](K61%20Automated%20combat%20harness%20in%20Studio.md)): scenario scripts become bot intent schedules.
- Rate limiting by Player does not apply to NPCs; give NPCs their own per-model bucket so a buggy AI loop cannot flood the server.

## Luau sketch

```lua
--!strict
-- Bot submits intents through the same path as players (no Player object).
local function botAct(bot: Model, action: string, aim: Vector3)
	if not Admission.allowModel(bot, action) then return end -- per-model token bucket
	Combat.Action(bot, action, aim) -- same validation of state, cooldown and rules
end
```

## Failure checklist
- AI calling `Hit` or setting `StunnedUntil` directly.
- Bots ignoring cooldown scale or post-string pause.
- Bots with perfect parries at zero reaction time (feels unfair, hides parry bugs).
- Test bots that do not share the player path (tests prove nothing).

## Sources
- [Code map](../../SMASH%20Production/Code%20map.md): AdminNPC155, BotProfiles155, CityTrainingAI, Survival153 descriptions (read).
- [Training AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Training%20AI.md) and [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md) notes (titles linked; not re-read in full).
- [Random datatype](https://create.roblox.com/docs/reference/engine/datatypes/Random) (read).

## Evidence limits
Bot code was not read in this session.

## Next exercise
Grep bot scripts for direct `TakeDamage`, `SetAttribute("StunnedUntil"` or `Combat.Hit` calls and list bypasses.

Related: [K Combat Systems Engineering](INDEX.md) · [K61 Automated combat harness in Studio](K61%20Automated%20combat%20harness%20in%20Studio.md) · [NPC AI](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/NPC%20AI/INDEX.md)
