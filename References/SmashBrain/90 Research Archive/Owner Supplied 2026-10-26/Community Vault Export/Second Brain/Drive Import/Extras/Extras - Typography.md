> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-typography
---
# Extras - Typography

Added on top of the Drive notes in [[skill_typography]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** turn on `RichText = true` on the label, or the tags show as plain text. Set `TextScaled` with a `UITextSizeConstraint` (MaxTextSize) so text is readable on phones but not huge on PC.
- **Tip:** use one display font for titles and one plain font for body text (for example `Enum.Font.FredokaOne` + `GothamMedium`/`BuilderSans`).

## Original Luau example
```lua
local label = script.Parent
label.RichText = true
label.Text = 'You found <font color="#FFCC00"><b>25 gems</b></font>!'
local c = Instance.new("UITextSizeConstraint")
c.MaxTextSize = 36
c.Parent = label
```

## Links
Drive hub: [[skill_typography]] · Second Brain: Skill - UI and GUI · Skill - Logo and Graphic Design · Second Brain Home · Index: [[Drive Import Home]]
