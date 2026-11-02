> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-typography
source: "Google Drive folder 'aihivemind' (brain/typography), imported 2026-10-23, scrubbed"
---
# Rich Text Markup in Text Objects
Skills: [[skill_typography]] (+ [[skill_ui_gui]])
Source: `roblox-docs/ui/rich-text/`
- Turn on `RichText = true` on TextLabel/TextButton/TextBox (Text section of Properties), then use XML-like tags in Text.
- Color: `<font color="#FF7800">orange</font>`; size/face also via `<font size="" face="">`.
- Stroke: `<stroke color="#00A2FF" thickness="2">25 gems</stroke>` highlights rewards.
- Transparency: `<font transparency="0.5">` fades a word.
- Highlight background: `<mark color="#009966" transparency="0">word</mark>`.
- Styles: `<b> <i> <u> <s>`, `<uc>` for UPPERCASE, `<sc>` for Small Caps (nice for names/titles).
- Line break: `<br />`; comments `<!-- -->` are hidden in output.
- Escape `< > & " '` as `&lt; &gt; &amp; &quot; &apos;` when shown literally.
- Use for single key words (currency, item names), not whole paragraphs; keep one accent color.
- HSP: blood-red `<font color>` for the one warning word in a note.
Related: [[horror_ui_style]] · [[d_ui_modifiers_corner_stroke_gradient]]
