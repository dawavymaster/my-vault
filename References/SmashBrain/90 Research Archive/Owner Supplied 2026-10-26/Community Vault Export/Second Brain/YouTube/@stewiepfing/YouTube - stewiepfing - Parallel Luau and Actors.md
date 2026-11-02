> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Parallel Luau and Actors"
tags: [source/youtube, lesson/video, deep-dive]
original_title: "How Roblox Uses Multiple CPU Threads (Parallel Luau) | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=_99zdTIqXFc
date: 2026-01-18
duration: "20:58"
duration_seconds: 1258
video_id: "_99zdTIqXFc"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains concurrency versus parallelism, Actor isolation, thread safety and cross-actor messaging, and walks through the official raycast and terrain parallel examples plus best practices"
---

# Parallel Luau and Actors

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=_99zdTIqXFc) · 2026-01-18 · 20:58

![[stewiepfing-_99zdTIqXFc-01.jpg|320]]

## Summary

Normal Luau is cooperative concurrency: scripts take turns on one thread. Parallel Luau lets code under different Actor instances run on multiple CPU threads at the same time. Roblox keeps this safe through strict isolation: each Actor's scripts form a unit, and parallel phases can read most of the DataModel but can only call thread-safe APIs and write safely. He covers thread-safety levels, communication through `Actor:SendMessage` and `BindToMessageParallel`, SharedTable and attributes, and two documentation examples: parallel raycasts for many NPCs and terrain generation split across cloned worker actors. He closes with Roblox's best practices.

## Key steps

1. Put each worker script under its own `Actor` (for example clone a template actor N times).
2. Start parallel work with `RBXScriptSignal:ConnectParallel` or call `task.desynchronize()` inside a normal connection.
3. Do pure computation in parallel: raycasts, math, noise and pathing data.
4. Call `task.synchronize()` before writing to Instances (setting CFrame, parenting, firing remotes).
5. Send work and results between actors with `actor:SendMessage(topic, ...)` and `actor:BindToMessageParallel(topic, fn)`, or share data through `SharedTable` (registered with `SharedTableRegistry`).
6. Split work into many small chunks and avoid long single computations, which block the whole parallel phase.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Actor`
- `task.desynchronize`
- `task.synchronize`
- `RBXScriptSignal:ConnectParallel`
- `Actor:SendMessage`
- `Actor:BindToMessage`
- `Actor:BindToMessageParallel`
- `SharedTable`
- `SharedTableRegistry:GetSharedTable`
- `WorldRoot:Raycast`
- `Terrain:WriteVoxels`

## Gotchas

- Writing to most Instance properties while desynchronized throws an error. Batch your writes after `task.synchronize()`.
- Scripts not under an Actor can't run in parallel. Parenting everything to one Actor gives you no parallelism.
- Each Actor has overhead. Use about as many actors as you have meaningful work chunks, not one per tiny part.
- Module state isn't shared between actors (each gets its own require). Use SharedTable or messages for shared data.

## Example (original Luau, not the creator's code)

```lua
-- Script inside an Actor (cloned N times): parallel ground checks for a batch of NPCs
local actor = script:GetActor() :: Actor
local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude

actor:BindToMessageParallel("Scan", function(npcs: { Model })
	-- parallel phase: read-only work
	local results = table.create(#npcs)
	for i, npc in npcs do
		local root = npc.PrimaryPart
		if root then
			params.FilterDescendantsInstances = { npc }
			local hit = workspace:Raycast(root.Position, Vector3.new(0, -50, 0), params)
			results[i] = if hit then hit.Position.Y else nil
		end
	end

	task.synchronize() -- serial phase: safe to write
	for i, npc in npcs do
		npc:SetAttribute("GroundY", results[i])
	end
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=_99zdTIqXFc&t=0s) Intro
- [0:29](https://www.youtube.com/watch?v=_99zdTIqXFc&t=29s) Parallel Computing & Concurrency
- [1:45](https://www.youtube.com/watch?v=_99zdTIqXFc&t=105s) Strict Isolation & Actors
- [3:53](https://www.youtube.com/watch?v=_99zdTIqXFc&t=233s) Thread Safety
- [5:15](https://www.youtube.com/watch?v=_99zdTIqXFc&t=315s) Cross-Thread Communication
- [8:43](https://www.youtube.com/watch?v=_99zdTIqXFc&t=523s) Code Example (Raycast)
- [13:01](https://www.youtube.com/watch?v=_99zdTIqXFc&t=781s) Code Example (Terrain)
- [18:50](https://www.youtube.com/watch?v=_99zdTIqXFc&t=1130s) Best Practices
- [20:41](https://www.youtube.com/watch?v=_99zdTIqXFc&t=1241s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:37](https://www.youtube.com/watch?v=_99zdTIqXFc&t=37s)**

![[stewiepfing-_99zdTIqXFc-01.jpg]]

**[4:01](https://www.youtube.com/watch?v=_99zdTIqXFc&t=241s)**

![[stewiepfing-_99zdTIqXFc-02.jpg]]

**[5:23](https://www.youtube.com/watch?v=_99zdTIqXFc&t=323s)**

![[stewiepfing-_99zdTIqXFc-03.jpg]]

**[8:51](https://www.youtube.com/watch?v=_99zdTIqXFc&t=531s)**

![[stewiepfing-_99zdTIqXFc-04.jpg]]

**[18:58](https://www.youtube.com/watch?v=_99zdTIqXFc&t=1138s)**

![[stewiepfing-_99zdTIqXFc-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Buffers and Serialization for Networking]]
- [[YouTube - stewiepfing - Sorting Algorithms Visualized]]
- [[YouTube - stewiepfing - Replacing Region3 with Spatial Queries]]

**Skill hubs:**

- Skill - Performance
- Skill - Scripting (Luau)
- Skill - NPCs and AI

**In the vault:**

- Luau Parallel Luau and Actors
- Actor Thread Safety
- Parallel Luau Actors in Server Code
- j_task_scheduler_parallel_actors

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In today's video, we're going to talk about Roblox's multi-threading feature known as parallel luau, which allows Luau code to run on multiple CPU threads at the same time. Unlike standard Luau, which uses cooperative concurrency, where scripts take turns executing rather than running in parallel, parallel Luau lets you split up work and improve performance. But before we get into it, if you guys do go on to enjoy or learn something from this video, make sure to leave a like and subscribe. But let's get into it.
>
> **[0:29] Parallel Computing & Concurrency**
>
> `[0:30]` First, let's talk about what parallel computing actually is in a broad sense. So, parallel computing is a technique where multiple tasks are executed simultaneously to improve speed and efficiency. And it does this by dividing [clears throat] large problems into smaller subpros, which are then processed concurrently by multiple processors or cores. Normally Roblox scripts execute sequentially within their own Lua threads and each line of code must finish executing before the next one can run unless the script yields. Roblox does support concurrency using things like task.spawn and task.weight and even events, but all of that code still ultimately gets scheduled back onto the same main thread. So even if multiple tasks are running, they're actually [music] still taking turns and not executing at the same time. And as I just mentioned, this is what you would call concurrency in [music] computer science. But let me clear something up. Parallel Luau is real multi-threading and it is
>
> `[1:32]` running Luo code on multiple CPU [music] cores and it's mainly made for heavy computation. But it is not async code. It is not promises and is not corines [music] and it is just not free
>
> **[1:45] Strict Isolation & Actors**
>
> `[1:45]` performance. And multi-threading can be dangerous if done wrong. So, how does Roblox make multi-threading safe? Well, they solve this with strict isolation. And so, instead of letting every thread touch everything, Roblox enforces isolated execution. So, that is why parallel luau can feel restrictive, but that is a good thing. So, here comes actors in Roblox Studio. Actors are special containers that Roblox uses to isolate code for parallel execution. And so another way you could put it is an actor is a container you put scripts into that tells Roblox that these scripts inside here have the ability to be run in parallel and also prevent shared state bugs and have those thread boundaries. [music] And you can think of actors like workers in separate rooms. They can think, they can calculate, but they can't directly grab or modify each other's data. And more what I mean on that is that actors cannot directly read or write each other's mutable state.
>
> `[2:47]` They cannot touch shared instances, tables or properties unsafeely and they can communicate with each other but only through safe boundaries which I will cover here shortly. But there's something important to note about actors and I think the documentation page on parallel luau explains this best. Scripts that are part of the same actor always execute sequentially with respect to each other. [music] So you need multiple actors. For example, if you put all parallel enabled behavior scripts for your NPC in one actor, they still run serially on a single thread. But if you have multiple actors for different NPC logic, each of them runs in parallel on its own thread. [music] And I will get into the best practices of parallel as well here in a moment. Now scripts and actors don't automatically run in parallel. They still run sequentially by default. So what you need to use is task.d desynchronize along with task.synchronize. And when you call tasks synchronize the following code after you call it allows
>
> `[3:48]` it to be run in parallel. And to switch back to serial you would call task.synchronize.
>
> **[3:53] Thread Safety**
>
> `[3:54]` As I said earlier there are some boundaries with parallel luau. And so let's get into thread safety. So in parallel, you can access most instances of the data model as usual, but there are some API properties and functions that aren't safe to read and write to. And if you use them in your parallel code, the Roblox engine will automatically detect that and prevent you from accessing those. And so we can look at the safety level of API members to see how we can use them in parallel, which can be unsafe, read parallel, local safe, and safe. And so safe is where [music] we can read and write to properties and for functions we can call them. But for unsafe we cannot read or write in parallel and the function cannot be called. Read parallel is where we can read but not write. [music] And so for example our workspace is current camera. We can read properties from the current camera but we cannot write a property to the current camera. And we can see that when we pull up the current
>
> `[4:55]` camera documentation, it says that it is read parallel. And then there's local safe where it can be used within the same actor, can be read but not written to by other actors in parallel. And for functions, it can be called within the same actor, but it cannot be called by other actors in parallel.
>
> **[5:15] Cross-Thread Communication**
>
> `[5:16]` But we can still allow scripts and different actors to communicate with each other to exchange data, coordinate tasks and synchronize activities. So the Roblox Studio engine supports some methods for communication which is actor messaging, shared tables which I have covered in a video already and then there is direct data model communication for simpler communication but also there's some restrictions with that. And so to get more into actor messaging since I've never covered it before, here in my workspace, I have two actors, actor one and then actor 2. And let's say I wanted to send a message from a script in actor 1 to this script here in actor 2. Well, let me open up the script in actor 1. And the first thing I'm going to get is the actor 2. So I'm going to make a variable actor 2. And that is going to be to workspace.acctor 2. And then what I can use is actor 2 send message. And this is how we can
>
> `[6:17]` communicate with the other actor. So first thing we need to put in here is a topic to identify the message. So [music] I'm going to go off of Roblox's example and use the topic of greeting. And then after that, we can type in our actual message. So, we have a topic of greeting and then I'm going to say hello world. And let's say I wanted to send another message. Well, I'm going to duplicate that with the same topic of greeting and replace hello world with welcome. And then just to actually look at our output and see that it ran, we're going to say [music] sent messages. So then we need to pick this up in the other script in actor 2. [music] So in here we are then going to get the actor of this script. So we can do that by saying script get actor just like that. So that gets the actor of the script [music] and then
>
> `[7:18]` there is two ways we can pick up this message. And so first way is by saying actor bind to message with the topic as I said before. So greeting because that was our topic over here. And so then we're going to run a function and in that function well we can also in this uh function we can get the string. So greeting string and so then we are going to say or print [music] the actor's name and we're going to say that it received the greeting string. So I'm just going to print actor name. I was going to add a longer more complicated thing here, but I'm just going to say greeting string. So we can say actor bind to message, but we can also say actor bind to message parallel, which just picks up the callback or it binds a lu call back with
>
> `[8:19]` the [music] message with the topic, but it just does it in a parallel context. So if I were to run the game and look at my output, we can see that it says sent messages. But then we can see [music] that actor 2 picks up those messages and prints them like we sent them [music] here. So there is actor messaging.
>
> **[8:43] Code Example (Raycast)**
>
> `[8:43]` Okay guys, so let's now get into some code examples of using parallel luau. And the first example here is taken from the documentation. And basically I'm just going to explain what it does and why this can be a better solution than the standard. [music] So first off, I want you guys to imagine that you have a multiplayer fighting game and you need to detect when a player's weapon hits something. And [music] so there is a little bit of a challenge that comes to that because if you only detect that on the client, there is a fast response and there is no lag, but players can cheat what they're hitting. But let's say you only did it server side. Well, then it's secure, but then it's also laggy because it's the server. And so the solution to that would be the clients would predict the hits for smooth gameplay, but then the server would validate them to prevent cheating. And so the architecture you would usually see is
>
> `[9:43]` that you would have one centralized server script that handles all player hits. So all of the validation requests would have to go through one remote event and create a bottleneck because it would have to process it [music] sequentially or one at a time. And so now let's get into this approach [music] which handles each player by giving their character its own validation script. So each character is a actor you could call it. And so then multiple validations can run simultaneously and improve performance. So I want you guys to imagine that this script is inside of a tool. And so then we create a remote event for this tool and set the parent to the tool for this remote event. And then when we come down here, we see we have the remote event connection which will be say equal to remote event.server event. when this is called. And so we connect this to on remote mouse event which gives us the player and then the click location. And so right now this is
>
> `[10:46]` running in serial because we haven't yet desynchronized the code to run in parallel. So this is still running in serial. And so we are getting the player's character and setting up some raycast params. [music] And so what that means is basically we're going to set up the raycast so that it ignores the player's own body so you can't hit yourself. So that's what these two lines are saying here. And then like I said earlier, we can call task.desynchronize to then perform the code under here in [music] parallel. So what we are doing here is performing the more expensive raycast operation which doesn't modify anything. It just reads and calculates a raycast. And if you want to know more about these settings, the origin, that is just where the ray starts. And the epsilon, I believe that's how you say it, that is a basically just a tiny extension to account for floating point and precision. So it's just a little thing that Roblox has in here. And then
>
> `[11:46]` we have look direction, which is just the direction of the ray, which is from where the weapon is to where the player clicked. And then once again we just get our raycast from that. And so then we check if we have a raycast result. And if we do we then check if we hit a part or an instance. And so if we have a hit part [music] and the hit part's name is block then we're going to make a new explosion. Now down here we are making it so we're running it back in serial. [music] And so in parallel we can't set parents of objects but we can start creating them in parallel. So here we are defining the explosion but we aren't setting the parent of it until after we call task not synchronize and then we run back in serial. And then finally, this part down here is just a double check that the object still exists before trying to destroy it. Because if two players might hit the same block at almost the same
>
> `[12:47]` time, then it might error because it's already been destroyed. And so it just checks if uh that hit part still exists. So here is the first example.
>
> **[13:01] Code Example (Terrain)**
>
> `[13:02]` So this next code example Roblox gives us allows us to generate terrain while also allowing us to perform some of it in parallel. And so this code example really is kind of cool because what it's doing is cloning itself to create workers for the actors. So this script that you guys are looking at now is basically the manager that coordinates everything. [music] And so what we do is we check if the this script has an actor. And if this script does not have an actor, then that means it is the manager script handling everything and setting everything up. And so since this script is the manager script, then we have a workers table here. And then we loop 32 times. And every single time we loop, we create a new actor and also clone this script and set the parent of it to that actor. And then we insert
>
> `[14:02]` this actor that we cloned into our workers table. And so the reason why we do this, remember, is because if you have all the scripts running inside the same actor, then it's basically the equivalent of still running in serial. So you need different actor instances to actually be able to run code in parallel. So that's why we are doing this here. And so then we come down here and just to organize it better, we loop through all of the actors in our workers table and set the [music] actors parent equal to this manager script. And so then when we come down to this part, this is where we randomly select a actor and assign some chunks for that actor to generate. So this SZ variable here basically means to generate chunks from -10 to 10 in each direction. So then that would make it 21 * 21 * 21 which would be 9,000 chunks [music] total. And so
>
> `[15:03]` here I forgot to mention we are using random new and getting a seed from random next number. And so that just ensures that there is consistent random generation because if we had the same seat every time, then we would have the same terrain [music] every time. And so down here, we get a random worker actor in our actors or workers table, sorry. So we [music] just get a random actor inside of our workers table that we got previously. And so here we then send a message to that actor with a topic of generate chunk because we want to tell that actor [music] we want you to generate this chunk and we send in XY and Z coordinates along with the seed. [music] And so from there the manager script job is done. So we just return from here. But remember if the script is not the manager script then this entire thing wouldn't even run. But since this is the manager script, then we're going to return right
>
> `[16:03]` here. And none of this other code down here even runs. So then coming down to this function, this is a helper function. And it basically you it it's called [music] an n-dimensional array. And the purpose of it is to create 3D grids or cubes [music] to store material and data for our terrain. And so for example, if we were to call this, we could say make the array and we sent [music] in three four and then had a value. Well, then this would give us a 4x4x4 cube. And so you can also just think of it as like creating a Rubik's cube [music] where uh each small cube stores some information. So that's basically what this function is doing. And so then when we come down here, this sets up two 4x4x4 [music] grids like I just mentioned. So remember we sent in three and four in here. And then we also we have the materials our terrain can be which is cracked lava,
>
> `[17:05]` assault and asphalt. And so then when we come down here to our X, Y and Z coordinates, basically this is saying that for each tiny voxil in the 4x4x4 chunk, it calculates how solid it is. So that is what the occupancy basically means is how solid it is. And so we use math.n noise or plland noise for the natural caves in our terrain. And then it decides what material. So, randomly picks either lava, bault, or asphalt like I said earlier. And then it returns this information back to wherever it was called. And then finally down here, if the actor gets [music] the message to generate terrain, then here we pick it up with bind to message parallel with the topic of generate chunk. So then we will tell the actor to generate the chunk at position XYZ. And so then it
>
> `[18:07]` calculates the voxil data and then we switch over back to serial because it says here write voxels must be called in a serial phase. So that's what we are doing writing the voxels make sending all the data in and making our terrain visible. And so if you guys actually wanted to see what the terrain looks like, then here it is. And as you can see, the tunnels or caves, not tunnels, but they're more like caves like in an underground system. So this is basically what that script creates using parallel [music] luau.
>
> **[18:50] Best Practices**
>
> `[18:50]` Okay guys, so the last thing I want to show you guys for this video is the best practices that Roblox gives us for parallel luau. So to apply the maximum benefits, we should refer to these practices. So the first one being avoid long computations cuz even in parallel they can block execution of other script and cause lag. So avoid using parallel to handle a large volume of long unyielding calculations. And we can see that [music] here if the parallel execution phase is too long then it uh drags over into the next frame [music] and creates lag. And then use the right number of actors. So for the best performance use more actors even if the device has fewer cores than actors. [music] And so this allows for more efficient load balancing between the cores. And as we can see here, if we use fewer actors, then it is not broken up as much. But more actors helps break up
>
> `[19:52]` and divide and conquer these [music] threads better. But they do say that this doesn't mean you should use as many actors as possible. You should still divide code into actors based on logic units rather than breaking code with connected logic to different actors. For example, if you want to enable ray casting validation in parallel, it's reasonable to use 64 actors and more instead of just four, [music] even if you're targeting four core systems. And so this is valuable for scalability of the system and allows it to distribute the work more efficiently. But however, you shouldn't use too many actors which are hard to maintain. So there you guys go. There is the best practices for parallel luau that Roblox gives us.
>
> **[20:41] Outro**
>
> `[20:41]` And so yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
