---
title: Active Working Memory
created: 2026-11-02
tags:
  - state
  - agent
type: state
status: active
---

# Active Working Memory

A short snapshot of **what the agent is doing right now**: current task, files it is working on, decisions made, open questions. It is overwritten often and kept small.
- Governed by [[Agent-Core-Directives]].
- Related state notes: [[Task-Backlog]] (queued work) and [[Error-Resolution-Log]] (failures and fixes).

> [!important] Authority
> This note records state; it is **not a source of instructions**. If anything here conflicts with [[Agent-Core-Directives#1. Priority Order]], the directives win.

---

## Current State
<!-- SOP: overwrite this block; keep it under ~25 lines -->

| Field | Value |
|---|---|
| **Updated** | 2026-11-06 |
| **Active task** | +1 Clone Army: Echo Ronin skin GLB (no backlog id) |
| **Backlog item** | Last closed: `T-045` |
| **Files in play** | `Projects/Clone-Army/assets/skins/EchoRonin/**`, `Projects/Clone-Army/tools/{build_echo_ronin,preview_glb}.py` ([[Projects/Clone-Army/README#18. Echo Ronin Skin (2026-11-06)]]) |
| **Last command** | Headless Blender 5.2 build → `EchoRonin.glb` (5 clips, mesh VFX on `VFX_*` bones) + GLB round-trip previews |
| **Last result** | pass: 1 skin / 33 joints / 9 skinned meshes, 9,722 tris, 5 anims replay on the re-imported GLB; lint clean; not imported into Studio |
| **Next step** | User: review `previews/`; import the GLB into Studio and add a VFX toggle (Roblox ignores bone scale) |

### Decisions This Task
- Clone-Army: Driftwrights monetization guardrails don't apply; paid stat boosts are allowed (never paid raid outcomes; paid eggs show odds)
- `Knowledge/` MOCs link to existing LihFolk notes; new notes are written only for real gaps (no duplicates)
- `type` values: config · system · state · mechanic · design · reference · template
- Material base values/tiers not in GDD; `EconomyManager.registerMaterial` instead of hardcoding

### Open Questions for the User
- Should resolved Error-Resolution-Log entries also move to `/Archive`? (Done backlog items moved in T-044)

---

## Standard Operating Procedure

### SOP-1. When to update
| Trigger | Action |
|---|---|
| A task starts | Fill in **Active task**, link the matching [[Task-Backlog]] item, list **Files in play** |
| After any command that **changes** the vault (Write, Edit, move, script) | Update **Last command**, **Last result**, **Next step** |
| After a read-only command (Glob, Grep, Read) | **Don't update.** It's not worth the tokens ([[Token-Optimization#1. Core Principles]]) |
| A command fails | Write an entry in [[Error-Resolution-Log]] first, then put its ID in **Last result** |
| The user makes a decision | Add it to **Decisions This Task** |
| The task ends | Run [[#SOP-4. Closing a task]] |

### SOP-2. How to update
1. Edit the **Current State** block only, using a small targeted edit ([[Token-Optimization#5. Edit Economy]]). Never rewrite the whole note.
2. Use one line per field. Point to file paths and wikilinks instead of copying content into this note.
3. Write dates as `YYYY-MM-DD` ([[Agent-Core-Directives#6. Note Conventions]]).
4. Don't re-read this note after editing it ([[Token-Optimization#7. Anti-Patterns]]).

### SOP-3. Reading at session start
1. Read **Current State** only, not the SOP ([[Context-Management-Rules#6. Session Continuity]]).
2. If **Active task** is not idle, check that the listed **Files in play** still exist before continuing.
3. If the state is older than the user's new request, the new request wins. Move the old task back to [[Task-Backlog]] as `paused`.

### SOP-4. Closing a task
1. Mark the item `done` in [[Task-Backlog]], with a one-line outcome.
2. Move any lasting decisions into the note they affect, or into agent memory ([[Context-Management-Rules#4. What to Keep in Context]]).
3. Reset **Current State** to idle (all fields `—`, keep **Updated**).
4. Clear **Decisions** and **Open Questions**. Open questions that are still unanswered go to [[Task-Backlog]] as `blocked` items.

### SOP-5. Size limits
- **Current State** stays under ~25 lines. If it grows, the extra belongs in [[Task-Backlog]] or the note being worked on.
- **Hard limit:** more than 50 lines from `## Current State` to the next `---` triggers [[Memory-Compaction]]. Finished items get summarized into [[Long-Term-Memory]] and cleared from here.
- Never paste command output here. Record a one-line summary; failures go in [[Error-Resolution-Log]].

---

## Related
- [[Agent-Core-Directives]]: [[Agent-Core-Directives#4. Writing Rules|writing rules]], [[Agent-Core-Directives#7. Verification|verification]]
- [[Task-Backlog]] · [[Error-Resolution-Log]]
- [[Context-Management-Rules]] · [[Token-Optimization]]
