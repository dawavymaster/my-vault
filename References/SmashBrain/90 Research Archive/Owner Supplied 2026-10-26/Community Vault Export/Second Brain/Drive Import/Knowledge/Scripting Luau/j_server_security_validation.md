> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Server Security: Validation, Exploit Surfaces, Detection
Skills: [[skill_scripting_luau]] (+ [[skill_combat]] [[skill_progression_economy]] [[skill_monetization]])
Source: `creator-docs/content/en-us/scripting/security/*.md`
- Validate every remote arg on server: context (allowed now?), type + structure, value range. NaN passes typeof "number" and fails every compare -> check `x == x` and math.abs(x) ~= math.huge.
- Rate-limit per player (token bucket) on server; client cooldowns are only UX.
- ProximityPrompt/ClickDetector/DragDetector are NOT safe: exploiters fire them from any distance even if Enabled=false; only ProximityPrompt.Triggered has a server distance check. Re-check enabled, alive, distance, cooldown on server.
- Prompts on unanchored parts: exploiter can own and pull the part to themselves; anchor critical ones.
- Network-owned parts: client can teleport them and fake Touched; never award off client-owned Touched alone.
- Anything replicated (LocalScripts, client/shared ModuleScripts, ReplicatedStorage) can be decompiled; keep secret logic in ServerScriptService/ServerStorage. Avoid obvious remote names.
- Subplaces: clients can teleport into any place of the universe; set Access Control "Secure within universe only"; keep test places in a separate private universe; kicking is too late (content already replicated).
- Data saves from client input: cap string length, check utf8.len (invalid UTF-8 fails save), reject NaN/nil table keys, no Instances; trades must validate both sides before commit (leave-mid-trade dupe).
- Purchases: grant only in ProcessReceipt / server ownership checks, never on a client "prompt finished" signal.
- Detection: heuristics (fastest possible time, rate of gain, inhumanly constant action cadence) add to a suspicion score; honeypot remotes no real client calls; escalate: log -> quietly mitigate -> kick -> ban (Players:BanAsync).
- Movement checks: project to XZ plane, allow lag slack; Server Authority (beta) is the real fix.
Related: [[j_remote_events_delivery_rules]] · [[j_datastore_limits_session_locking]] · [[g_weapons_kit_config]]
Linked from: [[j_network_ownership_sleep_units]]
