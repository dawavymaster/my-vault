> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Roll A Blade Devlog Pt1 (AI Workflow)"
tags: [source/tiktok]
creator: "@lihfolk"
platform: tiktok
url: https://www.tiktok.com/@lihfolk/video/7689573948119338253
date: 2026-09-25
upload_time_utc: 2026-09-25T20:36:02Z
duration_seconds: 262
views: 72400
likes: 4996
comments: 167
shares: 704
saves: 2113
music: "original sound - lihfolk - lihfolk"
hashtags: ["ai", "astra", "claude", "opus", "opus5", "robloxai", "robloxdev", "robloxgames", "robloxstudio"]
video_id: "7689573948119338253"
transcript_language: "en"
---

# Roll A Blade Devlog Pt1 (AI Workflow)

From [[@lihfolk Profile]] · [Watch on TikTok](https://www.tiktok.com/@lihfolk/video/7689573948119338253) · 2026-09-25 · 4:22

**Stats (as reported by TikTok):** 72,400 views · 4,996 likes · 167 comments · 704 shares · 2,113 saves

![[lihfolk-7689573948119338253-cover.jpg|240]]

## Summary

Part 1 devlog of Roll A Blade (about 35-40% done at that point), a blade-rolling RNG game built mostly with Claude (Opus 5.5 / Claude Design). He tours the UI, blades with auras and animations, enemies, a boss, and lists what AI couldn't do.

## Key points

- UI done: shop, rebirth page, backpack, blades/items, shards, equip/unequip, upgrades, friend boost, daily spin, crafting table for shards → blades.
- Each blade rarity gives an aura; some blades have custom animations (e.g. doves circling the blade).
- Enemies are animated (Claude Design); there is a Sun King boss that spawns lions (its summon animation was still to do).
- Claude Design previews don't carry over 1:1 into Roblox; the results look different once imported.
- To-do: limit enemy types to 1-3 per zone, fix render distance, add a death screen, scale weapon VFX down. He wondered whether blood splats would affect the game's rating.
- Market note: the current Roblox scene is "find a game that's popping and put your own spin on it".

## Steps for a Roblox dev

1. Keep 1-3 enemy types per zone so zones feel distinct.
2. Tie VFX/aura strength to rarity, and size effects to the weapon.
3. Check gore (blood splats) against Roblox's content maturity guidelines before publishing.
4. Test render distance and streaming early on low-end devices.

## Caption

pt1 , sorry for yap, heading home for the weekend so hella progress and pt 2 will be up on monday #opus #claude #opus5.5 #astra #ai #robloxai #robloxdev #robloxstudio #robloxgames

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` Yo, what is going on boys? It's the boys. So today's video man, I'm gonna be showing y'all a little bit about this game that I made as y'all can see.
- `[0:07]` This game is like 40, 35, 40% done. So I'm not gonna sit here and act like this game is finished and it's all, you know, perfect.
- `[0:13]` But I just wanna break down the workflow a little bit to y'all and kinda just explain a little bit about how to use AI.
- `[0:18]` Give y'all a little bit of insight on, you know, what the limits are for the AI. You know, what it can and cannot do and how to use it efficiently, right?
- `[0:25]` Let's get into it. So this is basically role of blade. Y'all have played like any of those role of games where it's just like a shit ton of level rolling for things, you know what I'm saying?
- `[0:32]` There's different rarity item, yada, yada, yada. It's basically that, obviously it doesn't look all that insane right now.
- `[0:38]` If you were to play this game, you'd probably be like, oh yeah, I'm out of here. But this is sort of just like the backbones laid out for the game.
- `[0:44]` There's still so much more to be added. But if we play the game, this is the game. I'm not actually sure if this is how the game is gonna look when it's posted.
- `[0:51]` I'm really hoping that it won't look like this because this looks like straight garbage, but you know, I'm gonna try to tune it up a little bit.
- `[0:57]` But yeah, as you can see, we have a lot of the UI down. GUI, you know what I'm saying? We got the shop. We got a rebirth page.
- `[1:03]` We've got a backpack. You know what I'm saying? We got blades and items. So you got these different shards.
- `[1:10]` You can unequip the blades. You can equip the blades. You know what I'm saying? Each blade rarity will give you an aura.
- `[1:17]` We've got some cases here that I gotta change. Obviously, we do have some floating shop elements here.
- `[1:23]` But then we got the upgrades page. Looks like this. Obviously, this is still requires a little bit of work.
- `[1:28]` But that's that. And then we got, you know, the friend boost. This doesn't work, obviously. I don't know if this can even work in studio.
- `[1:33]` But we got a daily spin. This, I think, was literally just AI generated. This is like a completely old model that I had.
- `[1:39]` I gotta delete that. I don't even know why that's there. But all of these, you know, all of that will be changed in due time.
- `[1:44]` For the most part, y'all know sort of how the scene has been set out recently with Roblox.
- `[1:48]` It's just like, you know, you find a game that's already popping and you just sort of change it up a little bit, you know what I'm saying?
- `[1:53]` You kind of put your own spin on it and you just repost it, you know what I'm saying?
- `[1:56]` As you can see here, I added like a little crafting table. So you're going to be able to like collect shards and craft blades or maybe upgrade blades.
- `[2:03]` I'm not entirely sure exactly what I'm going to do with that, but something along those lines, right?
- `[2:07]` But you'll notice, you know, I have a whole lot of different blades. We have a lot of different rarity blades.
- `[2:11]` This blade has a animation that comes with it. So as you'll notice, like this one, the Null Rift.
- `[2:17]` I'll get the Senbanzu. This is like birds, like doves that kind of fly around it. See, they form a little.
- `[2:24]` And again, all of this, literally all of this generated with Claude.
- `[2:28]` If I pull up Claude here, almost all of this bro is generated solely with Claude.
- `[2:32]` And the only thing that sucks about Roblox is like, it can't actually take these designs one to one.
- `[2:38]` So like, you know, it might look like this in Claude, but like when you import it into the game, it's not going to really much like that.
- `[2:44]` And that's, you know, it kind of pisses me off because it's like, damn, like it looks so damn cool in the design.
- `[2:49]` And then, you know, when you'll put it in Roblox, it'll just, it'll look a lot different.
- `[2:52]` But for the most part, man, the animations come out pretty crisply, you know what I'm saying?
- `[2:56]` I'm not going to sit here and like complain because it's not like I can really, you know, do something as cool as that.
- `[3:01]` So we have some blood splats when you kill an enemy, right?
- `[3:06]` So if we use like a shittier weapon, like a cleaver, this does not need to be this big.
- `[3:11]` I got to change that.
- `[3:12]` But if we use like a shitty weapon, oh, I just died.
- `[3:14]` Yeah, I also got to add in a death.
- `[3:16]` Wait a minute, I'm getting murdered within the first second.
- `[3:19]` I think it's pretty cool.
- `[3:20]` I really hope that having a blood splat isn't going to like affect my game at all.
- `[3:23]` That would be pretty bad.
- `[3:24]` But yeah, you'll notice each enemy has animations as well.
- `[3:27]` These are all, again, generated in Claude design.
- `[3:30]` All opus 5.5, absolutely beautiful model.
- `[3:33]` A whole lot of different enemies, right?
- `[3:35]` I still have to sort of sort all of these enemies by zone because I don't want like four different enemy types in a zone.
- `[3:40]` I only want like one or two, maybe three max, right?
- `[3:43]` So I kind of, you know, I need to fix that.
- `[3:45]` And then also like the render distance is also pretty shitty.
- `[3:47]` We've got like a volt ward in.
- `[3:50]` We have so many different enemy types.
- `[3:53]` We got a blight, right?
- `[3:55]` Throws like poison shit at you.
- `[3:57]` I got to move these Kegaroos.
- `[3:59]` I look, you don't even fuck with these.
- `[4:01]` It's better than nothing.
- `[4:02]` We have a boss.
- `[4:03]` We have the Leonis Sun King boss who actually spawns lions.
- `[4:08]` That is supposed to be different.
- `[4:10]` It's supposed to be a summon animation for them.
- `[4:13]` This is sort of the game right now.
- `[4:15]` I just want to sort of take y'all, you know, show y'all it.
- `[4:18]` You know what I'm saying?
- `[4:20]` But yeah, appreciate y'all.

## Keyframes

**0:16**

![[lihfolk-7689573948119338253-frame_01_016s.jpg]]

**0:49**

![[lihfolk-7689573948119338253-frame_02_049s.jpg]]

**1:21**

![[lihfolk-7689573948119338253-frame_03_081s.jpg]]

**1:54**

![[lihfolk-7689573948119338253-frame_04_114s.jpg]]

**2:27**

![[lihfolk-7689573948119338253-frame_05_147s.jpg]]

**3:00**

![[lihfolk-7689573948119338253-frame_06_180s.jpg]]

**3:32**

![[lihfolk-7689573948119338253-frame_07_212s.jpg]]

**4:05**

![[lihfolk-7689573948119338253-frame_08_245s.jpg]]

## Related

- Profile: [[@lihfolk Profile]]
- [[TikTok - lihfolk - Claude Opus Roblox Studio Cheat Sheet]]
- [[TikTok - lihfolk - AI Model Generation with Animations and VFX]]
- [[TikTok - lihfolk - Roll A Blade Postmortem (Funnels and Tutorial)]]

**In the vault:**

- Deep Dive - Simulator Collect Sell Rebirth Loop
- Skill - VFX and Particles
- Roblox Policies and Age Guidelines
- Skill - NPCs and AI
- Skill - AI-Assisted Dev
