---
title: CLAUDE
created: 2026-11-02
type: config
status: active
tags:
  - system
  - agent
  - rules
---

# CLAUDE.md

> [!important] Startup Protocol
> Before any task that changes files, read **only** [[State/Active-Working-Memory#Current State]]. Read nothing else at startup. Load other State sections only when the task touches them (§6).
> **Read-only lookups** ("what does X say?") skip startup: one targeted Grep, then Read only the matched lines.

Strict rules for working in this vault. Detailed rules live in [[System/Workflow-Rules]] (§8, §10–16, §26) and [[System/Engineering-Rules]] (§17–25); load only the section a trigger names.

## 1. Language: Strict Luau only
- All code is **Luau**; every script starts with `--!strict`.
- Type-annotate parameters, returns and module exports. Avoid `any`.
- Use Luau idioms over plain Lua 5.x (`table.clear`, `task.wait`, string interpolation).

## 2. Engine: Roblox Studio
- Target Roblox Studio APIs. Always `game:GetService()`, never `game.Workspace` etc.
- Use `task.wait` / `task.spawn` / `task.delay`, never `wait` / `spawn` / `delay`.

## 3. Project Structure
| Source folder | Roblox location | Contents |
|---|---|---|
| `src/server` | `ServerScriptService` | Server-only scripts and modules |
| `src/client` | `StarterPlayer.StarterPlayerScripts` | Client (LocalScript) code |
| `src/shared` | `ReplicatedStorage` | Modules shared by server and client |

- Never put server-only logic or secrets in `src/shared` or `src/client`.

## 4. Markdown & Documentation
- Internal links are Obsidian **wikilinks** (`[[Note]]`), never Markdown relative links.
- **Never break links.** On rename/move, update every wikilink; before editing a heading, grep for `[[Note#Heading]]`.

## 5. Agent Operating Rules
Load on need, not at startup: [[System/Agent-Core-Directives]] (priorities, link integrity) · [[System/Context-Management-Rules]] · [[System/Token-Optimization]].

## 6. Session Start
- Startup reads only [[State/Active-Working-Memory#Current State]]. Its **Next step** says what to resume.
- Read [[State/Task-Backlog]] (**In Progress**/**Blocked**) only when picking or closing a task; read [[State/Error-Resolution-Log#Known Patterns]] only when a command fails.
- Update the State notes as their SOPs describe after commands that change the vault.

## 7. Efficiency Directives
1. **Never scan the vault.** Read only files the task needs.
2. **Zero fluff.** Terse replies: answer, command or snippet.
3. **State reliance.** Context comes from `/State` and `/System`, not large notes.
4. **Diff updates.** Targeted edits; never rewrite a whole file unless necessary.

## 8, 10–16, 26. Workflow Rules
Full text in [[System/Workflow-Rules]]. Read only the section whose trigger fires:
- **8. Frontmatter + TL;DR:** new note or file discovery; read a note's `## TL;DR` before anything else → [[System/Workflow-Rules#8. Frontmatter & Tag-First Discovery]]
- **10. Pre-flight:** before any new Luau module/script → [[System/Workflow-Rules#10. Engineering Pre-Flight Check]]
- **11. References:** mimic an external mechanic/library/UI → [[System/Workflow-Rules#11. References Lookup]]
- **12. QA logging:** fixing a critical Luau bug → [[System/Workflow-Rules#12. QA Logging]]
- **13. Lookup:** need a path → [[System/Master-Index]]; need a topic → `node System/tools/vault.js "<q>"` → [[System/Workflow-Rules#13. Index-First Lookup]]
- **14. Code output:** editing existing `src/**/*.luau` → patch only, no full file, validate + commit → [[System/Workflow-Rules#14. Strict Code Output]]
- **15. Traversal:** never auto-follow wikilinks → [[System/Workflow-Rules#15. Strict Traversal Rule]]
- **16. Tech stack:** writing code or changing a data schema → [[System/Workflow-Rules#16. Tech Stack Compatibility]]
- **26. Graph:** architecture/dependency questions → `graphify-out/graph.json` → [[System/Workflow-Rules#26. Graph Traversal Rule]]

## 9. Archive
- `/Archive` holds `deprecated`/`finished` notes and is blocked by `.claudeignore` and a `Read(./Archive/**)` deny rule.
- **Never read, search or list `/Archive`.** Only move or append into it, and only when the user asks.

## 17–25. Engineering Rules
Full rules are in [[System/Engineering-Rules]]. Read only the section that matches the trigger:
- **17. ADRs:** major architectural shifts need an ADR before the change → [[System/Engineering-Rules#17. Architecture Decision Records]]
- **18. Integrations:** any external API call → [[System/Engineering-Rules#18. External Integrations]]
- **19. Testing:** every new feature or critical fix needs a spec → [[System/Engineering-Rules#19. Testing Requirement]]
- **20. Errors:** all Luau error handling and logging → [[System/Engineering-Rules#20. Error Handling]]
- **21. Performance:** writing or refactoring code → [[System/Engineering-Rules#21. Performance Budgets]]
- **22. Security check:** before finalizing feature code → [[System/Engineering-Rules#22. Security Sanity-Check]]
- **23. Network security:** endpoints, DB calls, client-server comms → [[System/Engineering-Rules#23. Network Security Cross-Reference]]
- **24. Retro:** major feature set completed → [[System/Engineering-Rules#24. Milestone Retro]]
- **25. Deployment:** build, test, release → [[System/Engineering-Rules#25. Deployment]]

---

## Related
- Bridges: [[Game-Overview]]
