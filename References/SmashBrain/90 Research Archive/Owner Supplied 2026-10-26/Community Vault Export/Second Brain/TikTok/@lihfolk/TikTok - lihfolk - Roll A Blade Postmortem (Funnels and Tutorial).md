> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Roll A Blade Postmortem (Funnels and Tutorial)"
tags: [source/tiktok]
creator: "@lihfolk"
platform: tiktok
url: https://www.tiktok.com/@lihfolk/video/7699896094947331342
date: 2026-10-23
upload_time_utc: 2026-10-23T16:10:19Z
duration_seconds: 290
views: 15300
likes: 604
comments: 41
shares: 46
saves: 205
music: "original sound - lihfolk - lihfolk"
hashtags: ["ai", "roblox", "robloxai", "robloxdev", "robloxgame"]
video_id: "7699896094947331342"
transcript_language: "en"
---

# Roll A Blade Postmortem (Funnels and Tutorial)

From [[@lihfolk Profile]] · [Watch on TikTok](https://www.tiktok.com/@lihfolk/video/7699896094947331342) · 2026-10-23 · 4:50

**Stats (as reported by TikTok):** 15,300 views · 604 likes · 41 comments · 46 shares · 205 saves

![[lihfolk-7699896094947331342-cover.jpg|240]]

## Summary

Postmortem on his own game Roll A Blade, which players called "one of the worst games ever created". It was badly optimized, the loading screens put new players off, and the analytics funnel showed where they quit. Cutting the tutorial from 10 steps to 3 raised conversion. It still earned about 8-9K Robux at a peak of about 11 CCU.

## Key points

- Poor optimization plus loading screens were the main reasons new players left.
- Creator Dashboard → Analytics → **Funnels** shows exactly which step players drop at. On-screen: an older tutorial funnel at 9.42% total conversion (biggest drop "10. boss") and Tutorial_v5 at 31.48% (biggest drop "8. gate1").
- Players were leaving at the *salvage* step, so he removed steps and kept a 3-step tutorial with a highlighted pointer ("Step 2/3: Open BACKPACK and EQUIP your blade").
- The first roll shows new players legendary/epic results right away, which gives them an early hook.
- Left-side ability buttons: heal and a force field (useful when AFK in a zone).
- Monetization still worked at tiny CCU: server luck and a bundle sold best.

## Steps for a Roblox dev

1. Add funnel events for each onboarding step (AnalyticsService) and check Analytics → Funnels after each update.
2. Find the step with the biggest drop and remove it or make it simpler; aim for a tutorial of 3 or so steps with a pointer/highlight.
3. Cut or shorten loading screens and test on a low-end device before publishing.
4. Give new players an exciting first reward within the first minute.
5. Offer a server-wide luck boost and a clear bundle in the shop.

## Caption

DISC IN BIO#roblox #robloxai #ai #robloxdev #robloxgame

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` So players are often saying that this is one of the worst games ever created
- `[0:30]` The loading screens which is kind of interesting, but I think that was honestly one of the deterring factors for new players
- `[0:37]` The game was just super super poorly optimized
- `[0:40]` I mean I went through so many so many different prompts trying to optimize the game and trying to like figure out ways to sort of
- `[0:46]` Keep know the games like visual style while also optimizing it because what you'll notice is you can go over here to the analytics
- `[0:53]` And click funnels you'll notice like my conversion is horrible and you can see exactly like when players are leaving
- `[0:59]` So I used to have an old tutorial. It was like a 10-step tutorial, but I then made a new tutorial
- `[1:03]` You can see the conversion ended up coming up, but players, you know still ended up leaving pretty fast
- `[1:08]` They ended up leaving like on the salvage button
- `[1:11]` So I ended up taking all of these steps out and just making the tutorial three three steps
- `[1:16]` So this is a huge thing in my opinion is like having a little highlighted slash pointer tutorial
- `[1:21]` So it tells you to roll your blade as you see you roll a blade
- `[1:23]` I have legendaries and epics showing in the first roll this way players are like, oh shit
- `[1:59]` This is the left side as you can see it looks pretty good of different abilities
- `[2:02]` All right, so we have a heal ability and then we have a force field in case like you want to go AFK in the zone
- `[2:07]` Finally enough have actually made like eight to nine thousand robux off this game
- `[2:11]` Which is incredibly funny because this shit peaked at like 11 ccu
- `[2:15]` But there actually were a few people who wanted to spend some good money on this game
- `[2:19]` A lot of people bought the server luck a few people actually bought this bundle which is crazy to me

## Keyframes

**0:18**

![[lihfolk-7699896094947331342-frame_01_018s.jpg]]

**0:54**

![[lihfolk-7699896094947331342-frame_02_054s.jpg]]

**1:30**

![[lihfolk-7699896094947331342-frame_03_090s.jpg]]

**2:06**

![[lihfolk-7699896094947331342-frame_04_126s.jpg]]

**2:43**

![[lihfolk-7699896094947331342-frame_05_163s.jpg]]

**3:19**

![[lihfolk-7699896094947331342-frame_06_199s.jpg]]

**3:55**

![[lihfolk-7699896094947331342-frame_07_235s.jpg]]

**4:31**

![[lihfolk-7699896094947331342-frame_08_271s.jpg]]

## Related

- Profile: [[@lihfolk Profile]]
- [[TikTok - lihfolk - Roll A Blade Devlog Pt1 (AI Workflow)]]
- [[TikTok - lihfolk - Claude Opus Roblox Studio Cheat Sheet]]
- [[TikTok - lihfolk - Slash VFX in One Minute]]
- [[TikTok - lihfolk - Connect Obsidian Vault and Graphify]]

**In the vault:**

- Analytics and Retention Metrics
- TizzyRBLX12 - Onboarding and First Session
- Reference - Performance Checklist
- Skill - Performance
- Developer Products
- Skill - Monetization
