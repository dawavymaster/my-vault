---
title: "Agent Skills packaging and existing Claude plugins"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Agent Skills packaging and existing Claude plugins

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Instruction and workflow packaging. **Readiness:** Existing project skills and Claude plugin installations detected. **Cost basis:** Local instructions consume context; provider usage remains separate. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## What the format provides

Agent Skills use a SKILL.md entry with optional scripts, references and assets, allowing detailed resources to load when relevant. Claude plugins can package skills, agents, hooks and MCP connections. Packaging instructions does not train model weights or grant application access. [Skills specification](https://agentskills.io/specification) · [Claude plugins](https://code.claude.com/docs/en/plugins)

## Local evidence

The inspected Claude installation record lists Superpowers 7.0.0, Figma 2.2.157, ponytail 4.10.3, roblox-dev 0.1.0 and roblox-studio at its recorded revision. These are installation records, not proof that every component is enabled in a current Claude session. The Codex directory showing Superpowers as uninstalled does not justify reinstalling it into Claude.

## Better packaging for this project

Keep the existing animation-evidence, Blender-reference, knowledge-training and performance-evidence skills as narrow entry points. Each should route to the relevant current note, execute an appropriate check and save evidence. A giant always-loaded instruction file is a poor substitute for a small trigger plus a reliable test script.

For an animation task, the entry point should retrieve the approved rig and locomotion constraints, inspect the asset, compare reference poses and produce a review capture. For optimization, it should retrieve the scenario and measurement contract, identify the bottleneck and compare the same workload. Neither task benefits from loading unrelated monetization or publishing instructions simply because they exist in a studio-wide pack.

## Acceptance exercise

Use held-out prompts for animation, VFX, profiling, UI and a simple text correction. Check that the relevant skill activates, unrelated ones stay quiet, and any implementation claim links to actual output. Measure unnecessary reads, tool calls, corrections and context use alongside quality. A workflow that saves tokens by skipping visual review fails the quality requirement.

Recommended next step is evaluating existing triggers and evidence handoffs before adding another general agent framework. No plugins, hooks, permission rules or model settings were changed during this research. Treat user intent and current project rules as controlling context; an imported skill does not override them.

Related tools: [Claude MCP scope and version compatibility](C07%20-%20Claude%20MCP%20scope%20and%20version%20compatibility.md) · [Existing SQLite vault retrieval](C11%20-%20Existing%20SQLite%20vault%20retrieval.md)
