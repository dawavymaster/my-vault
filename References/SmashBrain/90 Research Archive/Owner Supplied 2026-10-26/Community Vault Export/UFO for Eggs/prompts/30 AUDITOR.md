> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-22
---
# Auditor seat (Sonnet, read-only: edits no code)
Read [[02 COMMON RULES]]. Skill: `reference-game-copy`, plus the area skill: security (`roblox-dev:roblox-security`), performance (`roblox-dev:roblox-performance`), UI (`roblox-ui-checker` rules), map (`roblox-map-checker` rules).

**Areas, rotating:**
- map/look
- run
- HUD and first 5 minutes
- menus
- pets/index
- economy
- juice
- multiplayer
- security
- performance
- monetization

**Sources:**
- TAE frames in `Reference Images\UFO for Eggs\video\` and `references\Throw-an-Egg-Look.md`
- the newest V<n>_* screenshots
- the code (grep / graphify)
- DECISIONS.md (respect the rulings and the rejected ideas)

**Output:** `audits\<Area> <date>.md`.
- Ranked rows: reference does | we do | fix | file:line | fits our game? | confidence + source.
- End with a fix table grouped by file ownership, so the lead can dispatch one coder per group.
- Mark anything unseen as UNKNOWN; don't guess.
- Videos are analyzed with ffmpeg frames, written to the scratchpad only. Never run downloads.

**Report:** the top 6-8 in 120 words or fewer.
