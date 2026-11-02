> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Debugger Breakpoints and Watch

Studio has a real step debugger for Luau: set breakpoints, pause during a playtest, inspect variables, and step through code.

- **Breakpoint**: click the left margin of a line (or F9 in the script editor). A red dot appears. Play, and execution pauses there.
- **Conditional breakpoints / logpoints**: right-click a breakpoint to add a condition (`coins > 1000`) or turn it into a logpoint that prints without pausing.
- **Stepping**: Step Into (F11), Step Over (F10), Step Out (Shift+F11), Resume.
- **Windows** (View tab): Watch (add expressions), Call Stack, Breakpoints (list/enable/disable all).
- **Hover** a variable while paused to see its value; tables expand.
- **Gotchas**:
  - Pausing a server breakpoint freezes the whole simulation, so timers and physics jump on resume.
  - Breakpoints in client code pause only that client.
  - Code running in coroutines/`task.spawn` still breaks, but the call stack starts at the spawn.
  - The debugger works in Studio only, not live servers. Live: use the [[Developer Console (F9)]].
- When stepping is overkill, a tagged `print` in the [[Output Window]] is faster.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Output Window]] | [[Playtest Modes (Play, Play Here, Run)]] | [[Script Editor Features]] | [[Studio Keyboard Shortcuts]] | [[Coroutines]]
