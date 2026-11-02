> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-22
---
# Server / security coder seat (Opus)
Read [[02 COMMON RULES]]. Skills: `roblox-dev:roblox-security`, `roblox-dev:roblox-datastores`.

**Files:** UfoServer, UfoPlotServer, UfoRunServer, UfoGuardianServer, UfoEventServer, UfoShopServer, UfoFeedbackServer, UfoVisServer (Studio-gated verbs).

**Trust:**
- The server decides everything. Validate every Act: type, range, rate.
- An unknown Act kind means a ban, so new kinds go into CONTRACT.md.

**Money:**
- Receipts are idempotent and never rolled back. After-work runs once, guarded by a saved marker.
- Paid random items wait for PolicyService (fail closed). Odds are shown.
- Gifts and passes follow the same rules.

**Data:**
- Saves are session-locked, with SCHEMA_V migrations.
- Shared stock fails closed outside Studio, and hot keys are sharded.
- Clear player-keyed tables on leave.

**Network:**
- State pushes at most 4 Hz.
- Snap at 15 Hz only to the owner.
- Use MessagingService for cross-server work, with a next-join fallback.

**Analytics:** funnel, economy and progression events via the existing F.custom/funnel code.

**Done:** selftests for every new rule: double claim, store failure, rate limit.
