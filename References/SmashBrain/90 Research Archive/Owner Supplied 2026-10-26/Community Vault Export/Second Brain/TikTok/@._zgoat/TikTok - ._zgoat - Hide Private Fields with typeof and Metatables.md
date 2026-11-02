> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Hide Private Fields with typeof and Metatables"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau]
creator: "@._zgoat"
platform: tiktok
url: https://www.tiktok.com/@._zgoat/video/7605207244262640927
date: 2026-02-10
upload_time_utc: 2026-02-10T12:09:01Z
duration_seconds: 108
views: 8131
likes: 375
comments: 32
shares: 18
saves: 206
music: "original sound - Lofi Link - Lofi Link"
hashtags: ["coding", "roblox", "robloxstudio", "tutorials"]
video_id: "7605207244262640927"
transcript_language: "en"
---

# Hide Private Fields with typeof and Metatables

From [[@._zgoat Profile]] · [Watch on TikTok](https://www.tiktok.com/@._zgoat/video/7605207244262640927) · 2026-02-10 · 1:48

**Stats (as reported by TikTok):** 8,131 views · 375 likes · 32 comments · 18 shares · 206 saves

![[zgoat-7605207244262640927-cover.jpg|240]]

## Summary

Cleans up a basic metatable OOP class so other scripts only see what they should. Problem: autocomplete on the object shows internal "private" fields, `__index` and `new`. Fix: define a public state type (e.g. Health, Position), export a `Person` type built with `typeof(setmetatable(...))`, annotate `new()` to return it, point `__index` at a separate `meta` table instead of the class itself, and return a separate constructor table that holds `new`.

## Key points

- An underscore prefix signals privacy but hides nothing.
- `typeof(setmetatable({} :: State, meta))` tells Luau the value is a metatable-backed object.
- Indexing a separate `meta` table hides `__index` from autocomplete.
- Returning a constructor table (with `new`) keeps `new` off instances unless you actually want inheritance.
- Instance methods are then reached only with colon notation.

## Steps for a Roblox dev

1. Write a type for the fields outside scripts may read (e.g. `type PersonState = { Health: number, Position: Vector3 }`).
2. `export type Person = typeof(setmetatable({} :: PersonState, meta))`.
3. Annotate the constructor: `function Constructor.new(): Person`.
4. Create `local meta = { __index = Person }` and use it in every `setmetatable` call.
5. Put `new` on a separate `Constructor` table and `return Constructor` from the module.
6. Check autocomplete from another script: only the public fields and colon methods should show.

## Caption

using typeof with metatables #coding #robloxstudio #roblox #tutorials

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "untimed" = untyped, "Raps" = Wraps)._

- `[0:00]` So here we have a very basic OOP structure,
- `[0:02]` still completely untimed.
- `[0:04]` Let's see how it looks from an external script.
- `[0:06]` .autocomplete looks like a mess.
- `[0:08]` You can see even the internal properties
- `[0:10]` that are meant to be private.
- `[0:12]` Typically, you wouldn't want these to be shown.
- `[0:14]` Even if an underscore is meant to signal privacy,
- `[0:17]` it doesn't actually hide anything
- `[0:19]` so it's not good enough.
- `[0:20]` Let's fix that.
- `[0:21]` I'll create a person state where we define variables.
- `[0:24]` We only want outside scripts to read,
- `[0:26]` like health and position.
- `[0:28]` Exporting the type is not required,
- `[0:30]` but it can help other scripts understand
- `[0:32]` the structure of a person object
- `[0:34]` when the reference is ambiguous.
- `[0:36]` For this example, I do export a type called person.
- `[0:39]` Then I use type of to tell Luau
- `[0:41]` that this value represents a meta table backed object,
- `[0:44]` not just a plain table.
- `[0:46]` Now I'll set the return type of the new method to person.
- `[0:49]` Let's look again.
- `[0:50]` It's already a little cleaner
- `[0:51]` with better autocomplete and more type safety.
- `[0:54]` This is where most developers stop and that's fine,
- `[0:57]` but we can refine it further.
- `[0:59]` You can still see the index table,
- `[1:01]` so let's fix that.
- `[1:02]` Instead of indexing person to itself,
- `[1:05]` we create a new table called meta that indexes to person.
- `[1:09]` Now we update everywhere we apply the meta table.
- `[1:11]` Good.
- `[1:12]` The index is now hidden,
- `[1:13]` but we can still see the new method.
- `[1:15]` Unless you actually intend to support inheritance,
- `[1:18]` having new on the object itself isn't necessary.
- `[1:21]` Leaving new there doesn't automatically
- `[1:23]` give you inheritance.
- `[1:24]` It just exposes the constructor publicly,
- `[1:27]` so we'll remove that.
- `[1:28]` I like to move the new method to the bottom,
- `[1:31]` but you don't have to.
- `[1:32]` Instead, we create a constructor table,
- `[1:34]` add new to the constructor,
- `[1:36]` and return the constructor instead of the person table.
- `[1:39]` Now.autocomplete only shows the fields
- `[1:41]` you actually want exposed,
- `[1:43]` and instance methods are accessed
- `[1:45]` exclusively through colon notation.

## Keyframes

**0:06**

![[zgoat-7605207244262640927-frame_01_006s.jpg]]

**0:20**

![[zgoat-7605207244262640927-frame_02_020s.jpg]]

**0:33**

![[zgoat-7605207244262640927-frame_03_033s.jpg]]

**0:47**

![[zgoat-7605207244262640927-frame_04_047s.jpg]]

**1:00**

![[zgoat-7605207244262640927-frame_05_060s.jpg]]

**1:14**

![[zgoat-7605207244262640927-frame_06_074s.jpg]]

**1:27**

![[zgoat-7605207244262640927-frame_07_087s.jpg]]

**1:41**

![[zgoat-7605207244262640927-frame_08_101s.jpg]]

## Related

- Profile: [[@._zgoat Profile]]

**In the vault:**

- Luau OOP Classes
- Metatables
- Luau typeof
- Luau Type Annotations
- ModuleScripts
- Skill - Scripting (Luau)
