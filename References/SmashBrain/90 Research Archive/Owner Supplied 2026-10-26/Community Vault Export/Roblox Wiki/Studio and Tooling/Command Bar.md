> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Command Bar

The Command Bar (View tab > Command Bar) is a one-line Luau console at the bottom of Studio. Code you type runs immediately with plugin-level permissions.

- **Use it for** bulk edits that would be slow by hand:

```lua
for _, p in workspace.Map:GetDescendants() do if p:IsA("BasePart") then p.CastShadow = false end end
```
- **During play**: it runs in the context shown by the Client/Server toggle, so you can poke server or client state live.
- **History**: up/down arrows recall previous commands. Multi-line code can be pasted.
- **Undo**: changes made through the command bar are usually undoable with Ctrl+Z, but wrap big edits with ChangeHistoryService to be safe (see [[Writing a Studio Plugin]]).
- **Gotchas**:
  - It has higher security than game scripts, so code that works here may fail in a real Script.
  - Pasting code from strangers into it is as risky as installing a plugin.
  - `wait` in the bar can freeze Studio; prefer instant loops.
- For repeat tasks, turn the snippet into a plugin.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Writing a Studio Plugin]] | [[Explorer and Properties Windows]] | [[Plugin Security and Permissions]] | [[Roblox Assistant and Studio MCP]] | [[Luau]]
