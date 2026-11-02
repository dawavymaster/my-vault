> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Why You Need a Module Loader"
tags: [source/youtube, lesson/video, reference]
original_title: "Why YOU Need A Module Loader | Roblox Studio"
channel: "@iamLudius"
platform: youtube
source: https://www.youtube.com/watch?v=n8IDTRW1EfM
date: 2025-10-27
duration: "10:27"
duration_seconds: 627
video_id: "n8IDTRW1EfM"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains and builds a module loader: server, client and global sections, thin loader scripts calling a shared LoadAll that uses RunService to choose which folders to run, and why it removes the need for bindables"
---

# Why You Need a Module Loader

From [[@iamLudius Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=n8IDTRW1EfM) · 2025-10-27 · 10:27

![[iamLudius-n8IDTRW1EfM-01.jpg|320]]

## Summary

An introduction to module loaders, the base of his workspace layout. Nearly all code lives in ModuleScripts, and only one Script and one LocalScript exist. Three sections: a server folder in ServerScriptService, a client folder in ReplicatedFirst (client-only), and a global or shared folder in ReplicatedStorage containing the loader module both sides use. Each loader script just requires the global loader and calls `LoadAll()`. LoadAll uses `RunService:IsServer()` and `IsClient()` to pick the right folders (its own side plus shared), requires every module and runs it. Because modules can require each other directly, BindableEvents are rarely needed. Possible extensions include run priority. He credits a community member's open-source loader framework (third-party, not vetted).

## Key steps

1. Make three folders: ServerScriptService/Server, ReplicatedFirst/Client and ReplicatedStorage/Global (with the Loader module inside).
2. Add one Script in the server folder and one LocalScript in the client folder that both do `require(ReplicatedStorage.Global.Loader).LoadAll()`.
3. In `LoadAll`, choose the folders with `RunService:IsServer()`, require each ModuleScript, and call Init and then Start if present.
4. Put systems in modules and call across them with require instead of bindables.
5. Optionally add a Priority attribute and sort before running.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `RunService:IsServer / IsClient`
- `ModuleScript / require`
- `ReplicatedFirst`
- `ReplicatedStorage`
- `ServerScriptService`
- `pcall`

## Gotchas

- Client code in ReplicatedFirst runs very early. Wait for anything it needs (for example `game:IsLoaded()`) before Start.
- Wrap each module's Init and Start in pcall (or task.spawn), so one broken module doesn't stop everything else from loading.
- Cross-requires between modules can deadlock if both require each other at the top. Resolve them in Init.
- Server-only modules must never sit in ReplicatedStorage, because clients can read their source.

## Example (original Luau, not the creator's code)

```lua
-- ReplicatedStorage.Global.Loader: one loader for both sides
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Loader = {}

local function collect(folder: Instance, into: { ModuleScript })
	for _, child in folder:GetDescendants() do
		if child:IsA("ModuleScript") and child ~= script then table.insert(into, child) end
	end
end

function Loader.LoadAll()
	local list: { ModuleScript } = {}
	collect(ReplicatedStorage.Global, list)
	if RunService:IsServer() then
		collect(game:GetService("ServerScriptService").Server, list)
	else
		collect(game:GetService("ReplicatedFirst").Client, list)
	end
	table.sort(list, function(a, b)
		return (a:GetAttribute("Priority") or 5) < (b:GetAttribute("Priority") or 5)
	end)
	local loaded = {}
	for _, ms in list do
		local ok, mod = pcall(require, ms)
		if ok and type(mod) == "table" then
			if mod.Init then pcall(mod.Init) end
			table.insert(loaded, mod)
		else
			warn("Loader: failed", ms:GetFullName(), mod)
		end
	end
	for _, mod in loaded do
		if mod.Start then task.spawn(mod.Start) end
	end
end

return Loader
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=0s) Introduction
- [1:03](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=63s) What are module loaders
- [2:26](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=146s) Main advantages
- [3:00](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=180s) System setup
- [4:00](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=240s) Code implementation
- [9:32](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=572s) Conclusion

## Keyframes

_Frames from the video (metadata stripped)._

**[0:08](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=8s)**

![[iamLudius-n8IDTRW1EfM-01.jpg]]

**[1:11](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=71s)**

![[iamLudius-n8IDTRW1EfM-02.jpg]]

**[2:34](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=154s)**

![[iamLudius-n8IDTRW1EfM-03.jpg]]

**[4:08](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=248s)**

![[iamLudius-n8IDTRW1EfM-04.jpg]]

**[9:40](https://www.youtube.com/watch?v=n8IDTRW1EfM&t=580s)**

![[iamLudius-n8IDTRW1EfM-05.jpg]]

## Related

- Profile: [[@iamLudius Profile]]
- [[YouTube - iamLudius - How Good Devs Organize Their Workspace]]
- [[YouTube - iamLudius - Observer Module Instead of Bindables]]
- [[YouTube - iamLudius - Every Popular Combat System Explained]]

**Skill hubs:**

- Skill - Frameworks
- Skill - Scripting (Luau)
- Skill - Tooling (Rojo, CI, Testing)

**In the vault:**

- ModuleScripts
- Script vs LocalScript vs ModuleScript
- Cyclic Module Require
- BindableEvents and BindableFunctions
- Repo - Knit

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Introduction**
>
> `[0:00]` Let me ask you something. Does your workspace look something like this? >> Oh, hell no. >> Because if it does, then you got severe organization issues. And I don't blame you. In the YouTube space, which is where I'm assuming you're learning most of your scripting [music] from, people don't really tell you about what's the best way to optimize your code or what are the most common practices used in this space. Listen, bro, you can't have your workspace looking like this. This just looks disorganized. If I wanted to commission a scriptor and I see their organization looking like this, you'd be immediately disqualified. Something that's a lot more attractive is using module loaders. [music] And if you don't know what module loaders are, then pay close attention to this video because I'm going to put you on some serious game right now. Even though this is going to be more of a quote unquote boring tutorial because of the content of it, I promise you that learning module loaders is something that you [music] will definitely not regret. I cannot stress this enough. Ever since I learned them, bro, I've been using them nonstop, bro. I'm serious. Every single project that I've [music] created so far is using my module loader system. It's that strong. But yeah, I feel like I'm yapping too much, right? So, let me shut up and start the video that you actually came here to watch.
>
> **[1:03] What are module loaders**
>
> `[1:03]` Section one, introduction to module loaders. I think that the best way to start is by explaining what exactly is a module loader, what it's used for, and its advantages, right? So, let's start there. A module loader is an infrastructure system [music] that makes organizing and utilizing your scripts in your game a lot easier. As its name clearly says, it uses module scripts. And I'm assuming you already know what a module is, but if you don't, it's just a script that doesn't run by itself by default. And also, the contents of it can be accessed by other scripts by requiring the module script, [music] which just returns whatever you're returning in that script. I'm not going to explain it any further than that. If you need further explanation, [music] then go and do some research on it. But yeah, back to module loaders. Their way of organizing your scripts through the use of [music] module scripts. What does this mean? Instead of using the popular local scripts and server scripts, you [music] do almost everything in module scripts. If you know about module scripts, this is where you're going to start saying, "Well, Ludius, if I put all the code in modules, the code won't run because module scripts code doesn't run by default when the game starts and it's used to store data and blah blah blah." And you know what? I ain't going to lie, bro. It's a valid concern. But here's how module loaders work. They
>
> `[2:04]` have mostly module scripts, but they also have one local script and one server script, and they both require all the scripts that are available to them and run them. This way, all your code will run when the game starts. Obviously, the scripts need to have some code and a certain structure to them so that this is [music] possible. But I'll show you all that later on the video. But hopefully you get the general idea of how this works. Section two, its
>
> **[2:26] Main advantages**
>
> `[2:27]` coolest advantage. In my experience, module loaders open the door to a couple of very cool possibilities, but by far the coolest advantage is that you'll no longer need bindable events when coding. Ever since I've started using module loaders, I haven't used bindable events once. And if you're a beginner, I know I got your full attention now. You're probably so confused, but don't worry, bro. I got you. Since most of your code is in module scripts, then that means that most of your scripts will be able to require each other and use each other, which is what bindable events are used for, [music] making these absolutely useless, unless you're prototyping, but even then it's kind of meh. Section three, setup. All right,
>
> **[3:00] System setup**
>
> `[3:01]` now let's talk about the setup. Every module loader is divided into at least [music] three sections. It's server section holding all the scripts that are going to be accessible by the server, and it also contains a script that requires and runs all the script. We'll call this the loader script. All of this goes inside a folder that goes inside service because that's a server exclusive section. Then there's its local section holding [music] all the scripts that are going to be accessible by the client and exclusively by the client. And it contains a script that requires and runs all the scripts [music] just like the server section. So yeah, this also has a loader script. All of this goes inside a folder that goes inside replicated at first because that's the client exclusive section and it also has its global section holding [music] all the scripts that are going to be accessible by both the client and the server and it also has an initiator module script which is what [music] the previous two loaders make use of. All of this goes inside a folder that goes inside replicated storage because that's the shared section. So both client and server can see this. So how does this look on studio then? It looks like this
>
> **[4:00] Code implementation**
>
> `[4:00]` section 4 code. Okay. Okay, now into the content of every [music] single script in the module loader. So here you have the loader scripts and all the other scripts we can call the host scripts because they're being kind of like hosted by the module loader. I don't know if that makes sense. Hopefully it did. Let's get the content of each loader script first. Both the local script and the server script loaders have the same content. So they both get replicated storage. Then the global [music] module loader folder and then they get and require the loader that's inside that. [music] After that they call a function inside the global loader module called load all. Why do they both do this? Because the logic that really matters is going to be inside the global loader module. In [music] this script is where the real magic happens. This script first of all gets run service because that's what we're going to use to detect whether this script is being run by the server or the client. Why is this important? Since both of these scripts use this [music] so that they can load all the modules, we need to filter which modules the client can run and which modules the server can run. Because remember, [music] they're in different places. is there are going to be certain scripts that are going to be exclusive to the client and other scripts are going to be exclusive to the server. How do I know which ones can run
>
> `[5:01]` on the client and which ones can run on the server? Well, first of all, the ones in [music] replicated storage should be able to run both on client and on server. Hence why I refer to them as global scripts. Client can only see the ones in replicated first and the server can only see the ones in server script service apart from the replicated storage ones. That is so the client has to run the scripts in replicated first but also in replicated storage and the server has to run the scripts in server script service but also in replicated storage as well. The logic that detects which scripts can run is done here in the script. So as I said the first thing we get is the run service for that. After this [music] we can start with the main function load all. Inside this function the first thing we're going to do is get the global scripts folder. Then we create a variable that will hold the specific folder containing the scripts depending on if it's client or if it's server running the script. So, we're just going to create that variable and set its value to nil for now. Moving on, we'll get to one of the most important parts. We set an if statement to determine if the current script is being run by server. And we also add an else- if check to see if it's run by the client. These two ifs have [music] different content. Of course, if the server one, we get the server scripts
>
> `[6:02]` folder, and we set the server or local scripts variable equal to the server scripts variable. On the client [music] one, we get the client scripts and set the server or local scripts to the client scripts variable. And with this, we now have the folder of the scripts that it has to run regardless of [music] if it's running on the client or server, which is our variable RS scripts. And we also have the client exclusive or server exclusive scripts folder [music] that it needs to load, which is our server or local scripts variable. Now, we got to load all of them. And we'll do that by iterating through both of these folders. Checking if what it's iterating through is a module. If so, we require that module. We check if that module has an element called unload, [music] which should be a function. More on this in a bit. Stay with me here. And if it has that onload, [music] then we call that function. I know you might be a bit confused because of the onload function, but I'm going to proceed to [music] explain that. Now, this has to do with the scripts that your module loader will be hosting. Let's take test global script for example. Ignore the test global script 2 variable thing for now. I want you to see how I added a function to this module table. Yes, [music] you can add functions into module tables like this. I prefer to do it like this because I think it looks cleaner, but
>
> `[7:02]` whatever way you add [music] function works. The point is this module needs to include a function called unload. and the content [music] you want the script to run at the start of the game goes here inside the unload function. As long as you have that function and you call it from the global loading script, whatever code is inside this unload function will run whenever your game starts. All I have inside this script is a print that says the name of the script in brackets and then loaded after it. If I go ahead and test this now, the first print we get is this one. Test global script loaded. And just so that you see that I'm not pretending or something, if I click this print, it takes me right back to the script that this print is from, which of course is test global script. So, as you can see, it's working. I have other similar scripts with similar content. That's why you can see more prints. For example, you can see test global script 2, the one from test server script, prints from test global scripts. And again, I'll explain this in a bit. And the last print is just the one from test local script. All of these prints right here are not random, neither in order nor in repetition. The reason why the test global script and test global script 2 print repeat is because remember that
>
> `[8:04]` the server and client both run the [music] scripts that are in replicated storage. That's how it's set up. Therefore, we get two prints. Now, I'm explain why we're getting these two [music] prints. The ones from test global script 2 test function call. First off, we already know the reason why we get two. These scripts are replicated storage. But where do these prints come from? Well, if you click any of these, it'll take you to the source, right? Test global script 2 has another function inside it called test function which I'm calling back in test global script. The test functions here do not run when the game start. The only one that does is the unload. So then what's going on with this function? Well, this is the interesting part. You can have here pieces of code that can be run by other scripts as long as you connect them via functions. This is an example of two scripts communicating without the need of bindable events. [music] Test global script is using code from test global script 2 without the need for a bindable event. You can have as many functions here as you want. That's what's so cool about module loaders. Now you can communicate between scripts that are being run in [music] the same place, meaning both scripts on the client or both scripts on the server without having to go through the whole bindable events. Then you just require the module
>
> `[9:05]` you want to use like I did at the top. And you have access to all of its functions, but not only functions, you have access to [music] other types of data that the module might be offering. And yeah, that's why we're getting those two other prints. Hopefully, you were able to understand this. I think it's pretty cool. Also, something to note here is that not all your scripts have to have the unload function. Sometimes you don't want the script to run any code when the game loads. Sometimes all you want it to do is just to hold data or hold code so that other scripts can use it later, which is fine, too.
>
> **[9:32] Conclusion**
>
> `[9:32]` Conclusion section. All right, bro. Listen, this is just surface level stuff when it comes to module loaders. You can have other very cool customization features for your module loader. Like for example, making specific scripts run before others. [music] Not going to lie, that's the only thing that comes to mind right off the bat, but but I'm sure there's more you can do with this. This is just how I manage my module loader simplified into the most digestible format so that you can consume it can customize yours however you want if you're feeling bold. Also, let me shout out Nstromus Bro's a real one. He helped me understand module loaders a lot better. He has his own module loader and it's open [music] source to the public by the way called Cisco. The link will be in the description. I might have to do a tutorial on it on the future, but we'll see. If enough people ask me for [music] more advanced module loader videos, I might just have to. So, leave a comment on what other videos you'd like to see. All of this being said, keep leveling up, bro. Be safe and I'll see you when I see you. [music] Peace. >> [music]
