> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Editor Features

Studio's built-in script editor is a Luau-aware code editor with autocomplete, type checking, inline errors and navigation.

- **Autocomplete**: suggests APIs, locals, and members as you type; respects type annotations from [[Luau Type Checking]].
- **Inline diagnostics**: red/orange squiggles from [[Script Analysis Window|Script Analysis]]; hover for the message.
- **Go to Declaration**: right-click a name to jump to where it's defined, including into required [[ModuleScripts]].
- **Quick Open** (Ctrl+P): jump to any script by name.
- **Find**: Ctrl+F in the file, Ctrl+Shift+F across all scripts, see [[Find All and Replace in Scripts]].
- **Multi-cursor**: Alt+click adds cursors; Ctrl+D selects the next match in recent builds.
- **Code folding, bracket matching, function signature help**, and a script minimap-style outline in newer builds.
- **Gotchas**:
  - Studio's type checking is weaker than [[Luau LSP]] unless you add `--!strict`.
  - Settings like font, tab width and theme are in [[Studio Settings and Beta Features]] > Script Editor.
  - If you use [[Rojo]], edit in VS Code; Studio edits get overwritten on the next sync.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Script Analysis Window]] | [[Find All and Replace in Scripts]] | [[Luau LSP]] | [[Luau Type Checking]] | [[Studio Keyboard Shortcuts]]
