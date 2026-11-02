> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to build a simple dialog system on Roblox"
tags: [source/youtube, type/system, lesson/video, guide, topic-npcs-ai, topic-ui-gui, topic-scripting-luau]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=oemMqSgj7pw
video_id: "oemMqSgj7pw"
original_title: "How to build a simple dialog system on Roblox"
date: 2026-07-20
duration: "5:54"
duration_seconds: 354
views: 19837
likes: 388
comments: 44
chapters: 7
quality: keep
quality_score: 29.3
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to build a simple dialog system on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=oemMqSgj7pw) · 2026-07-20 · 5:54 · 19,837 views · 388 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-oemMqSgj7pw-02_00082s_goals-and-non-goals.jpg|480]]

## Summary

Andrew from Roblox walks through a deliberately simple, **non-branching** NPC dialogue system. NPCs "say one thing" across a few screens, with plain-text authoring.

Expressiveness comes from swapping **moods** (mood.happy, mood.annoyed). Each mood bundles a portrait image, a short sound, an animation and an optional camera shake. A typewriter effect and a tiny markdown-to-RichText converter finish it off.

The design lesson: start from the data format you enjoy writing, work backwards to the code, put every tunable in one config module, and drop features (animations, typewriter) you don't need. A baseplate with the code is linked from the video.

## Key steps

1. **Server:** use `CollectionService` to find every NPC tagged `Dialogue` and add a `ProximityPrompt` to each. On trigger, start a dialogue if the player isn't already in one.
2. Each NPC model has a `DialogueId` **attribute**. Fire a `StartDialogue` RemoteEvent to the client.
3. **Data:** one ModuleScript per conversation in a DialogueData folder. Each has a unique `id`, a list of screens (text + mood) and an optional idle animation, compiled into one lookup table.
4. **Client session:** build the GUI (code or hand-made), set key bindings, reuse a single Sound for the whole conversation, freeze the player, then show screen 1. The last screen's button says "Exit" instead of "Next".
5. Per screen: set the mood portrait and sound, run a shake if specified, and start the typewriter. Advancing cancels the typewriter and moves on.
6. **Animations play on the server** so other players see the NPC talking. This is the main source of complexity, and the first thing to cut if you don't need it.
7. Put typing speed and other knobs in a central `DialogueConfig`.

## Code and settings

Original typewriter that stays correct with RichText. It reveals characters with `MaxVisibleGraphemes` instead of slicing tags:

```lua
local function typewrite(label: TextLabel, text: string, cps: number)
	label.Text = text
	label.MaxVisibleGraphemes = 0
	local total = utf8.len(label.ContentText) or #text
	local cancelled = false
	task.spawn(function()
		for i = 1, total do
			if cancelled then break end
			label.MaxVisibleGraphemes = i
			task.wait(1 / cps)
		end
		label.MaxVisibleGraphemes = -1
	end)
	return function() cancelled = true; label.MaxVisibleGraphemes = -1 end -- call to skip
end
```

## API check (Creator Docs, 2026-10-24)

- `CollectionService:GetTagged()`, `ProximityPrompt.Triggered`, `Instance:GetAttribute()` and `RemoteEvent:FireClient()` are current.
- `TextLabel.RichText`, `MaxVisibleGraphemes` and `ContentText` are current. `MaxVisibleGraphemes` is a cleaner typewriter than string slicing because it never breaks RichText tags.
- The camera shake uses the community "CameraShaker" library, not a built-in.
- The legacy `Dialog`/`DialogChoice` classes still exist but aren't used here.

## Chapters

- [0:00](https://www.youtube.com/watch?v=oemMqSgj7pw&t=0s) Intro
- [1:14](https://www.youtube.com/watch?v=oemMqSgj7pw&t=74s) Goals and non-goals
- [1:59](https://www.youtube.com/watch?v=oemMqSgj7pw&t=119s) Let's get into it
- [3:27](https://www.youtube.com/watch?v=oemMqSgj7pw&t=207s) Why we replicate animations
- [4:02](https://www.youtube.com/watch?v=oemMqSgj7pw&t=242s) The typewriter effect
- [4:43](https://www.youtube.com/watch?v=oemMqSgj7pw&t=283s) The end result
- [5:01](https://www.youtube.com/watch?v=oemMqSgj7pw&t=301s) Conclusion

## Keyframes

![[robloxcreators-oemMqSgj7pw-02_00082s_goals-and-non-goals.jpg|360]]
[1:22](https://www.youtube.com/watch?v=oemMqSgj7pw&t=82s)

![[robloxcreators-oemMqSgj7pw-03_00127s_let-s-get-into-it.jpg|360]]
[2:07](https://www.youtube.com/watch?v=oemMqSgj7pw&t=127s)

![[robloxcreators-oemMqSgj7pw-04_00215s_why-we-replicate-animations.jpg|360]]
[3:35](https://www.youtube.com/watch?v=oemMqSgj7pw&t=215s)

![[robloxcreators-oemMqSgj7pw-05_00250s_the-typewriter-effect.jpg|360]]
[4:10](https://www.youtube.com/watch?v=oemMqSgj7pw&t=250s)

![[robloxcreators-oemMqSgj7pw-06_00288s_the-end-result.jpg|360]]
[4:48](https://www.youtube.com/watch?v=oemMqSgj7pw&t=288s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - NPCs and AI
- Guide - ProximityPrompts
- Guide - CollectionService Tags
- Skill - UI and GUI
- TikTok - flayodev - Multicolor Text with RichText
- [[YouTube - RobloxCreators - How to make guard NPCs using a state machine]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=oemMqSgj7pw&t=0s) Intro**
>
> This video is about building a simple dialogue system on Roblox. If your games include NPCs, you might want them to say something. Or a lot of somethings. Hey everyone, it's Andrew from Roblox. I grew up playing role-playing games and it's still my favorite genre. Final Fantasy, Ultima, Baldur's Gate, Chrono Trigger, the Mana series, I love them all so much. But when I look back at them today, I see a lot of this. It's understandable, of course, given the constraints of the time and the sheer amount of dialogue in your typical RPG. Many modern games have full voice acting and detailed facial animations, which can be incredible if you have the budget for it. But what we've also seen emerge in the past couple decades is this nice middle ground where static images, short sound effects, oh hey, text styling and effects like screen shake are able to convey the speaker's personality and mood without full voice acting.
>
> It lets you make dialogue dramatically more lively without all that complexity. Plus, you can iterate endlessly on the dialogue itself without having to re-record anything. Any dialogue system has to be tailored to your game, but let's examine this one
>
> **[1:14](https://www.youtube.com/watch?v=oemMqSgj7pw&t=74s) Goals and non-goals**
>
> together. In my case, I'm not interested in a branching system. I want plain old say one thing NPCs. There are some great libraries out there if you want to build a node-based system, and I encourage you to check them out if you need that level of complexity. I want the authoring experience to be super simple, plain text that lets me stay in the flow of writing. The idea is to mix and match different sets of assets to create moods, and that way I can just say mood.annoyed or mood.happy and not have to explicitly define every field for every line of dialogue. I want personality and expressiveness, so I include animations as part of the NPC mood. Not including animations would dramatically simplify the code. We'll We'll talk more about that later.
>
> **[1:59](https://www.youtube.com/watch?v=oemMqSgj7pw&t=119s) Let's get into it**
>
> All right, let's dig in and see how it works. When the server starts, it uses collection service to gather up all NPCs with a given tag, in this case, dialogue, and stick a proximity prompt onto each. I also add the desired behavior for the prompt, which is to start a new dialogue if the player isn't already in one. On the client side, we build the GUI, which in this case is specified as code, but you could easily create it manually as well. Set up the key bindings and wait. After a player triggers the prompt, we get the dialogue ID for the NPC in question. It's an attribute on the model. And kick off the aptly named start dialogue remote event, which brings us to the start session function. The first thing this function does is get the dialogue for the NPC from the dialogue data table. This table is a simple compilation of all module scripts in the dialogue data folder. Each one of these modules must have a unique ID, some number of screens, and an optional idle animation.
>
> After we have the dialogue table, we can set up the single sound instance that we'll use for the entirety of the conversation. Then we freeze the player, enable the GUI, and show the first screen. Then we can start filling in the screen with our assets and data. If it's the last screen, for example, the button should be exit instead of next. We get the mood image and sound, and if there's a screen shake effect for the dialogue, do that, too. The final two lines, though, probably require some explanation.
>
> **[3:27](https://www.youtube.com/watch?v=oemMqSgj7pw&t=207s) Why we replicate animations**
>
> Rather than just playing the animation on the client, we're playing it on the server so that it gets replicated to all players. If another player's watching you run around, they should be able to see that you're conversing with an NPC. They should see the same animation that you see. This looks great, but has the side effect of increasing code complexity since server, the server, has to keep track of animation state. If you don't care about other players seeing animations, or maybe you don't want to play animations at all, awesome, rip it out. I found out in the making of this video that working with rigs can be pretty hard. Simplify your life.
>
> **[4:02](https://www.youtube.com/watch?v=oemMqSgj7pw&t=242s) The typewriter effect**
>
> The last part is the typewriter effect, which gradually adds text to the label instead of showing it all at once. I've broken this out to its own module. I personally find the typewriter effect helps with immersion, since human beings don't speak instantaneously, but removing it is another way to simplify the code here. I also have an extremely short module that converts my own flavor of markdown into Roblox-styled rich text. When the player advances the dialogue, we cancel the typewriter effect and move to the next screen until we reach the end. If the typing speed is too slow for you, not a problem. I stuck that and as many other variables as I could think of into dialogue config.
>
> **[4:43](https://www.youtube.com/watch?v=oemMqSgj7pw&t=283s) The end result**
>
> The end result, to me anyway, feels very expressive, and players who aren't interested in a chunk of dialogue can fast forward without losing that expressiveness. You get different images, sound effects, animations, and even a shake when Lola is angry using Steven's nearly decade-old camera shaker library.
>
> **[5:01](https://www.youtube.com/watch?v=oemMqSgj7pw&t=301s) Conclusion**
>
> I'm not saying you should transplant this dialogue system into your game wholesale. Your game surely has its own needs, but I hope some bits of it are useful for anyone who, like me, prefers to do their authoring in plain text. My original goal was to create a super simple way to write expressive dialogue, so I started with the data format and worked backwards from there. Once I had a data format I liked, it was just a question of writing the code to handle that format. Sticking configuration options into a central file let me iterate quickly, and I generally just tried to keep things simple. You can download a baseplate with all the code from this video in the description below. Let me know how you handle dialogue in your games, and please don't hold back in the comments if you have any uh constructive criticism about how I've handled it in mine. We're all learning all the time. Thank you so much for watching and I'll see you in the next one.
