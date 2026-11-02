> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Find All and Replace in Scripts

Find All (Ctrl+Shift+F) searches text across every script in the place and lists matches in the Find Results window; Replace All edits them in one go.

- **Open**: Ctrl+Shift+F, or View tab > Find All / Replace All.
- **Options**: match case, whole word, regex (Lua patterns in some builds), and scope (all scripts or current script).
- **Results**: click a line to open the script at that spot.
- **Uses**:
  - Find every place that fires a remote: search `:FireServer(`.
  - Audit inserted models for backdoors: search `require(`, `getfenv`, `loadstring`.
  - Rename a module path everywhere.
- **Gotchas**:
  - Replace All in [[Team Create]] changes scripts for everyone instantly; there is no preview step. Undo is per-script.
  - It searches script Source only, not instance names; use the Explorer filter for names.
  - With [[Rojo]], search in VS Code instead so Git sees the change.
- In-file find/replace is Ctrl+F / Ctrl+H.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Script Editor Features]] | [[Toolbox and Creator Store]] | [[Studio Keyboard Shortcuts]] | [[Exploits and Cheaters]] | [[RemoteEvents]]
