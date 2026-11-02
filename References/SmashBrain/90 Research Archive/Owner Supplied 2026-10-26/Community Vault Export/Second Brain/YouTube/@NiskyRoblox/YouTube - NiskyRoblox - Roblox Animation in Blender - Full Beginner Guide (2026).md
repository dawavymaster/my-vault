> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Roblox Animation in Blender: Full Beginner Guide [2026]"
tags: [source/youtube, lesson/video, art-assets]
creator: "@NiskyRoblox"
channel: "Nisky"
platform: youtube
url: https://www.youtube.com/watch?v=eg6COxaPCyo
date: 2025-11-18
upload_date: 2025-11-18
created: 2026-10-24
duration: "7:45"
views: 499031
likes: 11698
comments: 973
video_id: "eg6COxaPCyo"
transcript_source: "youtube auto-captions"
---

# Roblox Animation in Blender: Full Beginner Guide [2026]

From [[@NiskyRoblox Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=eg6COxaPCyo) · 2025-11-18 · 7:45

**Stats (as reported by YouTube, captured 2026-10-24):** 499,031 views · 11,698 likes · 973 comments

## Summary

The shorter first version of Nisky's Blender route: load an R6 IK rig, pose in Pose Mode, refine curves in the Graph Editor, add Cycles/Noise modifiers, then export and import into Studio with a plugin. Superseded by his longer 2026-07 guides (linked below). The rig and add-ons come from his Google Drive and were **not downloaded or installed**.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- Install the rig's add-ons (Lazy Viewport, RBX Animations importer/exporter) **from disk** in Blender Preferences. ⚠️ These are third-party Python add-ons.
- **Pose Mode:** **R** rotate, **G** move; use the Tweak select tool.
- Dope Sheet: set the **End frame to 120** (he calls it 2 s; see below).
- **Graph Editor:** **Shift+F6**; select keys → **V → Automatic** handles for smoother curves.
- Add in-betweens, sway and overshoot.
- **N panel → Modifiers:** **Cycles** to loop a curve, **Noise** for subtle randomness.
- Use **Save As** for new animations so you don't overwrite the rig file.
- **Export:** RBX Animations → export to clipboard → Studio plugin *Blender Animations Ultimate Edition* → import from clipboard → upload; optionally open it in Moon Animator.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **F-Curve modifiers:** Cycles and Noise exist (Sidebar → Modifiers). Cycles must be **first** in the stack and can't be combined with Smooth (Gaussian). ✅ (docs.blender.org)
- ⚠️ **Frames to seconds depends on the scene frame rate.** 120 frames = 2 s only at 60 fps; at Blender's default 24 fps it's 5 s. His later guide sets the rig to **24 fps**.
- **Built-in alternative:** Studio's Animation Editor can import an FBX animation (**⋯ → Import → From FBX Animation**) and publish it, so the third-party plugin is optional. ✅
- ⚠️ Third-party add-ons and plugins (Lazy Viewport, RBX Animations, Blender Animations Ultimate Edition) were not vetted.

## Chapters

- [0:00](https://www.youtube.com/watch?v=eg6COxaPCyo&t=0s) Setting up the project
- [0:14](https://www.youtube.com/watch?v=eg6COxaPCyo&t=14s) Installing Blender add-ons
- [0:51](https://www.youtube.com/watch?v=eg6COxaPCyo&t=51s) Basic animation controls
- [1:54](https://www.youtube.com/watch?v=eg6COxaPCyo&t=114s) Using the graph editor
- [3:18](https://www.youtube.com/watch?v=eg6COxaPCyo&t=198s) Smoothing and refining
- [5:51](https://www.youtube.com/watch?v=eg6COxaPCyo&t=351s) Saving your animation
- [6:17](https://www.youtube.com/watch?v=eg6COxaPCyo&t=377s) Exporting to Roblox Studio

## Keyframes

![[NiskyRoblox-eg6COxaPCyo-01.jpg|320]]
*[0:59](https://www.youtube.com/watch?v=eg6COxaPCyo&t=59s)*

![[NiskyRoblox-eg6COxaPCyo-02.jpg|320]]
*[2:02](https://www.youtube.com/watch?v=eg6COxaPCyo&t=122s)*

![[NiskyRoblox-eg6COxaPCyo-03.jpg|320]]
*[3:26](https://www.youtube.com/watch?v=eg6COxaPCyo&t=206s)*

![[NiskyRoblox-eg6COxaPCyo-04.jpg|320]]
*[6:25](https://www.youtube.com/watch?v=eg6COxaPCyo&t=385s)*

## Related notes

- Art - Blender to Roblox Export Workflow
- Art - Rigging and Animation for Roblox
- Skill - Animation
- [[YouTube - NiskyRoblox - How To Become a Roblox Animator with Blender (2026)]]
- Video - Nisky Roblox Animation in Blender (Advanced 2026)

Back to [[@NiskyRoblox Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Setting up the project**
>
> [0:00] But if I told you making a Roblox animations in Blender is easy. Crazy, right? First, you'll need Blender and a Roblox Studio, obviously. Open the Google Drive link in the description and as you can see there's two folders here. So, click on Blender tutorial files over here and select download. Once you
>
> **[0:14] Installing Blender add-ons**
>
> [0:14] downloaded and extracted this, go to R6 IK rig, open up R6 IK. Now you're in Blender, but before you do anything, go into edit preferences. From here, go to add-ons, select this drop-down arrow, select install from disk. Now locate the folder important Blender add-ons and first get the lazy viewport install from disk and then do the RBX animation importer install from disk. The animation importer is to import your animations from Blender into Roblox Studio and the lazy viewport is kind of a quality of life thing. It just helps you rotate and move stuff around much easier. I'll make my interface a little bit larger so you guys can see everything. You should already be in
>
> **[0:51] Basic animation controls**
>
> [0:51] pose mode. If you're not and you're in object mode, then you need to click on the rig and go into pose mode over here. Now this toolbar is very important. You're mainly going to be using rotate, which we press R for, move, which you press G for, and select. You can see this is select box, so I have to left click and hold my mouse down and select tweak. Now once we've selected tweak, we can now move the this stuff around, right? So, you can move the torso around. As you can see, the whole rig moves with the torso. Down here you have what's called a dope sheet. Think of this as basically a timeline where you're going to be able to see all your keyframes. So, if I were to move this around, as you can see, it's going to make a new keyframe for the right upper arm. As you can see, the timeline ends on 40 frames. If you want to extend the animation, you want to make a longer animation, then you go ahead and go over here to end and you can select the 120, for example, and that's going to be 2 seconds long, I'm pretty sure. Basically, 120 frames long. Now let's make a super quick animation so I can show you the graph editor. All right, this is a super simple animation and it looks pretty bad, right? It doesn't look that smooth. So,
>
> **[1:54] Using the graph editor**
>
> [1:54] there's two steps to making an animation smoother. The first step is using the graph editor. Now, the graph editor might be a little complicated, but I'll try to explain it to you in as simple terms as I can, okay? So, on the left side, you might have already noticed there's something here, and that something is called the graph editor. If you want to know how to go into the graph editor, then you basically click on this or this icon, and you go into graph editor, or or press shift F6. But, your graph editor should be over here already. Now, when I click on the right arm, as you can see, a bunch of stuff pops up, and this might seem pretty crazy, you know? Like, you you might be like, "What the hell is going on here?" As you can see down here, are some flat curves, and here are some pretty steep curves. This is the movement of the arm. As you can see, the arm is moving quite a lot in the X direction, and that's why the X rotation curve is pretty steep, right? You see over here, the Y X Z. The arm is not moving in the Y axis whatsoever. So, the Y curve is completely flat, right? There's no movement. So, we don't care about that curve. The ones we care about are the
>
> [2:57] ones with the movement. So, this blue one, this blue one, and the red one. Now, before we go ahead and mess with this, I'm going to select all of these keyframes in here. I'm going to select V, and select automatic. Now, this applies easing to the animation, which is going to make it slightly smoother, but it's not completely smooth, right? I'm going to sidetrack a little from the graph editor, but we'll come back to this straight after, okay? The second
>
> **[3:18] Smoothing and refining**
>
> [3:19] step to making an animation smoother is adding in between movements, right? So, let's say this is the full movement I'm trying to do. So, I'm going to have some sort of an in between here. Let's say I'm going to rotate this arm a little bit more to to the side here on the Y axis. I'm going to go ahead and rotate this one over here like this, maybe. Bring it up a little bit. Maybe I can even bring it a little outward. I can maybe move the leg a little bit. And this is a little bit over exaggerated with the leg, but as you can see, it kind of looks already smoother. When When take it when you take a look at the arms, it definitely looks a little smoother. We're going to select these, press the V, automatic, and now this looks a lot more smoother, right? But if you want to take it a step forward, then let's select the right arm for example again. And now as you can see, the Y curve is not flat anymore because there's movement in the Y axis, right? I really hope you can understand what I'm saying here. So now select this keyframe for example, and if I start moving this around, as you can see, the arm is moving around a little bit. And if I go ahead and play this, it already looks so
>
> [4:21] much better even though I did like the most random movement, right? You can mess with this as much as you want, and there really doesn't exist the right way to do this, right? There's just so many ways you can kind of make this movement better. But one thing you're going to see in a lot of animations is that they have this sort of sway, right? Where the arm won't fully stop, and it will kind of extend and go back. As you can see over here, it's very subtle. And if I were to do it over here as well, as you can see, I'm going to bring up the curve so the curve can come down again, then you're going to see that over here, too. It's a little bit over exaggerated so you can see it. I mean, I could just like go crazy on this and just completely over exaggerate it to the point where you're really going to see that it does move up and then it goes down, right? There's that added sway. And you can do this with every single keyframe. Like I said, guys, there's no right way to do this. It's just a lot of experimenting, and the best part is that you can just like move around here, and you can see what movement what it does, basically. You can see the changes are in the real every Bro, you can basically see the changes in the real time. I
>
> [5:24] pulled up the graph editor here so you can see this a little better. So let's select this curve for example, and you can see the panel here. If you don't see it, then press N and go into modifiers. You can add a bunch of modifiers like cycles that will basically loop the movement that you're doing, as you can see. Then you can also add noise so you can kind of randomize the action here. As you can see, it's kind of shaking. Most of the time you won't really use those, but it's cool to know that you can do it, you know what I mean?
>
> **[5:51] Saving your animation**
>
> [5:51] Important tip, when you want to save your animation, don't click on file and save. Instead, click on save as because if you click save, then it's going to overwrite the original file, and that is something you may not want to do because you want to come back to this and just make another animation. It's not going to have the previous animation already in it. So, what I recommend doing is just save as and name it as whatever you want. And once you're done and you want to export this, go into your Roblox animations and select export animation.
>
> **[6:17] Exporting to Roblox Studio**
>
> [6:18] Now, open up Roblox Studio, go into the toolbox, select plugins, and type in Blender Animation, and I might also link this in the description if you want to do that instead. But, over here, Blender Animations Ultimate Edition, you want to install this, go into plugins, open this. Now, you also need a plugin to load a character, for which you can use a load character light, or you can use the character inserter from Moon Animator, which is something that I'll use, so I'll just insert my character here. Click on my character and for animation from clipboard, and paste whatever you copied, and the animation is here. I recommend trimming it. As you can see, mine is 101 frames long, but it obviously doesn't need to be. It doesn't matter as much, but it's just good to trim it inside of Blender. Now, scroll down, go into upload animation to Roblox. Now, title the animation. You can put a description in if you want. Save it. And this step is only if you have Moon Animator. This is kind of good if you have Moon Animator because yeah, it's just good. So, you close out from Blender Animations, select your rig, new rig animation, file, import Roblox, and select the animation that you just made.
>
> [7:23] And as you can see, I have imported my animation into Moon Animator. As you can see, it's just like way too long because I I didn't trim it, so go ahead and trim it, you know, don't make it so long. I probably didn't go over everything, so if you have any questions, go ahead and comment them below, or you can also join my Discord server, and there should be some people to help you out there, or me. If this helped you out, subscribe and thanks for watching.
