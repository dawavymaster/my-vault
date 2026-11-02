> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Get Text Bounds

> [!success] Checked 2026-10-22
> [TextService](https://create.roblox.com/docs/reference/engine/classes/TextService).

`GetTextSize(text, fontSize, font, frameSize)` measures an `Enum.Font` only. It does not yield. `fontSize` is a number, not `Enum.FontSize`. `frameSize` is the wrap box, in pixels.

`GetTextBoundsAsync` takes a `GetTextBoundsParams` and can use a `Font`, so it covers fonts that `Enum.Font` does not. It yields while that font loads, and it does not yield if the font is already loaded. Wrap it in `pcall`. `PreloadAsync` can load the font first. The params use `Text`, `Font`, `Size`, and `Width`.

`GetTextSizeOffsetAsync` returns the extra pixels for `GuiService.PreferredTextSize`. The `fontSize` and `font` arguments currently do not change that number.

`FilterAndTranslateStringAsync` is no longer supported. Chat translation goes through [[TextChatService]].

## Links
TextService · [[Text Filtering]] · [[TextChatService]] · [[UI and Interface]] · [[Engine Services]]
