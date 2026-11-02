> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Output Window

The Output window (View tab > Output) shows prints, warnings, errors and engine messages from scripts while editing and playtesting.

- **Message types**: `print()` white, `warn()` orange, `error()` and runtime errors red with a clickable stack trace.
- **Filter**: filter by text, by message type, and by context (Server / Client) during play.
- **Click** an error line to open the script at the failing line.
- **Log to code**: `LogService.MessageOut` lets scripts read output (useful for in-game debug panels).
- **Tips**:
  - Tag prints: `print("[Shop]", player.Name, price)` so you can filter by system.
  - Use `warn` for "this shouldn't happen" so it stands out.
  - Remove noisy per-frame prints; they slow Studio a lot.
- **Gotchas**:
  - Studio output disappears on Stop unless you copy it.
  - Live-game errors don't show here; use the [[Developer Console (F9)]] or the Creator Hub error report.
  - `error()` with a table value prints oddly; pass a string.

```lua
warn(("[Data] save failed for %d: %s"):format(player.UserId, err))
```

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Developer Console (F9)]] | [[Script Analysis Window]] | [[Luau Debugger Breakpoints and Watch]] | [[Playtest Modes (Play, Play Here, Run)]] | [[Luau]]
