---
title: VFX bootstrap compatibility review
tags: [vfx, tools, bootstrap, compatibility, research]
date: 2026-10-14
---
# VFX bootstrap compatibility review

Related: [Deep archive](../INDEX.md), [Existing VFX deep dive](../../../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md), [Tooling research](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/Tooling%20and%20plugins.md)

The owner supplied [this reusable Claude bootstrap](Sources/ROBLOX%20VFX%20-%20ONE-SHOT%20SESSION%20BOOTSTRAP.txt) and asked whether it was included. The exact text was not previously in the vault. It is preserved as reference material, not adopted as a new set of instructions for the current research task. Its embedded setup commands were not executed.

## Already covered

The existing VFX deep dive discusses the authoring plugin, the place-specific EmitModule, client initialization, shared.vfx, actual effect-module behavior, cleanup, and visual/runtime testing. The quality expansion adds version boundaries, cinematic camera cleanup, non-mesh effects, performance, and a focused tool adoption workflow. The useful principle in this bootstrap is to verify the actual environment instead of treating installed filenames or an AI skill as proof of a working runtime.

## Differences found locally

The supplied prompt hardcodes VFX Forge1.4.5 and VFX.rbxmx. The current local Plugins directory contains forge-v2.4.0-rc1.rbxm, MCPPlugin.rbxmx, and RojoManagedPlugin.rbxm. The Forge filename is evidence about the local package name only. It does not prove the toolbar's active version or the version of ReplicatedStorage.EmitModule. The earlier live audit also found differences between the installed runtime and upstream Forge sources. Preserve these distinctions; do not downgrade, replace, or patch Forge to satisfy a hardcoded old prompt.

The expected global Claude skill file at C:/Users/hayks/.claude/skills/roblox-vfx/SKILL.md was not found during this check. That establishes absence at that path, not absence from every possible project, agent, or plugin location. The roblox-vfx knowledge layer and Roblox Studio connection are separate capabilities. No new skill was installed in response to the comparison question.

The attachment contains typographic dashes in command flags. Executable forms would use node --version, npm --version, and npx --version. Its suggested installer flags would require --skill, --global, and --agent rather than a single en dash. The Windows user path also needs the separator after Users. These are text corrections only, not authorization to execute the installer or a verification of that repository's current package interface.

## How to adapt it safely for a future task

Resolve the requested job first: research, prompt writing, asset authoring, or live implementation. Read current SmashBrain rules and preserve the newest owner preferences. For live work, identify the intended place and existing authorization from the conversation. Ask only when either is genuinely unresolved; a reusable prompt should not force the owner to repeat an already explicit choice or authorization.

Inspect a working dynamic Studio launcher before changing it. Check the real exposed runtime rather than requiring every listed shared.vfx field. A runtime interface may differ by version and initialization state. Never substitute a fabricated EmitModule or silently replace a licensed distribution. If the product presents an agreement that specifically requires the owner's acceptance, record that boundary and leave acceptance to the owner.

The bootstrap's saving paragraph differs from this project's current rule: the vault says not to save or publish the place automatically and to leave that action to the owner. Merely authorizing VFX modifications does not override that project-specific saving preference. Keep temporary tests isolated and remove only the objects the test created.

This comparison did not launch Studio, inspect a current toolbar, initialize a runtime, or pass a Play test. Those remain future checks for a concrete VFX implementation. The archive expansion and requested plugin downloads continue independently, with the existing Forge, Blender integration, Figma, GitHub, and Rojo left untouched.
