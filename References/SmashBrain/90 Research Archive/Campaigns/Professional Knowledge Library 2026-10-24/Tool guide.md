---
title: Professional Knowledge Library tool guide
date: 2026-10-24
tags: [training, retrieval, optimization]
type: operational-guide
---

# Retrieval and tool guide

Related: [Library index](INDEX.md) · [Operational Training](../../../14%20Studio%20Production/Professional%20Library/Operational%20Training/INDEX.md) · [Existing task router](../../../14%20Studio%20Production/Studio%20Playbook/Task%20router.md) · [Tool README](../../../../Tools/StudioKnowledge/README.md)

The local search tool indexes the vault's Markdown for focused retrieval. It returns a small number of paths, excerpts, domain labels and current-file hash checks. It does not execute reference code or send vault contents to a service. The database is derived data outside the vault, so it adds no artificial graph nodes.

```powershell
& 'C:/Users/hayks/AppData/Local/Programs/Python/Python312/python.exe' 'C:/Users/hayks/OneDrive/Documents/RobloxGames/Tools/StudioKnowledge/knowledge.py' --query 'foot contact' --domain studio --limit 5
```

Use `--query 'horror' --domain studio` for genre guidance, `--query 'AudioContext' --domain web` for browser audio tooling, or `--query 'AnimationTree' --domain godot` for comparative engine concepts. Default search requires all terms; `--any-term` broadens it. Open the selected complete note and current project rules. Result hashes detect changed returned files; they do not discover new files. Rebuild with `--build` after intentional library updates. The default invocation does not launch agents or modify a game.

The [performance comparison tool](../../../../Tools/StudioKnowledge/performance_review.py) accepts prepared before/after JSON frame-duration samples and declared context. It reports median and tail frame times, spikes and budget misses, and flags incomparable conditions or missing quality checks. It does not collect measurements, parse all profiler formats, establish causality, or certify a game. Read the [schema and limitations](../../../../Tools/StudioKnowledge/README.md) before use. Synthetic test data must remain labeled synthetic.

Two native Claude Code skills were added at the project root: [studio-knowledge-training](../../../../.claude/skills/studio-knowledge-training/SKILL.md) and [studio-performance-evidence](../../../../.claude/skills/studio-performance-evidence/SKILL.md). They route tasks to current project rules, focused research, genre-specific design and measurable acceptance. Existing animation and Blender skills remain in place. These files do not prove an already-running Claude session has reloaded them; verify their availability in that session. No model, account, security or permission settings were changed.

The production method is deliberately demanding about evidence and economical about context. Retrieve only what resolves the present uncertainty, but preserve necessary visual and runtime checks. A long API manual can support a design decision; it cannot replace a playtest, contact review, latency test or a measured optimization experiment.
