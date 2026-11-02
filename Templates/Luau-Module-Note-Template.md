---
title: "{{title}}"
created: "{{date}}"
type: system
status: draft
side: server
implemented_by: "src/server/Services/{{title}}.luau"
up: "[[Luau-Architecture-MOC]]"
related: []
tags:
  - luau
  - module
---

# {{title}}

## TL;DR
- Kind: Service / Controller / shared module. Lives in `src/...`.
- Public API: `{{title}}.Method(arg: Type): ReturnType`.
- Remotes used: none / `RemoteName` (see [[Remote-Registry]]).
- Saves data: no / yes → follows [[System/DataStore-Protocol]].

## Responsibilities
- What this module owns, and what it must never do.

## Public API
```luau
--!strict
export type {{title}} = {
	Init: (self: {{title}}) -> (),
	Start: (self: {{title}}) -> (),
}
```

## Dependencies
- Services/Controllers it calls, in `Init` order.

## Cleanup
- Every connection, instance and thread goes in a Maid ([[System/Memory-Management]]).

## Tests
- Spec: `tests/.../{{title}}.spec.luau`
