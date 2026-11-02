> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: research
updated: 2026-10-17
seat: research
---
# Dev Tools 2026 (AI-assisted Roblox dev)

Method: each tool's page or GitHub API was fetched 2026-10-17; nothing installed or run. "Unverified" means I could not load a page. Our setup: local HTTP Install.luau into Studio, Blender MCP, Open Cloud key, luau-lsp + selene already installed.

## MCP and AI
| Tool | What / trust | Fit | Cost |
|---|---|---|---|
| **Studio built-in MCP server** [DOC] https://create.roblox.com/docs/en-us/studio/mcp.md | Official. Tools: script read/edit/search, instance inspect, execute Luau (edit/client/server), start/stop play, console, screenshots, simulated input, mesh/material gen, asset search/insert/upload. stdio; Quick-connect lists Claude Code. Roblox warns clients can modify places. | We already use it (Roblox_Studio tools). Best path. | Free; generation limits (50 procedural models/24 h, [DOC] https://create.roblox.com/docs/en-us/assistant/guide) |
| Roblox/studio-rust-mcp-server | Official but ARCHIVED 2026-04-03; 495 stars, MIT; says use built-in server. | Skip. | Free |
| boshyxd/robloxstudio-mcp | ARCHIVED 2026-06-06; 494 stars, MIT, 43 tools; owner points to fork Chrrxs/robloxstudio-mcp. | Skip. | Free |
| Chrrxs/robloxstudio-mcp | Fork, MIT, 310 stars, last push 2026-10-16 (API). Small maintainer; needs plugin + HTTP enabled, runs `npx` (third-party code). | Optional, scan first (owner no-injection rule). | Free |
| ahujasid/blender-mcp | 31.4k stars, MIT, last push 2026-10-06, not Blender-official. | Matches our Blender MCP use. | Free |
| Roblox Assistant | Built-in, Planning Mode, screen-capture subagent. [DOC] assistant/guide | Use for diagnostics only. | Included |
Claude Code skills/plugins: we have roblox-dev:* and our own Swoozy skills; nothing external is needed. Browsing community skill packs is [SPECULATION] risk-heavy; not evaluated.

## Sync and packages
| Tool | Facts | Fit |
|---|---|---|
| **Rojo** | rojo-rbx org, 1.8k stars, MPL-2.0, latest v7.7.1 (2026-10-02). | Possible, but we ship via HTTP Install.luau; Rojo would add a filesystem-to-Studio sync that duplicates it. Optional. |
| Argon | 149 stars, Apache-2.0, 2.0.29 (2026-05-19). | Same; skip. |
| Wally | Latest release v0.3.2 dated 2023-06-05 (API). | Stale; avoid. |
| pesde | Release v0.7.4+registry.0.2.3 (2026-09-09). Package manager for Luau. | Only if we adopt packages; not needed now. |
| Lune | lune-org, v0.11.0 (2026-10-11). Standalone Luau runtime. | Already our test/check runner. Keep. |

## Lint, format, types, tests
| Tool | Facts | Fit |
|---|---|---|
| luau-lsp | JohnnyMorganz, 1.70.1 (2026-09-27). | Already installed; keep updated. |
| selene | Kampfkarren, 0.32.0 (2026-10-01). | Already installed. |
| **StyLua** | JohnnyMorganz, v2.6.0 (2026-10-10). | Add: consistent formatting, cheap. |
| TestEZ | Roblox/testez archived 2024-09-14. | Do not adopt. |
| Jest-Lua | jsdotlua/jest-lua v3.10.0 (2024-12-23), slow cadence. | Optional; our Lune checks suffice. |

## Profiling, animation, UI, assets, VCS
- **MicroProfiler** [DOC] https://create.roblox.com/docs/en-us/studio/microprofiler: Ctrl+F6, mobile via IP/port, `debug.profilebegin`, server capture via Ctrl+F9. Free. Adopt.
- Stats / Script Performance panels: built into Studio, free (docs not fetched; common knowledge, [SPECULATION] on details).
- Moon Animator, Blender animation export, UI plugins: I could not verify a page for Moon Animator (GitHub URL tried returned 404; it is distributed via Creator Store). Unverified; do not rely on it. Blender via Blender MCP is already our mesh/animation path.
- Open Cloud place publishing [DOC] https://create.roblox.com/docs/en-us/cloud/guides/usage-place-publishing: needs API key with `universe-places` write; cannot update EditableImage/Mesh, PartOperation, SurfaceAppearance, BaseWrap. Owner rule: never publish without the owner. Use for scripted Saved pushes only after owner OK; the docs only describe `Published`, so confirm Saved semantics before use. Key stays secret.
- Git: plain git on the .tools folder; no extra tool. ffmpeg: not visited, unverified in this pass; known as a free, widely used CLI [SPECULATION].

## Top 5 to adopt now
1. **Keep the built-in Studio MCP** as the only Studio bridge. Setup: Assistant > ... > Manage MCP Servers > Enable Studio as MCP server; confirm the green dot. Retire third-party Studio MCP servers (both archived).
2. **StyLua** v2.6.0 for formatting. Setup: download the release binary to .tools\bin from the official GitHub releases page (verify the publisher JohnnyMorganz and hash, scan per no-injection rule); add `stylua.toml`; run `stylua --check` next to selene in the local checks.
3. **MicroProfiler routine** per update. Setup: Ctrl+F6 in a 5-player Studio test and a mobile profile; add `debug.profilebegin` around the plot/pet update loops; save dumps with the vault note.
4. **Keep Lune + luau-lsp + selene** updated to current (v0.11.0 / 1.70.1 / 0.32.0). Setup: compare installed versions with `--version`, update in place, re-run the existing check scripts.
5. **Blender MCP** (ahujasid, 31.4k stars, active) for animal models, as already wired. Setup: confirm add-on version matches the repo, keep Blender off-screen, limit tris to the owner's budget. Follow the roblox-3d-pipeline skill.
Deferred: Rojo/Argon (duplicates Install.luau), Wally (stale), TestEZ (archived), Jest-Lua (optional).
