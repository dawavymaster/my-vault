> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextBox

> [!success] Checked 2026-10-22
> [TextBox](https://create.roblox.com/docs/reference/engine/classes/TextBox).

A `TextBox` takes player text. Click, tap, or gamepad selection focuses it. While it is focused, a keyboard changes `Text`.

`ClearTextOnFocus` saves. The class description says it is enabled by default and clears existing text when the box is focused. The property sentence says a click clears `Text`. Set it false when the current text should stay, such as a search box. If `TextEditable` is false, the page says to turn `ClearTextOnFocus` off as well, or a focus can still clear the text.

`TextEditable` saves. It decides whether the player can change `Text` through input. The page does not state a default.

`MultiLine` true lets the text occupy more than one line, and Enter starts a new line. It saves. The page does not state a default.

`PlaceholderText` is shown when no text has been entered. The class description says it is visible when there is no text. `PlaceholderColor3` is the color used in that state. Both save. The page does not publish a default placeholder string.

`Focused` fires when the box gains focus, including from `CaptureFocus`. `FocusLost` passes `enterPressed` and the `InputObject` that caused the loss. It fires for a click or tap outside, for Enter, and for `ReleaseFocus`. `enterPressed` is true when Enter was pressed. `ReleaseFocus` takes an optional `submitted` boolean that defaults to false, and that value is what `FocusLost` reports as `enterPressed`. `CaptureFocus`, `IsFocused`, and `ReleaseFocus` are thread-safety Unsafe. `IsFocused` is a method.

`ReturnPressedFromOnScreenKeyboard` fires on mobile and console when the box is focused and the player presses the on-screen return button.

`CursorPosition` is a byte offset. `-1` means the box is not being edited. `1` is the position before the first byte. An emoji can take more than one byte. The property does not save.

With [[RichText]] on, focus shows the markup, including the tags. Losing focus parses those tags and renders them.

The page says player-to-player text must go through `TextService:FilterStringAsync` or `Chat:FilterStringAsync`. On a phone the keyboard covers the lower screen, so keep the box high ([[Mobile UI Design]]).

The `FocusLost` blurb says the event can be used alongside `FocusLost`. The `Focused` blurb is the one that names the pair. The `ReleaseFocus` sample reads `TextBox.IsFocused` as a property. The documented member is the method `IsFocused()`.

## Links
[[UI and Interface]] · [[TextLabel and TextButton]] · [[RichText]] · [[Text Wrap]] · [[Text Truncate]] · [[TextScaled]] · [[Mobile UI Design]] · [[Text Filtering]]
