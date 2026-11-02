> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How I'd Fix This Game (Onboarding Review)"
tags: [source/tiktok, lesson/video, business-growth]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7616527312682781954
date: 2026-03-12
duration_seconds: 95
views: 1531
likes: 26
comments: 5
shares: 2
saves: 4
video_id: "7616527312682781954"
quality: keep
quality_score: 5.1
stale_risk: true
api_checked: 2026-10-24
---

# How I'd Fix This Game (Onboarding Review)

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7616527312682781954) · 2026-03-12 · 1:35

**Stats (as reported by TikTok):** 1,531 views · 26 likes · 5 comments · 2 shares · 4 saves

**Original caption:** How I'd fix this #Roblox game as a #gamedev

![[gnomecode-7616527312682781954-cover.jpg|240]]

## Summary

GnomeCode plays a viewer's civilisation-building game and gives an onboarding critique. At join, the player faces five systems at once (a building table, a class table, a store, a town hall and more) plus text, so nothing feels worth investing in. His fix: cut the up-front stuff, skip text walls, and introduce **one mechanic at a time**, the way Minecraft starts with punching a tree, then a crafting table, then a furnace, with potions and enchantments only near the end game. Less to explain means easier onboarding. (Included by a manual quality override. The auto-scorer rated it lower because there is no code.)

## Key points

- Don't front-load systems. Every station visible at spawn is one more thing the player has to learn before they have fun.
- Replace text walls with step-by-step prompts that show the next single action.
- Unlock systems in a ladder (gather → craft → refine → advanced), each one introduced when it becomes useful.
- Start with gameplay, not menus. If the first minute is all explanation, players leave.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-12 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- No Roblox APIs in this video. It's design advice.
- To measure whether a step-by-step tutorial works, Roblox's onboarding funnel analytics (`AnalyticsService:LogOnboardingFunnelStepEvent`) logs each step. See LogOnboardingFunnelStepEvent and Onboarding Funnel.

## Keyframes

_The creator's webcam is blacked out in these images._

**0:05**

![[gnomecode-7616527312682781954-frame_01_005s.jpg]]

**0:17**

![[gnomecode-7616527312682781954-frame_02_017s.jpg]]

**0:29**

![[gnomecode-7616527312682781954-frame_03_029s.jpg]]

**0:41**

![[gnomecode-7616527312682781954-frame_04_041s.jpg]]

**1:05**

![[gnomecode-7616527312682781954-frame_06_065s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- TizzyRBLX12 - Onboarding and First Session
- First 60 Seconds Onboarding
- Onboarding Funnel
- LogOnboardingFunnelStepEvent
- h_quest_onboarding_design
- Core Loop Design
- Deep Dive - Genre Design Breakdown

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: manual: experienced dev reviews a live game with concrete onboarding/retention fixes (introduce one mechanic at a time, cut text walls) (auto said: substantive: 2 dev terms (onboarding, table), 1 step cues, 260 transcript words)
