> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Claude Opus Roblox Studio Cheat Sheet"
tags: [source/tiktok]
creator: "@lihfolk"
platform: tiktok
url: https://www.tiktok.com/@lihfolk/video/7689727813309435150
date: 2026-09-25
upload_time_utc: 2026-09-26T06:33:07Z
duration_seconds: 552
views: 710400
likes: 61600
comments: 755
shares: 9739
saves: 35964
music: "original sound - lihfolk - lihfolk"
hashtags: ["claude", "roblox", "robloxai", "robloxgames", "robloxstudio"]
video_id: "7689727813309435150"
transcript_language: "en"
---

# Claude Opus Roblox Studio Cheat Sheet

From [[@lihfolk Profile]] · [Watch on TikTok](https://www.tiktok.com/@lihfolk/video/7689727813309435150) · 2026-09-25 · 9:12

**Stats (as reported by TikTok):** 710,400 views · 61,600 likes · 755 comments · 9,739 shares · 35,964 saves

![[lihfolk-7689727813309435150-cover.jpg|240]]

## Summary

His top video (710K views): a do's-and-don'ts cheat sheet for building a Roblox game with Claude Opus 5.5 over MCP, using his RNG game Roll A Blade. Covers picking a game idea, building the map first, where AI is weak (prop placement, open GUIs), black-stroked GUI icons, shop layout for monetization, Claude Design 3D models with rig Luau, usage management, and a model-import skill.

## Key points

- Start from a proven simple loop (RNG/roll, "steal a ___"): repeatable core loop + progression + monetization.
- Use any AI to draft a game summary, paste it into Claude and say "ask me as many questions as you need" (it asks 5-10).
- Titles must be instantly clear to kids ("Steal a Cryptid" → "Steal a Mythical Creature").
- Connect Roblox Studio through the MCP and work **one step at a time**, starting with the map, not the scripts.
- AI limit: it builds terrain and structures (cliffs, volcano) but is bad at placing props like trees and bushes, so place those yourself.
- GUI: always black-stroke icons. AI can make HUD buttons, but opened GUI screens need specific prompts and manual tweaks.
- Shop: big tiles for bundles and premium buys, small tiles for single items. A good shop GUI raises monetization.
- 3D: Claude Design → "generate me a roblox ready model/animation of ..." → download the GLB + Luau → import, then paste the Luau in the command bar (or give it to Claude) to rig.
- Usage: Claude Max (5-hour resets), medium effort, Opus 5.5; Astra and "Fable" burn usage faster.
- Make a *model importing* skill so repeat imports don't take 3-5 minutes of re-coding each time.

## Steps for a Roblox dev

1. Write a one-paragraph game brief (loop, progression, monetization) and let Claude interview you.
2. Pick a short, kid-readable title.
3. Build order: map → core loop scripts → HUD → shop → models/VFX → polish.
4. Place props by hand after the AI makes the base terrain.
5. Black-stroke all icon PNGs, and design the shop with bundle tiles first.
6. Turn every repeated AI task (importing models) into a skill or saved prompt.
7. Plan your sessions around usage resets and keep a status note between sessions.

> [!warning] Vault Keeper note
> Transcript suggests making new ChatGPT accounts to get around image-generation limits (terms-of-service abuse), and screenshotting another game's GUI to have AI regenerate it (copying risk). Recorded as cautions only.

## Caption

OPUS is insane, pt.3 otw soon (DISCORD IN BIO) #roblox #robloxgames #robloxstudio #robloxai #claude

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` Claude opus 5.5 is a fucking cheat code when it comes to making games in Roblox studio
- `[0:05]` So I'm gonna be giving y'all the cheat sheet on actually like how to use it
- `[0:08]` You know I'm saying the do's and don'ts what I know what I don't the limits
- `[0:11]` You know what I mean just exactly you know how to make this process as easy as possible
- `[0:14]` And how you know you can get on your way and you know make some insane games
- `[0:19]` So let's get to it. So if you haven't watched my last video. This is the game
- `[0:21]` I'm currently making it's called roller blade
- `[0:23]` It's basically just like a normal roller or RNG game you roll something in my case. It's gonna be blades
- `[0:29]` Basically if you want to start all you got to do is just pick an existing game
- `[0:33]` Right, it's kind of hard to go out, you know the woodworks and and create your own like sort of game unless you have like a
- `[0:38]` So, you know like a simple game style most games
- `[0:40]` You kind of just want it to be a repetitive loop something simple something like easily
- `[0:45]` Recreatable and easy to enjoy easy to repeat right so you want a progression system
- `[0:49]` You want a way to monetize the game
- `[0:51]` You just want a good core game loop to actually make the game enjoyable
- `[0:54]` It's gonna start with the game idea right and you could do this in any AI you could do this in Claude
- `[0:57]` You could do this in chat you could do this in fucking deep-seek for all okay
- `[1:01]` It really doesn't matter
- `[1:01]` You just need some sort of AI to create a script basically or like a summary of the game that you can then input into Claude
- `[1:07]` And it'll start generating what it you know needs to start with I said boom
- `[1:10]` I said generate me a prompt for a steel or burn rot type game new idea niche
- `[1:14]` And then it gave me this little joint steel encrypted now
- `[1:17]` I'm not gonna lie steel encrypted is not a good idea
- `[1:20]` Because cryptid the word cryptid no one really knows what that is right
- `[1:24]` I'm gonna be honest a lot of the people who play this game are kids
- `[1:26]` So you want them to be able to easily understand what you know the game they're playing is through the title
- `[1:31]` If y'all don't know what a cryptid is it's like these these guys like mythical creatures type shit
- `[1:35]` But I would just change this to like steal a mythical creature even like just whatever like some some you know
- `[1:40]` Other than that because you know the title needs to be like recognizable
- `[1:44]` But yeah, so all you would do is just copy this put it into Claude
- `[1:47]` Paste it and then say ask me as many questions as you need and then it's gonna ask you like five to ten questions about the game
- `[1:54]` So you can you know this way you can tailor it more towards exactly what you want
- `[1:57]` Unfortunately, my usage is so cooked right now. I can't even I literally can't even paste this in you can see
- `[2:01]` So then it's just gonna start creating the game obviously make sure roblox is connected through the mcp
- `[2:06]` The thing is it's you want to do one
- `[2:09]` Step at a time. So, you know, you obviously want to start with the map
- `[2:12]` I wouldn't even start with the logic and scripts of the game
- `[2:15]` I would actually just start with the map right because a shitty map no one's even gonna play the game
- `[2:19]` So you've got to learn how to kind of make a decent map. Well, I can do 90% of it for you
- `[2:23]` Claude can make you like the basic structures and like the basic like actual map map, right?
- `[2:29]` But the textures not the textures, but the models inside the map are low key
- `[2:34]` You're gonna have to place them. Um, that is a limit that I would say AI has
- `[2:38]` I'm not sure if it's just like the complex setup of my map that makes
- `[2:42]` Like AI struggle or something, but I wouldn't even call this complex because it's it's flat
- `[2:47]` But AI really doesn't do it that well. It doesn't really lay things out well
- `[2:51]` For some reason like like trees bushes and things like that sometimes it struggles with that
- `[2:55]` I'm not saying it always does. Maybe I just used like bad prompts
- `[2:58]` But in my experience, it doesn't really like do trees and all that that way
- `[3:02]` But AI did generate like these cliffs
- `[3:05]` I changed the colors for all these obviously but generated, you know, basically most of the map of the volcano
- `[3:11]` This is just a toolbox asset. Um, the map kind of still looks like shit
- `[3:14]` Obviously, there's still a lot of work to do. But for the most part, this is pretty decent
- `[3:17]` And I would even consider this playable as long as you know, your audience isn't above the age of 10
- `[3:22]` And when it comes to GUI, it's pretty simple
- `[3:24]` All you really need to do is just get the logos and the PNGs
- `[3:27]` The PNGs are probably like the easiest thing to do because you know, you just have to
- `[3:31]` Low key just look up another game and it gets screenshot the GUI and just give it to chat to BT
- `[3:35]` And just be like give me, you know, generate me the PNG these GUI assets and it'll do that
- `[3:40]` Make sure all your shit is black stroked
- `[3:44]` If it's not, it's just not gonna look that good. You'll see you'll notice like the upgrades arrows here
- `[3:49]` That the black stroke is not that thick compared to these and you see how it just kind of throws it off
- `[3:53]` It always black stroke your GUI icons. That's like just it's very very important
- `[3:58]` So when it comes to like open GUI, right?
- `[4:00]` Like when you're actually like opening these icons like clicking on the icon and opening the actual screen
- `[4:05]` These are a little bit harder to make
- `[4:08]` AI can make decent ones, right?
- `[4:09]` But you're gonna have to be pretty specific with what you tell it and you're gonna have to do a lot of tweaks
- `[4:14]` So I honestly think that GUI is something that you should get comfortable kind of creating by yourself
- `[4:19]` I'm not gonna sit here and act like I did this exact, you know, this whole thing by myself
- `[4:22]` But the header, you know, the X icon the shop icon, you know, these like tile joints the text, you know
- `[4:28]` The buy buttons all that I pretty much did myself, you know the icons and all that like those are pretty easy things that is like
- `[4:34]` You got it. You kind of got to learn but at the same time, you know, if you want you could just tell AI to do it
- `[4:39]` So this is a pretty standard like shop layout
- `[4:41]` You have large badges or large tiles and then smaller tiles the large tiles typically go for bundles or like more
- `[4:48]` Like, you know crazier sort of purchases and this is, you know, really how you can get your monetization
- `[4:54]` Stats up there
- `[4:56]` Is by making a nice shop GUI, honestly, I think that like it goes such a long way people don't even understand
- `[5:02]` All right, so then comes 3d models, right? This obviously plays into the map a little as well
- `[5:07]` So 3d models are best generated in my opinion by claw design
- `[5:11]` This is an enemy that I actually just generated in claw design
- `[5:15]` You'll notice that you can actually put animations on there. You can use different effects, you know
- `[5:19]` I'm saying it and it'll basically do everything for you
- `[5:22]` All you have to do is tell it to set up the lua
- `[5:24]` So it actually knows how to rig the model but outside of that you can do that for basically about anything
- `[5:31]` Have biome assets, right?
- `[5:33]` I didn't actually end up using all these because they didn't look that good
- `[5:36]` But um, it generated assets for different biomes all pretty decent by the way
- `[5:41]` I told it to animate it and as you can see it kind of did some dumb shit
- `[5:43]` But I just wanted some particle effects and some lighting effects on it. Um, just to make it, you know cleaner
- `[5:49]` But it generated me all these assets, which you could use, you know, realistically you could use it
- `[5:53]` Even generated me a weapon inspection animation. So it's pretty insane. That's actually kind of shit now that I look at it
- `[5:58]` But um, it's pretty insane, bro. You literally all you have to do is just tell it what to do
- `[6:02]` You know what I mean when you're typing this in you just got to be like generate me a roblox ready
- `[6:06]` Model of so and so or if you want to animation you just be like generate me a roblox ready animation
- `[6:12]` For whatever, you know what I mean, you just have to be able to describe
- `[6:14]` Yeah, once you do that you download the glb you download the lua and then you could do two things
- `[6:19]` You could either paste the lua into the command bar yourself and then it'll rig it for you
- `[6:23]` Or you can just import the model and then give the lua to claw as far as usage goes
- `[6:28]` And how to like optimize your usage
- `[6:31]` I use clawed max, right? I don't really use chat gbt
- `[6:34]` When it comes to the mcp like I don't I don't really like use
- `[6:40]` Chat gbt for the actual like studio editing. That's I kind of just leave all of that to clawed
- `[6:44]` I think clawed is most efficient at that as they you know, since they just released 5.5 opus
- `[6:49]` Compared to astra bro astra burns through usage like like no other bro
- `[6:54]` So I really don't even use my astra all that much
- `[6:56]` It's actually mainly just clawed and the max like the hundred dollars a month subscription gets you low key like
- `[7:03]` All you need obviously the game is not gonna you can't make it in a day, right?
- `[7:06]` You can't make it in a day with the usage. It's gonna take like a few weeks. I'm not even alive, but it's 100% worth it
- `[7:12]` Um considering that you know, you you get a five hour reset
- `[7:16]` You know I'm saying so it's like you you know, you work on it for two three hours
- `[7:19]` You take it to our break you work on it again. It's a pretty simple thing
- `[7:22]` But in terms of managing it I do everything in medium effort before I was using opus five
- `[7:27]` I tried fable, but I personally don't love fable
- `[7:30]` I'm not gonna lie that shit burns through usage just as bad as astra does
- `[7:34]` So I would just stick it to 5.5. I mean they just released that but you know
- `[7:38]` And what you could do is you could go in here and you could add a skill
- `[7:42]` I added a import added an import model skill. So it's just like it helps
- `[7:47]` The ai like learn how to import things way quicker because it used to take like
- `[7:52]` Five minutes bro five straight minute or like three to five minutes of of straight coding from from
- `[7:57]` Claude to import a new model not even the first model a new model, right?
- `[8:00]` It's the same exact thing every time but it would still take like five minutes every time
- `[8:04]` So in order for me to like automate that process and make it quicker just added a model importing skill for roblox
- `[8:10]` I told chat gbt to just generate me the description for the skill and I can't actually open the skill for some reason
- `[8:16]` Oh, yeah, I imported this and then whenever I am importing a model I can just type
- `[8:22]` Model importing right and then it'll it'll read that skill and it'll know what to do faster, you know
- `[8:27]` I'm saying as far as png go chat gbt has no limit on image generation when it comes to
- `[8:35]` No paid subscription or anything. I'm pretty sure
- `[8:38]` You could just continuously make new accounts and generate like four to five images
- `[8:42]` I think per account outside of that bro. I mean I would say, you know, there's not much else to it
- `[8:46]` I mean, you know everything that you need to do the AI can honestly do it
- `[8:51]` But as far as like making things perfect, you know and making things like like, you know ready for the public
- `[8:57]` That is on you a little bit to, you know, sort of like fix things, you know, you got a sort of troubleshoot like here
- `[9:03]` You know, I don't want like I don't want people to look outside and see that the
- `[9:07]` Cliffs are kind of like jaggedy. So I'm gonna fix it right like it's just simple shit. Um,
- `[9:11]` So, yeah

## Keyframes

**0:34**

![[lihfolk-7689727813309435150-frame_01_034s.jpg]]

**1:43**

![[lihfolk-7689727813309435150-frame_02_103s.jpg]]

**2:52**

![[lihfolk-7689727813309435150-frame_03_172s.jpg]]

**4:01**

![[lihfolk-7689727813309435150-frame_04_241s.jpg]]

**5:10**

![[lihfolk-7689727813309435150-frame_05_310s.jpg]]

**6:19**

![[lihfolk-7689727813309435150-frame_06_379s.jpg]]

**7:28**

![[lihfolk-7689727813309435150-frame_07_448s.jpg]]

**8:37**

![[lihfolk-7689727813309435150-frame_08_517s.jpg]]

## Related

- Profile: [[@lihfolk Profile]]
- [[TikTok - lihfolk - Roll A Blade Devlog Pt1 (AI Workflow)]]
- [[TikTok - lihfolk - Shop GUI Tutorial with AI Polish]]
- [[TikTok - lihfolk - AI Model Generation with Animations and VFX]]
- [[TikTok - lihfolk - Optimize Claude for Roblox Studio Pt1]]
- [[TikTok - lihfolk - Roll A Blade Postmortem (Funnels and Tutorial)]]

**In the vault:**

- Skill - AI-Assisted Dev
- Skill - Map Building
- Skill - UI and GUI
- Skill - Monetization
- Guide - Game Passes and Developer Products Shop
- Art - Icons Thumbnails and Logos
- TizzyRBLX12 - Market Research and Idea Finding
- Skill - Blender and Model Making
