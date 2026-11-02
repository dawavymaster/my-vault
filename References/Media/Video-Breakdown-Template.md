---
title: "{{title}}"
created: "{{date}}"
type: template
status: draft
source_url:
source_duration:
mechanic:
tags:
  - reference
  - media
  - video-breakdown
---

# {{title}}

> [!note] How to use
> Copy this file into `References/Media/`, fill it in, and set `type: reference`. Describe what the video *shows*; the behaviour gets its own implementation, written to our standards.

**Source:** <link> · **Watched:** {{date}} · **Mechanic:** <one line>

## Timestamps
| # | Time | What happens |
|---|---|---|
| 1 | 00:00 | |
| 2 | 00:00 | |

## Action Descriptions
<!-- One block per timestamp. Describe input → feedback → result. -->
### 1. <Action name> (00:00)
- **Player input:** 
- **Visual / audio feedback:** 
- **State change:** 
- **Timings / numbers seen:** (durations, cooldowns, ranges; mark guesses with `~`)

## Expected Luau Logic
<!-- Follow [[Workflow-Rules#10. Engineering Pre-Flight Check]] before turning this into code. -->
| Piece | Kind | Location | Responsibility |
|---|---|---|---|
| | Service | `src/server/Services/` | Authority, validation, state |
| | Controller | `src/client/Controllers/` | Input, UI, effects |
| | Shared | `src/shared/` | Types, constants, pure rules |

**Remotes** (validated per [[Security-Standards]]):
- `RemoteName` client → server: `(arg: type)`; checks: 

**Cleanup** ([[Memory-Management]]): 

**Persistence** ([[DataStore-Protocol]]): none / fields: 

```lua
--!strict
-- Pseudocode sketch only
```

## Open Questions
- 

---

## Related
- [[Luau-Architecture]] · [[UI-Hierarchy-Template]]
