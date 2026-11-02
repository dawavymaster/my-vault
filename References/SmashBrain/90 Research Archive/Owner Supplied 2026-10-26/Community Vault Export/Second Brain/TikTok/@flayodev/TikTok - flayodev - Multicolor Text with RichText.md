> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Multicolor Text with RichText"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7682763911388532001
date: 2026-09-07
duration_seconds: 22
views: 33300
likes: 1773
comments: 64
shares: 154
saves: 1235
video_id: "7682763911388532001"
quality: keep
quality_score: 5.8
stale_risk: false
api_checked: 2026-10-24
---

# Multicolor Text with RichText

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7682763911388532001) · 2026-09-07 · 0:22

**Stats (as reported by TikTok):** 33,300 views · 1,773 likes · 64 comments · 154 shares · 1,235 saves

**Original caption:** RichText tutorial for roblox studio developers! #robloxdev #robloxstudio #robloxstudiotutorial

![[flayodev-7682763911388532001-cover.jpg|240]]

## Summary

Colors individual words or letters in one TextLabel. He uses the rich-text editor on his own site (flayodev.com): type the text, highlight the letters, pick a color, and copy the generated markup. In Studio, select the TextLabel, tick **RichText**, and paste the markup into **Text**. The label then shows "Follow me for **more!**" with the last word in a different color.

## Key points

- You don't need any website. The markup is just tags, so you can type `Follow me for <font color="#FF4D4D">more!</font>` directly.
- Other useful tags: `<b>`, `<i>`, `<u>`, `<s>`, `<stroke color="#000" thickness="2">`, `<font size="30">`, `<font weight="heavy">`, `<br />`.
- RichText must be on, or the tags show up as plain text.
- If players can type the text (names, chat), escape `<`, `>` and `&` before wrapping it in tags. Otherwise their input can break or restyle your label.

## API check and corrections (Creator Docs, 2026-10-24)

- `TextLabel.RichText` (bool) is correct and applies to TextButton and TextBox too.
- Font color accepts hex (`#FF7800`) or `rgb(255,120,0)`. Escape forms are `&lt;` `&gt;` `&quot;` `&apos;` `&amp;`.
- His label uses `FontFace` (Fredoka One). `FontFace` (a Font datatype) is the current property. The old `Font` enum property is hidden.

## Example (original, written for this vault)

```lua
-- Wrap part of a string in a colour; escapes anything the player typed
local function colorize(text: string, hex: string): string
	local safe = text:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;")
	return `<font color="#{hex}">{safe}</font>`
end

local label = script.Parent -- a TextLabel
label.RichText = true
label.Text = "Follow me for " .. colorize("more!", "FF4D4D")
```

## Keyframes

**0:06** · The creator's dev-tools site
![[flayodev-7682763911388532001-frame_02_006s.jpg]]

**0:11** · Select letters, pick a color
![[flayodev-7682763911388532001-frame_03_011s.jpg]]

**0:15** · Generated markup to copy
![[flayodev-7682763911388532001-frame_04_015s.jpg]]

**0:19** · TextLabel: RichText ticked, paste into Text
![[flayodev-7682763911388532001-frame_05_019s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** RichText · d_rich_text_tags · TextLabel and TextButton · Roblox Fonts and FontFace · Extras - Typography · Skill - UI and GUI

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- The web editor shown is the creator's own site. It is optional, and nothing from it was copied here.
- Import filter: substantive: 2 dev terms (text label, tutorial), 6 step cues, 82 transcript words
