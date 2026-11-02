> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How client-server architecture works on Roblox"
tags: [source/youtube, type/system, lesson/video, guide, topic-scripting-luau, topic-roblox-api, topic-optimization]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=ougjxNrDvQo
video_id: "ougjxNrDvQo"
original_title: "How client-server architecture works on Roblox"
date: 2026-03-26
duration: "8:43"
duration_seconds: 523
views: 105229
likes: 1449
comments: 88
chapters: 8
quality: keep
quality_score: 30.7
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How client-server architecture works on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=ougjxNrDvQo) · 2026-03-26 · 8:43 · 105,229 views · 1,449 likes

> [!warning] Staleness check
> This video is 212 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators-ougjxNrDvQo-02_00050s_project-architecture.jpg|480]]

## Summary

Andrew from Roblox explains Roblox's **client-server model** to developers coming from other engines. He uses a twin-stick shooter demo by Mr. Chicken Rocket and Dev Odysseus.

- **The server owns everything.** Studio's edit view is the server's world. Each client gets a subset (less with streaming) and can make local-only changes such as UI and VFX.
- Script locations: server code in **ServerScriptService**, client code in **ReplicatedStorage with RunContext = Client**, shared modules in ReplicatedStorage.
- **Script Sync** lets you use your own editor, Git and AI tools.
- Tag parts and use **CollectionService** instead of scripts inside models. Write event-driven code.

Examples:
- **Breakables:** the client swaps in a broken model, flings random debris and plays particles, then tells the server via a **RemoteEvent**. The server replicates to other clients, spawns loot only for the breaker and destroys the object. Each client sees different debris; the server tracks state, not visuals.
- **Procedural dungeon:** the server builds it from prefab rooms and halls with a seed.
- **Gates:** the server sets a `Closed` attribute and the client tweens the grill between two attachments.

He also covers streaming (atomic models) and server authority.

## Key steps

1. Put scripts in the right place: ServerScriptService for server code, ReplicatedStorage + `RunContext = Client` for client code, ReplicatedStorage for shared modules. ServerStorage and ServerScriptService never reach clients.
2. Build "mental scaffolding" first: block out the rooms and objects you'll make interactive.
3. Set up **Script Sync** (plus Git and, optionally, the Studio MCP).
4. Tag objects and handle them centrally with `CollectionService`. Prefer events over per-frame loops.
5. Keep visuals on the client and state on the server. Client → server RemoteEvent ("I broke X"). The server validates, fans out to other clients, grants rewards and destroys the object.
6. Housekeeping: load data on join, save on leave, and decide on custom vs default characters and spawns.
7. If players can see past ~100 m (357 studs), enable **streaming** and set models to **Atomic** so they arrive whole.
8. For competitive games, look at **server authority** (beta at the time; three sample games in the docs).
9. Procedural levels: the server assembles prefabs from a seed and room count, and clients just receive the result.
10. Server sets attributes, client animates (the gate grill pattern). Per-frame polling is fine at small scale. Don't over-optimize.

## Code and settings

Original event-driven version of the gate idea (the video's version polls every frame):

```lua
-- Client: tween grills when the server flips their "Closed" attribute
local CollectionService = game:GetService("CollectionService")
local TweenService = game:GetService("TweenService")

local function watch(grill: BasePart)
	local function apply()
		local target = if grill:GetAttribute("Closed") then grill.Parent.SpotClosed else grill.Parent.SpotOpen
		TweenService:Create(grill, TweenInfo.new(0.4), { CFrame = target.WorldCFrame }):Play()
	end
	grill:GetAttributeChangedSignal("Closed"):Connect(apply)
	apply()
end

for _, g in CollectionService:GetTagged("Grill") do watch(g) end
CollectionService:GetInstanceAddedSignal("Grill"):Connect(watch)
```

## API check (Creator Docs, 2026-10-24)

- `Script.RunContext` (`Enum.RunContext.Client`), `CollectionService:GetTagged()` / `GetInstanceAddedSignal()`, `Instance:GetAttributeChangedSignal()` and `RemoteEvent` are current.
- `Model.ModelStreamingMode` includes `Atomic`, `Persistent`, `PersistentPerPlayer`, `Nonatomic` and `Default`.
- `Workspace.StreamingEnabled` is current.
- Server authority (`Workspace.AuthorityMode`) is now documented as a full guide.

## Chapters

- [0:00](https://www.youtube.com/watch?v=ougjxNrDvQo&t=0s) Intro
- [0:42](https://www.youtube.com/watch?v=ougjxNrDvQo&t=42s) Project architecture
- [2:15](https://www.youtube.com/watch?v=ougjxNrDvQo&t=135s) A comfortable scripting setup
- [3:12](https://www.youtube.com/watch?v=ougjxNrDvQo&t=192s) Remote events and breakable objects
- [4:15](https://www.youtube.com/watch?v=ougjxNrDvQo&t=255s) Player housekeeping
- [4:47](https://www.youtube.com/watch?v=ougjxNrDvQo&t=287s) Streaming and server authority
- [6:11](https://www.youtube.com/watch?v=ougjxNrDvQo&t=371s) Procedural generation and gates
- [8:22](https://www.youtube.com/watch?v=ougjxNrDvQo&t=502s) THANK YOU

## Keyframes

![[robloxcreators-ougjxNrDvQo-02_00050s_project-architecture.jpg|360]]
[0:50](https://www.youtube.com/watch?v=ougjxNrDvQo&t=50s)

![[robloxcreators-ougjxNrDvQo-03_00143s_a-comfortable-scripting-setup.jpg|360]]
[2:23](https://www.youtube.com/watch?v=ougjxNrDvQo&t=143s)

![[robloxcreators-ougjxNrDvQo-04_00200s_remote-events-and-breakable-objects.jpg|360]]
[3:20](https://www.youtube.com/watch?v=ougjxNrDvQo&t=200s)

![[robloxcreators-ougjxNrDvQo-05_00263s_player-housekeeping.jpg|360]]
[4:23](https://www.youtube.com/watch?v=ougjxNrDvQo&t=263s)

![[robloxcreators-ougjxNrDvQo-06_00295s_streaming-and-server-authority.jpg|360]]
[4:55](https://www.youtube.com/watch?v=ougjxNrDvQo&t=295s)

![[robloxcreators-ougjxNrDvQo-07_00379s_procedural-generation-and-gates.jpg|360]]
[6:19](https://www.youtube.com/watch?v=ougjxNrDvQo&t=379s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Networking and Client-Server
- Guide - CollectionService Tags
- Guide - RemoteEvent Security and Server Validation
- [[YouTube - RobloxCreators - How Server Authority works on Roblox]]
- Skill - Procedural Generation and Terrain
- Reference - Roblox Services Cheat Sheet

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=ougjxNrDvQo&t=0s) Intro**
>
> This video is for developers who have experience with other game engines, but are new to Roblox. If you've used other engines, adapting to Roblox's client-server architecture can require a bit of a shift in mindset. Let's discuss why. Hey everyone, it's Andrew from Roblox. What I have here is a demo experience generously provided by Mr. Chicken Rocket and Dev Odysseus. It's a twin-stick shooter, a genre that I imagine many of you are familiar with. You shoot skeletons with friends, revel in the chaos, and grab gems. Let's dig into some key features of this experience, and along the way we can talk more broadly about developing on Roblox. It's a lot. I want to cover a lot. We'll talk about the following.
>
> **[0:42](https://www.youtube.com/watch?v=ougjxNrDvQo&t=42s) Project architecture**
>
> Let's start with project architecture. The first, maybe most important point to understand when getting started with Roblox is that the client-server architecture means that the server owns everything. As you build in Studio, what you're looking at is the server's view of the world. The client then gets some subset of that view depending on the situation, and can make its own local-only changes for things like the user interface and visual effects. This architecture means there are a whole bunch of places to put scripts. We have not one, but two other videos on this subject. Check them out if you want to get into the nitty-gritty. The basics are that server scripts go in server script service, and client scripts go in replicated storage with a run context of client. Shared module scripts also go in replicated storage. As we switch between the client and the server in Studio, you can see right away that the contents of server script service and server storage just aren't on the client.
>
> The difference is even more stark if you test an experience that uses streaming and enable the free cam with shift P. In addition to not having everything you saw on the server while editing the experience, you can see here that the client only has a subset of the whole workspace. When we start building, the first step is to give ourselves some objects to work with. Mr. Chicken Rocket calls this mental scaffolding, a term I love, but the more prosaic way to think about it is that games are all about interactivity, and it's hard to add interactivity to objects that don't exist. If you want to build a twin-stick shooter with a procedural layout and destructible objects, the first step is to build some rooms.
>
> **[2:15](https://www.youtube.com/watch?v=ougjxNrDvQo&t=135s) A comfortable scripting setup**
>
> Before we start scripting, let's get comfortable. You can absolutely use the built-in script editor, but if you're an experienced developer, you probably have a preferred text editor. Taking the time to set up script sync means that you can use your favorite editor and your favorite coding tools. Here I've synced everything to my local disk and open the project in Cursor. Because it's on my local disk, I can use Git or any other version control system. Depending on how deep you are down the AI rabbit hole, and and listen, I'm not judging either way, you might also want to hook up the Studio MCP server to Claude. You might be tempted to start putting scripts directly onto objects in the workspace, but it inevitably leads to a maintenance nightmare as you start duplicating models. Instead, tag the parts you need to reason around and use the collection service to gather them up so you can work with them in a single place.
>
> Rather than running every frame, code in Roblox tends to be more event-driven, so you listen for changes and then run some code.
>
> **[3:12](https://www.youtube.com/watch?v=ougjxNrDvQo&t=192s) Remote events and breakable objects**
>
> Speaking of events, communication between the client and the server occurs using what are called remote events. We have a video on this subject, too. Link in the description. Here, the client performs all sorts of work to create a compelling visual for the player. It takes a broken child model within the original model and adds it to a debris table. When a bullet hits the model, the script swaps it for the broken one, unanchors the parts so that physics apply, and then makes them go flying. Give those parts a randomized ejection vector. A simple particle effect then amps up the sense of destruction. Finally, though, the client script notifies the server, "Hey, player one broke this object." using a remote event. In response, the server replicates the action to all other clients, spawns loot only for player one, and then destroys the object. The final situation is very instructive. On player one, we see debris and a few gems.
>
> On player two, just the debris, but critically, it's different debris due to the random nature of the client code. On the server, we don't see anything at all because the server is keeping track of state, not visuals.
>
> **[4:15](https://www.youtube.com/watch?v=ougjxNrDvQo&t=255s) Player housekeeping**
>
> There's also general housekeeping, most of which uses the player and character events. When a player joins for the first time, initialize their data. If they're returning, load their data from a data store. Manipulate that data over the course of their session and save it when they leave. Do you plan to implement your own character solution or use default avatars? Will players use the built-in spawn system, or do you need to create your own? It's not the most exciting scripting work in the world, but it creates the testable skeleton of of your experience. Or whatever metaphor you prefer.
>
> **[4:47](https://www.youtube.com/watch?v=ougjxNrDvQo&t=287s) Streaming and server authority**
>
> There are a couple other key features to mention, but they're situational. First, streaming. If players can see beyond 100 m or so, that's 357 studs in Roblox parlance, you probably want to enable streaming. I mention streaming all the time on this channel and probably need to have my title changed to chief streaming evangelist, but a big gotcha with streaming is to organize your instances into models and mark them as atomic. Marking models as atomic means that clients get the whole model or none of it, which makes it dramatically easier to reason around the modeling code. Imagine a house streaming in incrementally so you get the walls and the floor, and then a few milliseconds later the roof and the doors, and then the windows follow a quarter second after that. It'd be a nightmare to code around. You want your scripts to be only minimally aware of the part composition of a model rather than having to constantly check to make sure they have everything they need.
>
> The other key feature is server authority. If you're designing a competitive multiplayer experience, check out server authority. It prevents entire classes of cheats like fly hacks and speed hacks by not trusting clients to report their position or state. It moves ownership of the player from the client, where they can cheat, to the server, where they can't. It's too much to cover here and still in beta, but I'll link to the documentation in the description, which has three sample games to help you understand the difference in project structure when server authority is enabled.
>
> **[6:11](https://www.youtube.com/watch?v=ougjxNrDvQo&t=371s) Procedural generation and gates**
>
> To close things out, let's review two more features from this experience. Procedural generation and gates. As you can see here, our view in building in Studio is quite different from the in-game view. You don't have to do this, of course, but if you want a procedural world, you can create any number of discrete building blocks, and then have the server put them together at runtime. Rather than each client having to do that work locally, they all just get the version the server created. Here, we have a server script that initializes the experience. It passes a desired room count and a random seed to the map gen module. Everything is hardcoded here for demo purposes, but could just as easily be random. The module script starts by taking every room and hallway in the prefabs folder and sticking them into tables so they're easy to work with. After some cleanup, you can see that it adds hallways and rooms until it reaches the desired number.
>
> If it runs out of unique rooms, it starts duplicating. Add hallway and room mostly deals with orientation and clearing rooms that have already been used from the table to make sure you don't get the same room over and over due to bad luck with randomization. And voila, a layout. And another, and another. Gates sure seem like they should be easy, but the implementation here shows off the separation of server and client concerns really well. You can see that we have a grill positioned below the map, and when we enter a room, the server sets the closed attribute on that grill to true or false. Then the client takes over. In what you might describe as a suboptimal approach, the client checks every grill once per frame to see if it's current open or closed state differs from the closed attribute that the server set. If the state differs, get the open and closed positions from the grill spot open and grill spot closed attachments, and play that tween.
>
> Is there a way to make this process event-driven rather than checking every frame? Probably yes, but but that's game development. Even if we look at it and think we can do better, optimizing this module might not yield any tangible performance gains. We're only going to have a few gates at a time, so it's probably better to just keep the simpler code. We can't let the perfect be the enemy of the good, or the good be the enemy of the You know what? I'm actually going to go back and see if I can rewrite that module.
>
> **[8:22](https://www.youtube.com/watch?v=ougjxNrDvQo&t=502s) THANK YOU**
>
> For so much more on how to work within Roblox's client-server architecture, check out the documentation at create.roblox.com. I want to extend a huge thank you to Mr. Chicken Rocket and Dev Odysseus for all their help and support on this video, and an equally large thanks to all of you for watching. See you next time.
