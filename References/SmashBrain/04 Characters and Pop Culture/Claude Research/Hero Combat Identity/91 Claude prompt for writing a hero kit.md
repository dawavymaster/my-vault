---
title: Claude prompt for writing a hero kit
tags: [research, prompt, hero-identity, kit-design, claude]
date: 2026-10-25
status: prompt
implementation: false
---

# Claude prompt for writing a hero kit

**Purpose:** a copy-paste prompt that makes Claude (or a helper agent) produce a SMASH hero kit or kit rework in the same shape as the 42 packets in this track, respecting current rules and checked against the roster. It produces a **design document**, not code or animation.

## Mechanism
The prompt forces four things that generic "design a moveset" prompts skip: reading current rules first, separating sourced facts from proposals, converting control effects to rule-legal forms, and checking collisions against the roster matrix. It ends with a self-review table so mistakes are caught before the owner sees them.

## The prompt (copy from here)

> You are designing a combat kit for **[HERO]** in SMASH Universe, a Roblox fighting game with blocky R6 heroes, a 4-hit M1 string, abilities on X, C and V, an ultimate on G and a special on RMB.
>
> **Read first, in this order:**
> 1. `SmashBrain/99 Vault Administration/Rules/Owner preferences.md` (combat, VFX, body, locomotion lines; newer dated lines win).
> 2. `SmashBrain/04 Characters and Pop Culture/Claude Research/Hero Combat Identity/00 Current combat rules as kit constraints.md` and `01 Translating fighting-game moves into SMASH keys.md`.
> 3. The hero's note in `SmashBrain/04 Characters and Pop Culture/SMASH Roster/` and dossier in `SmashBrain/04 Characters and Pop Culture/Quality Expansion/Characters/`.
> 4. `90 Roster differentiation matrix.md`, `03 Archetype taxonomy`, `05 VFX colour language and collisions` and the family note that fits the hero.
>
> **Hard rules (do not break):**
> - Only G may stun or knock down. X, C, V and RMB may damage, push, launch (land on feet), slow, pull and hold for at most 0.35 s.
> - M1: four hits, 4th is the finisher, 0.3 s hitstun, 1.1 s pause after the string. Do not change contact seconds; identity lives in presentation.
> - All effects are non-mesh (ParticleEmitters, Beams, Trails, flipbooks) except Green Lantern constructs. Props and weapons stay meshes.
> - Same blocky R6 body for every hero. Stylised locomotion layers on Movement Pack 322; fliers are unchanged.
> - No text, letters, numbers, links or handles in any texture, flipbook or cutscene sign.
> - Hair is always a real Roblox catalog hair, never modelled.
> - Quote catalog cooldowns as pre-scale (live = ×1.38).
>
> **Research:** use official pages for identity facts and fighting-game sources (Injustice, MK, MvC, Smash, DBFZ wikis, frame data) for move vocabulary. Label community sources as community. Don't invent frame data. Say what you couldn't access.
>
> **Write these sections:**
> 1. Purpose (one line) and archetype (primary/secondary).
> 2. Identity anchor (sourced facts, in your own words).
> 3. Source move vocabulary (with frame data where it exists).
> 4. Stance and body language.
> 5. Current SMASH kit and a rule audit.
> 6. Key-by-key feel table (M1, X, C, V, G, RMB), using the conversion table for any control effect.
> 7. Pose ledger: 4–6 poses in the notation from `06 R6 pose ledger notation for packets.md` with support foot and hold frames.
> 8. VFX palette: core/body/edge hex, carriers, and what it must not be confused with.
> 9. Counterplay in T/A/W/P/I form (`07 Counterplay grammar.md`).
> 10. G cutscene beats (`08 G cutscene beat template.md`), original, not a copy of any game's super.
> 11. Failure checklist (4–6 hero-specific items).
> 12. Sources and what you actually read; evidence limits; one next exercise.
>
> **Self-review before answering (fill this table):**
>
> | Check | Pass? | Note |
> |---|---|---|
> | No stun/knockdown/freeze on X, C, V, RMB | | |
> | All holds ≤ 0.35 s | | |
> | Differs from every matrix row on ≥ 2 columns | | |
> | No VFX hue + shape collision with the family | | |
> | Every pose names a support foot | | |
> | No pose needs an elbow, knee or wrist | | |
> | No text in any texture | | |
> | Sources labelled; nothing claimed as watched that wasn't | | |
> | Cooldowns labelled pre-scale | | |
>
> Do not edit the game, Studio or Blender. Output the document only. If the hero's identity depends on a mechanic the rules forbid, propose two legal alternatives and mark it as an owner decision.

## Failure checklist
- [ ] The prompt is used without the hero's current note (old catalog values go unaudited).
- [ ] Output skips the self-review table.
- [ ] Output claims footage was watched.
- [ ] Output copies a fighting game's super as the cutscene.

## Sources and what was read
- This track's notes 00–08 and 90; [F prompt pack (wave 1)](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md) for prompt structure; [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits and next exercise
The prompt hasn't been run yet. **Exercise:** run it for one hero not in this track (for example Black Panther or Thor), score the output with the self-review table, and fix the prompt wherever it failed.

Related: [Track index](INDEX.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md) · [00 Rules as constraints](00%20Current%20combat%20rules%20as%20kit%20constraints.md) · [06 Pose notation](06%20R6%20pose%20ledger%20notation%20for%20packets.md)
