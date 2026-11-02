> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RichText

Setting `RichText = true` on a text object lets you style parts of a string with XML-like tags, such as colouring one word or bolding a number.

- **Common tags:** `<b>`, `<i>`, `<u>`, `<s>`, `<br/>`, `<font color="#FFD700" size="24" face="FredokaOne" weight="bold">`, `<stroke color="#000" thickness="2">`, `<mark color="#FF0" transparency="0.5">`, `<uc>` (uppercase), `<sc>` (small caps).
- **Typical uses:** "You hatched a <font color="#FFD700">Legendary</font> Dragon!", price tags with a bold number, inline outlined words.
- **Escaping:** write `&lt;` `&gt;` `&amp;` `&quot;` `&apos;` for literal characters. Always escape player names or player text before inserting them, or a name with `<` breaks the markup.
- **Where:** `TextLabel`, `TextButton`, and `TextBox`. The property saves on all three. Close nested tags in the reverse order you opened them. A `<stroke>` tag takes `color`, `thickness`, `transparency`, `joins`, and `sizing`. Checked 2026-10-22 on [rich text](https://create.roblox.com/docs/ui/rich-text).
- **TextBox focus:** with `RichText` on, focus shows the markup, including the tags. Losing focus parses the tags and renders them. `ContentText` is the rendered string and does not save. Checked 2026-10-22 on [TextBox.RichText](https://create.roblox.com/docs/reference/engine/classes/TextBox#RichText).
- **Localization** strips the tags. Put the tags back on the translated strings.
- **Gotchas:**
  - Tags count toward the string but not toward `MaxVisibleGraphemes`, which makes RichText typewriter effects work.
  - Mixing font sizes with [[TextScaled]] can produce odd results; test.
  - Filter any player text first ([[Text Filtering]]), then escape it, then wrap it in tags.

```lua
label.RichText = true
label.Text = ('Hatched a <font color="#FFD700"><b>%s</b></font>!'):format(petName)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[TextLabel and TextButton]] · [[TextScaled]] · [[Roblox Fonts and FontFace]] · [[UI Notifications and Toasts]] · [[Text Filtering]]
