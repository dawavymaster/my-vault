---
title: "13 Reproducible source differs from generated cache"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 13 Reproducible source differs from generated cache

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's version-control guide distinguishes source and metadata from generated cache, and explicitly notes that exclusions differ between engine versions. Its Git LFS section describes external storage of large-file contents. These are reference concepts, not permission to change global Git settings, install extensions, rewrite history, or apply Godot ignore patterns to a Roblox project.

## Original SMASH exercise

Choose one finished ability package and classify every file needed to reproduce it: authored scene, exported mesh, texture source, animation source, import recipe, code, configuration, review receipt, and generated cache. State which file is authoritative for each decision. A cache can speed work but should not be the only surviving copy of a required source.

Rehearse reconstruction in an isolated destination using a manifest. Compare exported hashes where byte identity is expected and semantic measurements where a tool legitimately produces non-identical serialization. Record tool versions and options. If the result cannot be rebuilt without an undocumented local file, the handoff is incomplete even if the original machine still displays it correctly.

For binary files, verify whether a repository contains actual content or only a pointer. A clean checkout with missing large-file objects is not a complete asset package. Check the local availability of the files required by the fixture without uploading or changing storage policy. Preserve any existing repository conventions and owner preferences.

## Review and rollback

Bind approval to a complete package revision rather than a folder name. If a model, animation, or VFX dependency changes, identify which checks must be repeated. A small material edit may not require every gameplay test, but it may require a target-engine visual review. A renamed marker may require timing and lifecycle checks even when the exported file remains small.

Reverting should restore a compatible package, not just one script. Keep source, compiled definition, import metadata, and required assets aligned. A prior render can help compare appearance, but it cannot stand in for the actual recoverable files. Do not delete newer work to demonstrate rollback; use isolated copies or the repository's approved reversible workflow.

## Acceptance and Claude prompt

A pass reconstructs the declared package in isolation, identifies missing dependencies precisely, and distinguishes source from reproducible generated outputs. It reports which files were only checked for presence and which were actually opened, imported, or tested. The manifest should be useful to another developer who did not participate in the conversation.

“Classify this package's source, recipe, dependencies, caches, and review evidence. Reconstruct it in an isolated destination and verify the files are real content rather than unresolved pointers. Propose a compatible rollback package without changing global settings or rewriting history. Document the smallest evidence set the next Claude task needs to continue safely.”

Source: [Godot 4.7 reference](../Reference/tutorials/best_practices/version_control_systems.md). Review scope: Full source page read: version-sensitive exclusions, import metadata, line endings, and Git LFS concepts.

Related: [Bridge index](INDEX.md) · [09 Import recipes are part of the asset](09%20Import%20recipes%20are%20part%20of%20the%20asset.md) · [07 Parallel authoring needs an explicit commit boundary](07%20Parallel%20authoring%20needs%20an%20explicit%20commit%20boundary.md) · [Library index](../INDEX.md).
