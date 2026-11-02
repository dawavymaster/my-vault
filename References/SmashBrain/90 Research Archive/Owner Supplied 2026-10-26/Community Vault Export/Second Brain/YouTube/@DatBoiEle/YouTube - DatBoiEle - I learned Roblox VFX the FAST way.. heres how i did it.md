> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "I learned Roblox VFX the FAST way.. heres how i did it"
tags: [source/youtube, lesson/video, art-assets]
creator: "@DatBoiEle"
channel: "DatBoiEle"
platform: youtube
url: https://www.youtube.com/watch?v=l8wZp4JHXjw
date: 2026-03-14
upload_date: 2026-03-14
created: 2026-10-24
duration: "12:59"
views: 148589
likes: 7113
comments: 281
video_id: "l8wZp4JHXjw"
transcript_source: "youtube auto-captions"
---

# I learned Roblox VFX the FAST way.. heres how i did it

From [[@DatBoiEle Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=l8wZp4JHXjw) · 2026-03-14 · 12:59

**Stats (as reported by YouTube, captured 2026-10-24):** 148,589 views · 7,113 likes · 281 comments

## Summary

Stylized environment VFX for a forest scene: a waterfall made from layered Beams with hand-drawn scrolling textures, hand-drawn flipbook particles, wind lines and falling leaves.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- **Waterfall:** start from a Beam (he grabs a "light beam" from the Toolbox), set **Transparency 0**, equal **Width0/Width1**, swap in a hand-drawn white water texture, set **TextureSpeed**, and fade transparency at the bottom. Stack several beams with different textures and speeds.
- **Flipbook art:** draw a short looping GIF (flipanim.com, later Clip Studio Paint).
- **Sprite sheet:** convert with ezgif *GIF to sprite sheet* on a **4×4** (or 8×8) grid; remove the background in Photopea.
- **ParticleEmitter:** Texture = the sheet, **FlipbookLayout = Grid4x4**, **FlipbookMode = PingPong**; fix Rotation and **SpreadAngle** so the drawn effect faces the right way.
- **Wind lines:** a curved Beam with a circle/streak texture. **Leaves:** a leaf particle (Toolbox).
- Rocks and props are texture-painted in Blender to match.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **Flipbooks:** layouts **2×2, 4×4, 8×8 or Custom**; `FlipbookMode` supports **Loop, OneShot, PingPong, Random**; `FlipbookFramerate` maxes at **30 fps**. Leave transparent spacing between frames, and expect low-memory clients to turn flipbooks off. ✅
- **Particles:** max **400 particles/s per emitter (100 on mobile)**; lifetime capped at **20 s**. ✅
- ⚠️ Toolbox beams and particles are free models: check them for scripts before using them.

## Chapters

- [0:00](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=0s) The quest for better VFX
- [1:48](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=108s) Creating a stylized waterfall
- [3:43](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=223s) Mastering flipbook animations
- [8:07](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=487s) Building the scenery
- [9:13](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=553s) Finalizing effects and build
- [12:28](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=748s) Final showcase and conclusion

## Keyframes

![[DatBoiEle-l8wZp4JHXjw-01.jpg|320]]
*[1:56](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=116s)*

![[DatBoiEle-l8wZp4JHXjw-02.jpg|320]]
*[3:51](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=231s)*

![[DatBoiEle-l8wZp4JHXjw-03.jpg|320]]
*[8:15](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=495s)*

![[DatBoiEle-l8wZp4JHXjw-04.jpg|320]]
*[9:21](https://www.youtube.com/watch?v=l8wZp4JHXjw&t=561s)*

## Related notes

- Art - VFX and Particle Recipes
- Guide - Beam and Trail VFX
- Skill - VFX and Particles
- [[YouTube - Kekuzav - Sprite Sheets and Flipbook Animation in UI]]

Back to [[@DatBoiEle Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] The quest for better VFX**
>
> [0:00] I want to learn VFX animation, cuz I don't really know how to do VFX. Is this going to be hard? Is this going to be easy? I have no idea. No, it's definitely going to be hard. I don't know what I'm saying. Also, sorry if my mic sounds bad. I I figure out my mic later on the video. And there's no way in hell I'm re-recording this intro, so you're just going to have to deal with it for a bit. My terrible mic. Okay. Also, I don't know how to do a VFX animation because I'm a builder. I'm not like an animator or or a scripter or anything. I build in Roblox. I make Roblox sceneries. And you now may be wondering, "Okay, why does a builder want to know how to make VFX?" Well, that's because really good scenery has like some nice animations, some nice VFX stuff. So, basically, I want to level up my building skills and add some movement to my builds. And if I want to add some movement to my builds, I got to learn how to make some VFX. And I'm And I better figure out how to do it by the end of this video. Okay, well, this is going to be annoying and hard to do, but I really want to do it. So, okay, let's just start with the VFX. Okay, I don't even know where to start. I have to watch like a YouTube tutorial, right? Okay. Oh my god. All of like the VFX tutorials I've seen, they just covered
>
> [1:01] the basics on how to use the particle emitter. I know how to use particle emitters. What What do you think I am? 5 years old? Like, you really think I need a tutorial on how to change the size of a particle emitter? Like, the button's right there. Why do I need a tutorial on that? Come on now. Also, the tutorials don't really show how to get the textures or how to make the textures. They They just say get it from a texture pack and then you figure it out from there. Like, no. I want to learn how to do VFX from complete scratch, so I know how to do it completely myself. And so I can make it completely custom. Like, I don't I don't want to just take from a texture pack like these tutorials are telling me on YouTube. So, I'm kind of on my own on this one. Or maybe I'm just not finding the right YouTube video tutorials for VFX, but I'm going to have to figure out on my own. The only VFX It's not really a VFX, but the only VFX I know how to do is making waterfalls, like the stylized waterfalls. I learned how to make that.
>
> **[1:48] Creating a stylized waterfall**
>
> [1:48] Let me Let me actually just make a like a stylized waterfall really quickly, just so I can get like my bearings. And maybe I'll end up using this waterfall in my final build. I'm going to start out making a VFX of something I already know from scratch. So, I start out with a light beam cuz I'm too lazy to add a beam myself, and then I just edit it from here. So, then yeah, zero transparency, make the width the same, and then here's my starter for my waterfall. Let's Let's make it so it doesn't face the camera. Okay, there. Now I put my waterfall texture onto this thing. Unlike other VFX YouTube tutorials, I'm actually going to show my process in making the textures for the VFX. So, over here you can see the references to the right, and I'm just copying this part specifically. So, yeah, there you go. And then right now I'm making it I'm just doing it all in red, and then afterwards when I'm done I make it white and make the the background of it transparent. Now here I'm doing the second layer, which is just the edges of the texture, or the edges of the waterfall. So, yeah, I'm just showing my process here. There's nothing like crazy. Okay. All right. Okay, after making these textures, I now just apply it onto this light beam. Again, you don't have to look up a light beam. You just just add a beam to it. I
>
> [2:51] I get lazy and just look up light beam to get the beam. Okay, whatever. So, first I'm going to add this texture onto it at the base. Boom, there's the base added. Okay, there's its color, and I put its texture speed on. The base is done. Now for this one, I'm just going to like duplicate it and then put the texture. Okay, like that. I'm going to duplicate it once more and just do a different color. There you go. Okay, this is actually looking really nice. And then we add this thing right here to the edges. Once again, I'm just going to duplicate it and put the texture. Okay, there I made it lighter, and I'm putting and I'm putting it just on the edges. Okay. Yeah, there you go. Okay, I'm going to do the transparency, make it so the bottom of it just fades. Okay, that's it. Okay, that looks that looks yummy. I like that. There you go. There you go. I like that. Okay, so that's how I deal with my waterfall VFX. Now let's get into more like different kind of VFX, cuz I feel like this is at least for like the building world this is kind of basic for doing VFX. I want to do something more interesting. Maybe Maybe I'll Maybe I'll I'll figure something out, cuz I actually have nothing in mind to do for a VFX. But, there's that one.
>
> **[3:43] Mastering flipbook animations**
>
> [3:43] Do you want to know what I really want to do? You really want to know what I want to do for a VFX, cuz there's actually something I do have in mind. I really want to do flipbooks. Like flipbooks, if you don't know, it's basically just doing an animation, like a actual GIF animation. GIF, GIF, I don't know, I don't care. Don't badger me in the comments about that. So, one of these things, they just use a series of like different frames. I think this is called like a sprite sheet. So, they use the like animation sprite sheet, one of these, to make this. And with this like feature, with this thing, flipbook, it feels like the step one, the bare bones of to make any kind of animation you want, any kind of VFX you want. I really need to gain the knowledge of how to make this. And if I figure this out, then I can actually do whatever I want for the effects for my sceneries. So, I really got to unlock this skill, and we're going to figure out together with this video. Cuz one, I actually have no idea what software to use to get a sprite sheet like this. Like, I don't know any softwares to get animation. Do you guys know? Cuz like, if you know, then tell me in the comments what software to use to make animation like this. Cuz I need to know. Cuz I'm I'll just figure out something out. I'll figure something out right now. Cuz I
>
> [4:45] don't know. Cuz last time to make an animation, a sprite sheet, I used this program. It's like a program. a browser, flipanim.com. And I And I made it just a water foam animation. This looks so mid. It looks It worked out. It worked out fine. But like, it was It just didn't look professional. Like, it didn't look clean. This looks a little choppy, but it was the best I could do, cuz it's the best like app I found for sprite sheets. Again, if you guys have a good website or software to make sprite sheets, please let me know. Also, it can't be pixels. I need it to be like actual drawings. How about I give this site one more chance? Like, I'm going to do I'm going to do like a fire animation, and hopefully I know how to do that. I'm just going to do this like on my own, so this is probably going to look really, really terrible. Hello, can I like move the fourth one over here? Well, hello? Let me move it. I just want to move it. Move the fourth one right There you go. Why didn't it work? Okay. >> Okay, there's the end of the fire
>
> [5:55] animation that I did. This is really mid, but I really just want to get some flipbook animation for this video. And maybe I'll do something even better later on in this video. But yeah, I'm probably never going to use this for an actual build, but it's good practice, right? So let's just try to use this now. Anyways, save. All right, so let's download the GIF. So yeah, right click it and save image as. And then after you've downloaded the GIF, go to this website easy.gif. Literally all I did was look up GIF to sprite sheet and it's the first one. And then make sure the custom grid is either four or eight. So just make it four eight. If it's a long GIF, then do eight. If it's short like mine, then do four. So there you go. Here's my 4x4 GIF that it made. And then I save it. And then once it's saved, go to some photo editing software. This one, Photopea. And then um it was like this. So I just opened it up. Get the wand tool. Make sure its tolerance is high. And just delete the grid background cuz you don't want that in your animation. And then boom, there's my sprite sheet. So I now I just save this. Now we can import this to GIF or a flipbook. So I just looked up in the toolbox flipbook and I just got this. Uh so I'm just going to duplicate one of
>
> [6:58] them and then open it up. And then I'm going to have it so the grid is 4x4 cuz I don't need the column thing four. And then now just import the texture. Okay, I just imported it. Come on, please look good. Please look good. Please. Oh. Okay, wait. Hold on. I thought I adjusted it a bit. Instead of one shot, I'm going to do ping pong. Okay, why is it why is it like they need they need to fix this. Please come on. Be fixed and look normal. Like why is the rotation all over the place? Spread angle, don't want it to spread. Okay, there you go. There I fixed it up with the settings. These are These are the settings that I have. You can just look at them and copy it so it just looks normal for you as well if you're following along. Boom, I nailed it. That's how you do like VFX kind of stuff like with flipbooks. But would I ever use this for like a build of mine? Uh maybe. Probably not. But it's it the principle like the same principle is there, the same steps is there. So now I know how to do it when I actually want to do it. Right? Okay. So, there. Guys, it's not that bad. It's really not that bad. Not But again, like I said, now that I know how to make this, I can actually make something really good. So let's do that now. Let's make something really good
>
> [8:00] now. Cuz like I feel like I have to end off this video with at least a nice build using VFX or else it's not a banger. So, I'm going to do that. Okay,
>
> **[8:07] Building the scenery**
>
> [8:07] so here's like a time-lapse, [music] a quick speed build of me making some scenery. And then I'm going to get into the VFX part. I have this new way of doing speed builds where I'm just going to show like the entire build process in one angle cuz I think that'll just be interesting. And also this is a showcase build meaning it's not an actual game. So I want you to see in this angle at all times. So that's why I'm making a speed build where you just see this angle at all times. And I think it's interesting. Also, whenever you see anything that's red, that's me selecting it so you know what I'm actually like moving and in placing as the time-lapse goes on. Also, you're not going to believe it. Um this actually crashed like my the video file crashed. So I had to crop the bottom half of of the entire speed build cuz that bottom part is just completely corrupted. So I had to crop that out which also explains why the bottom part of this speed build there's like some rainbow flashes. It's cuz it it got corrupted. Yeah. It's not a Duffel Lily speed build unless a video file gets corrupted. It's so annoying. [music] I think it's cuz my computer is just weak. I don't have enough storage and all these video recordings are like an hour long. So maybe all those combos just makes it so it's bound to just crash at some point. Come on. Like why? Why does it have to do Why does it have to happen to me? It's frustrating. Oh, it looks like
>
> [9:10] we're about done with the time-lapse. So let me get to the VFX now. Okay, so now
>
> **[9:13] Finalizing effects and build**
>
> [9:13] I'm going to add in some VFX. I'm going to add in the waterfall I made earlier. I've been thinking of like adding it up here. I think that'll look good and I just make it so like the water goes all the way down. I think that looks good. I'll probably do two of them. I think that'll look good. I like that. Okay, I think that's good. Okay, I like that. Now I want to add in even more movement. Maybe I'm going to add like leaf particles coming down. So like water goes down here and then leaves would fall down from here like a nice movement of going down. Okay, there you go. I got the leaf particle. If I'm being completely honest, this leaf particle I got it from the toolbox cuz I'm too tired to make one completely from scratch on my own. I mean, come on. I could have made it myself, but like it's right there in the toolbox. I would have If I were to make it myself, it would have been the exact same from getting it from the toolbox. Okay, I'm going to make some wind line uh like VFX. And in order to do that, I'm going to do something like this. Just hear me out. Like doing some circular thing like this. Okay, there. Making something like this. And then I'm going to remove the background so it's transparent. And then just make it white, of course. So, there you go. I'm going to save this. And just hear me out. Watch this. This is going to be my wind. Okay, I got that light beam and I just curved it so it's like
>
> [10:15] this. Similar to like how a wind is, right? So, now we just import that circle thing that we just made. Okay, there you go. It looks weird, but hold on. Now we just have to increase like the length of it. And boom, there you go. Aha. Aha. Okay. See, I didn't I cook? I told you I'd cook with this one. Okay, it's not the It's not amazing, but like it looks like wind lines. And if it looks close enough, then I'm happy with it. And so should you. Now, just place this around. And now I'm wondering if I want like the wind to go like here or something. Maybe. Maybe. Maybe I want that. Okay, now I want to do this part. Um what do you call this? Like the cauldron, the the dome, whatever that holds the fire. I want to just do the fire VFX now. So, also at the same time, I didn't show you guys the my process of hand painting the uh middle stone thing. That's my bad. But I will show you my process of hand painting this dome for the fire. So, I'll show this dome thing. And then I'll get to the VFX part of it. Also, for those like hardcore game devs that build a lot that makes a lot of tons of assets, don't come after me in the comments for texture painting only in Blender. I know a lot of people texture paint within Substance Painter.
>
> [11:17] If you don't know what that is, it's basically the Photoshop for 3D assets. And texture painting in Blender is kind of weird. But I'm doing it here. Don't bother me about it. I don't care. I don't care. I do have Substance Painter, I know. But I choose not to do it. For stuff like this, I'm okay with doing it in Blender. Sometimes, yes, certain assets I'll make in Substance Painter, but with this one, I was like, I don't care. I don't I don't want to, so I'll just do it in Blender. And I did the texture painting all in Blender. But, some people would say it actually is impressive. It's really impressive that I did this all in Blender instead of texture painting in Substance Painter. So, how about you take that? Texture painting in Blender is weird. It's actually just impressive, not weird, though. Sorry for like blabbering. I'm actually psychotic. Anyways, now here I'm doing the VFX for the fire animation. This part was so difficult. I decided to just animation within Clip Studio Paint instead of that FlipAnim website. This was not This was honestly not that different from the FlipAnim website, but I still got something better because I actually had some brushes to use from the Clip Studio thing. Um, all I'm going to say is I I got so tired at this point that I did something that's just kind of mid again cuz I just didn't want to do anything any anymore. But, it actually turned out
>
> [12:20] pretty okay, I would say. It's done. All I had to do was place in that fire within the cauldron thing, and I'm done. It's done. So, let's look at the final product together now, shall we? In 3, 2,
>
> **[12:28] Final showcase and conclusion**
>
> [12:30] 1. Ah. You see all that movement, all the VFX? It just makes the scenery so much better. If you enjoyed this video, please consider subscribing or at least leave a like. If you have any questions, tell me them in the comments, and that's it. Bye.
