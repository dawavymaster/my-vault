> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Explorer and Properties Windows

The Explorer shows the DataModel tree (every service and instance); the Properties window shows and edits the selected instance's properties and attributes. They are the two windows you use most in [[Roblox Studio]].

- **Explorer**: services like Workspace, ReplicatedStorage, ServerScriptService, StarterGui, StarterPlayer. Right-click > Insert Object to add instances. Drag to reparent.
- **Filter box**: search by name, or use queries such as `ClassName = Part` or `Anchored = false` (Explorer query syntax, check docs for the exact forms).
- **Properties**: edit Name, Parent-related data, physics, appearance. Multi-select edits all selected at once.
- **Attributes**: bottom of Properties, "Add Attribute". Read with `inst:GetAttribute("Coins")`.
- **Tags**: the Tag Editor (View tab) adds CollectionService tags shown in Properties.
- **Gotchas**:
  - Where you put an object decides who can see it: ServerStorage is server-only, see [[Replication]].
  - Large folders slow the Explorer; group with Models/Folders.
  - Properties greyed out are read-only or locked by script security.
- **Tips**: `F` focuses the camera on the selection; Ctrl+Click multi-selects. See [[Studio Keyboard Shortcuts]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Roblox Studio]] | [[Command Bar]] | [[Asset Manager]] | [[Replication]] | CollectionService
