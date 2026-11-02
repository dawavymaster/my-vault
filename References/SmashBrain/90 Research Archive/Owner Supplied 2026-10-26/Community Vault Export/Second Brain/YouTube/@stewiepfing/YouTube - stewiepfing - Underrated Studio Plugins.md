> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Underrated Studio Plugins"
tags: [source/youtube, lesson/video, reference]
original_title: "Roblox Plugins You Didn’t Know You Needed | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=r3Xu4P4C3tU
date: 2026-04-26
duration: "17:11"
duration_seconds: 1031
video_id: "r3Xu4P4C3tU"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "demos seven workflow plugins (autocomplete, GUI particles, transparent renders, script templates, packet profiling) and shows what each solves"
---

# Underrated Studio Plugins

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=r3Xu4P4C3tU) · 2026-04-26 · 17:11

![[stewiepfing-r3Xu4P4C3tU-01.jpg|320]]

## Summary

A plugin roundup with a live demo of each. Require Autocomplete by Sleitnick (paid) autocompletes services and modules. Completo is a free alternative that also completes ReplicatedStorage instances, directives and function attributes. Emitter2D by Dog Warrior 24 adds particle emitters to GUIs. Photobooth and Model Photobooth (both paid) render models or particles with transparent backgrounds for icons, and Model Photobooth adds strokes and glows. Auto Script Template Injector by Coder Actual stamps a template into every new Script, LocalScript or ModuleScript. Packet Profiler by PySyph Dev shows the bytes each remote sends.

## Key steps

1. Install autocomplete (Completo if you want free) so `require` and `GetService` lines write themselves.
2. Use Emitter2D for UI sparkles instead of faking particles with tweened ImageLabels.
3. Render pet and item icons with a photobooth plugin to get transparent PNGs, then upload them as images.
4. Set up script templates (header, `--!strict`, service locals) so every new script starts the same way.
5. Run Packet Profiler during a playtest to find which remotes are the heaviest.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Studio plugins (Creator Store)`
- `Plugin permissions (script injection)`
- `RemoteEvent`
- `ParticleEmitter`

## Gotchas

- Plugins run with Studio-level access. Install only from known authors and check that a plugin asking for script injection actually needs it.
- Paid plugins can change or disappear. Don't make your build pipeline depend on one.
- Emitter2D particles are UI objects, so many of them cost frame time on mobile like any other GUI.
- Packet sizes in Studio are a guide. Live servers add replication overhead.

## Example (original Luau, not the creator's code)

```lua
-- Example script template you might store in a template-injector plugin
--!strict
-- {ScriptName} : created {Date}
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Module = {}

function Module.init()
	-- setup here
end

return Module
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=0s) Intro
- [0:19](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=19s) Require Autocomplete (Sleitnick)
- [0:57](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=57s) Completo (Free Autocomplete)
- [1:30](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=90s) Emitter2D (GUI Particles)
- [4:12](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=252s) Photobooth (Models & Particles w No Background)
- [7:57](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=477s) Model Photobooth (Models w No Background & Effects)
- [12:20](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=740s) Auto Script Template Injector (Script Templates)
- [13:54](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=834s) Packet Profiler
- [16:54](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=1014s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:27](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=27s)**

![[stewiepfing-r3Xu4P4C3tU-01.jpg]]

**[1:38](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=98s)**

![[stewiepfing-r3Xu4P4C3tU-02.jpg]]

**[4:20](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=260s)**

![[stewiepfing-r3Xu4P4C3tU-03.jpg]]

**[8:05](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=485s)**

![[stewiepfing-r3Xu4P4C3tU-04.jpg]]

**[14:02](https://www.youtube.com/watch?v=r3Xu4P4C3tU&t=842s)**

![[stewiepfing-r3Xu4P4C3tU-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Underrated Modules Every Game Should Use]]
- [[YouTube - stewiepfing - Network Bandwidth and Lag]]

**Skill hubs:**

- Skill - Tooling (Rojo, CI, Testing)
- Skill - Studio Basics
- Skill - UI and GUI

**In the vault:**

- Studio Plugins
- Plugin Security and Permissions
- k_ui_particles_2d
- TikTok - dminer_rbx - Plugin Tier List - Emitter2D and Model Photobooth

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're looking at some powerful plugins you didn't know you needed and that can greatly improve your workflow and overall quality of your Roblox games. In the last video, I went over some underrated modules, so now we're doing underrated plugins. And there is a really important one that you guys see in pretty much every single video that will change your lives forever.
>
> **[0:19] Require Autocomplete (Sleitnick)**
>
> `[0:19]` And that plugin is require autocomplete by Slightnick. Now, before you guys start arguing with me that it's paid, just give me 1 second. I will explain another one that is arguably better than this one, so just give me 1 second. Now, the one I use is require autocomplete, which costs \$5.99 USD. And what it allows us to do is instantly get services and modules. So, for example, I wanted to get this test module that's in replicated storage, I'd put a colon and test module. Bam, just like that, it gets replicated storage for me. It requires the module. Same thing if I wanted run service, just like that. Lighting, just like that. Very simple, very easy. Now, the free alternative to
>
> **[0:57] Completo (Free Autocomplete)**
>
> `[0:57]` this is called Completo. Now, [music] it has the same features as this one, so you can get services and modules, but there is more added onto that, which is instances in replicated storage. There's autocomplete directives and lintings and autocomplete function attributes, which is a very cool and more features than this require autocomplete plugin that I use. So, if you guys are interested in either one of these plugins, they will both be down in the description if you want to look into either one, but both of them will be down there if you're interested.
>
> **[1:30] Emitter2D (GUI Particles)**
>
> `[1:30]` Hey guys, so the next plugin on the list is called Emitter 2D by Dog Warrior 24. And what this plugin allows us to do is have particle emitters on our GUI, which is what you are looking at here for one of my example projects. Now, as you can see here, oh, ignore the the weird scaling with UI list layouts and scrolling frames right now. But as you can see, I have a fire particle and a shine particle on my pickaxe images, and both of these are done with Emitter 2D. So, let's get into how we can use this plugin. [music] Okay guys, so once you have the plugin installed, as you can see, we have four buttons up here for our plugin. And so, the first one we need to click is install client, which basically just allows it to work inside of our studio and in game. And so, the first thing we can do is just create a basic emitter. So, if I select my frame or any UI element and click create emitter, as you can see, it just creates a [music] basic emitter that we can go off of. And if you look down here, it has all of these
>
> `[2:30]` properties just like the regular particle emitter that you can change. So, color, size, there's flipbooks, which is even cooler, which is what I used, I believe, for my fire one in my previous example. Acceleration, dragon, everything you could ever need for regular particles are in here. But let's say I wanted to convert this gold particle coming off of this leaderboard into a frame particle emitter. Well, all I have to do is I'm going to copy this particle emitter, and then head back into this game. I'm just going to delete this emitter, so it gets rid of it on the frame, and I'm just going to insert this particle into the workspace, so then it's there. And all we have to do is click convert emitter while we have our particle selected. So, convert emitter, it gives us a configuration under the particle, and we can simply drag that inside of our UI element. And as you can see, then we have the particle just like the other one. Now, the coloring is a little bit off, so we would just, you know, it's
>
> `[3:30]` not very hard to change that, the coloring, which I'll just set it to white, so it's more of a gold color. And also, the sizing's a little off, so all I have to do is go down to the size, and if I can set that to maybe 100, then as you can see, our gold bars are quite a bit bigger. And we [music] can change any of these values if we really wanted to, but I think this looks very nice how it is, and it's very, very simple. And also, if we wanted to disable the particles, then we can come up here to toggle preview, and then we can disable the Emitter 2D preview, and we no longer see them. And then we can click enable again, and there we go. Very, very cool plugin. [music] You can create many cool things with it and greatly improve your UI.
>
> **[4:12] Photobooth (Models & Particles w No Background)**
>
> `[4:13]` Okay guys, so for this next section, I have two plugins that are very similar to each other, so I'm just going to show you both of them and compare [music] them and just go over which one might be better for your use case. Now, I'm just going to give you guys a warning, both of these are paid, but just hear me out, hear the prices, and I was a little skeptical at first, but just hear me out real quick, and you guys might change your mind on this. Now, the first plugin is a photo booth by EgoMoose, and this costs, I'm pretty sure, \$10 USD. And what it allows you to do is create pictures or images with transparent backgrounds of models inside your Roblox game and also particle emitters. So, let's go ahead and make an icon out of this car. Now, there is an example of this on the actual plugin page, but it's a very good example of what this can do, and I'll also do another example after this. Now, I have this in another place because the thing about this is it won't work if you have an atmosphere object in your lighting. So, make sure if you're
>
> `[5:13]` going to make an icon of something, you either don't have atmosphere in your lighting or take it to a new place to make an icon. So, what I'm going to do is I don't think I have to select it, but we can open up the viewport up here, which there we can control the viewport of our icon. Now, I can get a close up of the [music] car, maybe something like this. Now, I'm also going to get rid of the base plate so that it is just blank sky in the background because if I left the base plate in there, then the base plate would be in the picture. So, then I can click down here to take it. I can then go up to the gallery, and as you can see, then we have a car with a transparent background, and also we can see the beams of the car. >> [music] >> Now, if it isn't transparent, you can right-click and click none if it isn't already, but I think it should be already, but if it's not, just make sure to right-click and click none. [music] But then, we have our image. Then, you can also see that we have a mesh part inside of our starter GUI. And if
>
> `[6:15]` [music] you want to export this image, you would right-click it, click save export, >> [music] >> and then you can export it as an OBJ, and then name it, give the file a name, and then if you go to your files, there will be two or three different files, but once you export it, the PNG of the icon will [music] be in your files. So, let me go ahead and do all that right now. Okay, so I exported it, and then I opened up the PNG in my files. And as you can see, here is our icon or picture of the car using photo booth. So, very, very cool. And as I said earlier, this plugin also works with particles. So, I'm going to go to the toolbox, and as you can see, I typed in particle here, and I'm just going to put in the first particle pack, and I'm just going to choose a particle to make an icon out of, which I'm just going to use this one, drag it out here, >> [music] >> and then I'm going to do the same thing, plugins, viewport, make sure I line it up good. By the way, you can also hold down shift and then drag it around to easily maneuver it. But I'm just going
>
> `[7:17]` to put it about right there. We can then click the capture, go to our gallery, and as you can see, there is our image. And I think I also forgot to mention is in the settings, there are multiple things you can do. Bindings is how you're able to automate this, and there is more on it on the dev forum. There is the full-screen mode, which you can just >> [music] >> have the entire screen captured. The capture type, you can have no skybox, unmodified capture type, no background, or alpha mask. And then there's also experimental. So, there once again, we have our particle. We can export if we want to and do all of that. So, very, very cool plugin.
>
> **[7:57] Model Photobooth (Models w No Background & Effects)**
>
> `[7:57]` And the other plugin that is similar to photo booth is model photo booth by Shahir. I'm sorry if I pronounced that wrong, but here we have model photo booth. So, what model photo booth allows us to do is add more effects to our pictures. So, we can add strokes, we can add inner glow, we can add stuff like that to our images. But one thing this plugin cannot do is it cannot take pictures of particles. Now, photo booth costs \$10, I believe, USD, and model photo booth costs \$5 USD. And so, it's basically whichever one fits your guys' needs the most. So, let's say for example, I wanted an icon of this butterfly right here. I'm just going to select him, go to the plugins, and here I have model photo booth, and here I can drag around to get whichever orientation I want. Now, I have a preset, which you can make, and I can apply it, which applies it just like that, which is the FOV changes a little bit, which I'm just going to change it a little bit more.
>
> `[8:57]` So, then the FOV, we also have a distance from the camera setting. We have a roll, and I'm just going to set that back to zero. And offset, if we really wanted to, we could do that as well. There is light color and ambient. So, if I raise the ambient, it will be brighter, and same for light color if I were to change that. Oh, it's more ambient, changes it. And then we have the direction of the lighting, the background, which I'm just going to have as no background. And then here we can have an outline. Now, I already have it applied here, which I have the set thickness set to eight. I'm just going to raise that to 12. We can have a drop shadow, which you can see in the preview there. We can have an inner shadow, outer glow, and then a chromatic aberration, which is another effect we can have on it that looks like that, but I'm just going to add an outer glow to this, make it like an orange.
>
> `[9:59]` And then we can control the settings for that if we wanted to. I'm just going to make it so you can fully see it. And there we go. So then what we can do is then say render selected, which will render this one. And then we can go to renders. Go here and there is our butterfly, which looks very very nice. Now we can upload it. Which is unable to do right now because I think there's something with Roblox, I believe. I'm pretty sure it says it in here. Yeah, uploading it's something with Roblox. But again, we can export it, which is the basically almost the same thing as last time is where you can export it. Just like this so it has the mesh part and then you would save export export as OBJ and then you would do all of that. And so that is very cool. And the other thing you can actually do with this is automate it. So if we wanted to automate this and create an icon for every single pet here, what does this Oh, that was the icon. But if we wanted to make an icon
>
> `[10:59]` for all of them here, I could just select all of these pets, go to model photo booth, and as you can see all of them will be here for our models. And I'm just going to apply my pet one, which I probably shouldn't have done that because my ambient is set up weird and I'm going to change the FOV. But you can configure the settings for all of them. So all of these look pretty good. And change my thickness back to 12. And I'm just going to apply this current preset. Oh, I didn't mean to do that. I'm going to save current preset and I'm just going to call it pet new. Save it and I'm just going to get rid of the other pet one. So there we go. And so then what we can do is render all and then [music] it will go through and render all of our pets, which will take a little bit of time. So I will come back when this is done. Okay, guys. So that was done. So then I clicked export all and now I have all of them here. Now I believe I could group these all together and then export it or I could also export all of these individually or have them all selected and then do it. [music] Either way, we
>
> `[12:01]` can create these icons very very easily using model photo booth. So whichever plugin you guys want to use better, keep in mind the pricing, whatever you're going to use it for, whichever you think is better. I just wanted to show you guys both of them and how they differ, how they compare. And yeah, there we go.
>
> **[12:20] Auto Script Template Injector (Script Templates)**
>
> `[12:21]` Now guys, the next plugin I would like to go over is auto script template injector by Coder Actual. And what this allows us to do is when we insert a new script into our game, we can automatically apply a template to our script. Now we can do one for server or local or module or we can do one for all of our scripts. So as you can see, I inserted a script and I just have one template here, which is comments. So if I press comments, as you can see, it puts all my comments for the start of my script in here. So then I could just start typing run service, my variables. It could be if this was a local script game.players.localplayer and stuff like that. Now this is just how I like to format my scripts. It's very very, you know, I don't know if I don't know if it's different, but it's just how I like to format my scripts with the services variables. Probably I would could change this to have one for modules and I have the dashes in between them. But that is one you could do. Another one you could make a template for if we were to make a new one here. So we could compose
>
> `[13:21]` new template. You could put in the name, whichever type of script you want, any script module local server. For example, if I wanted a class script, you could put in class module script and then you would put in your code [music] in here. You would save that and then it would automatically save. And once you open a module script, then only the modules module templates will show up. So then you can just click class and everything is very very easy, very simple. And I highly recommend it if you have stuff you repeat in all of your scripts and have script templates that you repeat multiple times.
>
> **[13:54] Packet Profiler**
>
> `[13:55]` Okay, guys. So the last plugin I would like to cover for this video is packet profiler by PySyph Dev. Now this plugin allows us to see the remote data being sent between our different contexts. So it gives us a detailed report of the data being sent over the network and it's very very cool. So how it works is we have this profiler here, which works like the microprofiler. And we can head into our game and we can see the information being sent over the network. Now here I have two packets and we can view these by opening the pie chart and we can see that we have one send auto delete, which was 39 bytes and it took 2.9% of this. And then we have another remote event, which [music] is 1 kilobyte and it took up 97% of this. And all together it was 1,350 bytes being sent here. Now very detailed information and if we wanted to change the scale of it, then you could do here. So you can view the different sizes
>
> `[14:56]` better. But as you can see, it's very detailed and we can look at the information and how many bytes >> [music] >> each piece takes up. Now as you can already tell, this would be a very very important and very useful >> [music] >> in serialization and seeing the before and after effects of serialization. So before it would have a higher byte amount and then after it would have a lower one. So that is one thing you can do with this. So if I just >> [music] >> resume this once again and let it run. All right. So what I'm going to do is make this so I can see pretty much any size of data. So 10 bytes here. Make sure that's selected. I'm going to go up here. There's some information being sent here. One packet, 23 bytes. If I open up the chart, there is packet the remote event took 23 bytes. And now there isn't very much detailed information here. It just gives me a buffer because I use packet by Sufi Kainer. Now if you're just using regular remote events and stuff like that, it would give you more detailed information like you've seen before with my auto
>
> `[15:58]` delete. But as you can see here, this took 23 bytes, which is pretty much nothing. And think let's [music] leave this let this run again. I did not mean to open this up. All right. So now it's running again. I think if I come up here, this sends some information. Oh, I just missed it. And now I'm pretty sure if I walk up here, we will see something. There we go. 78 bytes here. If we open the chart, there is remote event and there every time we walk up to it, then it gives us the pets in the egg. So here we have a buffer, but we also have some more detailed information. So this took 78 bytes, which also isn't very much. That's [music] hardly anything. So here we have cat, dog, bunny took 5 bytes. But then there was extra information that was sent along in the buffer. So that took 78 bytes, but as you can see, it's very very cool, very useful for seeing data and all the information in your games. And yeah, there is packet profiler.
>
> **[16:54] Outro**
>
> `[16:54]` And yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
