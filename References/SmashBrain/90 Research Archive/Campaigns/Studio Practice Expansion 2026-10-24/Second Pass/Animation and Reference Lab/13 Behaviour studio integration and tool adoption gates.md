---
title: "13 Behaviour studio integration and tool adoption gates"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 13 Behaviour studio integration and tool adoption gates

Related: [Lab index](INDEX.md) | [09 Rigging workshop as a control-design exercise](09%20Rigging%20workshop%20as%20a%20control-design%20exercise.md) | [10 Action slots need a versioned transfer fixture](10%20Action%20slots%20need%20a%20versioned%20transfer%20fixture.md) | [16 Smaller Claude context with stronger evidence](16%20Smaller%20Claude%20context%20with%20stronger%20evidence.md)

## Primary reference and inspected evidence

[Michael Penta and Nicolas Leclerc, Blender Conference 2025](https://video.blender.org/videos/watch/144b8a50-659e-44ad-a549-c12d7bdd082e). The official description discusses Behaviour Interactive's adoption of Blender. Eight inspected frames include engagement and training material, art-pipeline examples, environment work, technical integration, migration, and tool deployment. At 679.14 seconds the presentation visually separates several integration concerns into numbered columns. The samples establish that adoption is addressed as more than selecting software. They do not provide a complete studio implementation recipe or prove a specific productivity gain.

## Original small-team adaptation

For Claude, a new add-on becomes useful only when its role is clear, its inputs are available, and its result can be checked. Record the installed version, invocation path, supported operations, expected files, failure behavior, and rollback path. A tool listed in a configuration file may still be disconnected or incompatible with the current application session.

Introduce one bounded task for each new capability. For a camera-matching tool, calibrate a controlled reference and inspect the resulting perspective. For an animation exporter, transfer a diagnostic clip. For a material helper, render a test object in the actual target workflow. Keep those tests small enough to repeat after an upgrade.

## Skills versus instructions

A long prompt describing professional standards cannot create an unavailable command or repair a missing importer. Pair each instruction with a concrete operation and evidence. If the agent is told to compare silhouettes, give it a saved camera and a comparison tool. If it is told to preserve foot contacts, give it explicit contact intervals and a measurement method.

Keep the retrieval path short. The task router should point to the relevant operational note, which points to the exact tool and one tested example. Avoid loading every studio study before each small action. The vault is a library; the working context is a selected packet. This reduces unnecessary context while preserving access to deeper evidence when a task needs it.

## Adoption review

After a tool is used, record what changed in the work. Did it reduce a recurring error, make a comparison reproducible, or speed up a repetitive step? If it adds setup cost without improving an observed problem, leave it optional. Installing every plausible add-on is not the same as building a reliable production system.

The current toolkit has concrete local tests and explicit limitations. Its native Claude skills are written on disk, while active-session loading and live Blender connection remain separate checks. This distinction should survive every status report. The conference supplies a primary studio reference; the proposed gates here are a SMASH adaptation, not a claim that Behaviour uses these exact files or procedures.
