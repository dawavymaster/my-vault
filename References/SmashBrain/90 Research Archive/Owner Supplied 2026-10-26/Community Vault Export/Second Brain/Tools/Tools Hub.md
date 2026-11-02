> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, skill-hub, tools]
checked: 2026-10-24
---
# Tools Hub

Roblox dev tools and GitHub repos, grouped by job. Each entry is a note with purpose, activity (last push), license and a safety line. Star counts and dates are from the GitHub API on 2026-10-24. Check them again before you pin a version.

## Start here: what Claude can actually run
- **Yes, Claude can run these:** Rokit, Wally, StyLua, Moonwave, Luau (CLI); asphalt and rbxcloud (CLI, needs an Open Cloud key); the official Studio MCP and Claude-code-roblox-mcp (MCP, needs Studio open or a plugin click once).
- **Needs a human click first:** Studio plugins from the Creator Store, Blender add-ons, Argon's Studio plugin.
- **Unverified:** pesde, Selene, Lune, roblox-ts, TestEZ, blink, Darklua. Their READMEs show no commands. Check before relying on them.
- Each tool note has a "Claude can use it?" verdict.

## Luau toolchain (lint, format, packages, runtime)
- [[Tool - Rokit]]: pins CLI tools per project
- [[Tool - Wally]]: package manager (registry)
- [[Tool - pesde]]: package manager (Luau and Lune)
- [[Tool - Selene]]: linter
- [[Tool - StyLua]]: formatter (rewrites files in place)
- [[Tool - luau-lsp]]: editor language server
- [[Tool - Lune]]: standalone Luau runtime
- [[Tool - Darklua]]: source transforms and bundling
- [[Tool - roblox-ts]]: TypeScript to Luau
- [[Tool - Argon]]: Studio sync, Rojo alternative
- [[Tool - TestEZ]]: testing (archived)
- [[Tool - Luau]]: language and type checker
- [[Tool - blink]]: networking code generator
- [[Tool - Moonwave]]: API docs from comments

## Animation and building
- [[Tool - Moon Animator 2 (Creator Store)]]: animation plugin
- [[Tool - Eclipse Animator]]: animation plugin
- [[Tool - Lazy Animator]]: animation plugin (uploads need owner approval)
- [[Tool - Roblox Blender Plugin]]: official Blender exporter (Open Cloud keys)
- [[Tool - Rokoko Studio Live Blender add-on]]: Blender mocap retarget
- [[Tool - RBX-Building-Tools (F3X)]]: building tools source (no license)
- [[Tool - Roblox-Plugins (MaximumADHD)]]: plugin collection
- [[Tool - Stravant building plugins]]: GapFill, Model Reflect and similar

## Libraries (code, used in game scripts)
- [[Tool - Matter]]: ECS (archived, last push 2024)
- [[Tool - Charm]]: state management
- [[Tool - Iris]]: immediate-mode UI
- [[Tool - Janitor]]: cleanup
- [[Tool - roblox-lua-promise]]: promises (last push 2024)
- [[Tool - ZonePlus]]: zones (last push 2024)
- [[Tool - sift]]: immutable data utilities
- [[Tool - Flamework]]: framework for roblox-ts
- [[Tool - GoodSignal]]: signals
- [[Tool - Flipper]]: motion (last push 2021, likely stale)
- [[Tool - ProfileService]]: data (predecessor of ProfileStore)
- [[Tool - RbxCameraShaker]]: camera shake (last push 2023)

- [[Tool - @rbxts-trove (npm)]]: Trove port on npm (last publish 2022, probably stale)
- [[Tool - luau-teardown]]: small teardown helper (1 star)
- [[Tool - rbxts-trove (Sleitnick)]]: the Sleitnick repo behind `@rbxts/trove`
- [[Tool - Sera (@rbxts-sera)]]: serialization typings, not a UI library (correction)

Trove: the roblox-ts repo is Sleitnick/rbxts-trove (found via the npm package). Sera: resolved to a serialization library (@rbxts/sera), not a UI library.

## Testing and CI (runs without a human, if Studio is available)
- [[Tool - jest-roblox-cli]]: Jest runner; the studio-cli backend launches Studio headless
- [[Tool - run-in-roblox]]: run a script inside Studio from the terminal (unmaintained per forks)
- [[Tool - place-ci-cd-demo (Roblox official)]]: CI reference (archived)
- [[Tool - Lest (lest-luau)]]: single-binary Luau test runner (CLI). Best new find for Claude-run tests.
- [[Tool - Lute (luau-lang)]]: official standalone Luau runtime (CLI, build from source).
- [[Tool - Lemur (LPGhatguy)]]: old headless Roblox API emulator (2020, reference only).

## More libraries and editor tools
- [[Tool - vide]]: reactive UI library (pushed 2026-10)
- [[Tool - vscode-rojo]]: VS Code extension for Rojo (GUI only)
- [[Tool - luau-polyfill]]: JS-style polyfills (read-only mirror)

Not added on purpose:
- Lemur (headless Roblox test runner): not found on GitHub. The API hit its rate limit during the check, so retry later.
- studio-run: 0 stars, 4 commits, runs with Studio plugin permissions. Too new to trust.

## AI and MCP (connecting Claude to Studio)
- [[Tool - Roblox Studio MCP (official docs)]]: start here, the official setup
- [[Tool - studio-rust-mcp-server]]: Roblox's reference bridge (archived, read it)
- [[Tool - robloxstudio-mcp (boshyxd)]]: npm MCP with about 51 tools (archived)
- [[Tool - Claude-code-roblox-mcp]]: Claude Code bridge (few stars, review first)
- [[Tool - rbxcloud]]: Open Cloud CLI (stale since 2025-03)
- [[Tool - asphalt]]: asset uploader (unproven)
- [[Tool - blender-mcp]]: Blender control (no Roblox export)

Left out on purpose (read before any reuse):
- Auto-installs the Studio plugin silently (princeofscale robloxstudio-mcp, `--auto-install-plugin`).
- License unclear or missing (weppy-roblox-mcp, animation-mcp).
- Too few stars and no repo check (Meganugger roblox-studio-mcp, el4cteo rbx-studio-mcp).

## Rules before you install anything
- Plugins and Blender add-ons run with full access to your PC or Studio. Read the code first.
- Keep Open Cloud keys out of prompts and notes.
- Uploads to Roblox need the owner's approval.
- Pin tool versions in rokit.toml, wally.toml or pesde.toml.

## Also in the vault
- [[Repo - Rojo]]: filesystem sync, the base of the Rojo toolchain (see [[Tool - Rokit]]).

## Related
- [[Second Brain Home]]
- [[Skill - AI-Assisted Dev]]
- [[Skill - Tooling (Rojo, CI, Testing)]]
