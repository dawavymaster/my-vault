> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "the ULTIMATE stylized tutorial for ROBLOX studio"
tags: [source/youtube, lesson/video, art-assets]
creator: "@DatBoiEle"
channel: "DatBoiEle"
platform: youtube
url: https://www.youtube.com/watch?v=YG-IZoKAaQI
date: 2025-12-13
upload_date: 2025-12-13
created: 2026-10-24
duration: "12:27"
views: 74962
likes: 3793
comments: 109
video_id: "YG-IZoKAaQI"
transcript_source: "youtube auto-captions"
---

# the ULTIMATE stylized tutorial for ROBLOX studio

From [[@DatBoiEle Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=YG-IZoKAaQI) · 2025-12-13 · 12:27

**Stats (as reported by YouTube, captured 2026-10-24):** 74,962 views · 3,793 likes · 109 comments

## Summary

How he builds a stylized, hand-painted-looking scene: paint a brushy base texture, turn it into a custom material, layer Textures on top, model and texture windows in Blender, and finish with lighting tricks. No chapters. The frames that show a Pinterest board of other artists' images and a screenshot of another game were left out.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- **Reference:** collect a mood board (he uses Pinterest) before building.
- **Base texture:** paint brush strokes in **Clip Studio Paint** (any paint app works), then **Ctrl+U** (Hue/Saturation) to make it **black and white** and push the contrast, so Studio can tint it with part colour.
- **Custom material:** Material Manager → new MaterialVariant from that texture → turn the **Organic** pattern **off** and scale it up (**StudsPerTile**) so the strokes read at a distance.
- **Layering:** put extra **Texture** objects on faces for dirt/variation and change their StudsPerTile so the repeat doesn't line up.
- **Trim trick:** reuse one texture for trims and edges by changing a Texture's **OffsetStudsU/V** with StudsPerTile.
- **Windows:** model in Blender, **Smart UV Project**, paint the texture, export, import into Studio.
- **Lighting last:** lower **EnvironmentDiffuseScale** (darker shadows), **Ambient** slightly orange, raise **Brightness**, **ColorShift_Top** yellowish; drop small **PointLights** into shadows to add blue; fake bounce light with a **SurfaceGui** + white glow image (LightInfluence 1) along shadow edges.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **MaterialVariant:** `StudsPerTile` sets texture scale; `Pattern = Organic` randomises tiling to hide repeats (Regular keeps a plain grid). ✅
- **Texture:** has `OffsetStudsU`, `OffsetStudsV`, `StudsPerTileU`, `StudsPerTileV`. ✅
- **Lighting:** `Ambient`, `Brightness`, `ColorShift_Top`, `EnvironmentDiffuseScale` all exist on Lighting. ✅ Note that `Lighting.Technology` is now **deprecated**: shadow and light quality are set with **`LightingStyle`** and **`PrioritizeLightingQuality`**, so older "set Technology to Future" advice no longer applies.
- **Texture resolution:** Roblox supports images up to **4096×4096**, but texture maps on meshes/SurfaceAppearance are limited to **1024×1024**; size textures to the object (≈256 for 5×5 studs, 512 for 10×10, 1024 for 20×20). ✅
- ⚠️ He gets some textures by **screenshotting another commercial game**. That is someone else's copyrighted art; paint or license your own instead.

## Chapters

- No chapters on this video.

## Keyframes

![[DatBoiEle-YG-IZoKAaQI-01.jpg|320]]
*[3:44](https://www.youtube.com/watch?v=YG-IZoKAaQI&t=224s)*

![[DatBoiEle-YG-IZoKAaQI-02.jpg|320]]
*[8:42](https://www.youtube.com/watch?v=YG-IZoKAaQI&t=522s)*

![[DatBoiEle-YG-IZoKAaQI-03.jpg|320]]
*[11:12](https://www.youtube.com/watch?v=YG-IZoKAaQI&t=672s)*

## Related notes

- Art - Map Environment and Interior Design
- Art - Lighting and Post-Processing
- Art - UV Unwrapping and PBR Texturing
- [[YouTube - Kingkade3D - Stud Textures with MaterialVariants]]
- Extras - Lighting Atmosphere

Back to [[@DatBoiEle Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> [0:00] It's tutorial time. Yay. What is this tutorial going to be about? Well, I don't know, but you do because you saw the title and clicked on it. Um, so I'm going to look at the comments and figure out what to do. So, apparently you guys really like my stylized builds and and you really want to know how to make stylized looking stuff. So, what I'm going to do is look up my most recent comment and this guy this guy says to make a stylized building or how to make stylized houses. I can do that. I can show you how to do that because I know how to do that easy. So, I'm gonna be showing you how I made this. I already finished the build. I have like a speed build recorded of me making this and I'll be showing you how I did it. And I'm telling you, making this kind of stuff is fun. It's really fun and it really does not look like Roblox, which is the best part. It doesn't even look like Roblox and it looks really, really stylized and cool looking. Okay, I'm going to show you how I did it. All right, now that we're in Roblox Studio, let's start. But before we do anything in Roblox Studio, we got to find us a reference, something to replicate for this tutorial. Where do I get my reference? I get it from Pinterest. That's how I spell it. Pinterest.com.
>
> [1:04] Get it from there. So anyway, this is my Pinterest just anime drawings and actual like uh houses that are stylized cuz I made my Pinterest act like that by searching both of those things. Okay, so anyways, what we're going to look up is stylized houses. [music] And maybe that will be good. You can see the first reference right here. very first image is the one I replicated >> as a reference cuz cuz I listen listen I copied this because I can't think of something on the spot. I don't know what to make. So I just copied this as my reference and that's what we're going to be doing in this tutorial. Shush I don't want to hear. So I'm just going to scroll through and just try to find something I'm going to replicate that won't take too long for this tutorial. All right. I'm going to be showing you how to make these kinds of buildings. The previous building I showed you was more like a medieval looking house. This one I'm going to do like a fun colorful looking building. So, I'll be showing you how to make this. Now, going back to Roblox Studio. If I'm going to be completely honest, making these stylized buildings, it's mostly done outside of Roblox Studio. So, I'm actually going to start this build in a drawing program, Clip Studio Paint. And you can use any other drawing program, any little program that [music] you use. Yeah. So,
>
> [2:07] anyways, I got to start with a base of the actual building. So, if you see like this building, you can see these weird looking painting strokes. There's also this build, for example. You can see the base of the building is painting strokes. So let's try to replicate that. So yeah, here's a speed paint of me making that the painting strokes. This is not that complicated. You're just doing different values of like an up and down painting strokes. That's all it is. So it's not that complicated. And you can just watch the speed paint to get an idea if you're lost or something. But yeah, it's not that hard. It's really not. And then boom, just something like that. Easy. I just color picked from the reference. And then I just did different strokes of different values of colors. I hope this isn't too complex. But then again, we're making something that doesn't even look like Roblox, so it's got to be a little confusing. But just follow along. Make something like this. Easy. Now, what I'm going to do is just press control U and then just make the saturation completely black and white. And then what I'm going to do is actually just boost the contrast a bit. There you go. Now it's completely black and white and pretty bright. So you want this. This is what we want. Now let's save it. We don't have to make it seamless either. So file and then save. Now we can go back to Roblox Studio and actually start. Now to make this even interesting, I'm going to use the
>
> [3:08] material manager thing. So let's click over here and then to material manager. Click this plus and then add in that material or add in that image that we just [music] made in within color. Now once you put your texture here, just select a part and then click on this button right here to apply the texture. And then there you go. It looks kind of weird right now. What we're going to do is make it so the pattern isn't organic and then just make it bigger. And boom. This will be our base of our building. So just make our general building. Again, this is our reference. So let me just get a similar shape to it. Okay, there you go. Something like that. Now you can see that already looks like it's been painted on like this part. [music] like it just looks like it's been painted, which is what we want. Okay, what I'm going to do now is just change the the lighting or just not the lighting, but just the sun position. Like this part should be in shadow. So, that's what I'm going to do. Now, you can see here in the reference, like [music] there's some nice looking orange colors on this thing. So, I'm going to try to replicate that by using a texture. So, I have this texture right here that I made again in Clip Studio Paint. So, I'm just going to copy it and paste it on top of this and then change the studs per tile here just to make it bigger. Once I have that, now I'm just going to change the color, make it like that orange kind of color. And then
>
> [4:11] maybe I can add in another texture onto it. And boom. There you go. That looks pretty good. And it's not exactly a one to one after the of the actual reference, but I'm just doing what I want to do. Also, I'm just going to note there's probably better way getting this instead of using multiple [music] textures, but for this tutorial, I'm just going to make it simple and just say use textures and stuff. Anyways, now that we have this, let's get the actual windows. Now, for this, since it's like an asset, I'm going to make it in Blender. So, let's first get the shape of the windows. Honestly, enough said. Now, we just need another speed model or a time-lapse [music] of me making the windows. Um, if it hasn't been obvious already, you basically [music] do everything outside of Roblox and then just bring it in Roblox Studio and that's how you get something that looks really good. You really cannot make anything that looks amazing just in Roblox Studio nowadays. Like, if you're going to get a nice looking texture, make it outside of Roblox. Of of course, you're going to have to. And then if you're going to be making an asset, make it in Blender. and then texture it in Blender as well. And then bring it in Roblox Studio, which is what we're doing with this window here. Boom. Now we got the actual objects of the whatever is done of the window. Now
>
> [5:14] we're going to texture it in Blender. Now I'm just going to do a speed paint of me texturing this because that's all that's left. I'm just going to copy the reference. Also, I just want to know why do people hate doing smart UV project? I feel like some people are like, "That's do that's stupid. Don't do that." But I do it. Let me know why. >> [music] >> Okay, that's the window all textured. I'm just going to do something like that. Not too complex. Now for the Now for the closing of the window part. [music] There you go. That's the window closing thing. Also textured. Again, nothing too crazy. There you go. Now, let's just upload this. So, we click file and then export it. Also, make sure you save your textures. Now, we bring these windows into the build and see how they look. Hold up. Before I do that, a lot of you guys in my previous video wanted to know where I got my textures from. It's not that complicated. I go to Valerant the game and then I take a screenshot of
>
> [6:17] like that brick texture. I don't really do this anymore, but And then after you take your screenshot, just take it to some photo editing software. And then I'm just going to get rid of the like the the the other parts that are not in brick cuz I don't want it. And then after you do that, you're pretty much done. Also, yeah, make sure it's in black and white. Pretty much it. Just upload this. Okay, let's go back to putting this window in your build and do the tutorial. Okay, there you go. Bring it into Roblox Studio. We just paste the windows. Now, with these windows over here above, since they're so simple, I'm actually just going to do them in Roblox. I'll just use this base thing that we made as like the material for it and just [music] make it within Roblox. Now, at this point, I'm going to just continue to follow the reference. And also, with the lighting, do not touch the lighting. Leave the lighting alone. First, do the actual build, then do the lighting. Do the lighting at the end. The reason you do this is so you don't rely on the lighting. Some people might think, "Oh, I'm going to have the lighting carry the build." No, that
>
> [7:19] that's not possible. Don't do that. Have the build carry the build, not the actual lighting. The lighting won't do you anything. So, first do the actual build with the default lighting settings and then after you're done the build, then do the lighting. Okay? Just trust me on that. Now, at this point, I'm just copying the reference. No tricks, no tutorial really needed. Just follow what you see in your reference. Again, I'm copying it one to one because for the sake of this tutorial, I can't just think of something on the spot. I got to do something that's simple [music] and easy. >> [music] [music] >> Now, let me show you a trick I do with textures when I do silize stuff. Now, one common thing that I do when doing like textures is, for example, if I want something like this on the edge of this like trim here, and now I'm going to try to achieve that with what I already have. So, let's say I already have this. What I'm going to do is since it's a texture, I'm going to try to make this into this little thing. How do I do
>
> [8:22] that? Let's go to his texture properties and then just mess around with the offset and the studs. So, first I'm going to turn this around. Then I'm just going to like push this down using the offset. So, like I pushed it down, scale this down. And then maybe I'll stretch it out a bit. Move it to the side with the offset. And then boom, just size it down. I just made that big thing into this tiny thing that I can now use for my corner right here, matching the reference. Okay, that's how much I'm going to do. I'm not going to go further than this, but you get the idea. I I hope I really hope you get the idea. Now, we're going to get into the lighting. Again, I didn't touch the lighting at all. It's the default lighting settings, and this is what I have. Now, we get into lighting. Okay, one big thing I realized between the difference in my build lighting wise is that the shadows are so much darker. That's important. You need dark shadows cuz that for some reason just makes your builds look so much better with lighting. So, let's go to lighting and then we're going to lower
>
> [9:24] down environment diffuse scale. This really shows our shadows. You can see if I lower it all the way down, the shadows are there. So, I'm going to lower it down just a bit. Just the same amount as you can see in the reference. So, lower it down. There you go. Same amount. Ambient color is the color of the the shadows kind of. So like if I raise this bit, you can see the shadows are slightly red now. And in the reference, I'm going to just like slightly orange-ish cuz then that will fit with the the rest of the colors. I'm going to get the light point. So it's just hitting this. I'm going to make it invisible. I'm going to make it so it's slightly orange. Also, I'm not going to get I'm not getting a one to one of the reference. I'm just getting the vibe the similar vibe and kind of similar look to the image. I'm going to lower this down a bit. The brightness. Now I'm going to make the brightness up cuz over here you can see it's like pretty white. Like the light is really light over here as well. You can see this is pretty light yellow and mine's not really a light yellow. So let's just increase the brightness. So you can see I increased it matching it sim more similarly. I'm going to change color diffuse top to like a yellowish color. Also I don't know why like the
>
> [10:29] shadows are like zigzaggy. That's just Roblox being Roblox. Roblox is being crap. That's I can't fix that, which is annoying. There you go. Honestly, that looks really good. I actually pretty really like that. I actually really like that. Nice. Now, there's this one thing that I'm realizing with this shadow over here. You can see it's pretty blue, but with my shadow, it's not. It's like not really blue. What we're going to do is just put a point light. So, just put a point line within the shadow that I want to be blue looking. So, let's get that blue color. Okay, there you go. Added in the point lights within the shadows. So, like this is without those lights and this is with those lights. So you can see I'm just adding some color to the shadow areas. And this actually made it look 10 times better. This is so good. Now I'm going to show you my secret little thing that I do with the edge of every shadow to make it look even better. Watch this. So like in the reference at the edge of the shadow, there's this slightly like vibrant color on the edge of the shadow, which I'm going to try to replicate. So you want to get a surface GY that has this glow image to it that's white. And then put it at the edge of it. And then since it's in a surface GUI, I'm going to select it and go to properties and make
>
> [11:31] the light influence all the way to one. So the image is more shown in within the light and less within the shadow. You just want it to be like that. Now let's get that red color. Oo, look at that. I love that so much. Okay, now I'm going to do that everywhere else. [music] And that's pretty much it. Let me do like a quick recap here. So like first put in the point lights within the shadows to add color to them. And then add in the color within the edge of the shadows using the surface GUI stuff. And then lastly, I didn't really cover this, but I just learned this as I was doing this. Collect this rough texture on the edge of every edge of anything cuz then it just makes it look like it's painting strokes, which looks really cool. And that's the end of the tutorial. I really hope you learned something. If not, then I don't know why even follow this YouTube video. Anyways, if you like this video, please consider subscribing or at least leave a like. If you have any comments, tell me them below and I'll try to respond. And that's it.
