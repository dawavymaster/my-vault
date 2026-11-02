> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How To Become a Roblox Animator with Blender (2026)"
tags: [source/youtube, lesson/video, art-assets]
creator: "@NiskyRoblox"
channel: "Nisky"
platform: youtube
url: https://www.youtube.com/watch?v=KawVMkCLL44
date: 2026-07-13
upload_date: 2026-07-13
created: 2026-10-24
duration: "25:39"
views: 71416
likes: 1974
comments: 254
video_id: "KawVMkCLL44"
transcript_source: "youtube auto-captions"
---

# How To Become a Roblox Animator with Blender (2026)

From [[@NiskyRoblox Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=KawVMkCLL44) · 2026-07-13 · 25:39

**Stats (as reported by YouTube, captured 2026-10-24):** 71,416 views · 1,974 likes · 254 comments

## Summary

The full beginner course for animating Roblox R6 rigs in Blender: setup, viewport navigation, the Dope Sheet, resetting poses, frame rate, a first animation refined in the Graph Editor, multiple rigs, importing your avatar, swapping textures, and exporting to Studio. Replaces his 2025-11 beginner guide. Rig and add-ons from his Drive were **not downloaded or installed**.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- Extract the zip fully (7-Zip/WinRAR) before opening, or textures go missing.
- Install the add-ons **from disk** (⚠️ third-party code).
- **Viewport:** middle mouse to orbit, **Shift+MMB** to pan; **G / R / S** to move, rotate, scale; IK foot controls and a root bone for the whole body.
- Dope Sheet: turn **Only Show Selected** off to see every bone's keys.
- **Reset:** **A**, **Alt+G**, **Alt+R**. Watch **auto-keying**.
- **Timing:** Output → frame rate **24**; End frame **24** = 1 second. Use Material Preview to see textures.
- **Keying:** **I** keys everything selected. Refine in the Graph Editor with overshoot and bounce; add in-betweens; follow the *12 principles of animation*.
- **More rigs:** Duplicate Collection; remove with **Delete Hierarchy**.
- **Your avatar:** an Insert Avatar plugin (third-party, DevForum) → set its position to **0, 3, 0** before OBJ export.
- **Textures per rig:** make the material **single-user**, swap the image, then **Ctrl+L → Link Materials** to copy it to the rig's other parts.
- **Export:** RBX Animations panel → clipboard → Studio plugin: anchor the HumanoidRootPart, priority **Idle**, upload. It shows under Toolbox → **My Animations**.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- ⚠️ **Maths slip:** he says 40 frames at 60 fps is "about 1.8 s". It's **0.67 s** (40 ÷ 60), or **1.67 s** at 24 fps.
- ⚠️ **IK claim:** he says Studio's Animation Editor "sucks" and implies it can't do IK. Roblox's Animation Editor **does have IK for R15 rigs** (Body Part / Full Body modes with pinning, from Roblox's IK announcement), but **not for R6**, so for his R6 rigs Blender is a fair choice. Roblox also offers runtime `IKControl`. ✅
- **Built-in import:** the Animation Editor imports FBX animations (**⋯ → Import → From FBX Animation**). ✅
- Quaternion channels in the Graph Editor (W/X/Y/Z) are not per-axis angles, which is why they look "inverted". Switch the bone's rotation mode to an Euler order if you want readable curves.
- ⚠️ The pose pack chapter (21:17) is a paid plug and not needed.

## Chapters

- [0:00](https://www.youtube.com/watch?v=KawVMkCLL44&t=0s) Intro
- [0:27](https://www.youtube.com/watch?v=KawVMkCLL44&t=27s) Downloading and Exporting Tutorial Files
- [0:51](https://www.youtube.com/watch?v=KawVMkCLL44&t=51s) Importing Necessary Addons
- [2:11](https://www.youtube.com/watch?v=KawVMkCLL44&t=131s) Orienting in the Viewport and IMPORTANT Shortcuts
- [4:48](https://www.youtube.com/watch?v=KawVMkCLL44&t=288s) Explaining the Dope Sheet / Timeline
- [6:08](https://www.youtube.com/watch?v=KawVMkCLL44&t=368s) How To Reset The Pose
- [6:39](https://www.youtube.com/watch?v=KawVMkCLL44&t=399s) Timeline Length / FPS
- [7:54](https://www.youtube.com/watch?v=KawVMkCLL44&t=474s) Navigating Blender
- [9:03](https://www.youtube.com/watch?v=KawVMkCLL44&t=543s) First Animation / Graph Editor
- [14:59](https://www.youtube.com/watch?v=KawVMkCLL44&t=899s) Animating 2 or More Rigs
- [16:17](https://www.youtube.com/watch?v=KawVMkCLL44&t=977s) Importing Your Avatar
- [20:14](https://www.youtube.com/watch?v=KawVMkCLL44&t=1214s) Changing Textures of Different Rigs
- [21:17](https://www.youtube.com/watch?v=KawVMkCLL44&t=1277s) NISKY'S POSE PACK RAAAAH
- [22:01](https://www.youtube.com/watch?v=KawVMkCLL44&t=1321s) Exporting Animations from Blender to Roblox Studio
- [24:59](https://www.youtube.com/watch?v=KawVMkCLL44&t=1499s) Outro

## Keyframes

![[NiskyRoblox-KawVMkCLL44-01.jpg|320]]
*[2:19](https://www.youtube.com/watch?v=KawVMkCLL44&t=139s)*

![[NiskyRoblox-KawVMkCLL44-02.jpg|320]]
*[6:16](https://www.youtube.com/watch?v=KawVMkCLL44&t=376s)*

![[NiskyRoblox-KawVMkCLL44-03.jpg|320]]
*[9:11](https://www.youtube.com/watch?v=KawVMkCLL44&t=551s)*

![[NiskyRoblox-KawVMkCLL44-04.jpg|320]]
*[15:07](https://www.youtube.com/watch?v=KawVMkCLL44&t=907s)*

![[NiskyRoblox-KawVMkCLL44-05.jpg|320]]
*[20:22](https://www.youtube.com/watch?v=KawVMkCLL44&t=1222s)*

## Related notes

- Art - Rigging and Animation for Roblox
- Art - Blender to Roblox Export Workflow
- Skill - Animation
- Video - Nisky Roblox Animation in Blender (Advanced 2026)
- Repo - Roblox-IK-R15 (Blender rig)

Back to [[@NiskyRoblox Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Intro**
>
> [0:02] [screaming] >> Why are you running? Why are you running? >> Ever ask someone about Blender and they talk about it like it's some kind of boogeyman, like you need a PhD just to open the program? Here's the truth, you don't. Blender is complicated, but if you're learning it for Roblox animation, saying you need even 5% of its features is an exaggeration. You only need the tools that actually matter, and by the end of this guide, you'll know every single one of them. So, what the hell are we waiting for? Start off by
>
> **[0:27] Downloading and Exporting Tutorial Files**
>
> [0:28] downloading this folder. You'll find a link in the description. Right click, download, easy. Next up, we need to extract the folder or else you're going to end up with a rig that's purple. Unless you like purple, you don't want that. You can either use 7-Zip or WinRAR. It really doesn't matter. Drag the folder to your desktop or wherever you want it to be, and it's done. Congratulations. If you don't have Blender yet, this would be a good time to get it. Once again, link's in the description or you can also get it on
>
> **[0:51] Importing Necessary Addons**
>
> [0:51] Steam. Now, finally, open the Blender tutorial files folder and go into R6 IK rig, and we're going to straight up launch R6 IK fix. It should look something like this. If it doesn't, make sure you're actually in the animation tab up here. You might be in the layout, so just click over from the layout into the animation tab. Now, before we do anything, go into edit, preferences, and add-ons. [music] Now, this little drop-down arrow over here, select install from disk. You need to locate the folder we just installed. If it's on your desktop, then just go to your desktop and find it there. Once you found it, open up important Blender add-ons. And over here, first of all, select the first one, install from disk, and we're going to repeat the same thing. So, again, drop-down arrow, install from disk. You might have to navigate back into the Blender add-ons folder and install the other one, Lazy Viewport. Lazy Viewport will automatically enable these gizmos, which make navigating or posing stuff much easier, especially when you're a beginner in Blender. And I'm kind of I would say I'm pretty advanced. I'm not a beginner anymore, and I still use this for posing. So, I recommend this, but if
>
> [1:55] you don't like it, you can go into the preferences again, type in lazy viewport, and you can disable it. But, I highly recommend leaving it enabled. The next add-on is going to be for exporting animations. We're not there yet, so we're going to press N, and this will close the tab on the right side over here, so it doesn't bother us. Let's
>
> **[2:11] Orienting in the Viewport and IMPORTANT Shortcuts**
>
> [2:12] first get used to actually orienting around the viewport. So, as you can see, I'm holding down my middle mouse click button, and this allows me to rotate and move around. Now, if [music] I hold shift and also hold my middle mouse button, I can [music] like move around like this. So, basically, mouse button or middle mouse button only is going to be for rotating, and shift plus middle mouse button is going to be for actually moving around. You'll get used to this super fast, guys, so don't worry. It might be a little confusing, but this is what it is. Obviously, scroll on the As you can see, I'm scrolling up and down. This This will zoom in and out. Very simple, very easy. Next up, a few shortcuts. I'm going to go easy on you. You don't have to remember every single one, but these are going to be super important. You're going to use these all the time. So, first of all, is G. This is for moving. This As you can see over here, either [music] if you forget about all these shortcuts, you can every single time you can just hover over each of these tools, and as you can see, it shows you the shortcut. Next up, we have rotate, which is R. This obviously allows you to
>
> [3:14] rotate different parts around. What you will notice, however, is that this part and this part will not rotate, which is because these parts are actually not meant to rotate. You're supposed to rotate this one. You're supposed to rotate the bottom parts, the bottom like foot controls. These are the ones that rotate. So, when you want to rotate the leg up, you won't do it like this. Instead, you will actually take this, move it like this with the move tool, and this is how you rotate it up. And then, you can also rotate this back, so it fits the fits the leg. It It's not something you need to do, or it's not something you have to do, but it will just keep it a little more nice to look at, you know, cuz this could get pretty messy as you pose. There's also scale, which is S, but the chances are you won't really be scaling stuff around, so you don't have to worry about that. It's also good to mention that over here is a root is or is the root. It might be a little hard harder to see over here, but basically when you click on this, this is used to actually move the whole body. So as you can see, this moves the whole body and the torso actually only moves
>
> [4:17] the torso and the legs cuz obviously the This is an IK rig, which means inverse kinematics. Most of you won't understand what that means, but all you need to know is that an IK rig basically moves the legs along with it. Now, this makes animating walk cycles and everything just so much easier. It's one of the main reasons why Blender is far superior in animating in comparison to, for example, you know, Moon Animator or the Roblox Studio animation thing itself, which absolutely sucks. You should not use that. Now, let's get familiar with
>
> **[4:48] Explaining the Dope Sheet / Timeline**
>
> [4:48] some of these tabs. This one on the left graph editor. I'm going to go back to this in a second, but just so you know what it's called and what it is. Over here, down here, this is the dope sheet, which basically means a timeline. So if you're used to Moon Animator or any other type of animation software, you're going to know what this is. It's basically where you're going to see every single keyframe. As you can see, we've got head master control and all that. We're not going to go through all of that. What you should do, however, is actually uh unless it's already done. It's usually Oh, okay, it's not already here. So go over here to this little thing. I don't know what this icon is, but just click on this icon and only show selected. Now, what this will do is that it will only show the things that you select over here, which makes animating much easier and especially you don't need uh like all of these here all the time, especially when you're, for example, not using the legs. You just don't need to have it. It just gets way too cluttered. So most of you probably already understand the purpose of not the timeline. Basically, it tells you which part is supposed to be where. These are keyframes and keyframes tell
>
> [5:51] you which part or tell the program which part is supposed to be where at that certain point in the in the timeline. So, let's say on frame 15, we're going to move the torso a little bit forward. As you can see, on frame on frame 15, the torso is forward. On frame zero, it's it's in the default position.
>
> **[6:08] How To Reset The Pose**
>
> [6:08] Another really good hotkey to know, and this is very important, guys. For example, you know, you mess up your pose, it's all over the place. What do you do right now to revert it? You press A, which selects the whole rig. Now, you press Alt G and Alt R. Done. Your rig is now in the in the default position. But, be careful. Every single thing you do, so let's say I move this, it creates a keyframe automatically. So, you got to watch out so you just don't, you know, make keyframes in the wrong spots and then wonder what's happening with your animation. Over here at the bottom,
>
> **[6:39] Timeline Length / FPS**
>
> [6:39] you're going to see start and end. Now, start you're going to leave that as zero frames 99% of the time. It doesn't make sense to to put any other value in here, but the end basically this means how long your animation's going to be. The question is, how do you know how long this animation is? It's 40 frames long, but this doesn't really tell you how many seconds because 40 frames is not it's not 40 seconds. The way you calculate this is you have to go over here to the output tab and over here we have frame rate. It's set at 60 FPS right now. I would recommend you set this, guys, to 24. Now, most of you know what FPS means. In case you don't, it's frames per second. So, there's going to be 24 frames per second. So, 24 frames is going to be 1 second. So, currently our timeline is long 40 frames, which I don't know how how much is exactly. I think it's about 1.8 seconds, something like that. So, we're going to select 24 over here, type it in the end, and now we have an animation that is 1 second long. Obviously, there's no animation, there's no keyframes here, but we have a timeline that's 1 second long. I highly
>
> [7:42] recommend animating at 24 FPS because at 60, you're going to have to do double the work. More frames per second means you're going to have to animate more poses per second. As simple as that. Now, it's important to learn how to
>
> **[7:54] Navigating Blender**
>
> [7:55] navigate through Blender at least a little bit. So, I've already mentioned the animation layout tab where most of the time we're going to be spending in animation. So, you don't even need to worry about most of all these don't matter. But sometimes you will press some wrong hotkey or something and you might find yourself in a peculiar situation. For example, like this one. So, [gasps] um this basically means you're in wireframe mode. This is one of the modes over here on the top right here. We have uh solid mode, we have this is the material preview, and we have rendered mode. Where most of the time we're going to be in material preview because when you're in solid mode, you you can't actually see the texture. So, go into material preview and every time every time your thing just switches through, make sure to remember it's over here. You go back to over here and you go back into material preview. Also, uh if you're in object mode, uh you select the armature, go into pose mode. Actually, I think Blender made it so you don't even need to select the armature before you actually needed to select the armature
>
> [8:57] to go into pose mode. Right now, you don't even need to have anything selected and you can go back into pose mode straight off the bat. It'll be a
>
> **[9:03] First Animation / Graph Editor**
>
> [9:03] good time to actually start moving stuff around now. Make sure we're at frame zero and everything is keyframed. If it's not and you actually deleted these, what you do to actually keyframe all these is press I and this this generates keyframes automatically on every single bone part. Now, let's move the timeline to 24 frames. This is the end of the animation. And one of the best ways to show you what the graph editor does and how it works is actually animating the head. So, we're going to turn the head about 90 degrees, something like that, 60 degrees, around 60 over here. And we're going to do one of those like slow starting slow and basically like ending fast type of head turns. I'm going to show you an animation on screen so you know what I'm talking about. So make sure the head bone is still selected and over here we have the graph editor. Now this again will look super complicated to a beginner beginner but it's not that complicated, all right? If we click this drop down over here you're going to see a bunch of different things. So this basically is used to actually understand what we're doing and which graphs we're actually pulling and what we're changing and what not. I feel like this is going to help you understand things so much better. So let's actually click on X
>
> [10:06] quaternion rotation. Now this doesn't have anything selected but if we click on Y quaternion rotation it suddenly selects this graph. Now this actually is very important because this means it actually is moving on the Y axis. If you see over here we have the green line. This is the Y axis. Now the reason we need to know this is once you start making complex animations your graph is going to look like spaghetti and it's very nice to be able to know which graphs you're actually moving and which graphs are actually being used in the animation. The only thing that might be slightly confusing is that we actually rotated the character on the Z axis. So why is it that when we click on Z rotation axis over here the the graph or the curve is flat? Now this is going to be super confusing because it might seem like it doesn't make sense but it actually does. When you look over here to the top right you can see the Z is up and the Y is over here to the back. What this means is that the graph editor functions a little differently than this this little rotation tool. And it
>
> [11:08] basically means that the two are inverted. So if I actually pose it on the Y axis as you can see the Z suddenly pops up and it's no longer flat. Now it's completely all right if you don't understand what I'm saying right now. It's fine guys. You're going to trust me you're going to get used to it. But now that we at least roughly understand what's going on let's move on with the animation. So right now I only have these key frames selected. If I actually drag my mouse and select both of these is going to appear. Both of these curves are going to appear. Now, as you can see this moves everything around. So, we're actually going to only select these two or and these ones at the start here. And we'll start pulling this graph that are right here. We're going to start pulling these points all the way to the right. Just pull them all the way to the right. And now let's play the animation. And as you can see, we already got what we were actually going to hoping for and what we wanted. But, it's not perfect. So, we're going to go ahead and select these key frames and we're going to pull this one down. We're going to pull it all the way down like this. And what this does, it makes the the end super sharp. So, you can actually experiment this. I think
>
> [12:12] this is This might be a little too sharp. So, we're going to put it like this. Also, if you go ahead and kind of overshoot the graph, what it's going to do is going to make a nice little bounce at the end. Which you cannot see this. I'm actually going to uh put the time on to 48. You might be able to see this. It's very subtle, so it might actually not even be shown. Basically, if I actually over exaggerate completely, you're going to see what I'm talking about. It just goes It goes back and then goes, you know, back. >> [laughter and gasps] >> I don't know how to how to explain it even simpler. It basically means that your pose is kind of going to overshoot and then go back. It's done a lot with these arm movements. So, let's say actually Hold on. Let's go to key frame zero. Let's go to key frame 12. Going to bring the arm up. And we're going to move it a little bit. Select these key frames. And as you can see, it's already looking way more complicated. But, it's actually not so complicated. Simply put, the curves that are most steep are the ones that are mainly being affected. So, we're going to select this point over here. Select all of these and just turn it all the way up to the right side. And
>
> [13:17] we're going to turn this one all the way or I'm just going to exaggerate it super much so you know so you know what I'm talking about. And we can also select this one. turn it all the way like this again, and once again make it overshoot. This is going to be super exaggerated. As you can see, it overshoots and then goes back. Obviously, if you put this way lower, if I actually select both of these and okay, I cannot do it like that, but I can do it like this. And select both of these and boom, we've got a slight It's It's a little bit too fast. You can make it slower if you actually do it like this. Do it like so, it's going to make it slower. And now it's going to be slightly slower. It's still pretty fast because it's only 12 frames. But, that's basically what I'm talking about. All right. To make this even smoother and kind of like the secret sauce everybody does is actually making in-betweens. This is going to be like every single animation is going to have some sort of an in-between. So, let's actually just do a really do a really random in-between here.
>
> [14:19] And as you can see, that all that already just looks a lot nicer. You're going to be experimenting with this a lot, but the good thing is that you're actually not going to be using this as much as you would think. If this seems super complicated, the good thing is that you don't even need to use it. Like, you could literally make linear animations without these graphs, and they will still look good. All you need is in-betweens and stuff like that. If you are new to animating in general, I would advise you to actually watch 12 principles of animation. It's one of the best videos out there when it comes to animations. It's the backbone of any type of animating, no matter if it's Roblox, 2D, 3D, stop motion. 12 principles of animation, I'll leave the link down below in the description. It is a must-watch. Let's quickly go over
>
> **[14:59] Animating 2 or More Rigs**
>
> [14:59] how to animate two rigs, which is something most of you will want to do because most of you will probably want to animate two fight scenes, or like not two fight scenes, but a fight scene between two characters. So, what we do is go over here to the right and actually select the right click and duplicate collection. What this does is makes a duplicate of the rig. So, we're going to actually select the armature of one rig and move it to the side so we can see the other one. And as you can see, there's a bunch of stuff that is visible that is not supposed to be visible. So, go over here to the collection and we're going to click on this eye icon next to the rig, rig meta, and circle. And now you've got two very, very same rigs, but the difference is if you actually pose this one, it won't mimic the other. So, you can actually animate each of your separate animations on these. Just make sure that both of them have a key frame at the frame zero. As you can see, this actually still does mimic the character, but the difference is if I actually change one of these, it won't change the other. That's basically what I mean. Uh the the reason they got pasted over is because when you duplicate the collection and there's
>
> [16:01] still an animation on one of the characters, it's going to automatically paste the animation over to the other character, too. With this, you can add as many characters as you want. If you want to delete the character, instead of highlighting it and pressing delete, you you go over to the collection and select delete hierarchy. Let's go over how to
>
> **[16:17] Importing Your Avatar**
>
> [16:18] import your own texture. If for whatever reason you want to actually have your own avatar shown on the rig, for that, we need to move into Roblox Studio. If you don't have it, link's going to be in the description, too. Right here, we need to go into plugins. Now, if you have Moon Animator, the character inserter is going to be the best for Moon Animator, but you don't need it. You can also use Load Character Lite or one that I prefer, I think this actually called Hold up, let me see what it's called. Insert Avatar Fast Character Loader. Now, this one is better in my opinion. You can also find it over here once you install it. I use the advanced insert because this actually lets you select the thing to R6, and as you can see in the [creator's Roblox username], that's me. We're going to turn off Use Display Name because we don't need that. I mean, it doesn't really matter if there is if if it's there or not, but we're just going to turn it off. When I was making this video, I kind of forgot about this, but you can always just select your avatar or whatever you're importing something, just select your avatar and make sure that the position of this is actually 0 3 0. Okay, so 0 3 0, like this, all right? This is going to save you time aligning this stuff later, so just make sure you always do that. Now, this is
>
> [17:21] me. We're going to select the drop down next to my name, and we're going to go over to the accessories, actually. So, we're going to select every single accessory on your thing. So, you're going to use control and left click to select all of the accessories. I only have one, so I'm just going to go ahead and select this one. Right click, save/export, export as OBJ. You can save this to whatever folder you want. I'm just going to name it uh Nisky. Make sure you're in layout mode and object mode, and select any single body part. It doesn't matter. You can select the head, the torso. Go into shading. Let's position ourselves so we can see the character. And over here, we move around with middle mouse button click, same way we we move around in the viewport. Now, back in Blender, go into the shading tab. Now, down here, you can hold middle mouse button to move around, and go over here, and click on the folder icon right next to the R61 text.png. Here, you're going to have to locate wherever you saved your exported model. As you can see, I already did, so I have this handle one_diff .png. So, we're going to select this, open image. And as you can see, this changed the texture to my avatar, but I'm bald cuz I haven't imported my accessories yet. I don't want to be
>
> [18:23] bald, so we're going to go into file, go into import Wavefront.obj, right here. And once again, you're going to have to locate the folder where you saved it. As you can see, I have my recent here, so I have the text export here. So, this is what I kind of I I did rename this, but it's fine. I said I'm going to name it to Nisky. It's named differently. It don't matter, guys. It was because I kind of forgot about the positioning. But, if you set the position, like I said before, to 030 in Roblox Studio, as you can see, I don't even have to line anything. It's already over here. What I would maybe recommend is It's just a little like thing. You can see when you move this, it kind of moves from the bottom here. And if you're moving your accessories around, you probably want to, you know, have the origin point at the center of the thing. So, make sure this is selected, go into object set origin, and origin to geometry. All now, if we select the armature and go into pose mode and rotate the head, as you can see, the hair doesn't move with the with the head. So, we're going to fix that. Go back into object mode if you're following along. If you're already in object mode, just stay there. And we're
>
> [19:25] going to select each of our accessories individually. Let's say you have an Let's say you have a back accessory and you have hair. So, we're first going to select the hair and we're going to shift select the armature. Now, you can either select it like this, but it might be kind of finicky. So, what I do is actually select the hair and select the the root over here. This is by far the easiest one to select. Now, another useful shortcut is control tab. This puts you straight into pose mode, so you can use that. Or you can just go over here to pose mode if you won't remember that. It doesn't really matter. It's just, you know, just a tip. Now, we're going to zoom in to see this clearly and you need to shift select the head bone. Press control P and parent it to bone. And now, as you can see, the hair moves with the head. All you have to do is repeat the same process. Let's say I have a back accessory. Instead of shift selecting the head bone, you're going to shift select the torso. One of the
>
> **[20:14] Changing Textures of Different Rigs**
>
> [20:15] issues you guys were running into is when you select the torso going to shading and you actually want to change the texture only for this character, right? You want this character to have a different texture. You want it to look different. So, I go ahead and, you know, just change this. And as you can see, it removes the texture from both of my characters. I'm going to press control Z to go back. There's a really easy fix. If you actually go ahead and click this button right here, it's going to make a copy of the same material. What you'll notice is if you change this or if I go ahead and remove this just to show you guys, you can see that it actually only removes for the body. So, what we're going to do is we're going to select everything and we're going to select this as the last thing. This is going to be selected last, all right? So, first select the arms or whatever whichever part you you changed. If you changed the torso, the torso needs to be selected last. Press control L and we're going to link materials. And as you can see, now whenever you change this, let's say I want to put back the old texture, everything is going to change to this cuz it's already linked. Now we're at the last stage of this video, guys. Congratulations if you've made it this far. All right, for importing stuff, we actually need an animation. And what
>
> **[21:17] NISKY'S POSE PACK RAAAAH**
>
> [21:18] better way to make an animation than with my pose pack? That's right, guys. With Blender, you can actually make poses stay in your current file. If you want to learn how to make these pose assets yourself, you're going to have to watch my advanced Blender guide. But, if you want a pack that's filled with 60 different poses, we've got M1 cycle run cycle, we've got two different walk cycles, we've got interaction poses. With a single double click, you can change all of these. You can make animations within seconds. It's only $5 on my Gumroad, guys. Go ahead and buy it. It's 100% worth it and it's definitely not only because I'm because I'm actually selling it. I'm not even kidding, guys. I'm using this for my animations, my thumbnails all the time. It saves me a whole lot of hours. All
>
> **[22:01] Exporting Animations from Blender to Roblox Studio**
>
> [22:01] right, I've made a super silky smooth, beautiful idle animation with my pose pack. And now, how do we export it? Honestly, it couldn't be more simple. Go into object mode. Select Make sure the armature is selected, guys. This is number one reason you you were you're going to get problems if you don't do this. You need to be in object mode and have the armature selected. You'll be able to tell it's selected by a growing orange. We're going to press N. This is going to pull up the Roblox animations tab. If it's not here and you're in for example item, you're going to have to scroll down or just find it here. I have a lot of lot of add-ons, so you're probably going to have it near the top. But, over here, RBX animations. All we need to do is select export animation. Now, this is going to copy the animation over to your clipboard. So, once you press this button, make sure you don't copy anything else until you import the animation to your Roblox Studio file. So, back into Roblox Studio, and now we want to import our silky smooth Blender animation made with my pose pack, which you can buy in the description. Now, I've already gotten over how to insert characters. In case you haven't seen that, you need to go back into the video. Now, I recommend if you have Moon Animator, always import your characters
>
> [23:05] with Moon Animator. I'm going to explain why in a second. It's simply going to save you a few nanoseconds of time, but obviously, I'm going to assume you don't have that luxury. So, what we need to do is actually select your avatar over here and make sure you're you go into window and have the properties tab open over here. We're going to have to go to humanoid root part and we actually just need to anchor this. So, scroll down over here until you see anchored and go ahead and check this. Boom, now it's anchored and it's ready to actually play our animation. But before that, we need Blender Animations plugin, which is also going to be linked in the description, so go ahead and download that into Roblox Studio. And let's go ahead and launch this. Actually, hold up. Oh, I can update it, but I don't need the update. I'm I'm cool like that. I'm chill like that, guys. I don't need the update. So, simply select your avatar with the Blender Animations um plugin open. Let's actually close the toolbox, so it's not messy. And select import animation from clipboard. This going to open a script file and you have to press Ctrl V. And boom. All right, so this is an idle cycle. Okay, so we need to go over here to animation priority. Set this to idle. We're going to upload
>
> [24:08] animation to Roblox. Boom. We're going to see this over here, this little title. We're going to go ahead and title it to idle. I actually have an animation called um idle already. In the description, you type Nisky is goated. This is actually necessary. It won't let you I'm just kidding, guys. You don't have to type that in there, but if you do, you are Ariel one. Go ahead and press save. And now, this is already saved to your Roblox Studio. So, if you go to toolbox and you go over here to my animations, where is my animations over here? You can see that it's already over here. You got the idle thing over there. For those of you who want to import this into Moon Animator and have Moon Animator once you're done with this, you need to create a new rig animation. Go to file, import Roblox and you're going to have your idle here. Uh this is actually going to you're going to have it in Moon Animator this way. This is just if you want to have it inside of Moon Animator, but it's not necessary. And that's it, guys.
>
> **[24:59] Outro**
>
> [25:00] Now you finally became cool and you can make animations in Blender and you can tell all your family about being a Blender Roblox animator because it's always going to sound cooler than animating in Moon Animator, even though your probably your family is probably not going to know what it is. Good thing is they don't even have to because they're going to feel your aura every time you walk into the room, every time you sit at the dinner table. And if this guide helped you out, go ahead and subscribe to my channel. Leave a like on the video. Comment Nisky is goated. Join my Discord server to actually become a part of the best animator community out there. And I'll either see you there or in the next video.
