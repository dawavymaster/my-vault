> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Every Popular Combat System Explained"
tags: [source/youtube, lesson/video, reference]
original_title: "Every Popular Roblox Combat System Explained"
channel: "@iamLudius"
platform: youtube
source: https://www.youtube.com/watch?v=QPNniezfQVA
date: 2025-11-24
duration: "11:08"
duration_seconds: 668
video_id: "QPNniezfQVA"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "game design breakdown of the three main Roblox combat styles (parry-based, combo-based, retro or simple) with shared building blocks, strengths, weaknesses and questions for picking one"
---

# Every Popular Combat System Explained

From [[@iamLudius Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=QPNniezfQVA) · 2025-11-24 · 11:08

![[iamLudius-QPNniezfQVA-01.jpg|320]]

## Summary

A design guide rather than a coding tutorial. All combat shares light attacks (fast, spammable M1s) and health, with add-ons of heavy attacks, blocking, skills and dodging or dashing. Parry-based combat (popularised by Deepwoken) is about timing: a well-timed block parries, leaving a short stun window, and dodges double as movement. It feels skill-based but works best at close range, and ranged fights can drag on. Combo-based combat (battlegrounds games, Shindo Life) is about memory: chaining skills and lights into combos, with more variety and freedom in movement and range. Retro or simple combat (approach, hit, retreat, use an item or skill) is easy for any player, letting you put effort into building, animation, VFX and lore. To choose, ask whether combat is the core of the game, who the players are, and how much planning time you have. You can also mix the styles.

## Key steps

1. List the essentials first: light attack chain, health, then choose add-ons (heavy, block, skills, dodge).
2. Parry-based: give blocks a short perfect-timing window that stuns the attacker. Balance dodges against parries, and keep fights close range.
3. Combo-based: design skills that link (hitstun longer than the recovery), add combo variety, and support movement-heavy fights.
4. Retro: keep inputs few and readable. Add depth through items or skills and the rest of the game.
5. Pick based on how central combat is, the target audience and team capacity. Hybrids are fine.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Humanoid.Health / TakeDamage`
- `Instance:SetAttribute (states like Blocking, Stunned)`
- `os.clock (timing windows)`
- `AnimationTrack:GetMarkerReachedSignal`

## Gotchas

- Parry windows judged on the client feel good but can be spoofed. Validate the timing on the server with some latency allowance.
- Combo systems need hitstun and recovery tuning, or one combo becomes an infinite.
- Close-range parry design breaks down if ranged skills dominate. Decide range early.
- Simple combat still needs strong feedback (hit flashes, sounds, knockback) to feel good.

## Example (original Luau, not the creator's code)

```lua
-- Server: parry window check (block pressed shortly before the hit lands)
local PARRY_WINDOW = 0.18   -- seconds
local LATENCY_GRACE = 0.08  -- allowance for network delay

local function onBlockStarted(character: Model)
	character:SetAttribute("BlockStart", os.clock())
	character:SetAttribute("Blocking", true)
end

local function resolveHit(attacker: Model, defender: Model, damage: number)
	local humanoid = defender:FindFirstChildOfClass("Humanoid")
	if not humanoid then return end
	if defender:GetAttribute("Blocking") then
		local since = os.clock() - (defender:GetAttribute("BlockStart") or 0)
		if since <= PARRY_WINDOW + LATENCY_GRACE then
			attacker:SetAttribute("StunnedUntil", os.clock() + 0.6) -- parry: punish attacker
			return "parry"
		end
		humanoid:TakeDamage(damage * 0.2) -- chip damage through a normal block
		return "blocked"
	end
	humanoid:TakeDamage(damage)
	return "hit"
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=QPNniezfQVA&t=0s) Introduction to combat
- [1:02](https://www.youtube.com/watch?v=QPNniezfQVA&t=62s) Universal combat essentials
- [2:10](https://www.youtube.com/watch?v=QPNniezfQVA&t=130s) Parry-based systems
- [4:20](https://www.youtube.com/watch?v=QPNniezfQVA&t=260s) Combo-based mechanics
- [6:44](https://www.youtube.com/watch?v=QPNniezfQVA&t=404s) Simplistic combat design
- [9:58](https://www.youtube.com/watch?v=QPNniezfQVA&t=598s) Choosing your system

## Keyframes

_Frames from the video (metadata stripped)._

**[0:08](https://www.youtube.com/watch?v=QPNniezfQVA&t=8s)**

![[iamLudius-QPNniezfQVA-01.jpg]]

**[1:10](https://www.youtube.com/watch?v=QPNniezfQVA&t=70s)**

![[iamLudius-QPNniezfQVA-02.jpg]]

**[2:18](https://www.youtube.com/watch?v=QPNniezfQVA&t=138s)**

![[iamLudius-QPNniezfQVA-03.jpg]]

**[6:52](https://www.youtube.com/watch?v=QPNniezfQVA&t=412s)**

![[iamLudius-QPNniezfQVA-04.jpg]]

**[10:06](https://www.youtube.com/watch?v=QPNniezfQVA&t=606s)**

![[iamLudius-QPNniezfQVA-05.jpg]]

## Related

- Profile: [[@iamLudius Profile]]
- [[YouTube - iamLudius - How Good Devs Organize Their Workspace]]
- [[YouTube - iamLudius - Why You Need a Module Loader]]
- [[YouTube - iamLudius - Observer Module Instead of Bindables]]

**Skill hubs:**

- Skill - Game Design
- Skill - Animation
- Skill - Networking and Client-Server

**In the vault:**

- Extras - Combat
- Guide - Tools and Combat Hitboxes
- Server Authority Inputs
- Cooldown Checks

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Introduction to combat**
>
> `[0:00]` For the years I've been on the Roblox platform, whether it's playing or Devon, the thing I've enjoyed the most is combat. I grew up playing combat games that had some sort of fight in them. If it didn't, I probably wasn't playing it. The psychologist did say I should be worried about that. Anyways, I've always loved martial arts, and my favorite shows and movies always have some sort of cool fight scenes. So, I guess it makes sense that the thing I've spent the most time both coding and playing is, well, [music] combat. Now, I'm not going to say I'm an expert, but after playing more Roblox combat games than I can count and rebuilding combat systems [music] over and over, I've definitely learned a lot. If you're watching this video, then chances are combat is one of the features that excites you the most about video games. There's a lot of tutorials already out there that teach you how to code different types of combat. But something that a lot of people usually don't talk about is what type of combat is better for your specific game. So, that's what I want to do today. [music] Cover the most popular combat systems that are on the Roblox platform right now. their advantages, their disadvantages, so that by the end of this video, you are better informed about what type of combat to put into your game.
>
> **[1:02] Universal combat essentials**
>
> `[1:02]` If you ask me, there are three big categories of combat. But before we jump into the different combat types, let's talk about what all combat systems actually have in common. At the end of [music] the day, the goal of any combat system is simple. Destroy your opponent before they destroy you. Everything else is just different ways of achieving that goal. Now, almost every combat system in Roblox and even outside of it is built around a few essentials. First, you have light attacks, which are your basic repeatable attacks, usually fast, low damage, and the main thing you'll be [music] spamming. And then the second and last thing that most of them have in common is health points, which is what your damage subtracts. Usually, if this reaches zero, then you lose. And then there are the add-ons that make each game feel unique. You have heavy attacks, which are usually longer in cooldown or wind up in exchange for more damage. You have blocking, which prevents damage. Skills, which are custom attack sequences or support mechanics. And last but not least, you have dodging or dashing, which lets you dodge and or reposition yourself somewhere else to avoid damage. All of these are what devs combine and [music]
>
> `[2:03]` tweak to make their own styles of combat. And depending on how you mix them, you'll end up in one of the main categories we're about to talk about.
>
> **[2:10] Parry-based systems**
>
> `[2:10]` Number one, [music] parry based combat. The best example of this in Roblox would be Deep Woken. I believe it's the game that popularized this. This combat system usually features different base attacks, your regular M1s. You have also running M1's and aerial M1 ones, plus a heavy attack and a bunch of skills. But what really makes this combat style stand out is its focus on timing. If you block an attack at the right moment, you perform a parry, a kind of mini stun that leaves your opponent vulnerable for a split second, and it [music] gives you a chance to counterattack. Sometimes players will start parry trading, which is when both players keep pairing each other over and over. It's kind of funny to look at actually. This combat style also includes dodging, which is usually easier than pairing, but harder to counter from. The dodge mechanic often doubles as part of the game's movement system. Some players even use it to get around the map faster. When you pair this combat system with a solid variety of [music] skills, this can feel very skill-based and rewarding. There is a downside, though. Most of your combat design has to revolve around close-range fighting. Otherwise, pairing and dodging
>
> `[3:11]` kind of lose their purpose and fights can drag on forever because players [music] can just keep dodging and pairing at range. You can make it work with some clever design choices, but at its core, this style just isn't built for long range combat. Also, another disadvantage is that these types of games are definitely not for everyone. The learning curve is usually pretty high because of the timing aspect. [music] And if you expect players to also use skills, then well, they also have to memorize a huge variety of skills and how to adapt to them basically. So, if your goal is to make a combat system that players can easily hop into and enjoy instantly, this might not be the best style to go for. On top of that, this combat type really depends on players having stable and low ping. Otherwise, you're pretty much cooked. The input delay becomes brutal. I've been there myself. I swear I'm not bad at Deep Woken. My Wi-Fi is just trash. I swear, bro. Trust. Also, the last point I want to make here is that at least in my humble opinion, most pair-based combat games end up feeling pretty similar mechanically, no matter how much the devs try to innovate or tweak it. That's not necessarily a bad thing, though. It can actually make the
>
> `[4:12]` learning curve feel smoother for new players coming from other pair- based combat games, but it does mean your game will feel a little bit less unique. Number two, combo based combat. Examples
>
> **[4:20] Combo-based mechanics**
>
> `[4:22]` of this can be pretty much any battleground game or even Shindo, even though Shindo is a bit more complex and has a lot more depth. No glaze. Hold on. Is that glaze? The real brothers are goed though. This combat style relies on figuring out the best skill combos that you currently have available. This combat style usually over relies on the use of skills. Even though a game doesn't necessarily need to be skill dependent for it to be a combo based game. Think about Barhala for example. It doesn't have any skills per se. You just alternate [music] between different heavy and light attacks. Contrary to prayer-based games, these games can come in a lot of different flavors. Two games can [music] be combo based and feel completely different mechanic-wise. For example, jiu-jitsu shenanigans combat feels very different to Shindos, and the previous two feel very different to the one featured in, for example, Boku and OG My Hero Academia game from my old days. Yeah, Ram old, get over it. [music] This combat style allows for a lot more flexibility in terms of how you're able to do movement and combat as a whole because its main mechanics don't necessarily restrict players to fight in close quarters or with stable low bang.
>
> `[5:24]` If pairbased game skill [music] condition was timing aka reaction time, this combat generous skill condition usually relies a lot more on memory. How many different combos for different situations can you recall while fighting? How long [music] are those combos? That's what this is mainly about. There's also a timing aspect here, but nowhere near as important [music] as for parry-based games. This makes these type of games a lot more user friendly since all players have to do upon joining is memorize a couple of key combinations. Me and my two brain cells find a [music] lot of comfort in being able to absolutely combo someone by just memorizing a set of keys. However, it also comes with its downsides. Infinite combos. Infinite combos is a problem present in a good amount of combo based combat games where the player figures out a combo that the opponent can't really break free once it lands. Sometimes it doesn't even require a skill to pull them off. And these were the reasons for half my crash outs because [ __ ] you mean there's an infinite combo in your game and you don't fix it for 5 months. Like bro, all right. These games also require a lot more planning of their skills if they have skills. that is players can very easily fall into a meta scenario where
>
> `[6:25]` they prefer using a certain character or a certain set of skills [music] solely because they have the most powerful combos or the game's just straight up unplayable outside of that character or set of skills. [music] Ideally, what you'd want is players to use them because of cool mechanics or aesthetics. If it's not, it usually makes your game feel very monotone, and nobody [music] wants that. Number three, simplistic
>
> **[6:44] Simplistic combat design**
>
> `[6:45]` combat. What I mean with this one is the more simple type of combat most Roblox games have. I could have probably named this something else, but I don't got enough brain cells to be bothered with that. Was that to use Chip to come up with a better name? Bro, if you really think I'd use Chip for that. Yeah, Chip did not cook with this one. I'm just going to call it retro combat. If you don't like the name, well, too bad. So, let's just run it back. Number three, Retro Combat. As I've said before, this sort of combat [music] is simple by nature, but it doesn't rely neither on pairing nor combos. It's kind of hard to explain, really. It's like [music] you go up to an enemy, you damage them, you see they're going to attack, and you retreat for a bit, maybe use a skill. Usually, these type of games have an item or skills you can use to complement [music] the base combat system, but it doesn't support long combos or over rely on pairing. The amount of brain power these games needs [music] is very low, automatically making it a perfect fit for me. I mean, kids and all sorts of players, anyone can join this game and understand [music] the fighting system. Even though these games don't really have a lot of depth in their combat systems, they can
>
> `[7:47]` still be enjoyable as long as you do a good job in the other aspects of the game, like building, animations, models, VFX, lore, all that stuff. The best advantage of choosing this type of combat above the previous two, is that it lets you focus on other aspects of your game that might be more or equally important as the combat. So, if you're a solo developer, then this is good. If you want a game that feels simple and intuitive, this is probably the best route [music] for you to go. This combat type also gives you a lot of freedom in terms of how you want to work around skills and movements [music] since there's nothing really restricting you. Obviously, you don't have to worry as much about balancing or anything of that sort because one, there's not much to balance and two, players really won't care too much if something is balanced or OP. Why? Because this style of combat is usually used in PvE focused [music] games. You can also use them in PvP, but then that's when you'll run into just the smallest of problems with balancing. It won't really take a lot of planning to get the different combat mechanics to work with each other because there aren't a lot of them. The planning should go into how and when they acquire
>
> `[8:48]` the skills and the different mechanics of the combat system. How simple you want to make your retro combat is really up to you. These are two games that both feature retro combat that I want you to think about. First one is Hunty Zombie, which is like a dungeon beater type of game. You just spam in once, damage NPCs, sometimes you dodge, you use your skills when you have them, but there's [music] no significant combo or parry aspect to it. At least not to the point where you can't play the [music] game effectively if you don't know them. This would be an example of one of the most complex types of retro combat games. You got skills, some movements, and M1's. That's it. It's simple, intuitive, and low-key fun. A little bit fried, but fun. Then you have the other end of the stick where you got a very simplistic type of combat like the one in 99 Nights in the Forest. And an argument can be made for this to not even be considered real combat. It's not a combat game, but it does have combat nonetheless. At late stages of the game, you got longrange weapons, and all you got to do is run around while firing. But in the earlier stages, you got to spin around the NPCs while hurting them, creating some sort of meta for fighting some NPCs, kind of like most [music] old Roblox games. And
>
> `[9:49]` even though there's no block or movement integrated into the combat, under the right circumstances, even this type of combat can thrive, proven by the game we're talking about, right? If you ask
>
> **[9:58] Choosing your system**
>
> `[9:58]` me, when the time comes on deciding what type of combat you want for your game, you shouldn't necessarily ask yourself if it's going to be one of these three, but rather ask yourself, is combat the bread and butter of my game? What's my target player base? Do you want it to be appealing for most people? How much effort can I put into the systems, into the planning? What other features does my game need? By asking yourself these questions, you'll be able to come up with a better decision. If you want a [music] combat system that appeals to most players, then the retro style is your best shot. If you want a more complex one, maybe consider adding some sort of combo aspect to your game. Maybe making it a combo based combat style. If all you care about is making the most skill-based combat system ever, then having parabas based combat is probably going to be a good idea. Also, you don't even have to necessarily restrict yourself [music] to one single category. If you're creative enough, you can mix them up in different ways. But again, this is all my opinion. With all this being said, keep leveling up, bro. Be [music] safe and I'll see you when I see you. Peace. Heat. [music]
>
> `[11:04]` [music] Heat.
