> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Networking Lessons (red, Tween+, Knit)
Skills: [[skill_scripting_luau]] (+ [[skill_optimization]])
Source: `dig1t/red (src/Store.luau, examples/); AlexanderLindholt/TweenPlus/documentation/networking; Sleitnick/Knit/ARCHIVAL.md`
- red = Redux-style actions over remotes: `red.bind("TYPE", fn(player, payload))` on server, `red.dispatch(player, {type, payload})`, `red.get(action)` waits for reply.
- Danger: any client can fire ANY action type with ANY payload. A server bind like "PLAYER_TELEPORT" using `payload.location` lets exploiters teleport. Server-only actions must not be bound to client input; validate every payload field.
- Runtime type checks are needed whatever lib: Luau types do not check network data. Minimal: `assert(typeof(x) == "number" and x == x)` (x == x rejects NaN).
- Tween+ trick 1, let the client animate: server sends only tween params once; clients play it; server sets final value at end. Server runs ~60 Hz and every property change replicates, so server tweens are costly.
- Trick 2, re-use data: send repeat count, derive direction (odd = reversed) on client. Math is far cheaper than bytes.
- Trick 3, compress: ids in 0-255 fit a UInt8 (buffer), not a 64-bit number. Tween+ caps at 256 live global tweens for this.
- Trick 4, batch: one RemoteEvent, fire at most once per frame with packed buffer; skips per-remote id overhead (Packet library idea).
- Use UnreliableRemoteEvent for cosmetic high-rate stuff (look direction, effects), reliable for state.
Related: [[k_service_lifecycle_patterns]] · [[k_tween_procedural_effects]] · [[g_perf_case_study_patterns]] · [[f_core_scripting_patterns]]
