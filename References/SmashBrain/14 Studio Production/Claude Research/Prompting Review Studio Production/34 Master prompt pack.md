---
title: "Master prompt pack (code, animation, VFX, modeling, UI, maps, audio)"
tags: [research, claude-campaign, track-f, prompting, templates, master-prompt]
date: 2026-10-25
---
# Master prompt pack

Related: [Track F index](INDEX.md) · [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md) · [Clear direct prompts](01%20Clear%20direct%20prompts%20and%20motivation.md) · [Art direction prompt patterns](09%20Art%20direction%20prompt%20patterns.md) · [Code prompt patterns](10%20Code%20prompt%20patterns.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Purpose

Ready-to-use prompts Claude can give itself or a helper for each discipline. Each one follows the same structure, so nothing gets dropped: objective, owner's words, reading, references, constraints, process, acceptance and report. Fill the `{braces}`. Wrap long inputs in XML tags as shown in the [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md).

## Mechanism

These prompts apply the Anthropic guidance collected in this track:
- **Explicit, with motivation.** A rule with its reason generalises better.
- **XML sections.** They keep instructions and inputs apart.
- **Grounding.** Quote or extract the relevant evidence first, then act.
- **A runnable check.** A test, a screenshot compared with the target, or an exported clip.
- **Evidence, not assertion.**
- **A fresh reviewer.**

The discipline-specific items come from SMASH rules and this session's failures. Each prompt ends with the same honesty clause.

## Shared preamble (paste at the top of every prompt)

```text
Before working: read SmashBrain/INDEX.md, 99 Vault Administration/Rules/INDEX.md and 99 Vault Administration/Rules/Owner preferences.md (newest dated lines win), then the task note(s) below. Open the actual references; a note summary is not a viewing. Never speculate about a file, clip or image you have not opened. If something is ambiguous and changes the result, ask one specific question with evidence rather than guessing.
Honesty: report only what you inspected and tested. Name the stages checked (source, export, Studio Edit, Play, multi-client) and those not checked. List known defects. No self-awarded scores, no "perfect".
Record: update the hero/system note and add a dated line to History/Timeline.md; unverified work goes to History/Open issues.md.
```

## 1. Code (Luau gameplay system or fix)

```text
<objective>{player promise, e.g. "an accepted hit has exactly one authoritative outcome"}</objective>
<symptom>{trigger, expected, actual, environment, owner words}</symptom>
<scope>{files and modules allowed; out of scope}</scope>
Process:
1. Read the current implementation and every caller of the function you will change (grep). Note the state owner, its lifetime and cleanup path.
2. State the root cause in one sentence before editing. Fix it where all callers route through.
3. Server is authority: validate every remote argument and rate on the server; the client only sends intent and renders.
4. Add the smallest check that fails if the logic breaks (an offline pure-function test, or a Studio run_test or execute_luau assertion).
5. Run it. Test the boundary that could fail (respawn, disconnect, cancel, double-fire, two clients with the network simulator).
Acceptance: test output pasted; for replication, a Server & Clients run; kill switch or rollback noted; backups named *_preNNN.
Avoid: unrequested abstractions, refactors outside scope, hard-coding to pass a test.
```

## 2. Animation (R6 move or cutscene beat)

```text
<objective>{what the move must feel like; owner words verbatim}</objective>
<reference>{clip path + excerpt}; run the Reference study protocol: normal-speed viewing, WIDE pass with floor and shadow, tight pass, beat sheet with support/facing/root travel, read-back against the owner's words.</reference>
<constraints>Rigid R6 (no invented joints). Preserve approved locomotion. G-only control denial except the dated M1/parry and X/C/V exceptions. Eclipse Animator for authoring per the owner tool choice.</constraints>
Process: beat sheet -> key poses (golden poses) on rigid R6 -> support/contact ledger -> timing with anticipation, apex hang and settle -> overlap/successive breaking -> export.
Acceptance: normal-speed exported clip or GIF; side-by-side with the reference at matched beats; airborne beats confirmed by shadow separation; known failure intervals re-checked; effects-off body review.
Diagnose twitches before adding smoothing or keys.
```

## 3. VFX (non-mesh)

```text
<objective>{what the power communicates: origin, direction, threat area, timing}</objective>
<reference>{clip or image + excerpt}; note primary element (the gameplay signal) vs secondary flavour.</reference>
<constraints>ParticleEmitters, Beams, Trails or flipbooks only (Green Lantern constructs excepted). Element colours, no blinding white or heavy bloom, never full-screen, clears fast. VFX Forge for authoring. Do not hide broken animation with effects.</constraints>
Process: layer/phase/carrier sheet -> primary element first, readable at gameplay distance -> secondary layers at lower value and saturation -> impact peak in the first quarter of the lifetime, quick fade -> cleanup on cancel.
Acceptance: capture from the target gameplay camera plus one side view; effects-on and effects-off; a clip at normal speed; emitter cleanup verified after cancel or death.
```

## 4. Modeling, skins and hair

```text
<objective>{character + skin name; owner words}</objective>
<reference>{owner reference images}; APPROVED in-game example to match: {e.g. YellowBatman099}; anti-reference: {e.g. 327 shell skins}.</reference>
<constraints>Slim blocky R6 body; keep the hero's base head pieces; bold flat comic suit as Figma clothing or decal; only thin panels, belt, boots, gauntlets and signature props as meshes; no bulky shells. Hair: best-matching high-quality catalog/UGC hair, never modelled. No text in textures.</constraints>
Process: silhouette comparison with the reference -> flat suit design in Figma with shading, seams and highlights -> minimal props in Blender -> export (FBX Unit Scale) -> import -> Import and orientation sanity checks.
Acceptance: side-by-side candidate | reference | approved example in Play via the real dressing path; front, 3/4 both sides, side; asymmetric witness from the front.
```

## 5. UI

```text
<objective>{screen + the decision the player makes on it}</objective>
<reference>Theme089/Inked Steel; UI327 "Inked Plate" kit; owner banned examples (VIP ACTIVE pill, [VIP] tag, Mega Pack card frame).</reference>
<constraints>Banned: rounded rect with a thin coloured stroke, corner glints, generic glow pills, default fonts. Use the deliberate language: square plates, heavy uneven ink edge, cut corner, solid tab or band, halftone, soft shadow. Design in Figma first.</constraints>
Process: list every state (default, hover, pressed, disabled, empty, loading, long text, error) -> Figma frames bound to tokens -> build in Studio -> check states.
Acceptance: Figma frame link + Studio captures of each state at phone and desktop sizes; side-by-side with the Figma frame; a list of any remaining old-style elements on screen.
```

## 6. Maps and arenas

```text
<objective>{fight experience: routes, cover, verticality, landmark}</objective>
<reference>{images or footage}; current released maps for scale.</reference>
<constraints>High-detail meshes, not part-built blocks; quick-clearing craters; performance on low-end; Injustice tone.</constraints>
Process: route/visibility sketch -> blockout -> walk at player height with several heroes (including flyers) -> art pass -> collision and CanQuery/CanTouch pass -> load measurement.
Acceptance: top-down route image; player-height captures of every lane; spawn and barrier check; before/after memory or frame numbers on matched captures.
```

## 7. Audio

```text
<objective>{what the sound tells the player: hit confirmation, threat warning, character identity}</objective>
<reference>{audio refs}; owner dislikes (e.g. the removed Battle Beast hit sound).</reference>
<constraints>Cue priority and ducking so ultimates stay audible; no obnoxious repeats; moderation-safe assets.</constraints>
Process: cue ownership map (who triggers, priority, max concurrent) -> placeholder -> timing sync to contact frames -> mix in a crowded fight.
Acceptance: a recorded clip of the move in a multi-hero fight; a note of volume and rolloff values; any cue that could stack.
```

## 8. Reviewer prompt (for a fresh helper, any discipline)

```text
You are reviewing, not building. You get the owner's words, the references and the candidate evidence, not the builder's reasoning.
1. From the references alone, list the 3-5 things the owner will look at first.
2. Compare the candidate beside the reference for each. Cite image paths and frame ranges.
3. Run the Pre-ship visual acceptance checklist. For each item: pass, fail or not verifiable, with a file.
Report only gaps that affect the owner's stated requirements or SMASH rules. Do not invent style nits.
```

## Application to SMASH

Store the filled prompt in the task note so it can be reused and improved. When the owner rejects something, add the missing constraint to the matching prompt here, with a date.

## Failure checklist

- [ ] The preamble was dropped to save tokens.
- [ ] Owner words were paraphrased.
- [ ] No approved example or anti-reference was named.
- [ ] The acceptance line names no concrete image or clip.
- [ ] The reviewer prompt received the builder's beat sheet.

## Sources

- [official] Prompting best practices (clarity, context, examples, XML, long-context quotes, overeagerness, hallucination prompt), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [official] Claude Code best practices (verification table, adversarial review step), https://code.claude.com/docs/en/best-practices. Read in full.
- [official] Riot VFX guidance via VFX Apprentice summary, https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips. Read.
- [official] Roblox security tactics, https://create.roblox.com/docs/scripting/security/security-tactics. Read via summary.
- [vault] Owner preferences, Reference-first workflow, Studio operating contract. Read.

## Evidence limits

These prompts are untested as written. They combine documented techniques with project rules. Their effect on first-pass acceptance has to be measured on real tasks.

## Next exercise

Use prompt 4 (modeling) on the next skin and prompt 5 (UI) to convert the remaining rounded hero cards. Record first-pass acceptance and the missing constraints that surfaced.
