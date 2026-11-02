---
title: "Luau code review checklist"
tags: [research, claude-campaign, track-f, engineering, luau, code-review]
date: 2026-10-25
---
# Luau code review checklist

Related: [Track F index](INDEX.md) · [Code prompt patterns](10%20Code%20prompt%20patterns.md) · [Module architecture and state ownership](39%20Module%20architecture%20and%20state%20ownership.md) · [Strict typing and contracts](40%20Strict%20typing%20and%20contracts.md)

## Purpose

To review Luau changes (by Claude, a helper, or the roblox-reviewer agent) against a consistent standard before they go into the live place.

## Mechanism

**Google's code review guide** lists what a reviewer looks for:
- design (does it belong, does it fit the system);
- functionality (intended behaviour, edge cases, concurrency, user-visible effects);
- complexity (over-engineering, speculative features);
- tests that would fail if the code broke;
- clear names, and comments that explain *why*;
- style per the guide, with personal preferences marked "Nit";
- consistency, documentation updates and context beyond the diff;
- reading every line;
- not accepting changes that degrade code health;
- praising good things.

**The Roblox Lua style guide** (roblox.github.io) adds:
- file order: purpose comment, services, requires (sorted and grouped), constants, module body, return;
- PascalCase for classes and Roblox APIs, camelCase for locals and functions, LOUD_SNAKE_CASE for constants, a `_` prefix for private members;
- metatables only for classes and typo guards;
- don't yield on the main task unexpectedly;
- fallible functions return success and result (or a Promise), with `pcall` around throwing calls and a comment on the expected errors;
- early-return validation blocks.

## Application to SMASH: review checklist

1. **Player promise** stated and met. Server authoritative ([Module architecture](39%20Module%20architecture%20and%20state%20ownership.md)).
2. **Remotes:** every argument type- and range-checked on the server. Rate limits. The first argument is the only trusted one (Player).
3. **State:** one owner per state. Cleanup on death, respawn, leave and cancel. No leaked connections or emitters.
4. **Callers:** all callers of changed shared functions checked.
5. **Yields and races:** no unexpected yields in hot paths. Double-fire is safe.
6. **Control-denial rule:** no non-G move silently stuns, anchors or locks input (dated exceptions only).
7. **Kill switch and backup** present for new systems. Rollback path recorded.
8. **Check:** a test or assertion that fails if broken, actually run.
9. **Style:** naming, file order, `--!strict` where feasible.
10. **Scope:** no unrelated refactors. Nits marked as such.

## Failure checklist

- [ ] Review read only the diff, not the callers or the file context.
- [ ] Reviewer passed code it did not understand.
- [ ] Style nits blocked a correct fix.
- [ ] No check was run.

## Sources

- [official] Google Engineering Practices, "What to look for in a code review", https://google.github.io/eng-practices/review/reviewer/looking-for.html. Read via a fetched summary.
- [official] Roblox Lua Style Guide, https://roblox.github.io/lua-style-guide/. Read via a fetched summary.
- [official] Roblox security tactics, https://create.roblox.com/docs/scripting/security/security-tactics. Read via summary.

## Evidence limits

Google's guide is for a large monorepo culture. SMASH is a single live place edited by MCP. The style guide is Roblox's internal one and is not mandatory for experiences.

## Next exercise

Run this checklist on the Spider325X server module (SpiderX325) and record findings without changing code unless asked.
