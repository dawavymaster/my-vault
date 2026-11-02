> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How To Animate Guns in Roblox - Moon Animator (2026)"
tags: [source/youtube, lesson/video, art-assets]
creator: "@NiskyRoblox"
channel: "Nisky"
platform: youtube
url: https://www.youtube.com/watch?v=lwigO9FDZkA
date: 2025-10-30
upload_date: 2025-10-30
created: 2026-10-24
duration: "5:59"
views: 25360
likes: 617
comments: 61
video_id: "lwigO9FDZkA"
transcript_source: "youtube auto-captions"
---

# How To Animate Guns in Roblox - Moon Animator (2026)

From [[@NiskyRoblox Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=lwigO9FDZkA) · 2025-10-30 · 5:59

**Stats (as reported by YouTube, captured 2026-10-24):** 25,360 views · 617 likes · 61 comments

## Summary

Rig a gun to an R6 arm and animate the slide and a muzzle-flash Beam in Moon Animator 2. Moon Animator 2 is a **third-party Studio plugin** (not made by Roblox); it was not installed or run for this note. The Glock model and beam come from the creator's description/community server and were not downloaded.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- Add a **Handle** part (Transparency **1**) inside the gun model.
- With the **Easy Weld** plugin, **Join in place** the Handle to each mesh, then to the Beam, then the gun's Handle to the arm. Tick **Animatable** for each part.
- In Moon Animator, add the Beam's **Width0** and **Width1** tracks (turn off its Transparency and Color tracks).
- **Slide:** key it, move it back a few frames later, paste the first key again.
- **Flash:** widths at **0**, then **2** (Width0) / **5** (Width1) for a frame, then back to 0.
- To hold between shots, set the easing to **None** on the hold keys.
- **Detaching the beam:** animate the Beam separately from the gun so it doesn't follow the slide; the cost is you must reposition it if the gun moves.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **Beam** has `Width0` and `Width1`; animating them is a valid flash technique. ✅
- Easy Weld is **third-party**. You can do the same with built-in **WeldConstraint** or a **Motor6D** (Motor6D is what makes a part animatable). ✅
- ⚠️ Free gun models from Discord or Toolbox may contain scripts; check them before use.

## Chapters

- [0:00](https://www.youtube.com/watch?v=lwigO9FDZkA&t=0s) Intro
- [0:10](https://www.youtube.com/watch?v=lwigO9FDZkA&t=10s) Free Rig
- [0:21](https://www.youtube.com/watch?v=lwigO9FDZkA&t=21s) Attaching Gun to Rig
- [1:37](https://www.youtube.com/watch?v=lwigO9FDZkA&t=97s) Moving to Moon Animator
- [2:06](https://www.youtube.com/watch?v=lwigO9FDZkA&t=126s) Animating the Shooting
- [4:22](https://www.youtube.com/watch?v=lwigO9FDZkA&t=262s) Cooking
- [4:35](https://www.youtube.com/watch?v=lwigO9FDZkA&t=275s) Detaching the Particle from the Gun
- [5:54](https://www.youtube.com/watch?v=lwigO9FDZkA&t=354s) Outro

## Keyframes

![[NiskyRoblox-lwigO9FDZkA-01.jpg|320]]
*[0:29](https://www.youtube.com/watch?v=lwigO9FDZkA&t=29s)*

![[NiskyRoblox-lwigO9FDZkA-02.jpg|320]]
*[2:14](https://www.youtube.com/watch?v=lwigO9FDZkA&t=134s)*

![[NiskyRoblox-lwigO9FDZkA-03.jpg|320]]
*[4:43](https://www.youtube.com/watch?v=lwigO9FDZkA&t=283s)*

![[NiskyRoblox-lwigO9FDZkA-04.jpg|320]]
*[5:56](https://www.youtube.com/watch?v=lwigO9FDZkA&t=356s)*

## Related notes

- Art - Rigging and Animation for Roblox
- Art - VFX and Particle Recipes
- Guide - Beam and Trail VFX
- [[YouTube - Kingkade3D - Model a Low-Poly Gun in Blender]]

Back to [[@NiskyRoblox Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Intro**
>
> [0:00] I'll teach you how to make something like this in under 10 minutes. I'll be using the subscribers avatar in today's video. If you want your avatar featured in the next video, leave a comment and subscribe. You'll find the model of this
>
> **[0:10] Free Rig**
>
> [0:10] Glock in the description. Also, if you join my Discord, you'll find a whole rig with this Glock already to go, so you can skip ahead completely for free. But, remember, if you want another gun, then you still need to watch this part. The
>
> **[0:21] Attaching Gun to Rig**
>
> [0:21] reason this model is so good is that all of the meshes are already connected and named. We're going to create a new part, and this is going to be the handle of the weapon. So, go ahead and resize it accordingly. Now, name it handle, turn the transparency to one, and put it inside the Glock 17 model. Now, go back to plugins, easy weld, select the handle, then select the trigger, go to parts, join in place. Now, once again, select the handle, select the slide, join in place, and do this with every single mesh here. Now that everything is welded, we're going to go ahead and position this gun into the hand of our rig. The way you want to position this is to have the arm cover the trigger fully. We still need a particle effect, and you have two options. So, either you're going to use this beam that I've made, or you're going to use this muzzle flash that I didn't make. You could also combine the two, but for this tutorial, we're going to be using this beam. So, what we're going to do is rotate this and position it at the barrel of the gun, basically at the muzzle. Now, once again, select the handle, hold down control, select the beam, easy weld, and join in place. You're going to find both
>
> [1:25] of these particle effects in the description, and you could also go ahead and use a casing. I'm also going to leave this in the description. To keep it simple, we're not going to be doing that, and it's time to actually put this into Moon Animator. So, now, move the
>
> **[1:37] Moving to Moon Animator**
>
> [1:37] Glock 17 into the rig, select which arm you want the gun to be in, hold down control, and select the handle, go into easy weld, and join in place. Also, make sure for every single part, animatable is checked. Now, once you add the whole rig into Moon Animator, as you can see, you have the entire gun here, and you can animate the trigger, you can animate the slide. Since the trigger is not visible, we're going to go ahead and select this eye and it's going to go ahead and turn off that part. So, we're not going to be able to see it here. Essentially, now you can start animating, but there's one thing that's
>
> **[2:06] Animating the Shooting**
>
> [2:07] missing and that's actually animating the beam itself. Right now, you can't really animate the beam. So, we're going to click on this plus icon and select the beam itself and go over here to width zero and width one. Turn both of these on and disable the transparency and color. And now, let's go over how to animate the shooting. So, every time you shoot a handgun that has a slide, the slide is going to slide back and forth. So, we're going to double click the slide. That's going to make a keyframe. Now, go a couple frames forward and move the slide back. Now, go forward again, copy the keyframe on the start and paste it. And as you can see, we have animated the slide. Now, we also need to animate the beam. For the beam, it's a little more complicated, but it's not hard, guys. I'm going to show you exactly how to do it. So, keyframe both of these. Let's move this to the start. Now, click on the beam, go into properties and change both the widths to zero. Now, go forward and keyframe this. And as you can see, we have a shooting animation. Now, it's not perfect because it lacks recoil and the timing is not the best. But, there's a problem with the beam because if you want to shoot again after this, and let's say you want to shoot
>
> [3:08] again at 40 frames, and you're going to paste these keyframes, it's not going to be like the slide. What's going to happen is after this stops, it's already going to be loading up the animation, which is not something we want. So, you're going to have to pause this by making a keyframe here again, selecting both these keyframes, press seven, go into ease, and select none. So, this basically pauses the animation. Now, go to where you want the next shot to be, go into beam once again, set the width zero to two, and set the width one to five. And now, make a keyframe for this. Actually, you could have just copied these two. I'm kind of dumb, but so, let's at least copy these two and paste them here. And as you can see, we have successfully animated another shot. And after this, just go one frame forward again and paste these two key frames and this is going to stop the animation. To make this more convenient for another shot then just move these key frames forward. Just move them like this and this is the whole animation and if you paste this, you can just keep shooting like this, you know, I can just paste this however many times. Yeah, it looks like it's shooting at least so it the
>
> [4:11] timing is completely off. It's not good. You're going to have to mess with the timing a lot on these but it is basically working. So it looks a little complicated but it's really not that complicated guys. Now let me go ahead
>
> **[4:22] Cooking**
>
> [4:23] and cook something up so you can see this in action. All right, so this is what I've made and
>
> **[4:35] Detaching the Particle from the Gun**
>
> [4:36] I kind of realized that the beam looks a little off because it's actually attached to the weapon. So if you pay close attention, the beam actually moves with the weapon which isn't that big of a problem. For example, over here it's just like a quick flash but there is a way to prevent this with a little bit of a downside. The only downside being is that it's going to be a little more annoying to animate because you're going to have to be moving the attachment points consistently or you're going to have to move the beam part because it's not going to be attached to the muzzle. If any of you know a better solution then let me know in the comments but I think this is the only solution that makes sense. Basically detaching the beam part from the weapon and animating it separately. In order to detach this, you have to delete the beam inside of the handle here. So now as you can see after the shot, it stays in the same position and no longer moves with the barrel. It no longer moves with the muzzle. Now obviously the main downside is if I actually copy these key frames and I go ahead and move the arm, you can see that it no longer follows the arm. Let's say I do something crazy and I move the arm like this and I want to
>
> [5:40] shoot up into the sky. What I'll have to do is add the beam part separately. Set a key frame where it ends and now move this part, and we're going to have to move it exactly in the direction. As you can see, this is a little bit annoying.
>
> **[5:54] Outro**
>
> [5:54] So, that's about it. If you've learned something from this video, like and subscribe, and I'll see you in the next one.
