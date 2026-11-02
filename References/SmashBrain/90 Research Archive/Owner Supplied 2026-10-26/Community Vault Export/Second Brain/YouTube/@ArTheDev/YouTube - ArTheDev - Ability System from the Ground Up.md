> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Ability System from the Ground Up"
tags: [source/youtube, lesson/video, deep-dive]
original_title: "The Ability System Tutorial You Actually Need"
channel: "@ArTheDev"
platform: youtube
source: https://www.youtube.com/watch?v=QRFuxryK4Vg
date: 2026-10-05
duration: "37:08"
duration_seconds: 2228
video_id: "QRFuxryK4Vg"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "builds a full expandable ability system: folder layout, input handler, client and server replicator modules that require one module per ability, state and cooldown checks, effects fired to all clients"
---

# Ability System from the Ground Up

From [[@ArTheDev Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=QRFuxryK4Vg) · 2026-10-05 · 37:08

![[ArTheDev-QRFuxryK4Vg-01.jpg|320]]

## Summary

A 37-minute build of an anime-style ability system meant to scale to a whole roster. Server scripts (data, server handler), a ReplicatedStorage layout (assets, remotes, util modules, a skill-sets module and a replication module) and a client input handler. Pressing a key sends `{SkillSet, Ability}` info. A replicator module finds the skill-set folder (for example a character kit), requires the module named after the ability and calls its `Initialize`. The same lookup runs on the server through a RemoteEvent, where a state handler module checks cooldowns and states before the server ability runs. The server then tells every client to play effects, and a separate module plays hit effects on the target. Adding an ability means adding a client module and a server module with the same name.

## Key steps

1. Lay out the project: ServerScriptService (data script, server handler), ReplicatedStorage (Assets, Remotes, UtilModules, a SkillSets data module, a Replication module with one folder per skill set) and a client input handler in StarterPlayerScripts. Add a workspace folder for temporary effect parts.
2. Client input handler: on a key press, look up the player's skill set and send `{SkillSet = ..., Ability = ...}` to the client replicator. Update the character variable on CharacterAdded.
3. Replicator: find the skill-set folder, require the ability module by name, and call `Initialize(info)`. Return early if the folder or module is missing.
4. Client ability module: do local checks (character alive, not stunned, not on cooldown by attribute), play the animation, then fire the server.
5. Server handler: `OnServerEvent`, repeat the lookup on the server side, and use a state handler module to check and set states and cooldowns. Don't trust the client's checks.
6. Server ability module: compute the hitbox and damage, then `FireAllClients` with what each client needs to play the effects (caster, target, positions). Clean up temporary parts with Debris.
7. Hit effects: a separate client function plays an effect attachment on the struck character.
8. New ability: add a same-named module under the skill-set folder on both sides and map a key to it.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ModuleScript (require by name)`
- `Instance:FindFirstChild`
- `UserInputService.InputBegan`
- `RemoteEvent:FireServer / OnServerEvent / FireAllClients`
- `Player.CharacterAdded`
- `Instance:GetAttribute / SetAttribute`
- `Animator:LoadAnimation`
- `Debris:AddItem`
- `RunService`

## Gotchas

- The client sends only which ability it wants to use. Cooldowns, states, range and damage must be decided on the server, because client checks can be bypassed.
- Requiring a module from a name the client sends: only look inside a fixed folder, and return if `FindFirstChild` gives nil. Never require anything built from an arbitrary path.
- Cache the character on CharacterAdded. A reference taken once at start breaks after the first death.
- FireAllClients for visuals means each client builds the effect locally, which keeps the server light. See the VFX note.

## Example (original Luau, not the creator's code)

```lua
-- Server: data-driven ability dispatch with server-side cooldowns
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")
local remote = ReplicatedStorage.Remotes.UseAbility :: RemoteEvent
local abilityRoot = ServerStorage.Abilities -- Abilities/<SkillSet>/<AbilityName> ModuleScripts

local cooldownUntil: { [Player]: { [string]: number } } = {}

remote.OnServerEvent:Connect(function(player, skillSet, abilityName)
	if typeof(skillSet) ~= "string" or typeof(abilityName) ~= "string" then return end
	if player:GetAttribute("SkillSet") ~= skillSet then return end -- only the kit they own
	local folder = abilityRoot:FindFirstChild(skillSet)
	local moduleScript = folder and folder:FindFirstChild(abilityName)
	if not (moduleScript and moduleScript:IsA("ModuleScript")) then return end

	local ability = require(moduleScript) :: { Cooldown: number, Run: (Player) -> () }
	local timers = cooldownUntil[player] or {}
	cooldownUntil[player] = timers
	local key = skillSet .. "/" .. abilityName
	if os.clock() < (timers[key] or 0) then return end
	timers[key] = os.clock() + ability.Cooldown
	ability.Run(player)
end)

game:GetService("Players").PlayerRemoving:Connect(function(p) cooldownUntil[p] = nil end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=0s) Intro
- [0:54](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=54s) Folder Organization
- [4:16](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=256s) Input Handler
- [8:00](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=480s) Replicator
- [9:50](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=590s) Client Ability Init
- [14:58](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=898s) Server Handler
- [15:58](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=958s) Server Ability Init
- [26:47](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=1607s) Client Finishing Up
- [32:00](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=1920s) Full Showcase
- [35:40](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=2140s) How To Add More Abilities

## Keyframes

_Frames from the video (metadata stripped)._

**[1:02](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=62s)**

![[ArTheDev-QRFuxryK4Vg-01.jpg]]

**[9:58](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=598s)**

![[ArTheDev-QRFuxryK4Vg-02.jpg]]

**[15:06](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=906s)**

![[ArTheDev-QRFuxryK4Vg-03.jpg]]

**[20:06](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=1206s)**

![[ArTheDev-QRFuxryK4Vg-04.jpg]]

**[35:48](https://www.youtube.com/watch?v=QRFuxryK4Vg&t=2148s)**

![[ArTheDev-QRFuxryK4Vg-05.jpg]]

## Related

- Profile: [[@ArTheDev Profile]]
- [[YouTube - ArTheDev - Handling VFX - Organization, Emitting, Client-Side and Lag]]
- [[YouTube - ArTheDev - Reusable Summoning System with Weighted Rates]]
- [[YouTube - ArTheDev - Modular Inventory System with DataStore and GUI]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Networking and Client-Server
- Skill - Security and Anti-Exploit
- Skill - Frameworks

**In the vault:**

- ModuleScripts
- RemoteEvents
- Cooldown Checks
- Server Sanity Checks
- Guide - Tools and Combat Hitboxes
- Guide - RemoteEvent Security and Server Validation

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` If you've ever tried making a game with a lot of abilities, you already know how quickly things can start to get messy. You have cooldowns, animations, inputs, V effects, sounds, states, and a bunch of different abilities, all needing to work together without turning your scripts into a complete mess. So, in this video, we're going to build a proper ability system from the ground up. I'm going to show you how I handle the actual ability structure, how abilities communicate with the rest of the system, how we handle things like cooldowns and states, and how we can make the system easy to expand when you start adding more abilities. By the end, you'll have a system you can actually build an entire game's abilities around. And if you want all the studio files for my tutorial videos, plus early access to videos and special videos only channel members will get, consider becoming a channel member. Like and subscribe if this video helps you. Now, let's get into it. Now, as usual, for starters, we need to do the organization and the setup. So, what we will need is two
>
> **[0:54] Folder Organization**
>
> `[0:56]` scripts in server script service. First script, we can just call it data. The script isn't going to have much in it at all, so don't worry about there being a lot of scripts. Second script is the server handler. And I'll go on to what this is going to mean later on. Next, we want inside of the replicated storage, we want a folder for the assets. Then, we want a folder for the remotes. Then, we want a folder for the util modules. And then, we want two module scripts, module script one and module script two. Now, the first one will be skill sets and the second one will be replication. Next, inside of starter player scripts, inside of starter player scripts, down here, we want to add a local script. And this one, we can just call it the input handler.
>
> `[1:57]` Then inside of workspace, we want to add a folder called temp files, like this. And that's pretty much everything we need. Now, there's one more thing, though. inside of our replication and our server handler, we're going to have our abilities server side and our abilities client side. So, inside of the server handler, we're going to add a folder for the skill set. For example, we can have Gojo. And inside of Gojo, we would put mod scripts for all of his abilities. for example, holo purple or for example, infinity. And now we can take these two. Actually, we can take all three of these and we can just copy paste them into the replication as well because these are going to be the same in the client and the server. It's going to be the same setup for everything, but this one is going to have the client and this one's going to have the server. I'll show you more in practice when we actually get to
>
> `[2:57]` it. That's it for the setup. Now, really quick, go into our skill set model script and inside of here, all we're going to do is this. We're going to add Gojo. And we're going to set it equal to ability one is equal to hollow purple and ability 2 is equal to infinity. And I hope you can get the idea of what I'm doing here. But pretty much you can keep adding on more and more and more for however many abilities you actually have. And of course, if you have a different skill set, for example, Suka, I guess, you can just add it inside of it. The main thing that this needs to show is which abilities the character has and in which slot they are as well. Now, of course, you can add more information inside of it, uh, if you need it for your game specifically, like how you would obtain the skill set, uh, and
>
> `[3:58]` other stuff related to that, but this is going to be showcasing the abilities themselves, so you can add on to that yourself. Now, that's all we need to do inside of here. Next, we're going to go to our local script input handler. And inside of here, first things first at the top. Now, I'm going to use user
>
> **[4:16] Input Handler**
>
> `[4:18]` input service, but this is just for the showcase. Uh you can use whichever one you want. Context action service or the new one. For this example, I'm going to use user input service just to showcase. When I press one, it'll do the ability. Now, then we want two module scripts. Going back to our explorer, we need to add some module scripts inside of the util modules. What we need to require here is replication and skill set data which are our two modules that we just added inside of here. Both skill sets and replication. So require these two like this. Next we want to get the player and the character. And after that we want to get well we want to do this. So, in case the character ever dies and a new character gets added to our player, we set the character var variable up here to the new character. Then, we just want to get the skill set. Now, what does this mean for this? We're going to go to the data
>
> `[5:19]` server script. And inside of here, very simple. All you need to do is this. Obviously, this doesn't have data store, so you would need to change this around to be how you would have it in your game, but the base idea is inside of our player, we're going to set an attribute for the skill set. So, for this example, I'm just going to use Gojo because I have a skill and everything made for Gojo that I can showcase. So, we're going to add the Gojo skill set. And this means that we're going to be using these abilities up here. So, we're going to have the hollow purple and the infinity. And of course if you want to add more you can add more like red, blue and so on. So this is all we need to do for the data. Now we can go back to our local script and inside of here we can continue on. And all we need to do next is our user input service input began connect function input, GPU and then of course if GP return end then
>
> `[6:23]` we want to get the input key code. If it's one then we're going to fire to our replication module. And just to showcase that you can add more abilities. I'll showcase if you press two as well that it will do the infinity. Now what do we need to actually send through the replicator. So this is what we need to send through. We want to send through a table. And this is very important that you send through only the table. And I'll get to that in the later on the video. But we want to send through the skill set which would just be Gojo at the moment. And then we're going to send through the module name which is going to be equal to skill set data skill set ability one. This means that the name of the module is going to be the name of the ability inside of our skill set. For example, go to ability one is hollow purple. Which means that inside of the server handler and both the replicator when it looks for the ability, the ability's name has
>
> `[7:23]` to be equal to what it is inside of the skill set. So make sure these two are named the exact same. Then we're going to get the function name, which it'll be initialize. I'll get to that. And then we're just going to send to the player. Now, where does this go? This goes inside of our replication module script. And real quick before I continue, I've been working on a Roblox game behind the scenes. It's an anime game based on Cookie Run Kingdom. I'll show a few sneak peeks on screen, but if you want to see more of the actual development and get updates as things progress, join the Discord. what is inside of our replication model script. It's quite simple. It is all of this. Now,
>
> **[8:00] Replicator**
>
> `[8:02]` obviously, there's a lot that I have to go through, so I can't like type everything out. So, we'll get the replicate storage. Then, we're going to create a new module function, which is going to be called fire module function info. Then, all we're going to do is find the folder that we're looking for, which is going to be equal to script find first child info.kill set, which means inside of here, it's going to find first child info skill set. So in this case it will be gojo because we're sending through the gojo skill set. If not folder return end then we get the module which means require the folder which will be gojo info module name which will be hollow purple or infinity or depending on which one you are sending through. For example if you press one it's going to send through ability one. But if you press two we can just make it send through ability 2 which means that it will be infinity. Now the function here is going to be equal to module info do function name and I'll show you what this means in a second. If not function
>
> `[9:02]` return in um of course warn because this one's very important. Uh it will break completely but then again these other ones are also important. So you can add this type of thing for these this other checkup here as well if you want. And at the end all we do is we're just going to fire the function and we're going to send through the info. What does this do? pretty much it's going to go into our let's say holo purple for this example. So you you press one then it goes into the replicator. It finds the function. It finds the module which is hollow purple. Opens it up and then it looks for the function inside of here that is going to be equal to what we sent through which is initialize. So what we need to do is we need to add a function inside of here which is called initialize. But really
>
> **[9:50] Client Ability Init**
>
> `[9:51]` quick before that we want to add a couple things at the top. So we want these few things now. Replicate storage, run service, and debris. As for these two, I'll get to these in a second. These are two util modules that you would want to have inside of here. Now, I've got a video on both of these if you'd like to go check them out. Uh, I won't go through all of the code for them because it's going to make this way too long, but I will skim through them so you can very quickly look at them and copy it down if you like. Or if you want the full studio file for this, you can consider becoming a channel member of course. But what we need is the module name. So what we need is module.initialize equal to function info. Now, first things first, we're going to add a print just so we can test it out and you can see it. Then we're going to get the character and if no character return in, of course, we need the character.
>
> `[10:52]` Then we're going to do three checks. These three checks are going to mean that we don't do the ability on the client side, specifically on the client side. We haven't gone to the server yet. So, all we're doing here is we're just checking if our character has the attribute stunned, can't anything, or hollow purple. Now, obviously, this is the client, so this is exploitable, but it wouldn't really matter, right? Because in here, we're only going to have the animation. So, next, we want to get the humanoid and human root. Then, we want to get the animation stuff. Now, it's probably time that I go and go ahead and show the animation handler and the effects emit. So, let me just copy these in. So, inside of modules, you'd add two more modules. Um, you can call them this. Now, I'm going to go through this, but I'm not going to explain anything. I have videos for these. Uh, if you want, you can just copy it down as I said, but I will show how you can play the animation without using this if you would like to. Though, it is worse
>
> `[11:57]` uh because you wouldn't be pre-loading the animations. But yeah, this is the code for the animation handler and this is the code for the uh FX emit. Now, I'll show you how to do it without the animation handler. Uh, I won't show you how to do it with the animation handler. I will just show you at the end why you would want to use something like this, but I'll show it without it. So, all we need to do is get the animation ID, which is the ID of your animation. So, just throw it inside of here and make sure it has RBX asset ID before it or it won't work. Then we want to get the animator. Then all we're going to do is this the anim new instance and the animations ID for this new instance is the anim ID. And then we'll create a new track and make the animator load the animation that we just created. Then track play. Displays the animation. That's it. But make sure your animation is not looped and make sure that it's set to an action
>
> `[12:58]` since this is an ability. Obviously, if you know what you're doing with animations and you're using it for different situations, you can know what I'm saying. Next, we're going to get these. So, we're going to anchor our cumul root part so that we can't move. And we're going to turn off auto rotate. This means that if we're in shift lock, we can't look around and it will change where we are looking. And I can actually just show you this really quick. And yeah, I haven't added absolutely everything. One more thing inside of the remotes, add a remote event and call it replication and should be fine. Now, yeah. So, if you press one, you see it locks you. So, you can't turn your camera if you shift lock. That's pretty much what the purpose of that is. And you can see that I printed client hollow purple after I pressed one. So, let's continue now. And the task of delay is just to turn it
>
> `[13:58]` off after 6 seconds. Now this would be the duration of uh however long you want the stump to be for for your ability. So obviously you mess around with that yourself. Now next thing we just do this remotes replication which I just added fire server and the same similar information to what we had in the other one. Now we want the skill set, the module name and the function name. It's all the same. uh we're sending through the player and this time we're going to send through the C frame. Now this is going to be very important because we're sending through the C frame that we are looking to the server so we can angle our ability that direction because we want to make sure that they are up to date. The server would be slightly delayed in getting the most upto-ate version of where you were looking. So your hitbox could be moving in the wrong direction compared to where your effect would be. From here we go to the server handler and inside of the server handler very similar code to what we had inside of my
>
> **[14:58] Server Handler**
>
> `[14:59]` replicator. We just do this. So this was for a test. You can ignore this but yeah we get the replicator storage and then we do replication on server event connect function player and info if not player return end. Then we get the folder we get the other stuff. It's the same thing. It's exactly the same thing. And from here, it'll do the same thing that the replicator did and go inside of itself and go to the hollow purple module. Now, hol purple module on the server will need these things. Replicate storage, players, run service, debris, and state handler. Another module that you would likely want to have or have something like it. Now yet again I will quickly just show it. I do have a video on something like this if you want to go see it. But this is the code for it if you want to copy down. You don't need the set stump part not for this. So you can just ignore
>
> **[15:58] Server Ability Init**
>
> `[15:58]` that. And yeah this is the main thing. There you go. Now what this is going to be used for is primarily for cooldowns and obviously as it says states. Now you'll see why it's good to have something like this. So what we need is another module dot initialize the function info. Now inside of here we're going to do uh if it lets if it shows it again. It's not showing it again. We'll get back to that. But we're going to get the player and the character and the human root part like this. Then we're going to Oh, and maybe take this out. Yeah. Then we're going to do these few things. So, similar checks to what we did on the client, but here we're doing get state. You don't have to use the get state part. You can just do like uh how you
>
> `[17:01]` did it inside of the client one where you check the attribute. But since I can use the state handler here, I would I'm just going to use it like they're both the same thing or quite similar. The main reason that we have the state handler is so we can add states for specific durations and also for other reasons like proper cleanup and uh it has many other uses. Maybe the stun removing states, clearing states and all these other things but we only need the simple parts of it right now. So all we need to do is this state handler set state character can't anything for 7 seconds and hollow purple for 7 seconds. Now this is also working as our cool down manager because we're just setting a state of hol purple for 7 seconds which means that that would be our cool down which is setable here to whatever you want the cool down to be. Then we're going to print server holo purple. And really quick I'll just show you that this does
>
> `[18:01]` work. So, let's press play. Press one. Did the client and then I did the server. There you go. So, yeah, it's a very simple framework. Uh you can expand on it. Of course, you can make this uh longer and have different things inside of here as well. But for a basic framework, this does work quite well. Now, we're going to get the start C frame, which was the thing that we sent through from the client one, which is this C frame. And I haven't mentioned, but this info here pretty much is this entire table, right? And that's why we're sending through a table because it means we can add as many parameters inside of here as we want. We can add as many as we want. And we don't have to constantly add new parameters in here and make it longer and longer, longer, longer and longer. And if you were to just keep adding parameters inside of here if for one scenario you didn't need a specific one then you would still have to add something for it and you know it would just start getting messy. So honestly
>
> `[19:01]` doing it like this is very very nice and this also does help when you're trying to do it for NPCs if you would like to do stuff for NPCs as well with this. So you can do that as long as you keep it inside of just a simple table like this. Now let's continue. Next, we're going to get the hitbox. And the hitbox you can just make yourself. And hitbox, you want to put it inside of the script itself. So, inside of hollow purple server side, we can just add a part. And this would be our hitbox. Now, I've already got the hitbox made, so I'm just going to dup it. Here's my hitbox. And I can just show you real quick. What you want for the hitbox is obviously make it the same size as your effect. And uh transparency obviously you would leave it to one but I'm leaving at point 8 so you can actually see it for the showcase. Uh can collide you could turn that off but I turn it off in the script anyway. So you know turn it off and make sure it's anchored as well.
>
> `[20:03]` So throw this inside of your script. Now what we do for it here is well we change the position right here but we're going to clone it and we're going to parent it to the temp files. Now for the C frame though, we're going to make it equal to our start C frame plus C frame collector time 10. So where we are facing time 10 what this would look like I can show you and obviously can light off and debris add item hitbox for 6 seconds. So this just adds a hitbox for 6 seconds and then deletes it. That's what debris is used for. Now yeah what this would do is boom it just adds the hit box in front of me. You can position this differently very simply by uh changing this. So, for example, if I change this to 25, it'll be way further ahead of me. And you get the idea. But let's not waste too much more time because this is going to make the video very long. Now, let's keep going.
>
> `[21:04]` Next, we want to get the direction and we want to get the uh touch characters and we can just leave that as a table and con. We'll get to that. Then we're going to fire to the replicator once again. Now, for this one, we're going to fire to the replication module because we're going to go inside of here. Originally what we were doing is we were straight up just calling the module itself because we were we were already on the client. So we don't have to use a remote event at all. But now we need to go through the replicator. But it's very simple. All we need to do is just fire the module from inside of the module. Right? Like we don't need to do any extra code. So we can just fire the module as I've done here. And the things you want to put inside of it are similar obviously skill sets and that's not great. Skill sets and the Gojo hol purple effects and O player is
>
> `[22:04]` equal to player. And what this means is the original player. Why would we need that? Because this is fire all clients. It's going to fire to every client. So we want to know who the original player was. That'll be quite important. Then we're going to wait for point uh for 2.5 seconds because that's what this specific ability needs to wait for uh before he actually fires the ability. It has some like a wind up. Now what we need to do for the hit box is this. So everything up here is absolutely fine. This is fine. And you are fine as you are. Or maybe this is better. It's a bit shorter. Now, what we're going to do is get all of this. So, this is going to be just some information for our hitbox. Uh, things to ignore is the main important part. So, we're going to make it ignore the hitbox itself. We're going to make it ignore your character. And we're going to make ignore everything inside of temp
>
> `[23:05]` files, which means that it won't get interrupted by any other effects or any miscellaneous things that you'll be throwing inside of here. And we're going to use overlap params for this. It's much better than doing a dot touched. So that's what we're going to use. And there's really a lot to go through. So let's keep going. Then we're going to do the run service heartbeat. And I'm just going to copy the entire thing in. And then I'll go through it. Now what do we have here? So we start down here with the con is equal to run. So it's the heartbeat. So this this is going to run every frame and it's going to check the hitbox's position and see if it hits anything. And make sure you have delta time inside of here. Uh this is important so it stays at the same rate as it does on the client. Uh because as you will see the client also uses delta time. Very important that it does. Then we're going to get the results which is all of this. And it's a get
>
> `[24:07]` parts bound in box which just does exactly what it sounds like. gets the parts in the box of this. And I don't know if I showed this up here. No, it's fine. I did it. Okay. So, then I'm just going to do a loop for everything inside of the results. Uh, this pretty much just checks what's inside of our box. And these are all the box like information. This is the box's location. This is the box size. And this is what you ignore. And obviously the max parts and stuff. Then we're going to do a loop for everything inside of the results. And we're going to find the first ancestor of class model. This is just a better way of finding the character. It keep going up and up and up until it finds a character or a model, but your character would be the only model. Then if the character is there and not already hit a character, so if you haven't already been hit, then we're going to do some other stuff. Now we're going to get the humanoid humanoid rup.
>
> `[25:08]` If the humanoid and the humanoid's health is more than zero and the human root, then we're going to add you to the already hit. Then we're going to make you take damage. And uh that's fine like that. And then we'll do knockback, which uh you will see how that looks. Then we're going to the target player, which is going to be able to play as a player of the character uh E character. Now, this is going to check if the thing that we hit has a player. If it does, we're going to fire this. If it doesn't, we're going to fire this. Now, this one is going to fire a hit. And this one's going to do the knock back for the players. And we do actually also want it to we do also want it to fire this real quick. So, we can fire both of those. Or we can add something else inside of here. But for the moment, we'll leave it like that. And in here, we're going to fire EFX. And make sure you send these things here. We're going to send to the direction. and we're going to send to the target. So yeah, and then we're just going to do the eum report assembly uh linear velocity is equal to knockback. This
>
> `[26:09]` will just do the knock back on the server. And what this knock back here is is uh just a simple linear velocity which gets applied one time. It doesn't uh continuously run like a body velocity would. So you can mess around with this and change the values yourself to what you would want. And finally, at the bottom, to wait 4 seconds, which is the duration of my ability that'll be remaining. And then we're going to disconnect the connection, which means that it's going to stop this entire uh loop because if if this loop kept going on, that would be quite problematic. There'll be memory problems. Now, for the client side for the holo purple,
>
> **[26:47] Client Finishing Up**
>
> `[26:48]` which in case you forgot is this one here, or in case I'm moving too quickly, it's this one here. And then we're going to add a new module down here which would be equal which would be named effects. And we also want another one called e hit. So add a new module called module dot effects to function info. And then the other one as well. So let me just actually let me just actually loop this one so I can quickly show this one. This one would be for players. And pretty much all we're going to send through uh is well all we're going to need to do inside of here is we're going to get the target character which is the infernal character. We're just making a new variable for it. We get the player which is the player uh the local player because remember this is a client script. It's a model script but it is client. So we can get the local player. And remember this is fire all clients
>
> `[27:49]` which means that this is going to be for six different players. The reason we do this is we're going to be checking if the player's local machine is equal to the O player. So, we're going to find the one player that actually should be getting knocked back. And if the target character is equal to the player character, then we're going to do the knock back. That's pretty much it. And the reason we do this is so it's smooth for players. Now, now we've got the the final part actually, which is the effects. Now, inside of the holo purple client side, we want our effect. So, I'm going to doop mine in, and I can quickly show it. So, here we go. This is my effect. I've put it at 08 so you can actually see where the ball is. And inside of here, I do have a I've shown it in my previous video, but it's it's the holo purple effect. So you throw this inside of your hollow module script and all we
>
> `[28:52]` do now is go back into our script and the things we need are these. So print effects obviously that's just to showcase. Uh we get the O character which is the original character this was because this is also a fire client. So we do need the original character of course and then we get the player and the character obviously client script. So we can do gameplay.lo player character is equal to player character of course the the usual stuff. Then we're going to get these effect and we're going to clone it. And after we clone it, we're going to parent it to the temp files. Then we're going to set the the C frame equal to the O character report C frame time C frame not new. This positions it in front of me. Now these are going to change depending on what ability you have, of course. So you're going to have to mess around with these values inside of here, but the idea stays the same. And this also would change depending on what uh ability you have. But for my one, I had to rotate rotate it by 180° on the Y axis. So, if
>
> `[29:53]` you need to rotate yours on some other axis, don't just leave these at zero. Make sure it's math. And then you can uh put the number in here for what you want it to rotate by. But if you don't need needed to rotate by anything, just leave it at zero. So, this is how I needed to rotate my one. Uh, next we're going to do the effect stuff. So, effects emit all, new f, and that handles everything to do with the effect. That's it. It emits absolutely everything for the effect. And uh that's because our script over here handles absolutely everything we're emitting. Previous video goes into that in more detail. I recommend you go watch it. But after this, all we want to do is similar stuff with the con. So we'll get the con. Oh, and we're going to wait 2.5 seconds because that's the windup as I mentioned before. So 2.5 seconds and then we're going to do these at the absolute end. Then all we
>
> `[30:56]` do is our con. Now our con is going to be equal to this and okay there we go. DIR is going to be equal to this right here, which is our original characters. Human report C frame.lo vector. That's why you want the original character in here because we need to do the effects uh movement. Now, unless I've missed something, this should be it. Let me just quickly check and then I can show a couple more things that you want to watch out for. So you see it's doing the effect and then it's moving and you can see that they are staying virtually in the same location and uh obviously you would want these to be like one so you don't actually see the ball and the hitbox but I kept those on just so I could show you that they are staying in the same place.
>
> `[31:57]` So you can see it again without the nonsense. But yeah, that's the effect.
>
> **[32:00] Full Showcase**
>
> `[32:01]` And obviously, uh, you can add more things like rocks and all the other stuff, but that'll make this too long. I'm just showing absolutely everything you need though for making an ability. Now, if I press one now, and we can hit the NPCs. You see, they get hit. Now, we do have our e hit uh module down here as well. So, we can also make the enemies take an effect. for example. Now, I don't have an effect ready, so I can just show you an example, though. So, I'll take one of the effects that I have inside of here. We'll take the glow. We'll dup this attachment. We'll dup the entire attachment. And we'll dup this inside of here. And we'll just call this uh e hit effects. Okay. And all we're going to do inside of here is put it down here. And we just call it whatever I call it in here. Eit effects. And inside of here, we don't need any of
>
> `[33:01]` this stuff over here. All we're going to do is this for the effects. So, it wasn't calling because I was only doing it for if it hits a player. Now, this should work. Let me go further back. Obviously, I can't rotate the effect. Yeah, you can see that it emits after I hit stuff. Of course, I don't have the actual effect to make it look nice, but you can see it. It emits only the the things that I hit. So, and now, yeah, here we can test it out. I've got two clients up, and I can show you what it would look like. So, if I shoot myself with the ability, this is what it would look like when you're hitting the player or a player. And there we go. Now, if we both fire at the same time as well, should still just not be a problem. We both still hit ourselves. Um, there seems to be a problem with the
>
> `[34:04]` knock back because remember when we are using our ability, we get anchored, but there are things you can do about that. You could instead not anchor and you could just make your walk speed zero instead. So, we can just do that instead. So go inside of it and instead of anchoring ourselves, we can make our walk speed zero. Actually, I think it would be fine. So if we just take off anchored and we just make our humanoid walk speed uh to zero jump power as well. Then we set them back to normal down here. So I think 16 and 72. No. Uh I'll leave it at 72. But if I press play now. Okay, test. And let me just see. Yeah, it's fine. You can just turn the speed to zero instead. So then the the force can still be applied. But you get the idea. So yeah, that's pretty much everything. Now, for one thing, you you didn't actually see the animation play.
>
> `[35:06]` I can just show you on this one that uh the animation would play and I can show you the problems with the animation that you would have. So, as you can see, the animation plays, but you can see that it's delayed because it's the first activation. So, you would need to preload the animation first. like on the second turn it would play of course but you know you would want to like preload it or use the animation handler if you uh would like to but yeah there it is hollow purple
>
> **[35:40] How To Add More Abilities**
>
> `[35:42]` and of course if you do want to add more abilities it's very very simple all you do is have the exact same stuff so let's add the infinity stuff this is the server one so we could just have uh module dot initialize edit the function info and we can print infinity client and for the client side we can just do this there we go same thing module initialize print client infinity and I'm going to fire to the server that would be the client one server one yeah I'll just copy this in there we go this is the server So just so we can actually showcase that uh here this one does ability two. So if I press number two it'll do ability two. So you'll see that print server infinity client infinity. Very simple. And uh then obviously the code you have to do yourself for what the ability is. Um I sent through something wrong. Let me see
>
> `[36:43]` what I sent through wrong. So I did forget to just add this because I copied this and forgot to add it. But I forgot to return the module. Now that should be it. Should be it. Let's see if I press two now. There you go. Client infinity server infinity. Then you add your own code, of course.
