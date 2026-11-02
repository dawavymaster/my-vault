> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Structure a Typed Module with Public and Private APIs"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau]
creator: "@._zgoat"
platform: tiktok
url: https://www.tiktok.com/@._zgoat/video/7600010586344213791
date: 2026-01-27
upload_time_utc: 2026-01-27T12:03:11Z
duration_seconds: 136
views: 37600
likes: 2213
comments: 234
shares: 181
saves: 950
music: "Wait - C418"
hashtags: ["coding", "developer", "robloxstudio"]
video_id: "7600010586344213791"
transcript_language: "en"
---

# Structure a Typed Module with Public and Private APIs

From [[@._zgoat Profile]] · [Watch on TikTok](https://www.tiktok.com/@._zgoat/video/7600010586344213791) · 2026-01-27 · 2:16

**Stats (as reported by TikTok):** 37,600 views · 2,213 likes · 234 comments · 181 shares · 950 saves

## Summary

On-screen code walkthrough (no speech; music only) of how the creator structures an OOP ModuleScript, using a Car class: `--!strict`, separate `PublicMethods`/`PrivateMethods` tables with `PublicAPI`/`PrivateAPI` metatables, a weak-keyed `Private` table (`setmetatable({}, { __mode = "k" })`) mapping each object to its private state, `type Public`/`type Private` definitions, `export type Car = typeof(setmetatable({} :: Public, PublicAPI))`, a `Constructor.new(): Car`, and public methods that read private state via `Private[self]`. Shows doc comments (`@param`) appearing in autocomplete.

## Key points

- Private state lives in a weak-keyed table indexed by the object, so it isn't visible on the object and is collected with it.
- Public and private methods sit on separate metatable `__index` tables.
- Exported `Car` type gives clean autocomplete (Model, Speed, Year) from other scripts.
- Doc comments above methods show up in autocomplete tooltips.
- Steps here are read from the keyframes; watch the video for the full code.

## Steps for a Roblox dev

1. Start the module with `--!strict` and create `PublicMethods`, `PrivateMethods`, plus metatables `PublicAPI = { __index = PublicMethods }` and `PrivateAPI`.
2. Create `local Private = setmetatable({}, { __mode = "k" })` to hold per-object private data.
3. Define `type Public = { Model: string, Year: number, Speed: number }` and `type Private = {...}`.
4. `export type Car = typeof(setmetatable({} :: Public, PublicAPI))`.
5. In `Constructor.new(): Car`, build the public object and store its private table in `Private[self]`.
6. In public methods (e.g. `PumpGas(self: Car, amount: number)`), read `Private[self]`; add `@param` doc comments.
7. Return the `Constructor` table.

## Caption

Replying to [user] that's really all #coding #robloxstudio #developer

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "untimed" = untyped, "Raps" = Wraps)._

_(no speech detected; the lesson is on-screen code and captions, summarised above from the keyframes)_

## Keyframes

**0:08**

![[zgoat-7600010586344213791-frame_01_008s.jpg]]

**0:25**

![[zgoat-7600010586344213791-frame_02_025s.jpg]]

**0:42**

![[zgoat-7600010586344213791-frame_03_042s.jpg]]

**0:59**

![[zgoat-7600010586344213791-frame_04_059s.jpg]]

**1:16**

![[zgoat-7600010586344213791-frame_05_076s.jpg]]

**1:33**

![[zgoat-7600010586344213791-frame_06_093s.jpg]]

**1:50**

![[zgoat-7600010586344213791-frame_07_110s.jpg]]

**2:07**

![[zgoat-7600010586344213791-frame_08_127s.jpg]]

_Some images left out on purpose (they show another user's comment bubble)._

## Related

- Profile: [[@._zgoat Profile]]

**In the vault:**

- Luau OOP Classes
- Luau Weak Tables and Caches
- Metatables
- Luau typeof
- ModuleScripts
- Skill - Scripting (Luau)
