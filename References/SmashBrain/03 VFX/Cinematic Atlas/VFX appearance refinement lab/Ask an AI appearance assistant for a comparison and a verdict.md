---
title: "Ask an AI appearance assistant for a comparison and a verdict"
tags: [research, vfx, appearance, ai, verification]
date: 2026-10-16
status: offline-tested-runtime-untested
---

# Ask an AI appearance assistant for a comparison and a verdict

A useful AI appearance task begins with a visible defect and a constrained proposal. Here the defect is the segmented blue body behind a moving cyan head. The proposal is to widen the body while preserving the original action. The assistant must produce a comparison that can disprove its own proposal, not merely generate a more elaborate image. The actual result is mixed: more body, persistent beads, and unresolved weakness on light backgrounds.

An original authoring prompt for this case is: archive the existing renderer and long-lifetime specification; reproduce the prior baseline; change only the trail width amplitude from 2.8 to 4.6 pixels; keep all clocks, path coordinates, birth identities, drift, color and head parameters fixed; render matched native RGBA frames; compare complete and trail-only layers on light and dark backgrounds; then state what became better, worse or unchanged. Do not add bloom, new sparks or a camera move to make the wider version look successful.

The prompt should distinguish unchanged inputs from unchanged output. Per-segment opacity is preserved, but wider masks overlap differently and change the final alpha field. Head-only pixels are equal, but the head's apparent prominence can still change beside a heavier body. A reviewer who overlooks those relationships may incorrectly report either an invalid experiment or a guaranteed improvement. The right question is whether the observed differences follow from the one declared intervention.

Require reproducible evidence with a bounded scope. This package saves an unmodified copy of the original renderer, both parameter files, thirty-two native frames, two atlases, diagnostic sheets and test reports. Sixteen baseline frames intentionally repeat the prior control and are not new external references. A separate process reproduces all saved frames and checks their row-major atlas placement. Deliberate cell replacement and gutter contamination are detected, so the export checks demonstrate specific failure detection rather than merely reporting that files exist.

The assistant's verdict should use visual language before numerical summaries. The wider body looks heavier and more rounded; it still resembles linked pieces in the inspected moments. Old residue is more apparent on dark backgrounds and still weak on light ones. Small display tiles hide some segmentation without fixing construction. Counts and hashes support this record, but none are an aesthetic score, a claim of realism or proof that a player can read the effect in combat.

If the proposed change does not solve the stated problem, preserve it as evidence and propose the next isolated question. A continuity experiment could alter construction; a contrast experiment could alter color; a hierarchy experiment could change the relationship between core and body. Do not combine all three and then claim to know which repair worked. The current lab intentionally stops after one authoring intervention and a separate display-size diagnostic.

For SMASH Universe, finish the handoff with explicit authority boundaries. These are original offline authoring experiments and research notes. No Roblox effect was imported, no live game was changed, and no installed AI model was trained. Approved locomotion and interface behavior remain outside this appearance exercise. Any later stun, anchoring, dragging, knockdown or other denial of control still follows the G-only rule. The vault makes the reasoning and artifacts available to future assistants; it does not alter their underlying model weights.

## Evidence and scope

[Width comparison](Artifacts/width-comparison.png) · [Trail-only comparison](Artifacts/trail-only-comparison.png) · [Minification comparison](Artifacts/minification-comparison.png) · [Experiment](Artifacts/experiment.json) · [Independent export checks](Artifacts/independent-audit.json)

Primary sources consulted for the runtime and production boundaries: [Roblox trails](https://create.roblox.com/docs/effects/trails) · [Roblox Trail source documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Trail.yaml) · [Riot clarity principles](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)

Related: [A wider streak can make its beads more obvious](A%20wider%20streak%20can%20make%20its%20beads%20more%20obvious.md) · [A stronger trail body can compete with its moving head](A%20stronger%20trail%20body%20can%20compete%20with%20its%20moving%20head.md) · [Four-clock authoring brief](../Moving%20VFX%20lab/An%20AI%20moving-effect%20brief%20needs%20four%20separate%20clocks.md) · [AI timing verdict example](../Phase-preserving%20VFX%20lab/An%20AI%20sampler%20must%20report%20timing%20failures%20separately%20from%20image%20gains.md) · [Study index](INDEX.md)
