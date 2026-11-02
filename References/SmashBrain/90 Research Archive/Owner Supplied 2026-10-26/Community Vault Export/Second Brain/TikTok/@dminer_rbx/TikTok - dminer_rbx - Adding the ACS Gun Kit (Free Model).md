> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Adding the ACS Gun Kit (Free Model)"
tags: [source/tiktok, lesson/video, reference, topic-combat, topic-studio-workflow]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7610851886060686612
date: 2026-02-25
duration_seconds: 16
views: 282100
likes: 8679
comments: 197
shares: 790
saves: 5334
video_id: "7610851886060686612"
quality: keep
quality_score: 7.5
stale_risk: true
api_checked: 2026-10-24
---

# Adding the ACS Gun Kit (Free Model)

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7610851886060686612) · 2026-02-25 · 0:16

**Stats (as reported by TikTok):** 282,100 views · 8,679 likes · 197 comments · 790 shares · 5,334 saves

**Original caption:** How to add realistic guns to your roblox studio game tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7610851886060686612-cover.jpg|240]]

## Summary

How he adds "realistic guns": search **ACS** (Advanced Combat System, a popular free FPS framework) in the Toolbox, insert the first result, drag each folder into the service it's named after (ServerScriptService, ReplicatedStorage, StarterPlayer and so on) and Ungroup. Then open **Avatar → Avatar Settings** and set the body type to **R6 Only**, because the kit is built for R6.

## Key points

- ACS ships as one model with folders named after their target services. Move each folder, then Ungroup.
- The kit expects R6 characters. In Avatar Settings the choices are R15 Only, R6 Only, or R15 & R6.
- This is a framework drop-in, not a scripting lesson. You get guns fast but inherit someone else's code.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-02-25 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

> [!danger] Security caveat
> "Insert the first Toolbox result" is risky for a framework this popular. Many re-uploads are modified. A **February 2026 DevForum community warning** showed that a modified ACS build's server code did `require(tool.ACS_SETTINGS)` on a value a client could send, which let exploiters load their own package. Use the **official ACS release** linked from its DevForum release thread, not a random re-upload. Then search the kit for `require(` calls before publishing. See [[TikTok - dminer_rbx - How require() Backdoors Break Your Game]].

- Avatar settings: the R6 / R15 choice is in Studio's **Avatar Settings** window (checked against the video frames). Switching the whole game to R6 changes animations, emotes and layered clothing support, so decide early.
- ACS is still maintained (official releases thread on the DevForum). Older 1.x builds are legacy.
- For a custom weapon system, see Guide - Tools and Combat Hitboxes and Guide - Raycasting and Projectiles.

## Keyframes

**0:02**

![[dminer_rbx-7610851886060686612-frame_01_002s.jpg]]

**0:10**

![[dminer_rbx-7610851886060686612-frame_03_010s.jpg]]

**0:14**

![[dminer_rbx-7610851886060686612-frame_04_014s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- g_weapons_kit_config
- Guide - Tools and Combat Hitboxes
- Guide - Raycasting and Projectiles
- Skill - Security and Anti-Exploit
- SECURITY-NOTES
- [[TikTok - whyitsjohnny - Check Free Models for Hidden Scripts]]

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 2 dev terms (toolbox, tutorial), 10 step cues, 50 transcript words
