---
title: "GitHub releases and unmerged features"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# GitHub releases and unmerged features

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Snapshot, not a permanent compatibility promise

The public GitHub API was read for three creator repositories: riftkuro/eclipse-video, riftkuro/eclipse-blender and zilibobi/forge-vfx. Selected release notes and issue bodies were reviewed. Downloaded repository software was not installed or executed. The source ledger preserves retrieval time and the exact URLs.

Eclipse Video v1.7.11 says it should address most stuttering; v1.7.9 describes a timeline-sync frame-skipping fix and a changed connection requirement. These statements concern the companion application, not proof that the animation plugin or an exported clip is defect-free. [v1.7.11](https://github.com/riftkuro/eclipse-video/releases/tag/v1.7.11) · [v1.7.9](https://github.com/riftkuro/eclipse-video/releases/tag/v1.7.9).

The video repository has open reports about synchronization, copy/paste/keyframes and Linux availability. Their scope varies and the synchronization report has no body. A proposed double-update prevention change is an open pull request. The Blender repository returned no issues in the inspected all-state query; this does not establish zero bugs. [Video issues](https://github.com/riftkuro/eclipse-video/issues) · [Proposed updater change](https://github.com/riftkuro/eclipse-video/pull/4) · [Blender issues](https://github.com/riftkuro/eclipse-blender/issues).

Forge's v2.4.0 release notes include emit-environment Clear, enabled-effect behavior and flipbook-caching fixes. v2.3.0 includes recolor/retime/resize methods. Closed packaging reports describe a duplicate pkg instance and a project-name mismatch. A closed issue alone does not establish that the user's installed artifact includes a correction. [v2.4.0](https://github.com/zilibobi/forge-vfx/releases/tag/v2.4.0) · [v2.3.0](https://github.com/zilibobi/forge-vfx/releases/tag/v2.3.0) · [Packaging issue 2](https://github.com/zilibobi/forge-vfx/issues/2) · [Packaging issue 3](https://github.com/zilibobi/forge-vfx/issues/3).

Most importantly, Pause/Resume/IsPaused are described in an **open proposed change**, not an established release contract. Do not generate SMASH scripts that call those methods merely because search found the proposal. [Forge pull request 1](https://github.com/zilibobi/forge-vfx/pull/1).

## Original production rule

Keep four separate fields in a task packet: editor version, export format/version, runtime source fingerprint, and optional companion version. A single label such as “Forge installed” cannot answer all four. Before adopting a method, identify its declaration in the actual runtime, its expected arguments, its return value, and the lifecycle owner that calls it. If any are unknown, stop that branch of implementation and use the verified route.

For slow-motion cinematics, do not assume a proposed pause feature solves synchronization. The authored timeline, animation playback speed, particle lifetime, delayed cues, beam texture motion, camera shake and audio may have separate clocks. Write the desired behavior for each clock, then choose an implementation that the current versions support. Never pause authoritative combat accidentally because an effects preview needs a freeze frame.

Do not update production packages during a research task. A future update should be evaluated in a copy with one representative burst, beam, looping effect, cancel/replay case and existing move. Retain the old fingerprint so regressions are attributable. This is a proposed validation protocol, not a completed migration.
