> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Roblox ANIMATION Guide #1 - Moon Animator (2026)"
tags: [source/youtube, lesson/video, art-assets]
creator: "@NiskyRoblox"
channel: "Nisky"
platform: youtube
url: https://www.youtube.com/watch?v=267aFypaeWU
date: 2025-10-28
upload_date: 2025-10-28
created: 2026-10-24
duration: "12:07"
views: 272978
likes: 6585
comments: 489
video_id: "267aFypaeWU"
transcript_source: "youtube auto-captions"
---

# Roblox ANIMATION Guide #1 - Moon Animator (2026)

From [[@NiskyRoblox Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=267aFypaeWU) · 2025-10-28 · 12:07

**Stats (as reported by YouTube, captured 2026-10-24):** 272,978 views · 6,585 likes · 489 comments

## Summary

A beginner course in Moon Animator 2: insert an R6 rig, learn the keybinds, animate a run cycle with onion skin and anticipation, record it with OBS, add a camera, smooth keys, export to Roblox and paste the animation onto other rigs. Moon Animator 2 is a **third-party Studio plugin** (not made by Roblox); it was not installed or run for this note. The avatar used is a viewer's; no username appears in the notes.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- **Rig:** Character Inserter → **R6** (easiest). Add the rig to a new Moon Animator file.
- **Keys:** **R** toggles move/rotate; **Shift+Y** resets a selected part; double-click the rig to key every part.
- **Timeline (… menu):** length defaults to **5 s**; FPS defaults to **60**. Use **24** for a choppier, stylized feel.
- **Run cycle:** animate the **torso first**, then limbs; copy the keys, **Ctrl+R** to mirror, paste **30 frames** later for the other side.
- **Onion skin:** **B**.
- **Why it looks goofy:** exaggerate poses and add **anticipation** (a small move the opposite way before the main action).
- **Recording:** OBS window capture + Studio's Device Emulator at **1080p actual resolution**; **Ctrl+H** hides the plugin.
- **Camera:** add a camera track; open its properties with **7** to set FOV (max **120**; he uses **50–80**).
- **Smoothing:** select a middle key, **M**, then easing style/direction via **7**.
- **Export:** File → **Export rigs** (saved under AnimSaves) → right-click → **Save to Roblox** → copy the ID.
- **Reuse on another rig:** File → Import the animation onto the new rig, then paste the keyframes.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **FOV:** `Camera.FieldOfView` is clamped to **1–120°** (default 70). ✅
- **Frame rate:** Roblox's built-in Animation Editor works at **30 fps** by default (0:15 = half a second); Moon Animator's 60 fps is its own setting. ✅
- **Publishing:** a saved KeyframeSequence lives in ServerStorage; you need to **publish** it to get an asset ID. If it replaces a default animation (run, jump), name the final key **End**. ✅
- **Priority:** set the right `AnimationPriority` (Idle < Movement < Action < Action2–4; Core is reserved) so a run doesn't fight the default animations. ✅

## Chapters

- [0:00](https://www.youtube.com/watch?v=267aFypaeWU&t=0s) Intro
- [0:15](https://www.youtube.com/watch?v=267aFypaeWU&t=15s) Importing Rigs
- [0:50](https://www.youtube.com/watch?v=267aFypaeWU&t=50s) Essential Keybinds
- [1:19](https://www.youtube.com/watch?v=267aFypaeWU&t=79s) The Basics Explanation
- [2:03](https://www.youtube.com/watch?v=267aFypaeWU&t=123s) Your First Animation
- [2:56](https://www.youtube.com/watch?v=267aFypaeWU&t=176s) Onion Skin
- [4:05](https://www.youtube.com/watch?v=267aFypaeWU&t=245s) Why Your Animations Look Goofy
- [4:37](https://www.youtube.com/watch?v=267aFypaeWU&t=277s) Motion Anticipation
- [5:44](https://www.youtube.com/watch?v=267aFypaeWU&t=344s) How To Record Animations
- [6:33](https://www.youtube.com/watch?v=267aFypaeWU&t=393s) Adding a Camera
- [7:42](https://www.youtube.com/watch?v=267aFypaeWU&t=462s) Smooth Keyframes
- [9:24](https://www.youtube.com/watch?v=267aFypaeWU&t=564s) Exporting Animations
- [10:24](https://www.youtube.com/watch?v=267aFypaeWU&t=624s) (community server plug, skipped)
- [10:36](https://www.youtube.com/watch?v=267aFypaeWU&t=636s) Pasting Animations onto other Rigs
- [11:54](https://www.youtube.com/watch?v=267aFypaeWU&t=714s) Outro

## Keyframes

![[NiskyRoblox-267aFypaeWU-01.jpg|320]]
*[1:27](https://www.youtube.com/watch?v=267aFypaeWU&t=87s)*

![[NiskyRoblox-267aFypaeWU-02.jpg|320]]
*[3:04](https://www.youtube.com/watch?v=267aFypaeWU&t=184s)*

![[NiskyRoblox-267aFypaeWU-03.jpg|320]]
*[6:41](https://www.youtube.com/watch?v=267aFypaeWU&t=401s)*

![[NiskyRoblox-267aFypaeWU-04.jpg|320]]
*[7:50](https://www.youtube.com/watch?v=267aFypaeWU&t=470s)*

![[NiskyRoblox-267aFypaeWU-05.jpg|320]]
*[10:44](https://www.youtube.com/watch?v=267aFypaeWU&t=644s)*

## Related notes

- Art - Rigging and Animation for Roblox
- Skill - Animation
- TikTok - flayodev - Animate with an IK Rig Plugin and Moon Animator
- [[YouTube - DatBoiEle - How to Animate in ROBLOX the RIGHT way (NEW) (Tutorial)]]

Back to [[@NiskyRoblox Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Intro**
>
> [0:00] Do you want to RF arm with your animations and make thousands of Robux for commissions? Well, then take a seat because I learned Roblox animation in 1 week and I'll teach you exactly how I did it. You will need Moon Animator and no, it's not cheap, but it's worth it if you're actually serious about animating. Once you're in the Roblox Studio with
>
> **[0:15] Importing Rigs**
>
> [0:16] Moon Animator installed, it's time to insert our first rig. So, head into plugins, character inserter right next to Moon Animator. We'll select R6 because it's the easiest and the best. If you don't want to use your avatar for whatever reason, you can also use a preset over here. Under my previous video, somebody asked me if I can animate his avatar. So, I'm going to go ahead and paste his name in here and we're going to be using his avatar for this video. If you want your avatar featured in the next video, leave a comment below with your name. And now finally, we're going to add the rig into Moon Animator. So, go ahead and select the rig and go over here and boom, just new rig animation. Now, I'm not going to
>
> **[0:50] Essential Keybinds**
>
> [0:50] overload you with information or keybinds, but there's a few that are very important. First of all, when you select a body part and press R, you go ahead and cycle through the move and the rotation or the position and rotation, basically. So, if I want to rotate this arm, I go ahead and rotate it, then I want to move it, I go ahead and press R again, boom. Then if I want to undo my changes, I press shift and Y and as you can see, that's going to restore it to the original position. Obviously, I pressed it multiple times, you can just undo one action if you want to. Now, let's go over the complete basics. So,
>
> **[1:19] The Basics Explanation**
>
> [1:20] this is your timeline. When you click on these three dots, you can go ahead and change the timeline size, which is going to be the length of your animation. The default is 5 seconds, you can also name your animation and change the FPS. The default is 60, but if you want your animation to look a little more choppy, you can set this to 24 and it's also going to look pretty good. So, you can go ahead and test that out. An animator's best friend is a keyframe. You can either make keyframes by rotating or moving a specific part, as you can see, or you can also double click a part if you want to do a keyframe of this position. So, let's say I would want to do a keyframe of this animation as it is right now. I'm going to double click the rig and as you can see it makes a keyframe for every single body part. Now let's build a little bit
>
> **[2:03] Your First Animation**
>
> [2:04] of muscle memory. So we're going to make our first animation and the first animation is going to be very simple. It's going to be a run animation and it's not going to be complicated at all. You don't got to worry guys. Just literally do a running animation. It's going to be really easy. Everybody knows what running looks like. We do um this one and then we go for example 30 frames forward. to go ahead and select all of these keyframes, press control C, and then press control R, and now press control V to paste these keyframes that we copied. As you can see, we got our run animation. So if we press this button, it's going to loop. Obviously, it's not good, but it's our first animation and you're building muscle memory by actually moving these parts around. So don't be afraid to experiment guys. That's how I learned so fast, okay? You just have to animate, try things out, fail, okay? You're never going to succeed if you don't fail. Now
>
> **[2:56] Onion Skin**
>
> [2:56] let's talk about onion skin. I personally don't use this as much, but when you press B, the sort of red outline is going to appear and this basically helps you know where your movements were. Let's say I did a really weird jump animation. So hold on, let me go ahead and set this up. Also also another thing guys, always animate the torso first. I kind of did a beginner mistake there. So there's like a really goofy Superman kind of position here. And if I press B again and again, it's going to go ahead and apply the onion skin to this. And now when I move this, I'll know that this position is where it was before. And I can kind of mimic or better get like the arch, you know, if you're Let's say you're like making a jump animation, the onion skin can be pretty good because you see how far up or down you have to move your character. One thing I didn't mention, you can obviously zoom in with the scroll wheel and you can also when you hold down the scroll wheel, when you press the scroll wheel and hold it down and move your mouse, yeah, as you can see, you can kind of pan over the the timeline, which
>
> [4:00] is a really, really useful keybind. I mean, it's not really a key, but you you get what I mean. Now, let's get a little
>
> **[4:05] Why Your Animations Look Goofy**
>
> [4:05] technical of why your animations look goofy. The way to make your animations actually look good is mimic real-life movements. For example, when you're throwing something in real life, you don't just move your arm like this. Your body moves with your arm. So, you have to animate the whole body, not just the arm. And the secret sauce that makes these animations look so good is to over-exaggerate that motion. As you can see in the sidekick animation I did at the intro, the motion is really over-exaggerated, and it could even be more. All right, so I've made this super
>
> **[4:37] Motion Anticipation**
>
> [4:37] simple punch animation, as you can see. It doesn't look perfect. It doesn't need to be, okay? This is just so I can show you what I mean by making animations that don't look goofy. So, there's one thing you're going to notice when you go ahead and scroll through these keyframes, and it's that the punch doesn't just start, you know? I don't go from being stationary to already punching. There's some kind of an anticipation of the movement. As you can see, the parts are moving back, my hand is moving back, basically the whole torso with uh with the leg is kind of moving sideways or to the back. And then, as the motion of the punch is starting to happen, the arm doesn't go forward as you would expect it to go, cuz obviously, there is that sort of anticipation. You kind of charge back that arm, and this gives it a very, very distinct feel as opposed to if you were just, you know, unload that the the arm without no anticipation or without no backwards movement. And that makes it look so much better. So, I hope this
>
> [5:40] made sense, and you kind of understand what I mean from that explanation. So, now let's talk about how to record and
>
> **[5:44] How To Record Animations**
>
> [5:45] actually export these animations. To record, you're going to need OBS. As you can see, this is OBS and basically you're going to need to set up a window capture. I can't show this to you right now, but you'll basically have to resize it so it fits this frame, okay? You're probably going to have explorer over here, so we're just going to close that out. You're going to have probably toolbox over here, so we're just going to close that out. If it still doesn't look like this, you also go to test and over here you're going to add tools and you're going to add device emulator. As you can see, I already have it here and you're going to go ahead and select the HD 1080 and you're going to go ahead and set it to actual resolution. Then to hide Moon Animator, you press control H and now I can press space bar and it will just play the animation. Now, if
>
> **[6:33] Adding a Camera**
>
> [6:33] you want camera movement, you're going to go ahead and go over here to camera, add, and there's a couple things you can set or basically one main thing and that is field of view. So, go ahead and double click this and you have a keyframe over here and you're going to go ahead and press seven. And here you'll find a number and this is the FOV of the camera, which basically means a lens. So, if I put in 50, this is 50 FOV or 50 mm camera lens. Think of this kind of like zoom, but the smaller the number, the closer it's going to be. The limit is 120. This is a very wide shot. You probably wouldn't use this in many occasions, but around 80 to 50 is what I usually use the most. I'll say I probably use 50 the most. If you want to zoom out, you can also keyframe this and then change this value to whatever you want and as you can see, that zooms out the camera. So, let's make it a long zoom out. Let's put it to 180 frames and let's double click the C frame and this made a keyframe of what I'm currently seeing. So, I'm going to go forward 60 frames and I'm going to move the camera over here and I'm going to go ahead and
>
> [7:35] double click again and this is going to make another keyframe. And as you can see, this is the camera movement. Now, let's make another keyframe here and
>
> **[7:42] Smooth Keyframes**
>
> [7:43] I'll show you another very cool thing. When you press M on this keyframe in the middle, it's going to smoothen out the movement. So, this is what it looks without it, and this is what it looks with it. The difference is pretty small, but if you look close enough, it really is smoother. Now, some of you that know a little bit more about Moon Animator might be thinking why I didn't mention the easing. So, when you press seven on a keyframe, there's a bunch of easing styles. Now, in my opinion, this is pretty complicated, and I might actually put this into a different tutorial. But, to very quickly and simply explain what they do, I'm actually going to go ahead and turn the head of of this character here, and I'm going to select this last keyframe, press seven. The default is linear, which means it's a linear motion. So, it doesn't change its speed. It's basically the same speed. It starts off at the same speed and finishes at the same speed. Now, these, however, have different curves, as you can see. Where the curve is really low, this is where the slow part is. And as you can see, at the end it gets super steep, so it's going to speed up very, very lot.
>
> [8:48] It's going to speed up like crazy at the end. So, let me go ahead and play this so you can see what I'm talking about. Okay, it wasn't working because you have to select both the keyframes. So, you can see the head starts turning very slowly, and then boom, just speeds up at the end. And the direction here flips it. So, if I went to go out, then this is going to be flipped. It's going to start off really, really fast and going to slow down at the end, as you can see. Now, you can experiment with these and find out what works for you. Honestly, me personally, I don't use this as much. I very rarely use this. But, as I said, I probably will go over this in a separate video. Now, exporting the
>
> **[9:24] Exporting Animations**
>
> [9:24] animation. Let's say you're sending the animation to somebody, you're sending it to a friend, you're sending it to a developer who needs it for their game, whatever the case may be. For this, we're going to go to window and enable explorer again. We're going to go to file. First of all, save this and then go to explore rigs. What this will do, it will make an anim saves model inside of the rig. And inside here, this is a keyframe object or I think it is. I I don't know. You're basically going to right click this and go ahead and go to save {slash} export and save to Roblox. You're going to title it. You can go ahead and put a description in. It don't matter. And once it's saved, it's going to give you this ID which you can copy by clicking this icon. And it's also going to give you this link that you can share with anybody that wants to download the animation for themselves or use the animation for themselves. I won't go over attaching objects to the rig weapons and stuff. I'll leave that for the next video because the next video is going to be pretty interesting. So, obviously make sure to subscribe so you don't miss it. And if you've made it
>
> **[10:24] Join My Discord Server**
>
> [10:24] this far, I'd like to invite you over to my Discord server. And there you'll be able to showcase your work, get valuable feedback, chat with other animators, and get notified whenever I upload a new video. I can't wait to see you there.
>
> **[10:36] Pasting Animations onto other Rigs**
>
> [10:36] Now, the last thing I'm going to go over is how to add more rigs and also how to copy animations from a rig to another rig. So, I made this scene. As you can see, this guy's typing on the computer, but I want everybody to be typing on the computer. The solution is very simple. You click this plus icon and you go ahead and select um the next person. Click okay. Select the rig that has the animation, go into file, and explore rigs. Once again, this made an anim saves model. Now, select the rig without the animation, file, import, and click on the keyframe object with the animation that you want to import onto this guy. And select paste keyframes. Now, we're just going to adjust them. And as you can see, the animation has been exported. The character is sitting a little too high up, so I can go ahead and fix that like this. Obviously, there's only one keyframe for the torso, so if you have like a lot of keyframes for the torso, it's going to be a little harder to adjust. In that case, I would go ahead and select um the rig from here, press two, and go ahead and just move them down like this instead. Now, I also see that I have to flip this because he's obviously not touching the
>
> [11:39] keyboard. So, I just press Ctrl R. Oh, wait, what happened? Okay, I pressed Ctrl R. There we go. And it's flipped. So, just like that, I would repeat this over to these other two guys. I wanted to include this at the end because it can come in handy. You should now know
>
> **[11:54] Outro**
>
> [11:54] all the basics to actually progress, and I hope to see your progress on my Discord server. I'm actually so excited to see some of you guys post their stuff there. So, make sure you scam over there. Link will be in the description.
