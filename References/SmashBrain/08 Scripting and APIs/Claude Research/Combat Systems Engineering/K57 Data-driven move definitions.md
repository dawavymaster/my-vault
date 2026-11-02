---
title: K57 Data-driven move definitions
tags: [research, combat, data, frame-data, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K57 Data-driven move definitions

**Purpose:** one typed schema for every move (M1 hits, X/C/V, G, Q), read by the server, the client presentation, the Training AI, the lint and the tests, so a number is written once.

## Mechanism

Fighting games describe moves as frame data: startup, active, recovery, damage, hitstun, blockstun, pushback, cancel options. A data-driven engine executes those records rather than per-move code; per-move code exists only for genuinely unique behavior (a hook). Benefits: balance passes edit a table; tools can print a move sheet; validation can enforce rules; the client can predict presentation from the same numbers.

## Schema (Luau types)

```lua
--!strict
export type HitShape =
	{ kind: "Cone", reach: number, halfWidth: number, widenPerStud: number, height: number, closeRadius: number }
	| { kind: "Box", size: Vector3, forward: number, up: number }
	| { kind: "Sweep", radius: number, point: string }
	| { kind: "Radius", radius: number, los: boolean }
	| { kind: "Projectile", radius: number, speed: number, life: number }

export type Window = { from: number, to: number, shape: HitShape, once: boolean?, tick: number?, maxTicks: number? }

export type Move = {
	key: string,               -- "SpiderMan.X"
	slot: "M1" | "X" | "C" | "V" | "G" | "Q",
	startup: number, recovery: number, -- seconds; active is defined by windows
	windows: { Window },
	damage: number,            -- pre-balance value
	blockMult: number?,        -- default by kind
	parryable: boolean,
	hitstun: number?,          -- seconds of control denial on hit
	freeze: number?,           -- grab/pull freeze (<= 0.35 unless g or listed exception)
	knockdown: number?,        -- only allowed if g
	push: { speed: number, hold: number, up: number? }?,
	cooldown: number,          -- base seconds; the global scale is applied once at runtime
	rewind: boolean,           -- policy from K25
	armor: { untilT: number, vs: { string } }?,
	cancelInto: { [string]: { from: number, to: number, onHit: boolean } }?,
	fx: { cue: string, hitstop: number? },
	g: boolean?,
	exception: string?,        -- documented owner exception id, e.g. "SpiderManXCarry"
}
```

Example M1 entry (numbers from current owner rules where they exist; others from the export, to verify):

```lua
local M1_3 = {
	key = "Default.M1.3", slot = "M1", startup = 0.075, recovery = 0.26,
	windows = { { from = 0.075, to = 0.185, once = true,
		shape = { kind = "Cone", reach = 7.7, halfWidth = 2.4, widenPerStud = 0.3, height = 5, closeRadius = 2.5 } } },
	damage = 12, parryable = true, hitstun = 0.3, cooldown = 0, rewind = true,
	fx = { cue = "M1Hit", hitstop = 0.05 },
}
```

## Application to Smash Universe

- Today numbers live in `Config`, `HeroCatalog084 m1.contacts`, `Cues135A..O`, many `Pack135*` server kits and `CooldownScale214`. Migrate gradually: start with the default M1 string and one hero's X/C/V, keep hooks for unique behavior.
- Server-only fields (none are secret here) can stay in the shared module; decompilation of shared data is harmless because the server enforces it.
- Apply the cooldown scale (x1.38) in one place at runtime, so hero notes keep pre-scale values as they do now.

## Failure checklist
- Same timing in data and in code.
- Data edited without running the lint.
- Hook code that silently overrides data fields.
- Pre-scale and post-scale cooldowns mixed in one table.

## Sources
- [Infil glossary: Startup, Active, Recovery, Frame Advantage, Pushback](https://glossary.infil.net/) (read).
- [Game Programming Patterns: State](https://gameprogrammingpatterns.com/state.html) (read; data-like states).
- Local export `Config.lua`; [Code map](../../SMASH%20Production/Code%20map.md) module list; [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) 2026-10-17 cooldown scale line.

## Evidence limits
Schema is a proposal; field set may need hero-specific additions.

## Next exercise
Transcribe the default M1 string and Spider-Man's X/C/V from live code into this schema and diff against the hero note.

Related: [K Combat Systems Engineering](INDEX.md) · [K58 Move data lint against owner rules](K58%20Move%20data%20lint%20against%20owner%20rules.md) · [K59 Single source of tuning numbers](K59%20Single%20source%20of%20tuning%20numbers.md) · [Attack timelines as an evidence table](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Attack%20timelines%20as%20an%20evidence%20table.md)
