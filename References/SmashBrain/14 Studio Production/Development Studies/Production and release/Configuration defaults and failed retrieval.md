---
title: "Configuration defaults and failed retrieval"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Configuration defaults and failed retrieval

Related: [Discipline index](INDEX.md) · [Configuration snapshots between rounds](Configuration%20snapshots%20between%20rounds.md) · [Incident containment before broad repair](Incident%20containment%20before%20broad%20repair.md) · [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)

Configuration is an external input with a schema. Define accepted types, ranges, combinations and defaults before consuming it. A missing optional display value can use a benign fallback, while a missing critical reward rule may require temporarily disabling the affected feature. Treat those outcomes separately rather than allowing every failure to produce a generic empty value.

Roblox documents server-side configuration retrieval, absent-key behavior and error handling. [Experience configs](https://create.roblox.com/docs/production/configs) The SMASH proposal validates a complete candidate snapshot before adopting it. A syntactically valid number can still be operationally wrong, such as a negative duration or a limit that conflicts with another value. Keep defaults versioned alongside the code that understands them.

Exercise initial retrieval failure, stale available values, missing keys, wrong types and an update delivered while the consumer is busy. Check whether the system remains understandable to players and whether diagnostics identify the rejected configuration without exposing unnecessary data. Avoid retry storms and avoid silently changing gameplay to an unapproved fallback. When recovery occurs, adopt the new values at the boundary defined for that feature. The release record should state which defaults were tested and what feature behavior is intentionally unavailable during failure, allowing an operator to distinguish safe degradation from a broken implementation.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
