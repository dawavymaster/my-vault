> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Luau Language Gotchas and Native Codegen
Skills: [[skill_scripting_luau]] (+ [[skill_optimization]] [[skill_bug_fixing]])
Source: `creator-docs/content/en-us/luau/{native-code-gen,type-checking,numbers,tables,metatables}.md`
- Numbers are doubles; API "int" = 32-bit (rounds/errors outside), "int64" for IDs, "float" props are 32-bit (lose precision).
- Type modes on line 1: --!nocheck / --!nonstrict / --!strict; default via Workspace.LuauTypeCheckMode.
- --!native compiles a script to machine code; @native for one function. Only helps hot functions, not top-level run-once code.
- Native has a game-wide code size cap and costs memory; do not tag every script. Server-side heavy math is the best target.
- Native breaks on getfenv/setfenv and on passing wrong types to annotated params; annotate Vector3 args for vector fast paths.
- Tables are references: assign does not copy; table.clone is shallow, write a recursive deep clone.
- table.freeze makes read-only (permanent, shallow); use for config constants; table.isfrozen to check.
- Weak tables (__mode = "k"/"v") let caches keyed by Instance get collected.
- Generalized iteration: `for k, v in t do` works without pairs/ipairs; `continue` exists; compound ops += -= etc.
Related: [[j_task_scheduler_parallel_actors]] · [[f_core_scripting_patterns]]
