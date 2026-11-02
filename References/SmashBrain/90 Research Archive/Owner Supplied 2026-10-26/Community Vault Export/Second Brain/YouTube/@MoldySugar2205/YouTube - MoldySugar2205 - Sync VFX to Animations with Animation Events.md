> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Sync VFX to Animations with Animation Events"
tags: [source/youtube, lesson/video, type/technique, guide, topic-vfx-particles, topic-animation, topic-scripting-luau, art-assets]
creator: "@MoldySugar2205"
platform: youtube
url: https://www.youtube.com/watch?v=VukcFn9PowA
video_id: "VukcFn9PowA"
original_title: "How to Sync VFX With Your Animations In Roblox Studio Without Moon Animator"
date: 2026-03-13
duration: "6:07"
views: 15893
likes: 595
comments: 37
chapters: 8
transcript_source: youtube manual subtitles (en)
reviewed: 2026-10-24
---

# Sync VFX to Animations with Animation Events

From [[@MoldySugar2205 Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=VukcFn9PowA) · 2026-03-13 · 6:07 · 15,893 views · 595 likes

> Reviewed 2026-10-24: about 7 months old (inside the 12-month window). Animation events and GetMarkerReachedSignal are unchanged, so it's still accurate apart from the caveats below.

## Summary

How to fire VFX at exact moments of an animation without Moon Animator: add named **animation events** (markers) in Studio's built-in Animation Editor, re-publish the animation, then in the effect script connect `AnimationTrack:GetMarkerReachedSignal("Impact")` and spawn the effect there. Two markers (Impact, Impact2) give two hits from one animation.

## Key steps and settings

1. **Setup:** folders in ReplicatedStorage for `VFX` and `Animations`, and a `Debri` folder in Workspace for spawned clones. A LocalScript in StarterCharacterScripts plays the effect on a key press. The video's particles carry an `EmitCount` attribute (their own convention, read by the emit helper).
2. **Rig:** insert an R6 dummy (a character-insert plugin) and open it in Avatar → **Animation Editor**.
3. **Get the animation into the editor:** ⋯ → Import → From Roblox (or from file). If it won't load, the creator converts the asset ID into a KeyframeSequence with an animation-converter plugin and saves that.
4. **Add events:** in the Animation Editor, gear icon → **Show Animation Events**. Scrub to the impact frame and click the add-event marker, then **Add Event** and name it (e.g. `Impact`). The name must match the script exactly. Repeat for `Impact2`.
5. **Publish again:** ⋯ → Publish to Roblox, copy the new animation ID and update the Animation object; the old ID has no markers.
6. **Script:** load the animation on the Animator (`humanoid.Animator:LoadAnimation(anim)`) and `:Play()` it. Then `track:GetMarkerReachedSignal("Impact"):Connect(function() ... end)` clones the effect from ReplicatedStorage, sets its CFrame to the HumanoidRootPart, parents it to the debris folder and emits.
7. If the animation doesn't play, check the rig type matches (Game Settings → Avatar → R6 for an R6 animation).

## Caveats and checks

- Animations only play if they're owned by the experience owner (you or your group). Only re-upload or convert animations you made or have permission to use; this video uses an animation made by another creator.
- Clones parented to the debris folder are never removed in the video. Add `Debris:AddItem(fx, lifetime)` or `fx:Destroy()` after the emit.
- Effects spawned from a LocalScript are visible only to that player. For combat, fire a RemoteEvent and let the server (or every client) play the effect.
- The Animation Editor UI has been updated over time, so the event button positions may differ slightly; the concept (named markers + GetMarkerReachedSignal) is the same.
- Any Creator Store model or plugin that ships scripts (tutorial packs, the Emitter2D client, exported tracks) should be opened and read before you publish; check for `require()` of unknown asset IDs and hidden scripts.

## Keyframes

![[moldysugar2205-VukcFn9PowA-01_00002s_intro.jpg|360]]
[0:02](https://www.youtube.com/watch?v=VukcFn9PowA&t=2s)

![[moldysugar2205-VukcFn9PowA-04_00083s_animations.jpg|360]]
[1:23](https://www.youtube.com/watch?v=VukcFn9PowA&t=83s)

![[moldysugar2205-VukcFn9PowA-05_00159s_event.jpg|360]]
[2:39](https://www.youtube.com/watch?v=VukcFn9PowA&t=159s)

![[moldysugar2205-VukcFn9PowA-06_00246s_vfx-timing.jpg|360]]
[4:06](https://www.youtube.com/watch?v=VukcFn9PowA&t=246s)

![[moldysugar2205-VukcFn9PowA-07_00317s_showcase.jpg|360]]
[5:17](https://www.youtube.com/watch?v=VukcFn9PowA&t=317s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=VukcFn9PowA&t=0s) Intro
- [0:08](https://www.youtube.com/watch?v=VukcFn9PowA&t=8s) [creator]'s Tutorial
- [0:20](https://www.youtube.com/watch?v=VukcFn9PowA&t=20s) Setup
- [1:15](https://www.youtube.com/watch?v=VukcFn9PowA&t=75s) Animations
- [2:31](https://www.youtube.com/watch?v=VukcFn9PowA&t=151s) Event
- [3:58](https://www.youtube.com/watch?v=VukcFn9PowA&t=238s) VFX Timing
- [5:09](https://www.youtube.com/watch?v=VukcFn9PowA&t=309s) Showcase
- [5:48](https://www.youtube.com/watch?v=VukcFn9PowA&t=348s) Outro

## Related

- Channel: [[@MoldySugar2205 Profile]]
- [[YouTube - MoldySugar2205 - 2D Particle VFX for UI with Emitter2D]]
- [[YouTube - MoldySugar2205 - Simple Explosion VFX with ParticleEmitters]]
- [[YouTube - MoldySugar2205 - Tween Mesh VFX with JV Mesh Player]]

**In the vault:**

- Skill - VFX and Particles
- Skill - Animation
- f_animation_editor_publish
- e_animation_editor_curves_ik
- i_scripting_animations_defaults
- a_combat_animation_juice
- c_hit_impact_vfx
- TikTok - flayodev - Animate with an IK Rig Plugin and Moon Animator
- Guide - RemoteEvent Security and Server Validation

> [!note]- Transcript
> _Three of the four videos have creator-written subtitles (so spelling is the creator's own); the mesh-tween video uses YouTube auto-captions ("tweeting" = tweening, "spyro"/"viral" = Spiral, "BFX" = VFX, "slay mesh" = PlayMesh). Links are removed and other creators' names are replaced._
>
> **[0:00](https://www.youtube.com/watch?v=VukcFn9PowA&t=0s) Intro**
>
> Hey everyone Ill be showing how to sync vfx with animations using Animation Events In Roblox Studio
>
> **[0:08](https://www.youtube.com/watch?v=VukcFn9PowA&t=8s) [creator]'s Tutorial**
>
> Im sure most of you have seen [creator]'s video on this with Moon animator and they touch on how to use animation events at the end but they don't go too in depth on how to do it without moon animator.
>
> **[0:20](https://www.youtube.com/watch?v=VukcFn9PowA&t=20s) Setup**
>
> To show how to do it, ill be using this vfx that I made from my simple explosion tutorial and this animation [animator] made a while back, ill also be using the same scripts from my tutorial on how to script vfx so check that out if you want in the description but its still pretty simple. First ungroup the pack i made if your using it. Make 3 folders, being VFX, Animations, and Debri. Put the vfx and anims in their folders and leave debri in the workspace. Now this local script i have from the scripting tutorial that plays the vfx in replicated storage at either yourself or the dummy and put it in StarterCharacterScripts. Now hit play and youll see the vfx play at your character. With that all done all we gotta to is time it with the animation at a certain point or marker that you choose in it. also if no vfx plays make sure your particles have an emit count attribute like 1.
>
> **[1:15](https://www.youtube.com/watch?v=VukcFn9PowA&t=75s) Animations**
>
> First add an R6 humanoid with a character inserter, I use this Character Insert plugin which you can find in the description and ill call it AnimDummy. Click on the dummy and head to the avatar Tab. Now click on the Animation Tab. Now to put this animation on this dummy click on the animation in replicated storage, right click, click on save and export, and click Save To Roblox. Now in here name it whatever and choose animation for asset category and click Save. Now hit close and back in the animation editor click the 3 dots, click import, and click import from file. Now choose your animation. If it didn't work instantly we'll have to use an animation spoofer, the one im using is in the description. simply all you do is copy the animation id, open up animation spoofer V3, paste it, and click convert and a keyframe sequence will show up. Now do the same thing, click on the sequence change the name to whatever and hit save. now close the spoofer, click the dummy, and go back to the animation tab. Now again 3 dots, import, import from roblox and choose the sequence or whatever you chose, and youll see the animation here.
>
> **[2:31](https://www.youtube.com/watch?v=VukcFn9PowA&t=151s) Event**
>
> Of course here you can play the animations, rewind, all that stuff but to actually add timings click on the little settings icon at the top right of the animation editor and click show animation events, a little space will open up for your markers. Here you can go frame by frame and choose where to add the markers, so ill go right on the impact of the animation, once you have the position of the blue line click the small marker with a plus button and a screen will popup. Then you can hit add event and name the event, Please make sure to remember what you named the event as its super important when references it, so ill name mine Impact and click save, and theres the event marker so when the animation reaches this the VFX will play. Now ill do the same thing for Impact 2, find the spot, click the event marker button, add event, name it something slightly different and click save. there we have 2 animation markers now that match where we want the vfx to play. Finally, click the 3 dots, then click publish to roblox to save it, name it whatever and before clicking close copy the animation ID and just replace the animation id in animations because we just added the event markers so it'll work great.
>
> **[3:58](https://www.youtube.com/watch?v=VukcFn9PowA&t=238s) VFX Timing**
>
> With our animations and everything setup we can go into the effect script and get the animations playing. Ill just add this, all it does is load the animation onto you and plays it so if i go back youll see the animation play along the vfx BUT not be timed correctly, if it doesn't work click on the settings in the avatar tab and force R6 only or whatever the animation you made is on and click save changes and you should see the animation play. Now to time it all were going to use is the getmarkerrached signal function right here, so when the animation reaches that event marker that you added the vfx will play on that point. change the green part to whatever to put the name as so mine was Impact and ill put everything i want to happen on this marker so all the vfx stuff. Hit play and when you click Q youll see the vfx timed properly with the animation. We did make a second impact so just go back to the script,
>
> **[5:09](https://www.youtube.com/watch?v=VukcFn9PowA&t=309s) Showcase**
>
> copy the other impact and change the string to the second one, mine being Impact2. Now when you go back in youll see the animation and vfx nice and timed together properly with both event markers. Thats basically the whole tutorial and I'm hoping it helped you out, If you enjoyed and want to see more make sure to like and subscribe and I'll see you all next time.
>
> **[5:48](https://www.youtube.com/watch?v=VukcFn9PowA&t=348s) Outro**
>
> _(no speech)_
