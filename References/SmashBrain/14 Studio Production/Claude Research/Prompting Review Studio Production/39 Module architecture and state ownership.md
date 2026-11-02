---
title: "Module architecture and state ownership"
tags: [research, claude-campaign, track-f, engineering, luau, architecture, networking]
date: 2026-10-25
---
# Module architecture and state ownership

Related: [Track F index](INDEX.md) · [Luau code review checklist](38%20Luau%20code%20review%20checklist.md) · [Strict typing and contracts](40%20Strict%20typing%20and%20contracts.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

To keep a large, many-version Roblox codebase understandable: every piece of state has one owner, and every module has a clear boundary.

## Mechanism

- **Server is the source of truth.** Roblox's security guidance: the server holds simulation state, rules, progression and critical decisions. Clients render and send input. For each request the server checks the action is possible and allowed, applies it, then replicates. "Never trust the client": exploiters can fire remotes at any rate with any arguments. Threat-model each feature: what is the worst outcome of any value, or of 1,000 calls a second? Keep logic and data in ServerScriptService, not in replicated containers.
- **Module patterns** (community leads): ModuleScripts over `_G`, client/server/shared layout, a single bootstrap, CollectionService managers, state machines or Rodux-style stores for complex state, Rojo plus Git for reviewable diffs.
- **The operating contract:** every consequential state has an owner, a lifetime and a restoration path. Do not let multiple controllers fight the same transform.

## Application to SMASH

- **State ownership table** per feature (put it in the system note):

| State | Owner | Lifetime | Cleanup trigger | Replicated how |
| --- | --- | --- | --- | --- |
| Haymaker active hit | Server SpiderX325 | cast to release | release, cancel, death | attribute or remote to client FX |
| Victim pin | Server | 0.63 s approved hold | release or death | server CFrame |
| Fist trail | Client SpiderXFX325 | cast | end cue or cleanup | none (cosmetic) |

- **Cosmetic vs authoritative:** VFX and animation never decide hits. The server decides and clients present.
- **Versioned modules** (SpiderX325, Skin327, etc.) need one dispatcher per concern, so two versions never both act. LanternBatman327 is a dispatcher example.
- **The disk copy is not the source.** Studio holds the master. Record which copy is authoritative per module.

## Failure checklist

- [ ] Two scripts both set the same Humanoid or CFrame state.
- [ ] A client script decides damage or rewards.
- [ ] A remote has no server-side validation or rate limit.
- [ ] State has no cleanup on death or leave.

## Sources

- [official] Roblox Creator Docs, "Security tactics", https://create.roblox.com/docs/scripting/security/security-tactics. Read via a fetched summary.
- [community lead] DevForum and community guides on Rojo and Git, Rodux, state machines (search summaries), e.g. https://create.roblox.com/docs/projects/external-tools.
- [vault] Studio operating contract, "Make technical ownership explicit". Read.

## Evidence limits

The table rows are illustrative, from Timeline descriptions. The actual SpiderX325 code was not inspected for this note.

## Next exercise

Fill the ownership table for Batman's grapple-and-glide (hold-Space glide) from the actual scripts, and flag any doubly-owned state.
