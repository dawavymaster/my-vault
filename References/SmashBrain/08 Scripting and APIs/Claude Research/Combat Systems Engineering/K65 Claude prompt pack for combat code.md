---
title: K65 Claude prompt pack for combat code
tags: [research, combat, prompts, claude, workflow]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K65 Claude prompt pack for combat code

**Purpose:** copy-ready prompts for Claude (or a helper agent) writing or reviewing Smash Universe combat code, with the rules and evidence requirements baked in. Each prompt ends with what the handoff must contain.

## Mechanism
A prompt works when it carries the current rules, names the exact notes to read, forbids the known failure (editing from the stale export, unauthorized live changes), and states the evidence the handoff must contain. Each prompt below routes to the K notes instead of restating them.

## Application: shared preamble (paste first in every combat prompt)

> You are working on Smash Universe, a Roblox R6 superhero brawler. Before code: read `SmashBrain/INDEX.md`, `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, `08 Scripting and APIs/SMASH Production/Code map.md`, `09 Physics and Networking/SMASH Production/Remotes and events.md`, and `08 Scripting and APIs/Claude Research/Combat Systems Engineering/INDEX.md` plus the K notes named below. Current combat rules (re-check the dated lines, newer wins): only G knocks down or stuns, except M1 hitstun 0.3 s, parry stun 0.35 s, X/C/V grab/pull freeze capped at 0.35 s, and the approved Spider-Man X carry; M1 finisher on the 4th hit; 1.1 s pause after a full M1 string; no endless lock when attackers alternate; Q is a 2 s movement dash with no damage; cooldown values in notes are pre-scale, runtime scale x1.38; all VFX are non-mesh (particles, beams, trails, flipbooks) except Green Lantern constructs. The server is authoritative: remotes carry intent only. Do not change the live place, publish, or touch Blender unless the owner explicitly asked in this task. Read the live script before editing; the `Blender/Cine189` export is older than the current tuning. Record every change in the vault (hero/system note + `99 Vault Administration/History/Timeline.md`), and put unverified items in `99 Vault Administration/History/Open issues.md`.

## P1: New ability (server + client)
> Using K35, K57, K14, K18 or K11/K12, K46-K48, K32 and K64: implement `<Hero>.<Slot>` as described in `<hero note>`. Output: (1) a move-data entry in the K57 schema, (2) the server function that only uses the shared hit path and the activation/cleanup pattern from K45, (3) the client presentation reading the cue (non-mesh VFX), (4) the K58 lint passing for this move, (5) unit asserts for any pure logic. State which owner rule each control effect relies on. Handoff: files changed, lint output, asserts run (with output), what was tested in Studio and at which Network Simulator presets, remaining defects.

## P2: Hitbox bug report
> A player reports `<symptom>` on `<move>`. Using K08-K13, K16, K22 and K24: (1) read the live hit code for this move, (2) state which query is used and its blind spots, (3) reproduce in a copy with the debug visualizer at Wired and 4G, recording attacker, victim and server views, (4) propose the smallest fix at the root cause in the shared function, not a per-move patch, (5) prove it with the same recordings. Do not enlarge hitboxes to hide latency problems.

## P3: Remote hardening
> Using K27-K30 and K64: list every `OnServerEvent`/`OnServerInvoke` handler touched by combat, then for each give validation status (types, finiteness, closed sets, context), rate-limit status and yield-before-validate risk. Fix in one shared admission function. Handoff: table before/after and malicious-payload asserts.

## P4: Knockback or ragdoll change (G only for knockdown)
> Using K46-K51: implement `<effect>` with an explicit ownership plan (who owns the victim during each phase and when ownership returns), a mover removal deadline with generation guard, wall/ground sweep, and cleanup on death. Confirm the move is a G or a documented exception. Handoff: 2-client capture at 4G from victim and bystander views, measured distance spread, and any stutter observed.

## P5: State machine or combo change
> Using K35-K42: express the change as rows in the K35 table and fields in move data. Update the pure resolver and its asserts first (failing test, then fix). Check the alternation budget (K37) and post-string pause. Handoff: resolver diff, assert output, harness scenario results (K61) if available.

## P6: Netcode review of a proposal
> Using K03, K07, K19-K26: evaluate `<proposal>`. Compute the K19 latency table at Wired, Wi-Fi, 4G and 3G, state whose screen wins per K25, list what it costs defenders, and say whether it needs server authority (beta) or determinism. Recommend the smallest step with a measurable acceptance test.

## P7: Reviewer prompt (independent check)
> Review this combat change against K66 and K64. You did not write it. Read the diff and the live context, run the provided asserts, and report concrete defects with file and line, missing evidence, and rule violations. Do not accept screenshots as proof of motion quality, and do not accept "tested" without preset, views and numbers.

## Failure checklist (for the prompter)
- Prompt omits the dated owner rules or says "G-only control" without the exceptions.
- Prompt asks for a fix but not for evidence.
- Helper edits from the export instead of live.
- Visual claims accepted from code alone.

## Sources
- This track's notes K01-K64 (the prompts route to them).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) and project `CLAUDE.md` (read for rules and evidence requirements).
- [F Prompting Review Studio Production](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md) (format precedent).

## Evidence limits
Prompts have not been trialed; refine after the first real use.

## Next exercise
Use P2 on the next real hit complaint and record what the prompt missed.

Related: [K Combat Systems Engineering](INDEX.md) · [K66 Combat code review checklist](K66%20Combat%20code%20review%20checklist.md) · [K64 Combat exploit checklist](K64%20Combat%20exploit%20checklist.md)
