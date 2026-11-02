> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LogService

> [!warning] Checked 2026-10-22
> [LogService](https://create.roblox.com/docs/reference/engine/classes/LogService). The class page does not mark this service deprecated. It says behavior can be unexpected or unreliable, content can be truncated, and the events and messages should not drive important game logic.

LogService reads outputted text and can write structured log entries. The page does not say the service replicates, and it does not say it is limited to one side.

- `GetLogHistory` returns the messages the client shows in the Output window. Each entry has `message`, `messageType`, and `timestamp` in seconds. `context` is present only for a structured entry. The history is capped at 512 entries by default. The page does not say that cap can be changed.
- `ClearOutput` clears Studio's Output window and the history. A later `GetLogHistory` returns only entries from after the clear.
- `MessageOut` fires for `print`, `warn`, and the structured methods. The message argument is the rendered text. `context` is the structured table, or nil when the call had no context table.
- `GetLogger` returns one logger for a name while something still holds that logger. The name cannot be empty, cannot contain `.`, and cannot contain a control character. The call also errors when the maximum number of live loggers is exceeded. The page does not publish that maximum.
- `Error`, and `Log` with `MessageError`, always throw. The thrown value is a table with `message`, `template`, `context`, and `stack`. Catch it with `pcall`.

## Links
[[Engine Services]] · [[Stats Service]] · [[Roblox Wiki]]
