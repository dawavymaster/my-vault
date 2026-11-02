> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "I FINALLY figured out how to add SHADERS to Roblox Studio"
tags: [source/youtube, lesson/video, art-assets]
creator: "@DatBoiEle"
channel: "DatBoiEle"
platform: youtube
url: https://www.youtube.com/watch?v=XMpc2KEwmfw
date: 2026-08-09
upload_date: 2026-08-09
created: 2026-10-24
duration: "8:55"
views: 24931
likes: 1556
comments: 117
video_id: "XMpc2KEwmfw"
transcript_source: "youtube auto-captions"
---

# I FINALLY figured out how to add SHADERS to Roblox Studio

From [[@DatBoiEle Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=XMpc2KEwmfw) · 2026-08-09 · 8:55

**Stats (as reported by YouTube, captured 2026-10-24):** 24,931 views · 1,556 likes · 117 comments

## Summary

Fake "shaders" for crystals: paint a lasso-shape pattern texture, colour it, put it on every face as a Texture object, and scroll it with a short script so the surface looks animated. These are **not real shaders**; it is scrolling texture offsets.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- Paint an abstract shape pattern in Photopea/Clip Studio, then **Ctrl+U** to colour it to match the crystal.
- Upload it and add a **Texture** to each face of the MeshPart (**Ctrl+D** to duplicate per face); match the mesh colour to the texture.
- To animate it, a script changes **`Texture.OffsetStudsU`** over time. He had the Studio AI assistant write it after several tries.
- Layer two textures moving at different speeds for depth.
- He says the idea came from another game's crystal effect.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **Texture** has `OffsetStudsU/V` and `StudsPerTileU/V`; scrolling the offset is the standard way to fake animated surfaces. ✅
- Roblox has **no custom shader support**, so the title is misleading.
- ⚠️ **Review AI-generated code** before using it. A better approach is one client-side loop (RunService.Heartbeat) that moves every Texture, instead of one script per face.
- His claim that you can only upload a texture once the game is **published** was not confirmed in the docs.

## Chapters

- [0:00](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=0s) Introduction to shaders
- [1:23](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=83s) Creating custom textures
- [3:09](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=189s) Applying textures to meshes
- [4:10](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=250s) Automating texture movement
- [6:56](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=416s) Advanced visual effects
- [8:11](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=491s) Showcase and conclusion

## Keyframes

![[DatBoiEle-XMpc2KEwmfw-01.jpg|320]]
*[1:31](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=91s)*

![[DatBoiEle-XMpc2KEwmfw-02.jpg|320]]
*[3:17](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=197s)*

![[DatBoiEle-XMpc2KEwmfw-03.jpg|320]]
*[4:18](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=258s)*

![[DatBoiEle-XMpc2KEwmfw-04.jpg|320]]
*[7:04](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=424s)*

![[DatBoiEle-XMpc2KEwmfw-05.jpg|320]]
*[8:19](https://www.youtube.com/watch?v=XMpc2KEwmfw&t=499s)*

## Related notes

- Art - VFX and Particle Recipes
- Art - UV Unwrapping and PBR Texturing
- Skill - VFX and Particles

Back to [[@DatBoiEle Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Introduction to shaders**
>
> [0:00] Guys, I figured it out. I'm serious. Like, look at this. Look, look. It's not moving. Oh, it is moving. Look at this. I actually cracked the code on this one. Like, look at it moving. Like, like, like, I don't think this is usually something you see in Roblox Studio. Like, how how how am I moving that around this mesh? Like, how am I getting this glimmer shiny thing around this mesh? You might be wondering. And this is what you call a little geometry shaders or something like that. Just shaders. I figured out how to do like these nice looking shaders in Roblox Studio. And you might be wondering, "How did you think of this idea?" Or wait, "I've seen something like this before." Well, that's because I stole it. Yeah. Yeah, I stole it. I didn't steal the asset. I just stole the concept of this from Valorant. Specifically, like this thing right here. So, the reason I'm telling you this is just to be like, go find other games other than Roblox and try to find or think of something new to make. Like these pistols. It doesn't look the exact same, but like I got the general concept of it from this thing right here. Again, I know I didn't get exactly the same. It's not 100% exact same. But, but the idea is still there. It
>
> [1:02] looks kind of similar to it, right? Okay, whatever. But, yeah, it still looks good in Roblox Studio. Also, I was going to do a quick disclaimer. The way I do this is like and not a lot of people are going to like it. The method of how I do this. You're going to figure out what it is soon enough. But, yeah, just watch the tutorial. Yeah, yeah. So, yeah, watch the the entire thing to learn how to do something like this, okay? And maybe then I'll actually get to that disclaimer. Okay, so, how do I explain
>
> **[1:23] Creating custom textures**
>
> [1:24] this? How do I break it down for you to understand how I did this? Well, the easiest way to just this do pop open explorer and then just break it down. Let me just open up it within here and you'll realize it's just textures. But, if you know, or if you don't know, textures are just static images. It's doesn't move. How is it moving? Well, we're going to get to that a little later. First, we got to actually get the texture for it. So, first let's go to Photopea I lied to everyone and told them Photopia. Anyways, so, just new projects. Just add a new layer and now select this tool. What is this called? tool. And just spam like this. So just click and drag and move your mouse like this randomly. This is going to be so boring to maybe some people. So I'm going to try to go as fast as I can with this part. Cuz like it's just boring. Okay, when you get something like this, just select and okay. Okay, so it doesn't it didn't do exactly what I wanted. But this is the actual tactic. This is the tactic. Spam shift and then just do click and click and drag. You see how there's like shapes over here? You can see there's a shape there, shape there. You want to get those all around within the canvas. Okay, there. That's good enough. Jeez, that took me so long. Okay, when you're done, yeah, make sure you have your new
>
> [2:26] layer. And then I don't know let's just do all black. Just make it all black. There. Now you have something like this. It looks kind of similar to what I had earlier with my own texture. So we're getting there. We're going to add a new layer on top of it. Right click it, click the mask. And then just click anywhere randomly like this. We honestly just want some like different values. That's all we're doing right now. Okay, that's good enough. Now we just get rid of the the white background. So just uncheck it. So all of this over here, just unvisible it. There you go. Now you have this. Now lastly we're going to do control U and then colorize and then let's go to the blue. We're just going to get the color that I had in the Roblox Studio. So like like this color is good enough. Now let's just [music] export this into Roblox Studio. All right, here is my texture. Where'd it go? What the heck? I didn't do anything. Okay, there's our
>
> **[3:09] Applying textures to meshes**
>
> [3:09] texture. Okay, now we have our texture. How do we get our 3D model? For this tutorial I'm just going to do a sphere. Like I just just get it. Just get it. You just make it. Yep, it's going to be one of those tutorials where I'm just going to be like, yeah, just do it. Do it yourself. Sorry, I'm sorry. This tutorial is for the shaders. Like the actual texture part, not the 3D modeling. I'm sorry. Okay, anyways, we're just going to skip past that and we're just going to use a a sphere. So in order to upload your texture onto your mesh, I'm going to go kind of fast cuz it's not that hard to upload. It's literally not that hard. So then So just click on your mesh over here. Click the plus icon. Search up texture right there. There's your texture. Now go to properties while clicking texture. And then upload the texture that we just made over here to color map. And it can only be uploaded if your game is actually published. Anyways, then change the size over here. And then we're going to duplicate it. So, then So, they duplicate the texture. Right click, duplicate, and then change the face. So, we did the front already. Let's do the back. You can press Ctrl D to duplicate it. So, then I'm duplicating and doing every other face. There, I did all the faces. Done. There. Now, we have our texture on. Now, let's change up the base color of the mesh. So, it would match with our texture. So, let's just do that blue color again. Now, the final
>
> **[4:10] Automating texture movement**
>
> [4:10] step, where you probably might be wondering, is how do I get the texture moving now? This is the moment where you guys actually might hate me. In order to do this, in order to get it moving, or at least how I got it to be moving, is that I used AI. Listen, I know AI is not good. I'm not a clanker. AI is not good, which I agree. But, listen. Listen. The actual way to do this, to get it moving, is that you have to code it. But, that's where the issue is. I don't know how to code. I can't code at all. So, what am I resorted to? Using AI to code for me. Okay, that doesn't really sound like a good excuse, but like I mean like a lot of people do it. So, a lot of people use AI to do the small things for them. And this is a small thing. So, it's okay, right? Yeah. You know how many times I get like sponsor offers, and all of them are talking about AI? Like And I always reject them. I always reject the AI sponsors. Oh my god. And this one's not even sponsored. Anyways, basically, all you have to do is tell AI to just get these textures, and within its properties, the property of offset studs, just have it always be moving.
>
> [5:13] You know, so just tell code to just constantly move this. That's all it's doing. And then, what kind of AI I use? Well, I just use the one that's pre-built in Roblox Studio. Okay? No actual sponsored one. Just Just use the one in Roblox Studio. Let me Let me rename this to something. So, like text [music] shine. So, then what I just told the AI was like, "Make the cell" Oops. "Make the selected again." Click on this button uh for the AI assistant, whatever. "Make the selected textures and put its name constantly be moving uh using the offset studs U property." I can't believe we're doing a tutorial on to use and do an AI prompt. Is this real? Oh my god, I hate 2026. I know I'm using AI. I'm literally using the enemy. I'm using the enemy on our side, but listen, you got to do what you got to do. And what I want to do is try to get this texture to be moving, okay? Okay, so it's done and it should be working when I test in game. Okay, let's see. Is it moving? It's not moving. Okay, so the AI actually sucks. It's not working. Try again. And this is This honestly happens so many times with the Roblox Studio's AI. You just keep telling it no it
>
> [6:16] didn't work. No it didn't work. No it didn't work. Until it actually works, which is so obnoxious, but yeah, that's just That's just a part of the process. >> [music] >> Keep telling it it's not working till it works. Oh, oh, it made a syntax error. The AI, the computer made a syntax error. What? I don't Can someone explain to me how AI can make an error? It's a computer. It cannot make mistakes. I don't know. I don't care. No one cares. Oh, there you go. It's working now. There you go. Okay, so there you go. There you go. That's basically it. Honestly, the texture is not as good as the one I did, but like it's it's the same steps, ish. But yeah, there you go. Now you got the idea. You now have the gist of how to do geometry shaders. You use a texture thing and then you move it with some offset using code. Now with
>
> **[6:56] Advanced visual effects**
>
> [6:56] that knowledge, let's try to make something even better and something even cooler. All right. So over here I'm trying to make something like fire texture. I don't even know. It doesn't really really look like fire, but at the end it kind of did. It kind of did end up looking fire. I'm just trying to here make it seamless to the texture. And then yeah, I just copy the reference from here and just take its colors and just make it look even more like a fire. And that's pretty much it. I don't even know. I didn't even know if this is even out. Like I just did some kind of like magma fire looking thing and I just prayed that it'll end up looking good. We'll see if it turns out good soon. Okay, now we just put the texture all around the arm mesh and then we get it moving. So yeah, let me just put the texture on right now. You know what? That looks good. Okay. I'm going to go ahead and add some like fire VFX and flip books onto this just to sell it and make it look even better. Okay, wait. This is good. This is actually turning out fine. >> Yeah, the fire foot looks definitely saved this. It's saving it. I definitely needed something to save it in the fire did it. The fire foot looks did it. >> Okay, oh my god. I just want to see it moving now. Okay, I'm going to go off camera and just do the vibe coding to get it moving. I'll show you the final result now. >> Oh, wait. That's actually sick. Wait, I like that. That's good. Okay, I actually
>
> [8:00] really like this method. This geometry shaders, that's what I'm calling it. I'm actually happy that I learned this technique because now I can do so much cool things just like this. This is good. Okay. >> Hope you guys also like it cuz I like it. I really do.
>
> **[8:11] Showcase and conclusion**
>
> [8:11] >> Okay, I can't end the video right here. I got to do like some amazing looking build to end it off. So, let me just do a quick a little quick speed build of me doing something really cool using everything I just made so far. Just to showcase this technique and and maybe I just mashed everything together to try to make something that looks cool and I didn't make something really cool and fleshed out. Who cares? I just mashed everything together, but it still looks cool though nonetheless, right? >> And there you go. I love my geometry shaders. Like look at it. >> Everything looks so cool. I love it. Yeah. Yeah, I'm definitely going to be using this technique sometime in some build of mine. But yeah, that's pretty much it. If you enjoyed this video or if you found it helpful, please consider subscribing, please. Or at least leave a like. Um, comment if you have any questions and that's about it. Thanks for watching. Bye.
