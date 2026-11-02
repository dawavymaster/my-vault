> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Tween Mesh VFX with JV Mesh Player"
tags: [source/youtube, lesson/video, type/technique, guide, topic-vfx-particles, topic-scripting-luau, topic-studio-workflow, art-assets]
creator: "@MoldySugar2205"
platform: youtube
url: https://www.youtube.com/watch?v=zRKn3Ry-npw
video_id: "zRKn3Ry-npw"
original_title: "Easiest Way To Animate VFX In Roblox Tutorial"
date: 2026-01-09
duration: "16:38"
views: 16882
likes: 731
comments: 50
chapters: 11
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Tween Mesh VFX with JV Mesh Player

From [[@MoldySugar2205 Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=zRKn3Ry-npw) · 2026-01-09 · 16:38 · 16,882 views · 731 likes

> Reviewed 2026-10-24: about 9.5 months old (inside the 12-month window). The plugin is still on the Creator Store and TweenService easing styles are unchanged, so it's still accurate.

## Summary

How to animate mesh VFX (explosion shells, shockwaves, spirals) visually with the **JV's Mesh Player** plugin instead of guessing tween values in code. Pose the mesh in an edit mode (size/move/rotate, transparency, easing, time, extra keyframes), preview with Emit, then **Export** a track ModuleScript. A one-line `PlayMesh(track, mesh, position, parent)` call plays it in game, and any track can drive any mesh.

## Key steps and settings

1. **Install:** get JV's Mesh Player from the Creator Store and enable it in Plugins → Manage Plugins. It shows Emit / Edit / Export when a mesh is selected.
2. **Meshes:** VFX meshes from the VFX Studio plugin's Meshes tab, the Creator Store (search "VFX meshes"), or your own.
3. **Edit a tween:** select the mesh → **Edit**. Press **R** to cycle move/rotate/size; size it outwards (e.g. 30 on each axis). A ghost shows the last keyframe. Reset Offset to 0,0,0 so it grows from the centre.
4. **Make it read as an explosion:** EasingStyle **Exponential**, end Transparency **1** (fade out), a small start size, optional rotation for spin. Shockwave: size ~35, Time 2. Spiral: **Elastic** easing.
5. **Keyframes:** add a second keyframe (e.g. shrink back to 0, transparency 0 → 1) for multi-stage effects. Scale the mesh to its start size **before** clicking Edit, because Edit stores the size it sees as the origin.
6. **Export:** select the mesh → **Export**. Keep the child ModuleScript (e.g. `ExplosionTrack`) and move it to a `Tracks` folder in ReplicatedStorage; the parent object it creates is not needed.
7. **Play in game:** ReplicatedStorage `Modules` (VFX helper + VFX module) and `Meshes` folders, a LocalScript in StarterPack that listens for key 1, and a transparent anchored `VFXSpawn` part (CanCollide/CanTouch off). Call `VFXHelp.PlayMesh(require(rs.Tracks.ExplosionTrack), rs.Meshes.Explosion, workspace.VFXSpawn.Position, workspace)`. Forgetting `require` breaks it.
8. **Reuse:** tracks and meshes are interchangeable (spiral track on the explosion mesh, and the other way round). The exported track is plain Lua data, so you can edit sizes, colours and times by hand or add keyframes in code.

## Caveats and checks

- Any Creator Store model or plugin that ships scripts (tutorial packs, the Emitter2D client, exported tracks) should be opened and read before you publish; check for `require()` of unknown asset IDs and hidden scripts.
- The helper's tweens run on the client, so other players won't see them unless every client plays the effect (fire a RemoteEvent to all clients). Destroy the mesh clone when the last tween completes.
- This replaces hand-written TweenService code, so learn what it generates: each keyframe is a TweenInfo (time, EasingStyle, EasingDirection) plus target Size/CFrame/Transparency.

## Keyframes

![[moldysugar2205-zRKn3Ry-npw-04_00077s_tweening.jpg|360]]
[1:17](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=77s)

![[moldysugar2205-zRKn3Ry-npw-05_00301s_keyframes.jpg|360]]
[5:01](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=301s)

![[moldysugar2205-zRKn3Ry-npw-07_00480s_scripting-setup.jpg|360]]
[8:00](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=480s)

![[moldysugar2205-zRKn3Ry-npw-09_00738s_meshtrack.jpg|360]]
[12:18](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=738s)

![[moldysugar2205-zRKn3Ry-npw-11_00972s_outro.jpg|360]]
[16:12](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=972s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=0s) Intro
- [0:15](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=15s) Plugin Setup
- [0:40](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=40s) Meshes
- [1:09](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=69s) Tweening
- [4:53](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=293s) Keyframes
- [7:16](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=436s) Explorer Setup
- [7:52](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=472s) Scripting Setup
- [9:24](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=564s) Playing VFX
- [12:10](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=730s) MeshTrack
- [15:34](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=934s) Examples
- [16:04](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=964s) Outro

## Related

- Channel: [[@MoldySugar2205 Profile]]
- [[YouTube - MoldySugar2205 - 2D Particle VFX for UI with Emitter2D]]
- [[YouTube - MoldySugar2205 - Sync VFX to Animations with Animation Events]]
- [[YouTube - MoldySugar2205 - Simple Explosion VFX with ParticleEmitters]]

**In the vault:**

- Skill - VFX and Particles
- Art - VFX and Particle Recipes
- k_tween_procedural_effects
- Guide - Tweening UI
- c_hit_impact_vfx
- TikTok - whyitsjohnny - VFX Studio Plugin for Making VFX
- Studio Plugins
- Plugin Security and Permissions

> [!note]- Transcript
> _Three of the four videos have creator-written subtitles (so spelling is the creator's own); the mesh-tween video uses YouTube auto-captions ("tweeting" = tweening, "spyro"/"viral" = Spiral, "BFX" = VFX, "slay mesh" = PlayMesh). Links are removed and other creators' names are replaced._
>
> **[0:00](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=0s) Intro**
>
> In this video, I'll be showing how to use JV's Mesh Player. With this plugin, you can animate your meshes and export the animation to script for your scripted VFX. It's super easy and the best method I found out.
>
> **[0:15](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=15s) Plugin Setup**
>
> So, first download JV's Mesh Player from the Creator Store or from the link in the description, and you're going to make a new experience right here. Then when it loads, click on plugins, manage plugins, and then enable JV's Mesh Player. And then now when you head to the plugins tab, you're going to see it right here. It doesn't do anything when you toggle it, but you should be seeing the icon right now.
>
> **[0:40](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=40s) Meshes**
>
> Now, you're going to want some meshes that you're going to be tweeting. So, for me, I made a model right here that you can find in the description also for this tutorial. It has all the scripts and meshes that I'll be using in this tutorial to actually show what the plug-in does. So, here it is. You can also find a ton of meshes in VFX Studio right here in the meshes tab. Just a ton of them. And there's also a bunch in the toolbar. Just search up like VFX meshes or something in the creator store. If you're using the model
>
> **[1:09](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=69s) Tweening**
>
> light, don't worry about the scripts yet. And just ungroup the model with control like that. And now I'll be starting with the explosion mesh that I use for my Lanza VFX over here. So with the explosion mesh selected and the mesh player actually on right here, you're going to see emit, edit, and export. For now, you're going to click on edit. And this menu will pop up. Now you can use R to cycle between move, rotate, and size. I'll choose size. And it's literally the same thing as studio. I just make it explode outwards by increasing the size upwards like this to like 30 right here. And you'll see a transparent mesh show up so you can easily see what the last key frame is. Now I'll click stop editing and emit. And you'll see it just tween upwards exactly like how you put it in the mesh player. Now, with that, I'mma go back to edit and continue sizing it like this. All 30 on each side. You'll see it's offset from where it started, which is bad for an explosion like this. So, you can either move it by cycling to move and just recentering it, or you can change the values directly in the menu in offset. So, I'll just turn everything to 000 so it's all nice and centered like this. And then I'll move it up a little and then hit stop editing and then emit. Now, it looks pretty bad right now, but what I do for most of my meshes is just go back to edit and change the easy style to exponential. And now, if they stop editing, it's going to look a little better. Just like that. Then make sure it fades out by going back to edit, setting the transparency to one. And that's it. It should look pretty good. Just a really small explosion. Super simple like that. This is the simplest and easiest way to twe a mesh for your VFX. You can, of course, change the time so it lasts longer. You can change the rotation so it has a little spin to it when it's animating. And you can even change the starting mesh to be super small so that it looks a little better like this. Boom. And then when you click on it, it's going to do the exact same thing like that. Mhm. Now, with the explosion mesh done right here, I'll be heading to shockwave over here and be doing the exact same thing as I did to the explosion. So, I'll set the size higher for all of them just to 35 from the input. And then I'll offset it with R here. And then I'll scale it even higher so it looks cooler. And then I'll set the time to two. Easing style exponential transparency to one. And I even add a little rotation so it looks cooler like this. That should be fine. And I'm going click stop editing and emit. You see do the exact same thing. Of course you can scale this down. You can do it however way you want. Just like doing this. And now go back to edit. Change it to bounce right here. And then it again. And you see it do this. Super easy with the bounce and everything. Should be really quick.
>
> **[4:53](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=293s) Keyframes**
>
> Now with the shock wave done, I'm going to head over to Spiral over here and click edit again. For this one, you'll see there are key frames you can add to it. I'll go through all the steps again. You make it bigger on the size, the time up, transparency. This time I use the elastic. And then I should put on five. And now with that, huge disclaimer. If you click edit before you scale down the actual mesh, it'll save the original size. It'll save this size right here that the mesh was on before clicking edit. So when I emit it, it would just go back to the original size without having to do anything going on. I just change the rotation upside down. That's fine. And like this should be fine. And then now I'll be adding a new key frame right here. I'll make it 10 seconds. this right there, the second key frame. >> And then I'll just make it shrink down and disappear back to 0 0. And then this one transparency also zero. So then you can have really nice effect. And I'll be using Yeah. elastic. And I'll hit emit. And you see this it finishes the first one. And then it goes to the next key frame. Just like that. Lifetimes. I you can make it like slower. You can change the rotation and everything. But you can be super creative with this. See how it does that really nice effect. That's key frame one. And then it going back down to the second key frame. Super simple. Just like animating any normal animation with the R six character and a bunch of other stuff. Obviously, it doesn't have to shrink back down to how I'm doing it, but there's a ton of other ways you can do this. There's so much stuff you can do with this, and it's it's so insanely helpful when you're getting started learning VFX. So, you don't have to guess through the code what you're tweeting or what you're doing. So, this is really awesome plugin. It gives you a super nice visual for the mesh you're tweeting, which is one of the best parts.
>
> **[7:16](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=436s) Explorer Setup**
>
> Now, hopefully you're familiar with a little bit of scripting like from one of my tutorials, but I made this as simple as possible. So, if you're using the kit, you see I got three scripts right here, but feel free to copy the code or download or use your own code. It doesn't matter. First, place BFX input for the starter pack right here. Then, you're going to go to replicated storage. Make a new folder. Call it modules. And then you're just going to put the two purple scripts in modules.
>
> **[7:52](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=472s) Scripting Setup**
>
> Now that we got the scripts here in starter pack with VFX input, all it does is check if you click one on your keyboard to actually play the VFX. And then in modules, we got VFX module right here. And this is where you're actually going to play your track or VFX. All you need is these two scripts. Super simple. We got the services module and the check. Same thing here. services module. Add the track. Now, head back to the workspace right here. You're going to go back to replicated storage. Make a new folder called meshes right here. And then all the meshes that you animated or if you made more than I did, I used explosion, shockwave, and spyro. I'm going just put these inside here in meshes. You can see you can still emit them from outside. I'll get all of them at the same time. So, with this, you're going to make a new part where you want the actual VFX to spawn. I'll make it here. Just name it VFX spawn right here. Boom. Make it transparent. Be sure to anchor it. Can't collide. Can't touch. This is normal stuff right here. Mhm. Put it anywhere you want. I'll just be putting it next to spawn. Now, I delete the meshes I didn't use to just clean up a little. And then and now with all that set up, all you have to do is go to VFX module. And here's where you'll be calling your track and the play mesh function so your VFX can actually play. All right. Now,
>
> **[9:24](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=564s) Playing VFX**
>
> head back to the workspace and click on the mesh you're going to want to be uh scripting. So, for now, I choose the explosion right here. And then now, make sure to focus in on it. You can see it's right here. Explosion. We're going to hit export. And then inside the exported thing right here, this one right here is useless. The parent, it doesn't do anything. But what's super important is what's inside the child right here. It's going to be explosion track because it's the track of the explosion like the animation. So now all you're going to do, you can make a new folder if you want. You can just throw it inside replicated storage. But it's going to be folder. I'll be making a folder. There's going to be tracks, explosion track. Just move it over here. And then delete whatever this is. You don't need that right now. Now everything is properly set up. We got the tracks, we got the meshes, and we got module and the scripting. All super easy. All you're going to need to do is write one line of code and just change where your track is. So here the explosion track is in tracks. So replicated storage. Just do that. and then explosion track. Make sure to use require because it'll break if you don't. So, we got that. Now, with the track properly referenced, all you're going to do is go VFX help dot slay mesh. That's all you need. And then it's going to say what you need. So, first we need the track that's referenced on the top. The mesh you're going to be using, which is in replicated storage. So, RS do meshes and then explosion, which is the mesh I animated that one on. You can use any mesh that the animation will save. And then we got position, which is in right here. VFX spawn. Probably already made it. So, I'll do workspace dot VFX spawn dot position. And then we're going to go finally just the parent. Super easy. I just make it workspace. Now I'll be heading to workspace. Now you can hit play. It's loading up. And when you click one on your keyboard right here, you're going to see the mesh play. Super easy, super nice. Doesn't have no collision or nothing, but easiest way to play VFX meshes and easiest way to make them too. Seems insane. Now, you shouldn't have any problems as long as you reference everything correctly. You shouldn't be having to do any debugging at all. Just make sure you follow it and just make
>
> **[12:10](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=730s) MeshTrack**
>
> sure you're good. Now, with that one up, we still have the other ones to add. I won't be adding anymore. I'll just be replacing them. So, we're going to do the exact same thing. I'm going to go to Spiral instead. Export. We're going to go up here and inside the exported animation code, just change this to viral rat or whatever you name yours. I'm not good enough. Mhm. We go track VFX module and then inside tracks, just change it to spiral track. And then something cool. This is a different track, but it's using a different mesh. So when I click play right here, it's going to use a different track, but the same mesh. You can see right here, it does a spiral track where it comes out like that and then does the second key frame and then goes out. So, it's super flexible, super nice. You can do a bunch of stuff with this. You don't have to make a bajillion different tracks for a bunch of different V effects. You can just use the same one. So, it's pretty nice. Again, here, of course, it works vice versa. So you can do a different mesh and then use a spyro here. And then I'll use the explosion one. And then now instead spyro is going to be doing the explosion track right here. You see? Super simple. Super nice. Now, one last thing you can do if you really uh don't like using the plugin or want to stick with the traditional way, you can still you can go inside the actual track and change however you want. So, we're going to go here. All this isn't important. I don't use that. But right here, this is like the actual code that it exports. So, let's say explosion. You didn't want to use the plugin. You can just do this. Copy it. Paste it. Second key frame. You can change the size, color, everything. I just change it red. It's fine. 200. And just do that. And then we're going to go size. I just change it to like 500 or something. 290 300. Uh 5 seconds. And then if you go back to the module using track, using spiral, you go back, you click play, it's going to do that second key frame after check it. This didn't work. Didn't work. The transparency is set to one on the first key frame. So you couldn't see the second one. Just change that back to zero. Then go here and boom. Just like that. So you can change it from code, you can change it from anywhere. You can add a bunch of key frames. You can do it from the plugin. Bunch of options for this. But that's mostly everything about the plugin. Super nice. I really like this plugin. I still use it for all my meshes since I don't know how to make super complicated ones like mesh flip books. Like leave it as that. But this is pretty good right now. Mhm. Super easy alternative. You don't even have to script. just call it like this. But that's everything for this plugin. Of course, this plugin is
>
> **[15:34](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=934s) Examples**
>
> super awesome and I've been using it for a while and wanted to show it off since there not a lot of tutorials on mesh tweeting at all and they're usually super insanely simple and you don't even get to see what you're making. But hopefully this plug-in helps a lot or this tutorial helps a lot. Super versatile. You can use it in a bunch of ways. isn't just the absolute easiest to get your meshes tweening and playing. You can do a lot more with it if you're good or working on a game or something.
>
> **[16:04](https://www.youtube.com/watch?v=zRKn3Ry-npw&t=964s) Outro**
>
> Hopefully this video helped. I tried to make it as simple as possible so anyone could use it. I have more plugins and meshes now, more plugins to show, more tutorials to make. So hopefully you guys enjoyed. Hopefully this helped. And I'll see you guys next time. [Music]
