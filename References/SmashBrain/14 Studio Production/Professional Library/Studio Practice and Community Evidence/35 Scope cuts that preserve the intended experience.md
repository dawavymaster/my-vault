---
title: Scope cuts that preserve the intended experience
date: 2026-10-24
tags: [smash, professional-library, production, planning, scope]
type: applied-study
implementation: false
---

# Scope cuts that preserve the intended experience

Evidence context: [Supergiant Olympic Update account](https://www.supergiantgames.com/blog/hades2-olympic-update/) (previously read primary historical studio account); [Capcom Street Fighter 6 production account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) (previously read primary report text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Reducing scope should protect the experience that makes the feature worth building. Cutting random details can leave a large amount of work that no longer achieves its purpose. Define the feature's essential promise, then distinguish supporting quality from optional breadth. This is a planning method for choosing a coherent deliverable, not an excuse to call unfinished work complete.

Write the minimum convincing experience in concrete terms. For a cinematic ability, it may require clear setup, believable contact, character-specific performance, and a clean return to play. Additional camera angles, environmental destruction, or elaborate secondary effects may be valuable but not equally essential. The hierarchy should follow the actual brief. Do not assume that visual detail is always optional; a recognizable silhouette or material cue may be central to the promise.

For a hypothetical forty-second hero sequence, cutting ten seconds blindly may damage pacing while saving little implementation work. Removing an unsupported location change or a redundant secondary actor may reduce complexity more effectively. Compare the effect of each cut on audience understanding, emotional progression, and dependencies. Preserve the important action phrase rather than shortening every hold and rushing every transition.

Use dependency-aware planning. A seemingly small feature can require new targeting, camera adaptation, asset export, localization, and QA cases. A larger-looking visual detail may reuse an accepted workflow safely. Estimate uncertainty as well as effort. When a dependency is unproven, schedule a small capability test early. Do not hide uncertainty inside an optimistic completion label.

Keep deferred work explicit. State what is included, what is intentionally excluded, why, and what evidence would justify adding it later. Avoid quietly dropping a user requirement and reporting success. If the requested scope cannot be completed, preserve useful finished work and describe the remaining gap honestly. The current task authorization still governs whether publication or live integration is appropriate.

Pass when the reduced scope remains coherent and fulfills its stated promise with evidence. Fail when the deliverable retains breadth but loses contact quality, when unfinished dependencies are disguised as polish, or when the team repeatedly adds new features instead of stabilizing the current one. A smaller complete experience can support expansion; an ambiguous partial system makes later work harder.

**Prompt:** Identify the essential experience and rank dependencies by uncertainty and value. Propose scope reductions that preserve the central promise, not arbitrary percentage cuts. Record deferred work and remaining evidence. Do not claim completion when a required behavior is still missing.

Related:
- [[20 Ability verbs and implementation scope]]
- [[34 Review decisions with explicit authority]]
- [[36 Content acceptance by evidence type]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
