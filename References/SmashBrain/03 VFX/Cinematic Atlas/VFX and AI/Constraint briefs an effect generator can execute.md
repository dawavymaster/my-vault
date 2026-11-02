---
title: "Constraint briefs an effect generator can execute"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Constraint briefs an effect generator can execute

**Source basis:** Riot supplies a primary rationale for treating clarity as a constraint. The executable brief structure below is this campaign’s original workflow proposal. [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)

A request for a spectacular effect is too ambiguous for reliable automated authoring. Convert it into a brief containing purpose, spatial anchors, phase boundaries, permitted representations and protected behavior. The brief should say what the viewer must understand and what the generated artifact must preserve. For SMASH, include the approved action timing and the fact that visual work cannot introduce non-G stun, knockdown, anchoring or input denial. Keep locomotion and the established UI outside incidental revision.

Use measurable or inspectable constraints where possible. Specify the source joint, intended camera range, essential threat cue and end conditions. Separate hard requirements from negotiable art choices. A required source-target connection is different from a preference for curling secondary sparks. Ask the assistant to propose two construction paths when a representation is uncertain, with the expected failure of each. This produces a reviewable decision instead of a single opaque script that mixes design, asset creation and live integration.

The failure is an overconstrained prompt that demands exact visual similarity, minimal cost, arbitrary camera freedom and unsupported engine features simultaneously. The assistant may silently violate one requirement while claiming success. Require a contradiction report before authoring. If a baked planar effect cannot satisfy a free-camera requirement, the response should identify that conflict and offer a bounded alternative. If a tool is unavailable, the brief remains useful as an offline design contract; it does not authorize installing software, buying a service or replacing a plugin.

Validate the brief with a dry interpretation: ask a second reader to state the expected artifact, its acceptance checks and what is explicitly outside scope. Compare that answer with the owner's intent. Then generate the smallest prototype that tests the riskiest visual assumption, not the entire final effect. Store the brief alongside its revision and reference evidence card so later refinements do not erase why a choice was made. A useful prompt is a compact production specification with an honest uncertainty list, not a collection of superlatives or a promise of automatic AAA quality.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Reference evidence cards before effect reconstruction](Reference%20evidence%20cards%20before%20effect%20reconstruction.md) · [Effect manifests with stable identifiers and explicit units](Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) · [Geometry Nodes graph contracts and version probes](Geometry%20Nodes%20graph%20contracts%20and%20version%20probes.md) · [Existing study: Assigning one visual responsibility to each effect layer](../../Development%20Studies/VFX%20production/Assigning%20one%20visual%20responsibility%20to%20each%20effect%20layer.md)
