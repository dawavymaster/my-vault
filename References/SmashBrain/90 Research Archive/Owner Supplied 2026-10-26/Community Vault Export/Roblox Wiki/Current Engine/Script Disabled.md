> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Disabled

> [!note] BaseScript.Disabled
> Checked 2026-10-22. [BaseScript](https://create.roblox.com/docs/reference/engine/classes/BaseScript). The class page does not publish a default.

`Disabled` is a property of `BaseScript`. It determines whether the script runs. The property loads and saves. Read and write security are both `None`.

- Setting `Disabled` to true while the script is running drops the engine's references to that script's thread. A thread that is already yielded, or that yields later, is never resumed and becomes eligible for garbage collection. A thread that is actively executing continues until it next yields or returns.
- Changing `Disabled` from true to false starts a fresh run. Toggling it restarts the script.
- The same page recommends `Enabled` over `Disabled`. `Enabled` is the opposite switch. Setting `Enabled` to false uses the same thread rule. Changing `Enabled` from false to true starts a fresh run. `Enabled` does not load and does not save.

The four `RunContext` modes, and the conflict about whether a context change terminates a running thread, stay on [[RunContext]].

## Links
[[RunContext]]
