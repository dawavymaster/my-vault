---
title: Claude VFX prompt and self-review pack
tags: [vfx, prompt, claude, self-review, non-mesh]
date: 2026-10-25
---
# Claude VFX prompt and self-review pack

## Purpose
A paste-ready brief for Claude (or a smash-vfx helper) to author one SMASH non-mesh effect, plus the self-review it must return. It condenses this track; it doesn't replace the vault's [reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) or the earlier [non-mesh production brief](../../Non-mesh%20Production/Prompts/Claude%20non-mesh%20VFX%20production%20brief.md).

## Mechanism (own words)
Good VFX briefs force decisions in the order professionals make them:
1. gameplay read;
2. tier;
3. phase timing;
4. shape, value and colour hierarchy;
5. layers and carriers;
6. lifecycle;
7. budget;
8. evidence.

The self-review turns professional critique ([12-point pass](13%20Punch%20checklist%20from%20VFX%20critique.md)) into captured, timestamped checks. A score Claude awards itself counts for nothing (project rule).

## Roblox recipe: the authoring prompt
```text
ROLE: SMASH VFX author. Non-mesh only (ParticleEmitter, Beam, Trail, flipbook,
light/camera support). Mesh allowed only for Green Lantern constructs.

0. RETRIEVE: vault INDEX, Rules/Owner preferences (VFX lines), the hero note,
   D Nonmesh VFX Craft INDEX + the matching recipe, Plugin Training (Forge).
   Open the relevant reference footage/images; log path, timestamps, review mode,
   observed lesson, intended adaptation. A filename is not evidence.
1. READ: one sentence - what must the player understand? (where/which way/when)
2. TIER: T0-T4 with the ceiling from note 01 (coverage, duration, particle cap).
3. PHASES: table in seconds from the animation contact frame (t=0):
   anticipation / peak (by 25% of life) / body / dissipation / hard cleanup.
4. HIERARCHY: name the single primary layer; value bands; dominant + accent colour;
   shape family for this hero.
5. LAYERS: table per layer - job, class, carrier/socket, space (body-locked/world),
   Orientation, key properties (Size/Transparency keys, Speed, Drag, Accel,
   LightEmission, LightInfluence, ZOffset), Emit count, EmitDelay.
6. LIFECYCLE: cancel behaviour, missed hit, owner death/teleport, repeat cast,
   pool return time, Clear calls, camera/post-processing restore.
7. BUDGET: live particle peak, beams, lights, flipbook textures; Reduced tier
   (what is dropped, what read survives).
8. OWNER RULES CHECK: non-mesh, no avatar copies on dashes, Gotham no-glow,
   GL aura not outline, craters clear fast, G-only control denial untouched,
   no gameplay timing changes without approval.
9. BUILD in a test place or task-owned copy; never auto-publish.
10. RETURN the self-review below with captures.
```

## The self-review Claude must return
| Check | Evidence required | Pass rule |
|---|---|---|
| Reference receipt | paths plus timestamps viewed | at least 1 relevant clip actually opened |
| Contact sync | 60 fps capture frame numbers | primary within ±1 frame of contact |
| Peak timing | capture | peak by 25% of the effect's life |
| Hierarchy | greyscale frame grab | core brightest; secondary dimmer and under 2x the area |
| Direction and depth | side view at 90° | asymmetric along force; at least 2 depth layers |
| Angles | attacker, victim, side, top captures | read survives all 4 |
| Duration and cleanup | capture plus instance count after 2 s | nothing left after hard cleanup; trails cleared |
| Overlap | 5 back-to-back triggers | still readable; under the budget |
| Effects-off | capture with VFX disabled | animation still reads as the action |
| Reduced tier | capture | the read survives |
| Normal-speed motion | normal-speed video reviewed, not stills only | no pops, jitter or late layers |
| Unverified list | text | every unchecked item named |

Report format: "Built: … Inspected: … Tested: … Failed / fixed: … Unverified: …". Never "perfect", never "done" without the table.

## Failure checklist (for the reviewer)
- The receipt lists files but no timestamps or observations.
- Stills offered as proof of motion quality.
- Layers without carriers or space defined (floating effects).
- No cancellation path.
- The read sentence is missing or vague ("make it cool").

## Sources
- Synthesised from notes [01](01%20Visual%20impact%20must%20equal%20gameplay%20impact.md)–[39](39%20Recipe%20ice%20and%20frost.md) of this track and their cited sources.
- Vault: [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md), [failure-driven authoring protocol](../../Non-mesh%20Production/Expansion%2002/Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), project CLAUDE.md visual-acceptance rules.

## Evidence limits
This prompt hasn't been trialled on a live task yet. Its usefulness needs evaluating on a real effect, not assuming.

## Next test
Use the prompt for the [punch impact recipe](29%20Recipe%20punch%20impact.md) in a test place. Have a smash-reviewer agent check the returned table against the captures, and record what the prompt missed.

Related: [Track index](INDEX.md) · [Punch checklist](13%20Punch%20checklist%20from%20VFX%20critique.md) · [Source ledger and gaps](41%20Source%20ledger%20and%20gaps.md)
