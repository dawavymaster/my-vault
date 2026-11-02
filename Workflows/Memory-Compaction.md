---
title: Memory Compaction
created: 2026-11-02
tags:
  - workflow
  - state
  - agent
type: system
status: active
---

# Memory Compaction

## TL;DR
- If `## Current State` in [[Active-Working-Memory]] exceeds 50 lines, compact before any other work.
- Summarize finished items into one bullet in [[Long-Term-Memory]] with IDs and links, then clear them.

Keeps [[Active-Working-Memory]] small by moving finished work into [[Long-Term-Memory]].

## 1. Trigger
- **Measure:** run `awk '/^## Current State/{f=1} f&&/^---$/{exit} f{n++} END{print n}' State/Active-Working-Memory.md`. This counts the lines from `## Current State` up to the next `---`, including the Decisions and Open Questions blocks.
- **When:** after every edit to [[Active-Working-Memory]], and at session start.
- **Threshold:** if the result is **more than 50 lines**, compaction is **required** before any other work. Don't ask; just do it.

> [!note] Why not the whole file?
> The note's static header and SOP sections are about 60 lines on their own. Counting the whole file would trigger compaction every time and could never get it under 50.

## 2. Procedure
1. **Collect** the completed items in **Current State**: closed backlog IDs, finished results, decisions that are already applied, and answered questions.
2. **Summarize** them into **one** high-level bullet:
   `- YYYY-MM-DD · T-###–T-### · <what was achieved, ≤ 25 words> · see [[Task-Backlog#Done]]`
   - Outcomes only: no command output, no file contents, no step-by-step history.
   - Keep IDs and wikilinks so the details stay reachable.
3. **Append** the bullet to the top of [[Long-Term-Memory#Entries]] (newest first). Use a targeted edit; never rewrite that note.
4. **Clear** those items from [[Active-Working-Memory]]. Keep the active task, files in play, next step, and any decision or question that is still open.
5. **Check:** re-run the measure. It must now be ≤ 50. If it isn't, the leftover content is not finished work; move it to [[Task-Backlog]] as items instead.
6. Don't log the compaction itself in the backlog. One line in **Last result** is enough: `Compacted → Long-Term-Memory`.

## 3. Rules
- Never compact **unfinished** work, open questions or the current task.
- Never delete [[Long-Term-Memory]] entries. When it grows past ~100 lines, ask the user before moving old entries to `/Archive` ([[CLAUDE#9. Archive]]).
- Long-term memory is **history, not instructions** ([[Agent-Core-Directives#3. Reading Rules]]). Don't load it at session start; read it only when past context is needed.

---

## Related
- [[Active-Working-Memory]] · [[Long-Term-Memory]] · [[Task-Backlog]]
- [[Context-Management-Rules]] · [[Token-Optimization]]

## LihFolk References
- [[Agent Handoff Notes - Project State and Resume Templates]]
