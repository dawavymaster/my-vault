> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "pairs vs ipairs (and Generalized Iteration)"
tags: [source/tiktok, lesson/video, type/technique, reference]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7619327011860892950
date: 2026-03-20
duration_seconds: 52
views: 7677
likes: 369
comments: 26
shares: 21
saves: 102
video_id: "7619327011860892950"
quality: keep
quality_score: 9.3
stale_risk: true
api_checked: 2026-10-24
---

# pairs vs ipairs (and Generalized Iteration)

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7619327011860892950) · 2026-03-20 · 0:52

**Stats (as reported by TikTok):** 7,677 views · 369 likes · 26 comments · 21 shares · 102 saves

**Original caption:** What are pairs and ipairs in #robloxdev

![[gnomecode-7619327011860892950-cover.jpg|240]]

## Summary

Explains the `i, v` loop pattern. On a plain array (`{"Apples", "Oranges", "Lemons"}`) both `pairs` and `ipairs` print `1 Apples, 2 Oranges, 3 Lemons`, where `i` is the index and `v` the value. Switch to a dictionary with string keys (each fruit mapped to a small table with a price) and `ipairs` prints nothing, because it only walks numeric indices 1, 2, 3... `pairs` still works. He finishes by deleting the iterator call altogether: since 2022 Luau lets you loop over a table directly.

## Key points

- `ipairs` = numeric indices in order (arrays). `pairs` = every key/value (dictionaries).
- `ipairs` on a string-keyed dictionary loops zero times. That's not an error, which is why it's easy to miss.
- Modern Luau: `for k, v in myTable do` works for both arrays and dictionaries (generalized iteration).
- His own output shows the dictionary printing as Lemons, Apples, Oranges. Dictionary order isn't the order you wrote it in, so never rely on it.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-20 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `pairs`, `ipairs` and generalized iteration (`for i, v in t do`) are all current in the Creator Docs ("Control structures": *Generalized iteration*). Nothing is deprecated. `pairs`/`ipairs` still work, they're just optional now.
- The docs page doesn't give a date. The "as of 2022" claim is the video's.
- Standard Lua behavior (not spelled out on the docs page): `ipairs` stops at the first `nil` gap in an array. Generalized iteration on an array goes through the array part in index order.
- Generalized iteration also respects a table's `__iter` metamethod (docs example).

## Example (original, written for this vault)

_Not the creator's code. A fresh example of the same idea._

```lua
-- Original examples
local hotbar = {"Sword", "Bow", "Potion"}
for slot, item in hotbar do          -- array: 1 Sword, 2 Bow, 3 Potion (in order)
	print(slot, item)
end

local prices = {Sword = 50, Bow = 35, Potion = 10}
for name, cost in prices do          -- dictionary: every pair, order NOT guaranteed
	print(name, cost)
end

-- Need a stable order for a shop UI? Sort the keys first.
local names = {}
for name in prices do table.insert(names, name) end
table.sort(names)
for _, name in names do print(name, prices[name]) end
```

## Keyframes

**0:16**

![[gnomecode-7619327011860892950-frame_03_016s.jpg]]

**0:22**

![[gnomecode-7619327011860892950-frame_04_022s.jpg]]

**0:29**

![[gnomecode-7619327011860892950-frame_05_029s.jpg]]

**0:42**

![[gnomecode-7619327011860892950-frame_07_042s.jpg]]

**0:48**

![[gnomecode-7619327011860892950-frame_08_048s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- Luau Generalized Iteration
- Luau Arrays
- Luau Dictionaries
- Luau Tables
- Luau table Library
- Video - BrawlDev Scripting 17 Tables
- Reference - Luau Quick Reference
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: substantive: 6 dev terms (array, dictionary, function, ipairs, loop, pairs), 2 step cues, 178 transcript words
