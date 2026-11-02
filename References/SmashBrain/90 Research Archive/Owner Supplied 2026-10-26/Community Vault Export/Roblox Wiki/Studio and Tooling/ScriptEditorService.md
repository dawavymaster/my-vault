> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ScriptEditorService

> [!success] Checked 2026-10-22
> [ScriptEditorService](https://create.roblox.com/docs/reference/engine/classes/ScriptEditorService) and [ScriptDocument](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument). PluginSecurity. Studio plugins and the command bar only.

Plugins use this service to open, find, and edit script tabs. A `ScriptDocument` exists only while that script's tab is open. Closing the tab makes `FindScriptDocument` return nil, even if the script instance is still in the place.

- Every method and event on this page is PluginSecurity. Thread safety is Unsafe.
- `GetScriptDocuments` includes the command bar. `IsCommandBar` tells those apart. `TextDocumentDidOpen` also fires for the command bar.
- `OpenScriptDocumentAsync` yields. It returns true and nil on success, or false and a string on failure. An already open script succeeds and switches to that tab. `Temporary` defaults to false. `HighlightRange` and `InitialReadOnlyReasons` are optional.
- `GetEditorSource` is the text the editor is showing, or the text it would show if the script is closed. The page says that text is not always the same as `Script.Source`.
- `UpdateSourceAsync` yields. The callback receives the old text and returns the new text. It must not yield. Returning nil cancels the update. An open editor can reject a stale write and call the callback again. A closed script is written as the text the editor would show.
- Autocomplete and script-analysis callbacks run in ascending priority. The same priority has no defined order. They must not yield. Deregistering a missing name throws. Removing an analysis callback reruns analysis on every open script.
- A bad autocomplete return is discarded and the editor keeps the built-in list. A `learnMoreLink` or analysis `codeDescription` href is shown only for `https` on `create.roblox.com`.
- `TextDocumentDidClose` fires just before the document is destroyed. After that, its methods throw. The object is not reused if the same script is opened again.
- The editor viewport is `ScriptDocument:GetViewport`, also PluginSecurity. It returns a 1-indexed inclusive `(startLine, endLine)`. The first and last line can be only partly on screen, and a fold can hide lines between them. `ViewportChanged` passes those same two numbers. The page publishes no line cap.

> [!warning] Two sentences on this page disagree with the signatures
> `UpdateSourceAsync` opens by saying the method returns the edit-time `Script.Source`. The signature returns nothing. The callback is what returns the new text. `TextDocumentDidChange` takes `changesArray`. The sentence above that table calls the same array `textChanged`.

## Links
[[Studio and Tooling]] · [[Script Editor Features]] · [[Command Bar]] · [[Script Analysis Window]]
