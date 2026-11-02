> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Roblox Animation in Blender: Advanced Guide (2026)"
tags: [source/youtube, lesson/video, art-assets]
creator: "@NiskyRoblox"
channel: "Nisky"
platform: youtube
url: https://www.youtube.com/watch?v=EM9u4gIHoRg
date: 2026-07-06
upload_date: 2026-07-06
created: 2026-10-24
duration: "31:26"
views: 49220
likes: 1423
comments: 136
video_id: "EM9u4gIHoRg"
transcript_source: "youtube auto-captions"
---

# Roblox Animation in Blender: Advanced Guide (2026)

From [[@NiskyRoblox Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=EM9u4gIHoRg) · 2026-07-06 · 31:26

**Stats (as reported by YouTube, captured 2026-10-24):** 49,220 views · 1,423 likes · 136 comments

## Summary

Advanced Blender techniques for Roblox rigs: swap faces, bring in your own avatar and accessories, set 24 fps, build a pose library, make loops cyclic, stop-motion stepping, multiple rigs, fixing a purple (missing-texture) rig, and exporting to Studio. The existing lesson note covers the steps; this note adds the docs check, keyframes and full transcript.

Step-by-step lesson already in the vault (not repeated here): Video - Nisky Roblox Animation in Blender (Advanced 2026)

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- **Faces:** Shader Editor → face Image Texture node → open another face image.
- **Your avatar:** in Studio, right-click your character → **Export Selection** as OBJ and keep the texture file; import accessories as OBJ → **Origin to Geometry**, zero the location, rotate **Z 180°**, then **Ctrl+P → Bone** to parent to the head bone.
- **Frame rate:** Output Properties → **24 fps**.
- **Pose assets:** Pose → **Create Pose Asset** (current file or user library) with a preview image.
- **Loops:** Graph Editor → **Shift+E → Make Cyclic**; offset head/arm keys **2–3 frames** for overlap.
- **Stop motion:** add the **Stepped Interpolation** F-modifier, Copy/Paste F-Modifiers to other curves, step **2** or **3** ("on twos/threes").
- **Reset pose:** **A**, then **Alt+G** and **Alt+R**.
- **Second rig:** right-click the collection → **Duplicate Collection**.
- **Export:** N panel → RBX Animations → export to clipboard; in Studio **anchor the HumanoidRootPart**, import with the Blender Animations plugin, set priority (e.g. **Idle**), upload.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **Stepped Interpolation** F-modifier: samples the curve every *Step Size* frames and holds the value. ✅ (docs.blender.org)
- **Pose Library:** *Create Pose Asset* in the Action Editor or 3D Viewport Pose menu; Current File vs another library writes a `.asset.blend`. ✅ (docs.blender.org)
- **AnimationPriority:** Idle (0), Movement (1), Action (2), Action2–4 (3–5), Core (1000). ✅
- ⚠️ The rig and add-ons are third-party downloads; the paid pose pack he promotes isn't needed. His Roblox username is spoken in the video and was redacted.

## Chapters

- [0:00](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=0s) Intro
- [0:23](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=23s) IMPORTANT Info
- [0:57](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=57s) Changing Rig Faces
- [1:36](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=96s) Changing Rig Faces
- [2:25](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=145s) Importing Your Avatar
- [7:55](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=475s) How To Change FPS
- [9:24](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=564s) Creating Pose Assets, Cyclic Animations
- [16:13](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=973s) Stop Motion Style Animations
- [19:45](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1185s) Reverting Rig to Default Pose
- [20:03](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1203s) Animating 2 or More Rigs
- [22:36](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1356s) Moving Rigs Around The Scene
- [25:06](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1506s) Purple Rig Incident / Missing Texture
- [26:23](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1583s) Exporting Animations
- [31:12](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1872s) Outro

## Keyframes

![[NiskyRoblox-EM9u4gIHoRg-01.jpg|320]]
*[1:05](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=65s)*

![[NiskyRoblox-EM9u4gIHoRg-02.jpg|320]]
*[9:32](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=572s)*

![[NiskyRoblox-EM9u4gIHoRg-03.jpg|320]]
*[16:21](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=981s)*

![[NiskyRoblox-EM9u4gIHoRg-04.jpg|320]]
*[20:11](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1211s)*

![[NiskyRoblox-EM9u4gIHoRg-05.jpg|320]]
*[26:31](https://www.youtube.com/watch?v=EM9u4gIHoRg&t=1591s)*

## Related notes

- Video - Nisky Roblox Animation in Blender (Advanced 2026)
- Art - Rigging and Animation for Roblox
- Art - Blender to Roblox Export Workflow
- Skill - Animation
- Repo - Roblox-IK-R15 (Blender rig)

Back to [[@NiskyRoblox Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Intro**
>
> [0:03] [groaning] >> Welcome to the advanced guide for Roblox animation in Blender. Many of you thought I died, but I didn't. And after 7 months of silence, I'm back to teach you how to become the best Roblox animator the world has ever seen. But first, if you haven't seen my beginners guide yet, make sure to watch it. You can click right here or you can find it in the description. All right, before we
>
> **[0:23] IMPORTANT Info**
>
> [0:23] start, make sure to download the R6 IK rig again. If you downloaded the rig off my Blender tutorial files, just go to the same drive folder. It's going to be in the description. Download this again because I've made a few fixes to the rig. It's going to be called R6 IK fix. I'm going to talk about those fixes in a second, but I also want to mention that this time around, you're going to see that there is actual keys being shown here. Whenever I press something, you can see it in the bottom right. So, if if I don't say or if you don't understand what I just pressed, then you know, you're going to have that over here. I'm going to actually just move that a little bit. You can now update
>
> **[0:57] Changing Rig Faces**
>
> [0:58] faces and you can change faces super easily. I've made it like >> [music] >> anybody can change the texture of this rig. And I I can guarantee you guys. I'm also going to show you how to change the texture to your avatar because that's something a lot of you wanted to know how to do that. So, in the tutorial folder, you're going to notice that there's different faces here. And this is basically the easiest way to change the face. And it literally tells you what to do. You just rename every single If you want this face, let's say I want this face, right? So, what I would do is I would rename this first and then go into the Blender tutorial files and just replace this one. Uh if you don't like this face for whatever reason. Also,
>
> **[1:36] Changing Rig Faces**
>
> [1:37] another way to change this is if you click on any body part, make sure you you're in the layout and you're also in object mode. When you click on any body part and you go over um over here and you change this to shader editor, you change uh change it to shader editor. Over here, if you scroll, and going to um yeah, get to this, you can see I can press this folder icon over here, and I can just go into the different faces folder, and I can basically change change this very super easily. I think this is actually the better way to change this cuz you don't have to rename everything or stuff like that. It's also not that complicated, so you know, you can rewatch it if you miss something or if I'm going too fast, you can always just stop the video, play it on lower speed
>
> **[2:25] Importing Your Avatar**
>
> [2:25] or whatever, guys. I have to go to Roblox Studio for a second to show you how to actually change the texture to your model, to your avatar. It's literally the same thing, but there is also accessories, so you're going to be able to add those to to your rig. So, let me go ahead and actually go into plugins here, and we're going to go ahead and insert our character here. You can use the Moon Animator inserter, or you can use any other one. It won't make a difference. So, once you have your avatar, go into the explorer here, and then right click on your on your model or or on your character model, and save and export. We're going to export this as OBJ. You can save this wherever you want. Make sure to just title this whatever you want. Let's say I just titled this Nisky. We're actually not going to be using the OBJ of this, so it doesn't matter what it's titled. We're just going to be using the texture. But, I have this saved already, so I don't need to save it again. But, this is not all, all right? You You need to make sure you also save only the accessories cuz when I actually save the whole thing, it would import like everything to my Blender, and I don't want the base plate and all that to be there. So, I only want the accessory. So, we're going
>
> [3:28] to actually go ahead and right click on the accessory. Now, if you have multiple accessories, you can go ahead and select control, and you know, click on each of the accessory, but I only have one accessory on this model. You can see that it's an accessory by the little wizard hat or whatever symbol it's right next to the thing. Anyways, just go into right right click, save and export, export as OBJ, and this is the actual OBJ model we're going to be using. So, I'm actually going to title this hair, and we're going to go ahead and click save. Now, let's move back into Blender, and we're going to go back into the Shader Editor tab. So, we're going to go ahead and select any piece of the body, it doesn't matter, you can select the head, the torso, it doesn't matter. Now, back in the Shader Editor, this time we're going to be changing two textures. So, this one, I think it's meant to be this one is meant to be like the face texture, and this one is meant to be like the body texture. I'm not really sure, I haven't made this already myself. So, I don't really know what what the logic behind this is. I'm assuming that's what it is. So, we're going to go ahead and open image here once again, and navigate over to the folder where you saved all
>
> [4:33] of these things. Oh, you remember we exported the the model, and we also exported the accessories. The place where you exported the model, there there's going to be a handle one underscore diff. So, we're going to go ahead and open image, and as you can see, that's it. Actually, I said we're going to change both of these. I guess we should. Let's just change these just to make sure. So, now let's finally go over how to add the accessories. By the way, guys, there's going to be timestamps on this video, so you can click through the whole timeline. You can also find the timestamps in the description, you can click through anything. Everything is going to be organized, so you can just skip to the section that you are interested in if that's the case. Anyways, to add the accessories, go into file over here in the top left corner. We're going to go ahead and import, and we're going to import OBJ Wavefront OBJ. Now, navigate over where you saved the accessories. As you can see, these this is my accessories, the hair dot OBJ. This is what I titled it. And now, simply press import. Okay? So, once we have that imported, it's not going to be in the middle, as you can
>
> [5:35] see. For some reason, this is the way Roblox things get imported from a Roblox Studio. It is what it is. All we need to do though is go into object over here. We're going to set origin and origin to geometry. And what this is going to do is going to move the control point to over here. And now we can go press N, press N over here, go into item, and simply press a zero on all of these. And as you can see, this is going to make it so it's in the in the center. And it's still rotated, it's still rotated 90 degrees, so we can just press zero. Actually no, no, wait, wait, wait. Uh it should be rotated on the Z. So we're going to actually press 90 over here. Actually no, 180 on the Z cuz um yeah, it's it's on the Z axis. You rotate that from the Z axis. I don't really know how to explain that. Anyways, all we need to do now is just drag the hair up with uh G and just position it on our character uh
>
> [6:38] cuz it's not directly in the middle even though it should be. I don't really know why that is. Uh but this is basically how you add any accessory. Depending on how your accessories import into Blender, it can be kind of finicky getting getting this into the right place, but it shouldn't really take long. And once you actually have it in the right place, I think this looks about right. Once you have this, keep this selected, right? We have their hair selected, and we want to select the armature. Now it might be a little tricky to select the armature. What I do is select the the root over here. This is called the root. We're going to go ahead and shift select the root. Now go over here to the top left. We're going to go into pose mode. And once again, very finicky. Since this is the hair, if you had any accessory that's on the shoulder or wherever else, you're going to be parenting it to the bone that you want it to move with. So this is the head bone right here. So we're going to go ahead and shift select that, and we're going to select control P. And we can select set parent to bone. What this does now is whenever I rotate
>
> [7:43] this, as you can see, the hair moves with it. Um it actually Yeah, I I don't think I positioned the hair correctly, but it doesn't really matter. It was just to show you guys you can go ahead and make it perfect on your character. All right,
>
> **[7:55] How To Change FPS**
>
> [7:55] the next change I've done to this rig is actually um over here in the in the right panel here. We're going to go into output, and this is just to show you guys Oh. Okay, this is This is weird because I think I changed this. Okay, it's going to be changed by the time you get this file is going to be at 24 FPS, the frame rate over here in the format tab is going to be at 24 FPS. Now, the reason why we animate in 24 FPS is because 60 can look like it's way too smooth. 60 is way too smooth. So, what happens it it just makes the animations look kind of CG or like really weird. Most people will swear by 24 FPS. Like I probably haven't really met that many animators who even animate at 60. It just doesn't look too good, but you can obviously experiment with this. Just so you know, this is where you change the frame rate. You can even go lower. I wouldn't recommend this. Uh if you actually want to animate at like 12 FPS, I'm going to show you how to do that in
>
> [8:58] a second, and it is not by changing this, all right? Keep this at 24. Mo- 99% of the time you want to keep this at 24 when you're making your Roblox animations. It's the best. Now, let's go back into the animation tab over here. Uh this is going to be the place where you're going to animate most of the time. By the way, pressing N is going to hide this because it's pretty annoying. So, just press N, and you don't have to watch this here. But, if you want to have it there, you can go ahead and go
>
> **[9:24] Creating Pose Assets, Cyclic Animations**
>
> [9:24] ahead. Now, we're getting to the best part of this video because I think this is like a thing that nobody ever on YouTube in history of Roblox animations in Blender ever teach anyone. Or um be wrong, okay? don't actually quote me on this. But, this is probably the biggest time saver and the biggest pro of Blender in general. This is why I think Blender is actually goated. It's not only that, but it is a huge part of the reason. So, what this is is this little button here, this little tab here, create pose asset. Now, this right here will save you hours, guys. And if you want to save hours straight off the bat without creating pose assets yourself, which is basically Well, let's say I want to make a a pose asset. What I would What I would do is just like, let's say I want to make like a wave. It's going to look really weird because I'm going to just make it like super fast. Just let's let's say I want to make this so I don't have to redo this, right? I want to save this so every time I open a
>
> [10:27] Blender, I can just double-click an asset and I can have this here. So, we're going to select A and make sure these keyframes aren't selected. So, just click over here and click back into viewport and select A again and make sure these are not glowing yellow or orange. And we're going to select create pose asset. Now, here you can either change it to user library or you can also select current file. Now, user library basically means every single Blender project you're going to open, you're going to have the pose assets in that Blender project. So, this is actually what I would recommend. And we're going to save this to wave. I actually cannot save this because this is what I want to showcase to you guys. I've been working on this. I've spent hours working on this, guys. It's my ultimate pose pack. And I'm going to show you what this is. Actually, I'm not going to show you how to use it in this video, but it is paid, guys. It is only $5, though. All right. I spent hours on this. And if if you ask me, I know it sounds kind of weird because I made it,
>
> [11:29] but uh this is this is really worth it. All right, I'm going to show you everything that it has. It has action, combat, defaults, expression, poses, interaction poses, M1 cycle, run cycle, uh, some thumbnail poses. It has two different walk cycles. It's just really, really good if you want to animate. And the best part is that when you're making, let's say I want to make I want to show you the power of this, right? So, we're going to go into defaults here. And let's say I want to make an idle animation. so I'm going to go ahead and select the idle A. Uh, make sure we're actually on the on the zero on keyframe zero. So, I'm actually going to go ahead and just right click this. As you can see, it already made the keyframes. I'm actually going to turn this into the dope sheet just so it's a little faster. And here at the bottom, we're going to change this to 60. We're going to change the end to 60. And I'm going to go ahead and go halfway through this. And we're just going to select idle B and go into the go and like at the end, we're going to go go to the end. I cannot speak, you guys. I'm sorry. So, I've literally made
>
> [12:31] an idle cycle in like 4 seconds. Like, if I wasn't explaining this, I would have this done in 5 seconds. And it's done. All right, it's it's literally done. You can see it's it's already cycled. Uh, by the way, if you want to cycle some things, you're going to go into the dope sheet. Make sure you select everything. And you're going to go ahead and select all of these and you're going to go ahead and press shift E and make cyclic. Now, this makes it so it's actually going to cycle even past the thing and it actually makes it slightly smoother. And to make this even better for idle cycles, what I do is I'm going to select the head over here. Um, the actually, let's go ahead and select it like this. We're going to select the head, shift select both arms. And we're going to select the uh, these keyframes here. And we're actually going to delay them by about like two or three frames. >> [music] >> And this looks super smooth, guys. This looks super smooth and I've done this in few clicks. All right, and this is how you save This is how you save the poses. Like, the way I showed you how to save these poses is how I've made every
>
> [13:35] single one of these. What you're going to notice though is actually Hold on, let me go into go back Turn this back into timeline. Go into the dope sheet here. And let's say I want to save this again if I didn't have this pose already. >> [music] >> Uh let's Let me actually delete all of these keyframes. So, select all. Create pose asset. We're going to select idle. And I'm actually going to save it to the current file just so I don't mess up my my pose pack. You'll find the link to buy my pose pack down below in the description. I really recommend it to you guys if you if you are serious about animating. It's going to save you hours, especially when you're kind of beginning and you want to make some cycles really fast. You want to make some thumbnail poses or some graphic poses, whatever you want. It's literally I've literally used this for the thumbnail of this video. It saved me time while making it. Saved me so much time while making it. Anyways, let's go ahead and create this pose asset. And what I wanted to mention here is if we go over here to the asset browser again, we're going to go into We're going to change this from user library to current file because that's
>
> [14:37] where I saved it. And it's going to be over here. When you don't You can actually make like catalogs here so you can organize it. But when you don't make a catalog, it's going to go into the unassigned thing. Also, this little star icon here means this is not saved. So, make sure Make sure to watch out for that. You know, cuz you might actually close Blender and your pose assets are not going to be saved, which which could be super annoying. Anyways, [music] what you're going to notice is that it doesn't automatically create a thumbnail for you. So, it's all it's all like empty here. So, what you do is go into the little like circle here, like the settings icon. Zoom out a little bit so you can see your character. I can actually pull this down so we have a little bit more space here. And go over here, scroll down. You're going to see preview, this little this little arrow thing. We're going to capture screenshot preview. And now when we do this, you can see you have your idle animation that's also showing you your thumbnail of it. So super useful once again guys, if you want to download or if you want to buy my pose pack, it's going to be
>
> [15:40] down below in the description. It's $5 on Gumroad. You have all of these really really cool poses here. It's just it's great. Honestly, I use it on a daily basis when I'm making Roblox videos or actually I I know I haven't uploaded for 7 months, but hear me out. I used it when making this video. That's that's what I wanted to you say. I'm not going to go in depth about my pose pack in this video because there's going to be an individual video you're going to get when you buy my pose pack where I explain everything about this so you don't have to worry about that. Let's move on to the next thing that I want to
>
> **[16:13] Stop Motion Style Animations**
>
> [16:14] show you how to do because I feel like this is another yet another thing that really like no Roblox animator in Blender is going to show show how you show you how to do this or at least I haven't seen it or I don't want to discredit anybody, but I haven't seen it. It's basically the way I animate my mascot in the beginning. You can see that it's kind of like this stop motion choppy style that's also used in I think Spider-Verse uses it. I might be wrong, all right, but there's a lot of animated movies and all types of things where this is really used and is really popular. And personally, I think it looks pretty cool. So it you need to know how to do this guys. You need to know. So to save time making animation so I don't actually have to like, you know, animate the whole thing just to once again showing you guys how powerful this pose pack is. I'm already going to make a kick animation in like 4 seconds over here. Just go ahead and select uh each key that I want it to be on or each frame and we've got a very very simple away. We We a very very simple kick animation. It's actually kind of
>
> [17:19] it's kind of slow, so I'm going to go ahead and select all of these key frames. You can just select the summary here and that's going to select every single key frame under it and we're just going to just going to select S and scale this down. Um I'm thinking this is what it should be like. Hold on, let me just make sure I'm in Yeah, I'm in 24 FPS. Very important, guys. Always make sure in 24 FPS. We can make this a little shorter. We're going to make this like 24 frames long. And as you can see we've got a very cool kick animation. But, if we want to make it choppy, this is where the magic comes in, all right? So, make sure you have graph editor pulled up here. What I actually like to do for this is uh pull up the graph editor over here. So, hold up. Select the graph editor here. What I like to do is because I don't I don't know why I just like to have the graph editor here for some reason. I'm I'm weird. But, you can you can obviously just have it here. It doesn't matter. So, select any single point. It doesn't matter. Uh I know this looks like spaghetti, but just select any single point. We're not going to be like changing the easing or whatever. We're going to go to the right here and
>
> [18:23] it says modifiers here. We're going to add a modifier and we're going to select stepped [snorts] interpolation. Now, once you've selected this, press A and that's going to select every single key frame out there. And over here next to the add modifier, we have copy F modifiers. So, we're going to click that and paste and boom, it pasted it to every single uh frame out here. And now if we go back, you can see that it's choppy. Boom, that's it, guys. And you can change over here how many frames you want it to stay on for. So, basically if you're animating on twos, you're going to have two here. If you're animating on threes, you're going to have three here. It's basically how long each frame stays on for and this is just Honestly, guys, this is the secret sauce. This is like the secret sauce, guys. It just works so well. I love the style of animation and especially when you actually learn how to do it correctly. I'm still kind of learning. I am not the best at it but I'm still learning. I'm pushing hard to to be there someday. >> [laughter]
>
> [19:26] >> But this is just so good guys. Let's actually go ahead and loop this just so you can see this a little little more. Yeah, that's a that's a little too fast. >> [laughter] >> But you can see that it is choppy and it looks good when it's not looped. When it's when it gets looped it kind of looks ridiculous but that's literally
>
> **[19:45] Reverting Rig to Default Pose**
>
> [19:45] it. I haven't mentioned this in the beginner guide but to reset your animation is select A or press A and go and select alt G and alt R and this selects and basically refreshes your animation. We can delete these keyframes because because we don't need them anymore. And let me go into the layout here so you
>
> **[20:03] Animating 2 or More Rigs**
>
> [20:04] can see things a little easier and this is where we need to be. So go into layout for this next section. We're going to be I'm going to be showing you how to animate two rigs. So if you have a fight scene or you have a conversation scene or any scene in general that needs two rigs it is very very simple to do. Now what a lot of beginners will do well they will select this or even or even worse they will select the whole thing and select control C and control V. Now what this does is it basically makes a whole mess because you try to move it around the torso moves around. It is just a mess guys. Don't do that. Control Z to undo it and what we're going to do instead guys we're going to do this the right way. So actually notice the hair is not inside of the collection so go ahead and move it in there and right click the collection and select duplicate collection. This is the right way to duplicate this. Now this is not everything this is not all. It's not over yet guys. So move this rig out of the way so we can see the the
>
> [21:06] So as you can see it looks a little different. Now, there's there's some bones here. There's a circle. That's because when you duplicate collections in Blender, it unhides the things that are supposed to be hidden in the in the viewport. Now, there's two icons next to each each object, and that's hide in the viewport and disable in renders. Now, all you need to do for this, because these are not objects, even if you rendered this, this is not going to be shown in the render because it's not an object. It's not like a cube or something. >> [music] >> So, the only thing you need to do here is just select the rig one, actually just select both of these, and also select the first circle here, and just you know, click the little eye icon next to them. And that's it. That's it. You you have your rig duplicated. So, if I have an animation on this, or actually go into once again, go into my post bag. I'm not trying to promo myself that much. It's just because this literally just This is made for this tutorial, guys. I'm I'm telling you. This just saves so much time. So, if I
>
> [22:09] have an animation here, it no longer gets duplicated because it's it's inside of a different or mimicked, sorry. It no longer gets mimicked by this rig because it's a different collection. So, I can have this one Let's say we want the landing pose. So, I can have this one over here right next to this one. It's going to be a completely different animation, and I can now animate my five scene or whatever I want. Also, a good thing to
>
> **[22:36] Moving Rigs Around The Scene**
>
> [22:37] mention is if you're actually moving your characters around, there's two ways of actually moving your your rig around around the scene. Now, the first one is obviously moving it around in in object mode, but there's also, if you go back into the animation tab, there's also this thing that I talked about before. Hold up. This thing over here. You can't really see it too well because it's kind of gray. And this is the root. I guess this is kind of a beginner thing, but a lot of people don't even notice and they they've been animating for some time, but this is basically the root controls the whole body. But, [music] this is very important, guys. Uh this is good for making like, you know, jumps, falls, and runs. So, let's say you want to like move this forward, the So, it's going to run. But, guys, very important. If you're actually moving this like a long way, let's say like you want to move this all the way over there, I wouldn't I wouldn't do it like this. I wouldn't do I wouldn't do it like this uh because it actually you can see these little things. They kind
>
> [23:41] of point to somewhere, right? And what happens is this can kind of become a little bit of a nuisance and every time you're moving the rig somewhere like really far, I would just move it in the object mode. That's just a little tip, guys. It's It's really not that deep. It's just a little tip. Whenever you're moving your rigs, I would just move them like this unless it's a part of the animation, right? Unless it's a part of the animation, then just move them like this. And also, uh in this file, there's auto keying involved. So, you want to make sure that when you're actually moving these, what can happen sometimes accidentally, you can go ahead and go into let's say let's say I I'm like, all right, let me just move this rig, but I don't notice that I'm not on frame zero. And what this does, it it it makes an animation, right? And you usually don't want this and you might be like sitting there for hours like, what is happening? Why why is this like this? It's because you were not on frame zero. Every time you're moving anything in object mode or
>
> [24:44] anything in in a file in a Blender file that has auto keying, you need to keep in mind that every single thing you move, even in object mode, not only in pose mode, it's going to make a keyframe at at at which point you're you're located in the timeline. I hope you understand what I mean by that and we're going to head over into the final section of this
>
> **[25:06] Purple Rig Incident / Missing Texture**
>
> [25:06] video. In the last section, I want to focus on some of the problems you guys were having from from the beginner guide. The most infamous problem was the purple rig. It's like this is like an event in history that has happened at this point. Like it's so so widespread. If you look at the comments of my beginners guide, you're going to see so many people wondering, "Why is my rig purple? Where is the texture of my rig?" And it's the most funny and I don't want to laugh at you guys, but like whoever had that problem, like I just find it funny because it's the most easy fix ever. And what happens or why your rig is purple or why it has a missing texture is because you haven't extracted the files, guys. When you download anything from the internet, it's in a zip file or it's in a RAR file. You have to actually drag that folder, the actual folder, the Blender tutorial tutorial files folder, you actually go ahead and drag it over to your desktop or wherever you want it to be and you just need this this file, this little, you know, R61 text, the
>
> [26:10] actual texture, it needs to be in the same directory. It needs to be in the same location or else Blender is not going to be able to find this. But yeah, that that was a little funny thing. That was probably the most common
>
> **[26:23] Exporting Animations**
>
> [26:23] problem. And the second problem is actually importing the animations and I feel like I kind of did a pretty bad job at explaining how to import these. So, let's go over that again. When you're in object mode, you select the rig, you press N, and you go ahead and scroll. I have a lot of, you know, different add-ons here. You're probably going to have way less stuff, but you're going to go into RBX animations. As you can see, it's vertical, so it might be a little hard to read, but you have this add-on. If you have the Blender tutorial files, you have this add-on. If you don't have this add-on, once again, go ahead and watch the beginner guide. I'm going to show you how it's shown there how to install this, but you're going to need this add-on. And what you do is export animation. Now, some people in the comments were telling others to export animation to file, which this you you can do this, but in my opinion, it's kind of unnecessary because what this does is when you when you press this button, it's going to show up like a little text here, "Baked
>
> [27:26] animation data exported to the system clipboard." So, what you do with this is go into Roblox Studio, and you're going to need two plugins. Basically, one for inserting characters. The best one is Moon Animator. I'm going to explain why it's the best one in a second. So, I'm going to go ahead and insert one with Moon Animator. And I'm also going to show you how to do this if you don't have any play paid plugin. There's also Load Character Lite. Now, I don't really like this one because what it does is if I go ahead and type my name here, [creator's Roblox username], that's what I'm called on Roblox. If you buy my post pack and send me a DM on Discord with proof, I'm going to go ahead and add you on Roblox, all right? So, I'm going to go ahead and spawn my character here, and this is why I don't like Load Character Lite. You know, it doesn't actually put my head in there. Just like it looks weird, dude. There's also another one I found. It's called Load Character something. I'm going to go ahead and leave a link down below in the description, but this one is slightly better. As you can see, it actually puts my head here, and I feel like they're exactly the same. So, what we're going to do is we're going to
>
> [28:28] go ahead and select this one. Actually, hold on. Which one is it? Okay, let me delete these just so it's not confusing. So, the reason the Moon Animator's inserter is a little bit better and it's just slightly better and it's because it actually anchors the parts. So, if if we go into the Blender Animations plugin, it's just to show you "Rig primary part is not anchored. Now, we can quickly see what the primary part is so we know which part to anchor. And as you can see over here, if we just hover over our rig or our model, we can see primary part is the humanoid root part. So, we go into the humanoid root part and we're simply going to anchor this. Anchored. Boom. Now, that's anchored and we can finally insert the animation. That's literally the problem 99% of you guys were having. And all you need to do is just pay attention because it's literally it literally said over there it's not anchored. That's why it wasn't working or that's why it wasn't working for you. I haven't tested it out. But you go ahead and import animation from clipboard and make sure you still have that copied. And what I And what it does
>
> [29:31] is just boom. All right, it plays it plays the animation. That's done. You got your animation in in Roblox Studio. It would have been faster if I wasn't explaining this, but you can literally do this in under 10 seconds maybe. I don't Actually, actually that's a little bit of a over exaggeration. Maybe like 30 seconds. From here, all you do is select the animation priority. This is an idle so I'm going to select it to idle. And we're going to upload animation to Roblox. And we're going to go ahead and title this idle. We're going to save this. And you know, if you have Moon Animator, you can actually go ahead and we're going to make another rig here because the Moon Animator rig is slightly better. We're also going to rename this because it cannot be the same name. I'm going to go into Moon Animator new rig animation. File, import, Roblox, idle, import, okay. And boom. We've got our idle. We've got our animation here. All you need to do is select toggle loop. And boom. That's our Blender animation
>
> [30:37] in Roblox even with the free one even with the free character. I've managed to do it. Uh you just have to hide the name and anchor the part. That's all you need to do, and it's going to be literally the same avatar as you would get from Moon Animator. Super cool, super easy. You don't have to pay for Moon Animator to actually, you know, import animations. Some of Some people thought that's the case, but it really isn't. It just makes it like one step easier. It just makes it a little bit easier if you have Moon Animator, but
>
> **[31:12] Outro**
>
> [31:12] that's all. >> She said she loves [music] the islands. Turn around, I see you shining. Now, [music] now I need you by my side. Can you join me for the night?
