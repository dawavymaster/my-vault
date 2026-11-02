> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Source

> [!note] Script.Source
> Checked 2026-10-22. [Script](https://create.roblox.com/docs/reference/engine/classes/Script). The page publishes no size cap.

`Source` is the code the script executes. The type is a `ProtectedString`. The property loads and saves. Thread safety is `ReadSafe`. The page says it is protected and discouraged for direct edits.

- The property dump lists the access as ReadWrite. Read security and write security are both `None`. The capabilities list is `PluginOrOpenCloud`.
- The description says a read or write from a `Script` or a `LocalScript` errors. The command line can read it.
- For a script the user has open, the page points at [[ScriptEditorService]] instead of writing this property. Whether a script runs stays on [[Script Disabled]].

> [!warning] The dump and the description disagree
> The dump says a caller with security `None` can read and write `Source`. The same page says a `Script` or `LocalScript` that touches it errors, and it lists the capability `PluginOrOpenCloud`.

## Links
[[Script Disabled]]
[[ScriptEditorService]]
