> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Collaborative Script Editing and Drafts

In [[Team Create]], scripts are edited collaboratively: by default multiple people can type in the same script live, and an older optional Drafts mode let each person work on a private copy and commit it.

- **Collaborative editing (default)**: everyone sees each other's cursors and typing in real time, like Google Docs. Changes reach the server version as you type.
- **Drafts mode (legacy)**: edits stay in your local draft; open the Drafts window and **Commit** to push them, or **Merge** if someone else committed first. Roblox has been phasing this mode out in favour of live collaborative editing.
- **Script history**: right-click a script > view or restore older versions where supported.
- **Gotchas**:
  - A half-typed line from a teammate can break a playtest for everyone; agree when to test.
  - Live editing means no "staging" step; for real review, use [[Rojo]] plus [[Git Workflow for Roblox]].
  - Uncommitted drafts are not in the published game.
- **Tip**: give each system its own [[ModuleScripts|ModuleScript]] so two people rarely edit the same file.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Team Create]] | [[Version History]] | [[Script Editor Features]] | [[Git Workflow for Roblox]] | [[ModuleScripts]]
