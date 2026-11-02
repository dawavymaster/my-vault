> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How Good Devs Organize Their Workspace"
tags: [source/youtube, lesson/video, reference]
original_title: "How Good Devs Organize Their Workspace"
channel: "@iamLudius"
platform: youtube
source: https://www.youtube.com/watch?v=hbff6amece0
date: 2026-05-06
duration: "9:13"
duration_seconds: 553
video_id: "hbff6amece0"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "concrete project layout: server, client, shared and utility module folders, Init and Start functions, loaders with priority attributes, a last-loading PlayersManager with a registry debounce, and networking and asset folders"
---

# How Good Devs Organize Their Workspace

From [[@iamLudius Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=hbff6amece0) · 2026-05-06 · 9:13

![[iamLudius-hbff6amece0-01.jpg|320]]

## Summary

His full project structure. Almost everything is a ModuleScript, placed by who runs it: ServerModules in ServerScriptService, and in ReplicatedStorage/Modules a Client folder, a Shared folder (used by both sides) and a Utility folder (helpers such as a CFrame-to-table converter or a key generator). Modules that should run at startup expose `Init` (fetch and prepare) and `Start` (begin work). A loader on each side requires every module, sorts them by a priority attribute, calls every Init and then every Start, and a tiny Script or LocalScript just runs the loader. A server PlayersManager loads last. It handles PlayerAdded and PlayerRemoving, loops over players who joined before it ran, and uses a registry table so nobody is processed twice. The client loads only after the server is ready, which leaves room for a loading screen. Networking (he uses the third-party BridgeNet library, or a Remotes folder) and Assets (models, VFX, sounds) get their own ReplicatedStorage folders. His video description corrects one claim: module code outside functions does run when the module is first required.

## Key steps

1. Create ServerScriptService/ServerModules and ReplicatedStorage/Modules/{Client, Shared, Utility}, plus ReplicatedStorage/Networking and ReplicatedStorage/Assets.
2. Decide per system who runs it (server, client or both) and put the module in the matching folder. Pure helpers go in Utility.
3. Give startup modules `Init()` and `Start()`. Assign cross-module references in Init to avoid require-order problems.
4. Loader: collect modules, sort by a `Priority` attribute, call all Init in order, then all Start.
5. PlayersManager (server, loads last): connect PlayerAdded and PlayerRemoving, run the added handler for players already in the game, and guard with a registry table.
6. Start the client loader only after the server signals it's ready.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ModuleScript / require`
- `Instance:GetAttribute`
- `table.sort`
- `Players.PlayerAdded / PlayerRemoving / GetPlayers`
- `ReplicatedStorage`
- `ServerScriptService`

## Gotchas

- A module's top-level code runs once on first require, not never (his own correction). Init and Start exist to control order, not to make the code run at all.
- Assigning dependencies in Init avoids cyclic require errors, but you lose type inference on those variables.
- Players can join before the PlayersManager connects, so always process `GetPlayers()` once at start.
- BridgeNet is third-party and wasn't vetted. Plain RemoteEvents work with the same layout.

## Example (original Luau, not the creator's code)

```lua
-- Server: PlayersManager that is safe to start late
local Players = game:GetService("Players")
local PlayersManager = {}
local registered: { [Player]: boolean } = {}

local function onPlayerAdded(player: Player)
	if registered[player] then return end -- debounce: may be called twice
	registered[player] = true
	-- load data, build leaderstats, then tell the client it can start
end

local function onPlayerRemoving(player: Player)
	registered[player] = nil
end

function PlayersManager.Start()
	Players.PlayerAdded:Connect(onPlayerAdded)
	Players.PlayerRemoving:Connect(onPlayerRemoving)
	for _, player in Players:GetPlayers() do
		task.spawn(onPlayerAdded, player)
	end
end

return PlayersManager
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=hbff6amece0&t=0s) Introduction
- [0:40](https://www.youtube.com/watch?v=hbff6amece0&t=40s) Understanding modules
- [1:10](https://www.youtube.com/watch?v=hbff6amece0&t=70s) Folder structure
- [2:54](https://www.youtube.com/watch?v=hbff6amece0&t=174s) Initializing modules
- [4:09](https://www.youtube.com/watch?v=hbff6amece0&t=249s) Module loaders
- [6:02](https://www.youtube.com/watch?v=hbff6amece0&t=362s) Players manager system
- [7:44](https://www.youtube.com/watch?v=hbff6amece0&t=464s) Additional organization

## Keyframes

_Frames from the video (metadata stripped)._

**[0:08](https://www.youtube.com/watch?v=hbff6amece0&t=8s)**

![[iamLudius-hbff6amece0-01.jpg]]

**[1:18](https://www.youtube.com/watch?v=hbff6amece0&t=78s)**

![[iamLudius-hbff6amece0-02.jpg]]

**[3:02](https://www.youtube.com/watch?v=hbff6amece0&t=182s)**

![[iamLudius-hbff6amece0-03.jpg]]

**[4:17](https://www.youtube.com/watch?v=hbff6amece0&t=257s)**

![[iamLudius-hbff6amece0-04.jpg]]

**[7:52](https://www.youtube.com/watch?v=hbff6amece0&t=472s)**

![[iamLudius-hbff6amece0-05.jpg]]

## Related

- Profile: [[@iamLudius Profile]]
- [[YouTube - iamLudius - Why You Need a Module Loader]]
- [[YouTube - iamLudius - Observer Module Instead of Bindables]]
- [[YouTube - iamLudius - Every Popular Combat System Explained]]

**Skill hubs:**

- Skill - Frameworks
- Skill - Scripting (Luau)
- Skill - Tooling (Rojo, CI, Testing)

**In the vault:**

- ModuleScripts
- Cyclic Module Require
- Script vs LocalScript vs ModuleScript
- Scripting and Architecture
- Repo - Knit

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Introduction**
>
> `[0:00]` If when you start a new project, you just start throwing random scripts wherever you consider it to be best and your explorer ends up looking something like this, then you really should watch this video. My script organization went from looking like this to this to finally this. >> [screaming] >> And it took me so long. People that make YouTube tutorials tell you more or less where scripts are supposed to go, but never go into any type of depth when it comes to that stuff. At this point, I just believe they're gatekeeping. But hey, bro, get it. This economy making us do some shameless [music] things. Anyway, today I'm going to show you the exact system I use to organize every Roblox project I make. But yeah, let me stop yapping and start the video now. Part one, modules. The first thing that
>
> **[0:40] Understanding modules**
>
> `[0:42]` you need to know if you want to organize correctly is what modules are. Modules will make your work so much easier since you can easily call functions that are inside [music] them without the need of bindable events or bindable functions. If you don't know what modules are or how they work, I suggest you immediately go and learn about them since it's one of the most important basics of making Roblox games. Now that I think about it, I don't have a video explaining modules. Should I make one? Anyway, modules are going to save you a lot of time and pain. Essentially, using more modules just makes connecting your systems 10 [music] times easier. Part two, three
>
> **[1:10] Folder structure**
>
> `[1:11]` types of modules. Now, the code inside the modules can be run by either the client, the server, or both depending on where you put them. And here's where we actually start doing actual organization. When you need a script done, you need to ask yourself, will this be run by the client, by the server, or do both client and server need access to this? Depending on the answer, you'll put the module in one out of four folders. Server modules, this is a folder that you will have inside service script service containing all of your modules that are meant to be run by the server. We have client modules, this is a folder that goes inside another folder called modules that goes inside replicated storage. Hopefully the visuals make sense so that you can clearly see what I'm trying to say. Then we have shared modules, this is another folder that goes inside the replicated storage modules folder. Module scripts that are meant to be used by both the client and the server go here. And then we have utility, which also goes inside replicated storage's modules folder. In here, you put systems that can be used by both client and server. But their only purpose is to serve as utility.
>
> `[2:13]` Meaning for example, a module that converts CFrame into a table or a module that generates a random set of keys. If something is used as utility >> [music] >> and it's not one of your main systems, it would go in here. So there you go, those are our main folders. Depending on what purpose a script is going to serve, it goes into one of those four, server modules, client modules, shared modules, and utility modules. If you got some experience, you might start asking yourself, wait, why are client modules in replicated storage? That's a good question. You could have your client modules folder in replicated first if you wanted to or even in starter player scripts. But me personally, I think that the least spread out you keep stuff while keeping it clean, the better. But you could have separated them by putting it in replicated first or in starter player scripts if you really wanted to.
>
> **[2:54] Initializing modules**
>
> `[2:54]` Part three, inside the modules. Now that we know exactly where we want our scripts to go, we can move onto how I usually structure my module scripts depending on the situation. Module scripts by default do not start by themselves. So you can have all the code inside them set up and everything, but the code won't run unless it inside a function. Obviously, you can set variables and whatnot, but not really do anything with that data unless it's wrapped inside a function that you call. So how do we make the code inside the modules run by itself when the game starts? That's where module loaders come in, which we'll talk about in a bit, but first we've got to prepare our scripts for it. If you want a script to run immediately when the game starts or when the client starts, which we'll also get into in a bit, you'll want to make two functions inside the module script. You're going to call one init and the other one start. Init will run first in case there's something the module needs to fetch or do before the start function gets called. There's a cheat code here that you can use to go around module dependencies. You can declare the variables up and assign the value to it in the init, but you'll lose intellisense. But hey, you'll be able to
>
> `[3:55]` use other modules in this one without having to worry about dependency errors. And there's also another way around it, which I'll explain when we get to the module loaders part. And that's how you prep the scripts. Now onto what actually makes those two functions run when the game or client starts. Part four, module
>
> **[4:09] Module loaders**
>
> `[4:11]` loaders. A module loader is basically just a script that automatically runs all your modules for you when the game starts. Since most of your scripts are modules, we need a way to automatically run them when the game starts. That's where module loaders come in because the alternative is getting every single module separately and then requiring them and then calling the functions in every single one of them. And ain't no one doing all that. On both [music] the server and the client, I have a loader module. What it does is look through the modules folder, grab every module inside it, and run their init and start functions. [music] Obviously, the init gets called first and the start gets called after the init. It also does the same for the shared modules folder. Then I just have a normal script that runs the loader, and that's how all the [music] modules start. For client, I have script here in starter player scripts called starter, which does the same thing but for the client loader. However, this has an extra thing. You'll notice a bridge here, that's just networking. I'm using Bridgenet instead of remote events, but don't worry about that for now. Also, two quick tips here when doing your module loader, make sure to put them all into a table first and then order them in order of priority. This lets you assign a priority attribute to your
>
> `[5:12]` module. So the important ones load first, very useful. So make sure to add a loading priority feature to your module loader. That's a must for me. And two, make sure to load all your modules into G. And yeah, I know there are going to be some people in the comments saying how using G is not optimal, how it's deprecated and whatnot. But me personally, I love G. It's like a global table all scripts have access to. This will also allow you to work around module dependencies since [music] you can use functions from other modules through this. But just like the previous workaround, you lose intellisense. So you're going to be careful of what you're doing. Anyway, what you're seeing here is the client receiving a message from the server telling it to start all of the client modules. This makes sure all the server systems [music] load first before the client starts. If you are a complete beginner, you'll want to use a remote function here instead of the bridges. I know you're confused, but don't worry, I'll show you what's going on. This isn't meant to work hand in hand with another must-have system. Part
>
> **[6:02] Players manager system**
>
> `[6:03]` five, players manager. This is another must-have system for me since this is what lets you have that server-side loading first and the client-side loading second. Only after all the required systems for the server have been loaded. So we're going to assign the highest level of priority to the script to make sure it runs last since that's what we want, remember? All server scripts load before loading the client. So probably put this as 10 [music] or something, I don't know. Just make sure it's the last one. I forgot to say, this is a server system by the way, my fault. Okay, now what you want to do is inside the script, set up your player added and player removing. I do this through having functions for both of these because since this is the last server to load, [music] there's a chance some players might have already loaded by the time this module starts running. So right after setting up the player removing, I loop through the players and run the on player added function on all of them. But Louis won't that run the on player function [music] twice for each player in some cases. Well, it's a concern. But that's why I have this players register table right here. At the start of on player added, I check if he's already been registered and make sure it returns if he already is.
>
> `[7:04]` Essentially just acting as a debounce. If he's not, then we register him and let the function run normally. In my on player removing, I remove him in case he rejoins after he leaves. And just like that, we've got a debounce for this. [music] We went a little bit sidetracked, but I was just trying to make sure you understood the important parts. Back to making the client run after all server modules have been initialized. Here in on player added in the end, I have start client bridge fire player, which is just like firing a remote event. This then is received in the local script starter I mentioned before, triggering the init triggering the init triggering the initialization of triggering the init Why is that word so hard, bro? What the triggering the triggering the initialization or loading of all the client modules. Part six,
>
> **[7:44] Additional organization**
>
> `[7:44]` other important stuff. There are two other folders that I usually have as well. First one being networking folder inside replicated storage. In here, I keep everything related to networking. [music] In this case, I'm using Bridgenet for it. If you don't know what that is and you're trying to better your scripts and organization, I recommend you learn how to use Bridgenet since it'll help you by saving you some time. Also, it's a little bit more performance friendly than just having a bunch of remotes. Back to the networking folder. You could also have remotes here if you really need them. I just create a separate folder and call it remotes. Obviously, put the folder inside the networking folder. And the second folder I usually have is assets, also inside replicated storage. This is where I put all of my models, VFX, sound effects. Could put animations here as well. Basically, all of your assets that your game uses, you organize them into different folders by categories in here. And yeah, this is basically what I use as a setup for when I'm starting a new project. It's pleasing to the eyes. Everybody knows where everything is, where everything must go. Client loads after the server is finished loading, so
>
> `[8:45]` you could implement some sort of loading screen or waiting screen. It just makes sure my devving process goes smoothly. I won't lie, it does take a bit to set up the first time, but it's worth it, at least for me. That's all I got for today. Keep leveling up, bro. Be safe, and I'll see you when I see you. Peace. >> [music]
