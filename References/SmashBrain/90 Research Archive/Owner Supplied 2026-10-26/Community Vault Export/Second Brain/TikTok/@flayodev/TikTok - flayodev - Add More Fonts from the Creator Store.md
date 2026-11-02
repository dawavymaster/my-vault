> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Add More Fonts from the Creator Store"
tags: [source/tiktok, lesson/video, type/technique, art-assets, topic-ui-gui]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7698124250552536353
date: 2026-10-18
duration_seconds: 29
views: 13200
likes: 677
comments: 37
shares: 47
saves: 305
video_id: "7698124250552536353"
quality: keep
quality_score: 7.5
stale_risk: false
api_checked: 2026-10-24
---

# Add More Fonts from the Creator Store

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7698124250552536353) · 2026-10-18 · 0:29

**Stats (as reported by TikTok):** 13,200 views · 677 likes · 37 comments · 47 shares · 305 saves

**Original caption:** How to get more fonts in roblox studio? 🤷‍♂️ #roblox #robloxdev #robloxstudio

![[flayodev-7698124250552536353-cover.jpg|240]]

## Summary

Studio's font list is longer than the default dropdown. Select a TextLabel, open the **FontFace** dropdown in Properties, scroll to the bottom and click **Add more fonts**. The Toolbox opens on **Creator Store > 2D Assets > Fonts**. Click any font (Dancing Script, M PLUS Rounded 1c, Montserrat, Silkscreen, Comic Neue, Builder Extended, Rajdhani, Italianno, Bungee Inline, and more) to install it. It then shows up in the FontFace list for every text object. If the Toolbox doesn't open the first time, click "Add more fonts" again.

## Key points

- Pick one display font for titles and one readable font for body text. Mixing more than two looks messy.
- Script fonts (Dancing Script, Italianno) are hard to read at small sizes on phones. Keep them for big headings.
- Weight and Style are set inside FontFace (Bold, Italic), so you don't need separate "bold" font entries.
- Some fonts only support certain weights. If Bold looks the same as Regular, that font has no bold face.

## API check and corrections (Creator Docs, 2026-10-24)

- `TextLabel.FontFace` takes a **Font** datatype: family + `Enum.FontWeight` + `Enum.FontStyle`. The older `Font` enum property is hidden.
- In scripts, build fonts with `Font.new("rbxasset://fonts/families/....json", weight, style)`, `Font.fromName("Montserrat")`, or `Font.fromId(assetId)` for a Creator Store font family asset.
- Font families are assets like images or meshes. The docs list the built-in families with their `rbxasset://fonts/families/...` paths. The "Add more fonts" menu wording is as shown in the video (Creator Docs don't document that menu item).

## Example (original, written for this vault)

```lua
-- Give every TextLabel in a ScreenGui the same heading font
local heading = Font.fromName("Montserrat", Enum.FontWeight.Bold)

for _, obj in script.Parent:GetDescendants() do
	if obj:IsA("TextLabel") then
		obj.FontFace = heading
	end
end
```

## Keyframes

**0:12** · Multi-font labels in a game
![[flayodev-7698124250552536353-frame_03_012s.jpg]]

**0:16** · FontFace property expanded
![[flayodev-7698124250552536353-frame_04_016s.jpg]]

**0:21** · Creator Store > 2D Assets > Fonts
![[flayodev-7698124250552536353-frame_05_021s.jpg]]

**0:26** · Browsing and installing a font
![[flayodev-7698124250552536353-frame_06_026s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** Roblox Fonts and FontFace · g_roblox_font_picks · Toolbox and Creator Store · TextLabel and TextButton · Extras - Typography · Art - UI and GUI Design

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- The two intro frames (avatar, game promo) were left out.
- Import filter: substantive: 4 dev terms (font, server, text label, toolbox), 5 step cues, 95 transcript words
