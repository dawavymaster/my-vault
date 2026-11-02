> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, skill-hub, tools, moc]
checked: 2026-10-25
---
# Claude Roblox Dev Stack

Map of the tools Claude can use while building a Roblox game, in the order a project uses them. Each link goes to a checked note with a "Claude can use it?" verdict.

## 1. Connect Claude to Studio
- [[Tool - Roblox Studio MCP (official docs)]]: start here. Built into Studio.
- [[Tool - Claude-code-roblox-mcp]]: third-party bridge for Claude Code.
- [[Tool - rbxcloud]]: Open Cloud CLI for asset and publish calls (owner approval first).

## 2. Set up the project
- [[Tool - Rokit]]: pin tool versions per project.
- [[Tool - Wally]] and [[Tool - pesde]]: packages.
- [[Tool - roblox-ts]]: TypeScript route, if the project uses it.

## 3. Write code
- [[Tool - luau-lsp]]: language server.
- [[Tool - Zap]] or [[Tool - blink]]: networking code generators.
- Libraries: [[Tool - Charm]] (state), [[Tool - Janitor]] (cleanup), [[Tool - ProfileService]] (data).

## 4. Check code
- [[Tool - Selene]]: linter. [[Tool - StyLua]]: formatter (commit first).
- [[Tool - Lest (lest-luau)]]: test runner. [[Tool - Lute (luau-lang)]]: runtime for pure-logic code.
- [[Tool - jest-roblox-cli]] and [[Tool - run-in-roblox]]: run tests in Studio from a terminal.

## 5. Build art and animation
- [[Tool - Roblox Blender Plugin]]: Blender exporter (uploads need owner approval).
- [[Tool - Moon Animator 2 (Creator Store)]] and [[Tool - Eclipse Animator]]: store plugins (human install step).

## Rules that apply to every step
- Scan every plugin, add-on and script before running it.
- Keep Open Cloud keys and tokens out of prompts and notes.
- Nothing is uploaded or published without the owner's approval.

## Related
- [[Tools Hub]]
- [[Second Brain Home]]
- [[Skill - AI-Assisted Dev]]
