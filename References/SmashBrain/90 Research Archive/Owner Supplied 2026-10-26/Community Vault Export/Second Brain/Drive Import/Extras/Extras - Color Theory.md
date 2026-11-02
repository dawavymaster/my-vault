> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-color-theory
---
# Extras - Color Theory

Added on top of the Drive notes in [[skill_color_theory]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** check contrast. Body text needs about **4.5:1** against its panel (WCAG AA), and big titles about 3:1. Many dark "horror" palettes fail this on phones.
- **Gap filled:** don't use red and green as the only difference (about 8% of men are colorblind). Add an icon or shape too.
- **Tip:** a 60/30/10 split (background / panels / accent) keeps a UI calm. Save the accent color for buttons you want pressed.

## Original Luau example
```lua
-- Relative luminance contrast check (paste into the command bar)
local function lum(c: Color3)
	local function ch(v) return v <= 0.03928 and v / 12.92 or ((v + 0.055) / 1.055) ^ 2.4 end
	return 0.2126 * ch(c.R) + 0.7152 * ch(c.G) + 0.0722 * ch(c.B)
end
local function contrast(a, b)
	local l1, l2 = lum(a), lum(b)
	if l1 < l2 then l1, l2 = l2, l1 end
	return (l1 + 0.05) / (l2 + 0.05)
end
print(contrast(Color3.fromHex("#FFFFFF"), Color3.fromHex("#1E1E2E")))
```

## Links
Drive hub: [[skill_color_theory]] · Second Brain: Skill - Logo and Graphic Design · Skill - UI and GUI · Second Brain Home · Index: [[Drive Import Home]]
