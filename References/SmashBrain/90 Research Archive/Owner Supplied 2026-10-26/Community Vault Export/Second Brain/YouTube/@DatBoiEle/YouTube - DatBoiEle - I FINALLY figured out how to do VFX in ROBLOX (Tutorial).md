> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "I FINALLY figured out how to do VFX in ROBLOX [Tutorial]"
tags: [source/youtube, lesson/video, art-assets]
creator: "@DatBoiEle"
channel: "DatBoiEle"
platform: youtube
url: https://www.youtube.com/watch?v=JUZFYim0eew
date: 2026-03-29
upload_date: 2026-03-29
created: 2026-10-24
duration: "10:37"
views: 91994
likes: 4042
comments: 132
video_id: "JUZFYim0eew"
transcript_source: "youtube auto-captions"
---

# I FINALLY figured out how to do VFX in ROBLOX [Tutorial]

From [[@DatBoiEle Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=JUZFYim0eew) · 2026-03-29 · 10:37

**Stats (as reported by YouTube, captured 2026-10-24):** 91,994 views · 4,042 likes · 132 comments

## Summary

A tighter flipbook workflow: animate in Clip Studio Paint, interpolate and clean the GIF in ezgif, pack it into a gap-free sprite sheet, and play it with a Custom flipbook layout. The second half is a livestream build showcase; frames showing stream chat were left out.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- Animate the effect as a GIF in Clip Studio Paint.
- ezgif: **interpolate frames** to double or triple the frame count for smoother motion; **remove background**.
- ezgif *GIF to sprite sheet*: choose a column count (he uses **8**) and delete frames so the last row has **no empty cells**.
- ParticleEmitter: **FlipbookLayout = Custom**, size **8 across × 7 down** for his sheet; raise **TimeScale** if it plays too slowly.
- His rule: Roblox VFX comes down to **Beams, Particles and Flipbooks**.
- He sells a trim sheet in his shop; the link was left out.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **Custom layout:** set with `FlipbookSizeX` and `FlipbookSizeY`. ✅
- **Framerate:** `FlipbookFramerate` maxes at 30 fps, so doubling frames beyond that makes the clip longer, not smoother. ✅
- **No custom shaders** in Roblox: true; effects are built from ParticleEmitter, Beam, Trail, textures and lighting. ✅
- "Spreadsheet" in the captions means *sprite sheet*.

## Chapters

- [0:00](https://www.youtube.com/watch?v=JUZFYim0eew&t=0s) Roblox VFX overview
- [1:20](https://www.youtube.com/watch?v=JUZFYim0eew&t=80s) Creating animated textures
- [2:04](https://www.youtube.com/watch?v=JUZFYim0eew&t=124s) Sprite sheet optimization
- [3:24](https://www.youtube.com/watch?v=JUZFYim0eew&t=204s) Implementing flipbooks
- [4:47](https://www.youtube.com/watch?v=JUZFYim0eew&t=287s) Live stream build showcase
- [6:33](https://www.youtube.com/watch?v=JUZFYim0eew&t=393s) Planning advanced VFX
- [7:45](https://www.youtube.com/watch?v=JUZFYim0eew&t=465s) Final project results

## Keyframes

![[DatBoiEle-JUZFYim0eew-01.jpg|320]]
*[1:28](https://www.youtube.com/watch?v=JUZFYim0eew&t=88s)*

![[DatBoiEle-JUZFYim0eew-02.jpg|320]]
*[2:12](https://www.youtube.com/watch?v=JUZFYim0eew&t=132s)*

![[DatBoiEle-JUZFYim0eew-03.jpg|320]]
*[3:32](https://www.youtube.com/watch?v=JUZFYim0eew&t=212s)*

## Related notes

- Art - VFX and Particle Recipes
- Skill - VFX and Particles
- [[YouTube - DatBoiEle - I learned Roblox VFX the FAST way.. heres how i did it]]
- [[YouTube - Kekuzav - Sprite Sheets and Flipbook Animation in UI]]

Back to [[@DatBoiEle Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Roblox VFX overview**
>
> [0:00] VFX, the number one thing to add movement to your games, but also feels like the number one thing that's hard to learn. And why is that? Lack of tutorials? Is it that because no one actually knows how to make VFX? Or is it that Roblox has zero features with VFX? What is that? I don't know what that is. Why is there Where's like a weird blinking Okay. Well, I'm going to figure out some cool VFX by the end of this video. And together we'll figure out the secret of making VFX. I don't What? Like what? Oh, I figured you out. Okay. W Roblox update. Just kidding, no, terrible. Anyways, I already did a VFX video earlier, but that is when I feel like I just knew the bare bones, the beginner level of doing VFX and flipbooks from scratch. So, you want to know the basics of creating a flipbook from complete scratch or basics in using beams? Watch that video first. With this video, I want to improve my VFX skills even more. So, let's get to the next level. And to do that, how about I just listen to the VFX community by following the
>
> [1:03] tips from the comments in my previous VFX video. Okay, there you go. Now, that sounds like a plan. But before I listen to you guys and to learn about VFX, let me show you what I've learned on my own. Cuz I think my process is actually pretty good without learning from anyone. So, here's how I do my VFX so
>
> **[1:20] Creating animated textures**
>
> [1:20] far. All right, I had no idea what to do for my VFX. So, I decided to just do like a water ripple effect, you know, like a puddle or something and there's like lines in the puddle. You know what I mean. Anyways, I'm using Clip Studio Paint to do the animation. You guys also recommended in the comments for my last video to use Krita. I don't I don't know why you guys asked me to do Krita when I already have Clip Studio Paint, but I'm going to try Krita anyways cuz maybe it's better. Eventually soon in this video I'll try Krita. But yeah, here's the water ripple effect. Now, after you made the animation and you saved it as a GIF, before we go to Roblox Studio, let me show you a secret that basically does the in-between [music] frames for your VFX. Meaning I found something that does the VFX for you. Uh Like maybe I cracked the code with this one. Let me show you guys. Just look up GIF to spreadsheet and then cuz we need
>
> **[2:04] Sprite sheet optimization**
>
> [2:05] it in a spreadsheet of course. And then just open up your GIF animation, load it. And then once you're here, before you actually This looks pretty mid because I I ruined it, but whatever. Once you're here, click on more tools and then check this out, interpolate frames. This basically makes it so like if your animation isn't smooth enough, it'll smooth it for you. So, just interpolate it. You can double it or triple it, whatever. But it's basically just makes it more smoother. You can see how it was before and this is it now. It's smoother. This is a terrible example, but I'm telling you it actually helps out a lot. And then you can save this. Now, with this, there's like a white background. I want it to be transparent. You can also do that. So, click on more tools again and then do the remove background right here. And then submit. And then there you go. As you get's rid of the It gets rid of the background. That's good. Now, I'll just save it again. Now, go back to the GIF to spreadsheet and then just open up the one that was interpolated and the background's removed. Upload it. Now, hold on. Actually, once you're here, you have to figure out what your column number's going to be. To figure it out, click on frames right here and you can see 1 2 3 4 5 6 7 8. And if you go down here, you can see there's gaps here like there there's none over here when there should be. You don't want that. So, just remove this last one and boom, you have
>
> [3:07] like a proper square or rectangle, which is what we want. And then yeah, make sure to save it again if you adjust something. All right, so now I know my column should be eight and then convert to spreadsheet. There you go. Like I have a nice square rectangle and there's no gaps. So, this is good. This is perfect. Now, let's save it. And I'm just going to keep it completely white. There you go. Now, go back to Roblox
>
> **[3:24] Implementing flipbooks**
>
> [3:24] Studio and now we need a flipbook. So, I'm just going to look up flipbook in the toolbox cuz I'm too lazy to get it on my own. I'll just duplicate one and then just delete the rest cuz I don't need them. I don't need them. So, now we have this one. Now, within the particle emitter properties of the flipbook, copy these settings. I don't want to go through each and single one of them. I don't want to be one of those tutorials that are like, "Okay, so just change this to that. Change this to that." Like this is getting already boring. Like come on. Just look at the screen and copy it. Okay, good. Whatever. Now, we're going to upload the spreadsheet texture that we got. All right, when it's uploaded it looks kind of weird cuz it's because we have to change one thing. If you remember, our column was 1 2 3 4 5 6 7 8. So, it's 8 by 1 2 3 4 5 6 7. So, 8 and 7. Remember that. So, we have to make our flipbook layout custom and then do eight across and then seven going down. And boom, there you go. Now, it looks normal, but it's slow. So, I'm just going to increase the time scale. And boom, there you go. There's like my water ripple effect. Now, if I put that on water, it would look something like that. That's nice. Now, if I had like multiple of them, and boom, something like that. Something quickly like that looks pretty good. I like that. You know what? That's a flipbook. Yeah, that's a
>
> [4:28] flipbook. Imagine if like Imagine all the possibilities I could do with this. Like now that you know this method, you can do like any kind of VFX that you want. Like let that sink in. And it's actually crazy. Now, that was a lot. That was just covering flipbooks. I feel like flipbooks are just like the hardest part to learn. So, that's why it was a lot. Now, what's left with VFX is like particle emitters and beams and you
>
> **[4:47] Live stream build showcase**
>
> [4:48] wind. Let me showcase those with another build of mine. Cuz using those three are a lot more simpler. So, as usual, I'm going to first do a speed build of the actual build and then I'm going to put on the VFX afterwards. For this build, it was actually a live stream. That's why you can see like a chat like a like a typical chat at the top left and then there's also like Discord bubbles cuz I had people talk within my stream. So, yeah, this was a live stream that I did of doing this build. And it turned out pretty well. It turned out pretty okay, I must say. I really like how it turned out. And if you guys want to join my live streams, like I usually stream Friday or Saturday. It's not every Friday or Saturday, just every so often. My Discord server does notify when I do a live stream. So, you can just join my Discord server, which is linked in the description, if you want to join my live streams. And also, hold on. Could you just tell that I have a stuffy nose? Like throughout this entire video, I have a cold, which is so bad timing. I swear to god, every time I record a video, I I'm always sick some for some reason. I don't know why. My voice usually isn't this nasally, but today it's really nasally cuz I got a stuffy nose. I'm sorry. But yeah, that's pretty much it. So, I'm just going In this live stream, I basically just covered like every single thing that I usually do when doing builds, like going into
>
> [5:50] Blender, texturing stuff in Blender, and then just bringing it into a showcase build of mine. But I really cooked with this one. Like I genuinely cooked a lot with this build. It really feels like an actual 2D painting, which is what I was which is what I was trying to go for. Like you can see by the end of the speed build, you'll see like this build was really really good at making and coming across as a 2D painting, which is perfect. I think the speed build is about done. And then some like off-camera mining, off-camera retouching, I got this. Look at the wind. Look at the butterfly moving. Look at the cape flag, whatever, moving. It's really good. But wait, I feel like I didn't use enough VFX. Now,
>
> **[6:33] Planning advanced VFX**
>
> [6:33] I got a lot of movements in this showcase. I reached my goal of getting enough movements. But I feel like I didn't use enough VFX. Like there isn't really any flipbook in this showcase. It's more predominantly showcasing like the wind and using smart bones rather than actually doing VFX. So, how about I give it another go? I'm going to quickly do something that's completely using VFX and have that be the showcase. So, let's give it one more go where again I use flipbooks more. Before I do that, I feel like I should brush up what and how to make VFX. Like what kind of big games do it themselves? Like outside of Roblox, people do VFX using shaders and do it procedurally. Like I don't know I don't know I don't know how it works, but they use like weird things to get it to work. Something about shaders, something about procedure, I don't know. But I don't have to know because Roblox doesn't have that feature. Roblox doesn't have shaders in terms of like procedural VFX making. So, that's that's not an option. I can't really do that. I'm literally just resorted to just using beams, particles, and flipbooks. And I think that's the only three to
>
> [7:37] making VFX. If there's more, tell me them in the comments, but I don't think so. So, let's just continue with those three, beams, flipbooks, and particle emitters for this next build. Okay, this
>
> **[7:45] Final project results**
>
> [7:45] next build is probably not going to be as good. Okay, like one nice build is probably enough, right? Yeah. Okay, so we're just going to focus more on the VFX. Like I want to try to do some sort of VFX like this. Like look at that. It looks so cool. Maybe more movements. I'll figure something out, but something like this looks really really nice. If I'm being quite honest, I feel like if I'm going into something, I should have some idea how I'm going to do it. And with this, I have zero idea how I'm going to do it. Um But we're going to I'm going to try to figure out as I go. I actually have zero idea how I'm going to do this. Well, well, I told myself I'm going to do it, so I'm going to do it, I guess. Now, I started to use Krita for the animation like you guys commented for me to do, but I couldn't figure it out. So, I'm just going to go back to Clip Studio Paint even though probably Krita is better. Anyways, I'm doing like this back part. I don't know what it's supposed [music] to be, but you know what I'm making cuz you can see it in the reference. And I'm just wobbling it a bit with the liquify tool as the GIF animation. Now, here I'm doing the animation of the lightning strike, which is pretty fun to make. I like this. So, I don't know what else am I supposed to talk here? I don't know. It's a lightning strike. I'm doing the animation for it. You got it? Okay. Now, before I add in the VFX, [music] I of course got to do the actual build for
>
> [8:49] it. So, over here, I'm just doing a speed build of doing the actual build. And guess what? I made all of this with just one single trim sheet texture. And guess what? That texture, I'm selling it in my shop. So, if you want to make something like this completely with the same textures, again, I'm selling it. It's in my Kofi shop, which is linked in the description below. So, if you want to buy this texture, go get it there. Um yeah. Now, here it goes, the fun part, adding in the VFX. Yeah, this is pretty fun to make. Like it's like so rewarding. I did the animation for it and it took so long to get it right. And I'm finally now adding it in. Like for the lightning thing, [music] it was kind of like finicky to like rotate it around because it's not an actual object. It was like a beam. So, it was kind of it was kind of hard to do. Not even a beam, it was a particle emitter. So, yeah, like rotating and sizing the lightning strike was kind of awkward, but I got it to work anyways. And I'm actually about done with this now. So, let's see the final result where the VFX is finally the center of attention. And there you go. That honestly turned out a lot better than I expected. That's actually really nice. It looks a lot like the original, so I'm kind of glad with what
>
> [9:51] I made here. Pretty cool looking. I actually really like the flipbook that I did with the the lightning. I actually like carried it kind of. I'm really glad about that. Yeah, there you go. I did it. Now, I feel like I finally understand how to make VFX. If I'm being completely honest, there's probably more to it. And obviously obviously there's more to learn, like using meshes as VFX in animations or using tweening within scripting. But from what I've learned with this video, I think it's a good foundation or a sufficient process to get what my main goal was in the beginning, which was just to add some movement to my Roblox builds. And I got what I wanted. Anyways, if you found this video entertaining or helpful, please consider subscribing. We got to get to 100k subscribers. If not, then maybe leave a like. And thanks for watching. Bye.
