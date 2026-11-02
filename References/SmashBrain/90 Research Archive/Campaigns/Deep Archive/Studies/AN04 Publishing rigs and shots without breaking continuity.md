---
title: "Publishing rigs and shots without breaking continuity"
tags: [research, deep-archive, animation, production, pipeline]
date: 2026-10-14
status: research-and-proposed-exercises
implementation: false
---
# Publishing rigs and shots without breaking continuity

## Evidence reviewed

Cody Winchester's [DillonGoo pipeline talk](https://www.youtube.com/watch?v=aDsyNfISVLA) was sampled through automatic captions at 13:32–16:00 and 35:52–37:50. The passages describe separate artist working areas, publishing tools, consistent naming, and stable asset paths. The recommendation for stable linked names concerns production references; it does not require discarding historical versions. Blue Zoo's [toolkit presentation](https://www.youtube.com/watch?v=JP59Xan_54w) and Sybren Stüvel's [2024 animation-system report](https://www.youtube.com/watch?v=N7micU0YyOw) were inspected at the metadata and chapter level only. The latter is a dated development report, not a current feature-availability guarantee.

The archive's practical question is how to improve a hero without silently changing every shot that uses it. A rig is both an artistic object and an interface. Bone names, control behavior, scale, rest pose, and attachment locations can all be relied on by animation. A visually improved shoulder may still break an existing punch if its local axes change. Treat those dependencies as part of the asset's contract. A production should know whether a change affects appearance only, deformation, control behavior, or the exported skeleton before deciding how broadly to publish it.

## Proposed asset lifecycle

Maintain a clearly identified working state and a clearly identified approved delivery state. The working state can contain experiments, alternative controls, and temporary geometry. The delivery state should expose only the tested result required by downstream scenes. Stable references can point to approved assets while snapshots preserve previous deliveries. This combines reliable links with recoverability. It does not mean every artist must use the same personal folder arrangement, but it does require an agreed place where a shot obtains its dependencies and an unambiguous record of which revision it used.

For each published hero revision, record the rig schema, scale convention, attachment names, and a small compatibility test set. The set can include a neutral pose, an extreme shoulder reach, a deep leg bend, a weapon grip, and one previously approved action. These are not tests that merely mirror code; they exercise the visible agreements that other work depends on. If a change breaks the weapon grip while improving the shoulder, the release note should state that tradeoff and identify affected shots. Silent replacement turns a local improvement into an expensive search for unexplained regressions.

Shot ownership deserves the same clarity. A camera file should not become the accidental master copy of a hero mesh. A lighting experiment should not overwrite the approved animation action. Separate the concerns sufficiently that each contributor can publish a reviewable change, while keeping the scene easy to assemble. The best division depends on team size and tools; an individual creator may need only a few folders and a manifest. The goal is understandable responsibility, not reproducing a large studio's entire infrastructure in a small project.

## Automation with a useful boundary

Automate repetitive decisions only after the rule is clear. Naming exports, collecting dependencies, making playblasts, and checking missing attachments are good candidates because success can be defined. Artistic approval is different: a script can confirm that a hand bone exists, but it cannot prove that the hand convincingly holds a trident. Keep the automated check and the visual review as separate evidence. A green technical report should never be presented as a guarantee of polished animation. Conversely, a beautiful playblast should not hide that the exported asset contains the wrong skeleton.

The proposed migration exercise is to duplicate one approved test scene into an isolated research copy, replace a single asset revision, and compare its compatibility set. Do not use the live game as the first test bed. Record what changed, why it changed, and which dependencies were intentionally preserved. Existing project reversions remain authoritative: research about better rigs is not permission to reintroduce rejected locomotion changes. The archive contains no such implementation. A useful final handoff would include the approved files, a small visual comparison, and a compact dependency record, allowing another agent or artist to continue without rereading a long conversation or guessing which file is safe to use.

Related: [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [Media candidate records](../Records/animation_media_candidates.json).
