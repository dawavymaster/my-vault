> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Luau Type Checking Basics - type, typeof and export"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau]
creator: "@._zgoat"
platform: tiktok
url: https://www.tiktok.com/@._zgoat/video/7605112404665503007
date: 2026-02-09
upload_time_utc: 2026-02-10T06:00:55Z
duration_seconds: 108
views: 4076
likes: 201
comments: 12
shares: 2
saves: 87
music: "Pursue what you like - LMS"
hashtags: ["coding", "roblox"]
video_id: "7605112404665503007"
transcript_language: "en"
---

# Luau Type Checking Basics - type, typeof and export

From [[@._zgoat Profile]] · [Watch on TikTok](https://www.tiktok.com/@._zgoat/video/7605112404665503007) · 2026-02-09 · 1:48

**Stats (as reported by TikTok):** 4,076 views · 201 likes · 12 comments · 2 shares · 87 saves

![[zgoat-7605112404665503007-cover.jpg|240]]

## Summary

Intro to Luau type checking in Studio: annotate variables (`local health: number = 100`), cast with `::`, annotate function parameters and return types, define custom `type` structures, the `typeof` pitfall (it returns "Instance" for parts and folders, so use `:IsA()` or `.ClassName` for class checks), and `export type` from ModuleScripts so other scripts can use `Module.TypeName` (optionally via a local alias).

## Key points

- Annotations improve autocomplete and catch mismatches before play.
- `::` casts a value to a type.
- `typeof(part)` is "Instance"; use `IsA` or `ClassName` for the class.
- `export type` in a ModuleScript shares the type; read it as `Module.Type`.

## Steps for a Roblox dev

1. Add `--!strict` (optional) and annotate a variable: `local health: number = 100`.
2. Annotate a function: `local function heal(amount: number): number ... end`.
3. Define `type Enemy = { Health: number, Damage: number }` and annotate a variable with it.
4. For class checks use `part:IsA("BasePart")`, not `typeof`.
5. In a ModuleScript write `export type Enemy = {...}`; elsewhere `local Module = require(path)` then `local e: Module.Enemy`.

## Caption

learn type checking in luau #roblox #coding

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "untimed" = untyped, "Raps" = Wraps)._

- `[0:00]` I will be showing you the basics
- `[0:01]` of how to type check-in Roblox Studio.
- `[0:03]` We will go over the following keywords.
- `[0:06]` Type, type of, and export.
- `[0:08]` First, static typing.
- `[0:10]` In this example, you can see I annotate health as a number.
- `[0:13]` This helps autocomplete and catches type mismatches
- `[0:16]` before play.
- `[0:17]` You can also get a similar effect by casting a type
- `[0:20]` onto a variable using double colons at the end of the line.
- `[0:24]` This tells the type checker that you are explicitly
- `[0:26]` treating that value as that type.
- `[0:28]` When making functions, you can annotate your parameters
- `[0:31]` and also define a return type.
- `[0:33]` Next, custom types.
- `[0:35]` In this example, you can see how I define a type, structure,
- `[0:39]` and then annotate a variable using that type.
- `[0:42]` This helps autocomplete and catches type mismatches
- `[0:44]` before play.
- `[0:45]` Next, let's talk about type of and some pitfalls
- `[0:48]` to avoid when using it.
- `[0:50]` Type of returns a string that describes the runtime
- `[0:52]` value type.
- `[0:53]` In the comments in the code, you
- `[0:55]` can see what each type of call returns.
- `[0:58]` One thing to mention is that type of does not return class names
- `[1:01]` for objects, like parts or folders,
- `[1:04]` for those type of will return instance.
- `[1:06]` Class checks are instance-specific.
- `[1:09]` So if you need the actual class, use isa or dot class
- `[1:13]` name on the instance.
- `[1:15]` Lastly, we will talk about exporting types.
- `[1:17]` You export types from inside module scripts.
- `[1:20]` So other scripts can use the same type definitions.
- `[1:23]` You define your type structure like normal,
- `[1:25]` but prefix it with the export keyword.
- `[1:27]` Then from another script, you can read that type
- `[1:30]` with the module variable name, a dot, and then the type name.
- `[1:33]` Optionally, you can create a local type,
- `[1:36]` alias at the top of the script to avoid repeating the module,
- `[1:40]` dot path every time you use that type.
- `[1:42]` This should give you a solid foundation
- `[1:44]` for writing safer and more maintainable code.

## Keyframes

**0:06**

![[zgoat-7605112404665503007-frame_01_006s.jpg]]

**0:20**

![[zgoat-7605112404665503007-frame_02_020s.jpg]]

**0:33**

![[zgoat-7605112404665503007-frame_03_033s.jpg]]

**0:47**

![[zgoat-7605112404665503007-frame_04_047s.jpg]]

**1:00**

![[zgoat-7605112404665503007-frame_05_060s.jpg]]

**1:14**

![[zgoat-7605112404665503007-frame_06_074s.jpg]]

**1:27**

![[zgoat-7605112404665503007-frame_07_087s.jpg]]

**1:41**

![[zgoat-7605112404665503007-frame_08_101s.jpg]]

## Related

- Profile: [[@._zgoat Profile]]

**In the vault:**

- Luau Type Checking
- Luau Type Annotations
- Luau typeof vs type
- Instance IsA
- ModuleScripts
- Luau Data Types
