> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Assistant and Studio MCP

Roblox Assistant is the built-in AI helper in Studio; the Studio MCP server lets outside AI agents (Claude, Cursor, etc.) read and edit the open place through the Model Context Protocol.

- **Assistant**: chat panel in Studio that writes and explains Luau, inserts assets, builds simple scenes, and edits selected instances. Since 2025 it can take multi-step "agentic" actions and run playtests in some builds.
- **Studio MCP**: Roblox ships an official MCP server (first as the open-source `studio-rust-mcp-server`, later built into Studio settings). An external agent connects and can run Luau in the edit DataModel, read scripts, search the tree, insert assets, start/stop play, and read console output.
- **Good uses**: bulk edits, boilerplate systems, searching big places, reading errors after a playtest, generating materials/meshes.
- **Gotchas**:
  - AI code still needs review: watch for client-trusting remotes ([[Server Authority]]) and DataStore misuse.
  - MCP actions are real edits; keep [[Version History]] or a backup, and save before big runs.
  - Code run via MCP has [[Command Bar]]-level power.
- AI 3D tools are covered in [[Material Generator and AI Texture Tools]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Command Bar]] | [[Studio Plugins]] | [[Material Generator and AI Texture Tools]] | [[Version History]] | [[Server Authority]]
