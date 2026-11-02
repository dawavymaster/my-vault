---
title: FPS encounters and trustworthy combat feedback
date: 2026-10-24
tags: [smash, professional-library, genre-fps, combat, optimization]
type: applied-study
implementation: false
---

# FPS encounters and trustworthy combat feedback

Evidence context: [Roblox client-server boundary guidance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md) (selected primary technical sections); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

An FPS prototype needs agreement among aim, visible contact, authoritative results, and player feedback. A satisfying weapon presentation cannot compensate for unclear hit outcomes or an encounter that offers no meaningful positioning choices. This playbook proposes a small evidence-driven FPS exercise. It does not import a shooter's rules into SMASH or claim a particular networking model has been implemented.

Define the loop as locate, position, expose, aim, commit, interpret the result, and reposition. Specify what makes exposure worthwhile and what information allows a player to judge risk. A weapon should have a role in that loop beyond its visual style. Distinguish close pressure, controlled precision, area denial, or another intended purpose without assigning unsupported real-world claims to fictional weapons.

Build one encounter with two useful positions and a clear obstruction. Test a stationary target first, then movement and partial cover. Record what the shooter sees, what the target sees, and what the authoritative result says when implementation is available. Do not trust a client-provided damage claim. Current official boundary guidance should inform validation, while the actual game needs inspected rules for eligibility and feedback.

Separate aim difficulty from feedback ambiguity. A miss can be fair but poorly explained. A hit can register correctly while its visual effect appears offset. Ask participants what they think happened before showing internal evidence. Their interpretation can identify presentation defects without proving the underlying collision wrong. Keep those conclusions separate so the team does not change accuracy merely to hide an unclear impact cue.

Optimization must protect responsiveness and useful visibility. Profile the same firefight with representative effects and scene geometry. Do not test only a weapon firing into an empty wall. Inspect costs associated with repeated shots, lingering effects, simulated objects, and UI updates. A cheaper version should retain muzzle direction, contact meaning, and important threat cues rather than remove information indiscriminately.

QA should cover repeated input, reload or equivalent resource transitions if present, death during an action, target loss, and interaction near cover. Test relevant devices and camera settings. Avoid declaring competitive fairness from one local session. Document latency or multiplayer evidence only when actually observed, and distinguish a proposed test from a completed one.

Pass when encounter choices, authority, and presentation agree in the selected cases. Fail when hit feedback is used as the authority to damage, when effects obscure opponents, or when performance improvement comes from weakening essential cues. Ethical progression should avoid hiding a functional advantage behind unclear purchase terms; any economy belongs in a separate review.

**Prompt:** Define weapon role and exposure decisions, then compare visible and authoritative outcomes in a controlled encounter. Validate requests, profile a representative firefight, and separate feedback ambiguity from accuracy problems. Report only tested networking and device conditions.

Related:
- [[26 Destructibility and surface promises]]
- [[37 Economy integrity and understandable transactions]]
- [[30 Performance experiments with comparable scenes]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
