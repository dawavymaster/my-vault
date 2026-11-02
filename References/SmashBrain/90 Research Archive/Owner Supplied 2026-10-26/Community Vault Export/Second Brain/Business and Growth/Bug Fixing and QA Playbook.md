> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/qa]
---
# Bug Fixing and QA Playbook

**Summary:** This is a repeatable way to find, reproduce, fix, and prevent bugs, and to ship releases that don't break purchases or saves. It uses Studio's test modes, Team Test, the Developer Console, and Creator Hub's Error Report. ([Testing modes](https://create.roblox.com/docs/en-us/studio/testing-modes.md), [Developer Console](https://create.roblox.com/docs/en-us/studio/developer-console.md), [Error Report](https://create.roblox.com/docs/en-us/production/analytics/error-report.md), checked 2026-10-23)

## 1. Bug report template (copy for each bug)
```
Title:
Severity: crash / data loss / purchase / gameplay / cosmetic
Players affected (estimate):
Platform/device:
Steps to reproduce:
1.
2.
Expected:
Actual:
Error text (Dev Console / Error Report):
Build/version:
```
Prioritize by **severity, effort, and number of players affected**. ([LiveOps essentials](https://create.roblox.com/docs/en-us/production/game-design/liveops-essentials.md), checked 2026-10-23) Purchase and data-loss bugs always come first.

## 2. Reproduce in Studio (from [Testing modes](https://create.roblox.com/docs/en-us/studio/testing-modes.md), checked 2026-10-23)
| Mode | Shortcut | Use it for |
|---|---|---|
| Play (Test) | **F5** | Normal play as a character |
| Run | **F8** | Simulate the server without a character (physics, NPCs) |
| Stop | **Shift+F5** | End the test |
| Server & Clients | **F7** (after choosing the client count) | Multiplayer bugs, replication, RemoteEvents. Up to **8** clients |
- **Device emulator:** screen sizes, phone and tablet UI, touch.
- **Network simulator:** test with added latency.
- **Player emulator:** test locale and region behavior (e.g. PolicyService paths, see [[Roblox Policies and Age Guidelines]]).
- **Team Test:** multiple people test together in a live Studio session. Only **one** Team Test session can run at a time.

## 3. Read the errors
- **Developer Console:** **F9**, chat `/console`, or the in-game menu. Shows **client and server logs**. The server log is visible only to the **owner or editors**. Tabs include Memory, Luau heap, Network, and the Script Profiler for performance bugs. ([Developer Console](https://create.roblox.com/docs/en-us/studio/developer-console.md), checked 2026-10-23)
- **Error Report** (Creator Hub > your game > **Monitoring > Error Report**): live-server errors grouped by message. Up to **100** custom rules. Tracks up to **500** unique errors and **500** warnings, plus the top **100** new errors per version, with a window that resets every **6 hours**. Strip changing IDs out of error messages so they group properly. ([Error Report](https://create.roblox.com/docs/en-us/production/analytics/error-report.md), checked 2026-10-23)

## 4. Fix loop
1. Reproduce reliably, keeping the minimal steps.
2. Find the cause: read the stack trace, add temporary prints, use the Script Profiler for lag.
3. Fix the cause, not the symptom. Validate on the server if a RemoteEvent is involved (see Guide - RemoteEvent Security and Server Validation).
4. Re-run the reproduction steps and the related flows (shop, saving, join/leave).
5. Write the bug and fix in the changelog or release notes.

## 5. Release checklist
- [ ] All new features tested in **F5** and in **Server & Clients** with 2+ clients
- [ ] Phone and tablet layout checked in the device emulator
- [ ] Purchases: each pass and product prompts, grants, and **survives rejoin**. `ProcessReceipt` returns `NotProcessedYet` on failure. See Developer Products.
- [ ] Data: join, play, leave, rejoin. Progress saved, no duplicate grants. See Guide - ProfileStore Save System.
- [ ] No new errors or warnings in the Developer Console
- [ ] Policy checks if monetization or content changed. See [[Roblox Policies and Age Guidelines]].
- [ ] Team Test pass with at least one other person for big updates
- [ ] Publish, then watch **Error Report** for the first hours and roll back if a severe error spikes
- [ ] Update notification and event set up if relevant. See [[LiveOps and Events]].

## Related
- [[LiveOps and Events]] · [[Analytics and Retention Metrics]] · [[Commissions and Freelancing]] · [[Business and Growth Home]]
- Skill - Bug Fixing and Debugging · Reference - Common Bugs and Fixes · Skill - Tooling (Rojo, CI, Testing) · Reference - Performance Checklist
- Drive Import: skill_bug_fixing, n_symptom_to_fix_table, g_studio_playtest_emulation, Extras - Bug Fixing

## Sources
- [Studio testing modes](https://create.roblox.com/docs/en-us/studio/testing-modes.md), checked 2026-10-23
- [Developer Console](https://create.roblox.com/docs/en-us/studio/developer-console.md), checked 2026-10-23
- [Error Report](https://create.roblox.com/docs/en-us/production/analytics/error-report.md), checked 2026-10-23
- [LiveOps essentials](https://create.roblox.com/docs/en-us/production/game-design/liveops-essentials.md), checked 2026-10-23
