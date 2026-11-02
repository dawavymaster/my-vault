> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "The RIGHT way in making Stylized Trees & Plants {Tutorial} [ROBLOX STUDIO]"
tags: [source/youtube, lesson/video, art-assets]
creator: "@DatBoiEle"
channel: "DatBoiEle"
platform: youtube
url: https://www.youtube.com/watch?v=LrHxzOvF0kc
date: 2026-01-02
upload_date: 2026-01-02
created: 2026-10-24
duration: "15:12"
views: 77687
likes: 3174
comments: 90
video_id: "LrHxzOvF0kc"
transcript_source: "youtube auto-captions"
---

# The RIGHT way in making Stylized Trees & Plants {Tutorial} [ROBLOX STUDIO]

From [[@DatBoiEle Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=LrHxzOvF0kc) · 2026-01-02 · 15:12

**Stats (as reported by YouTube, captured 2026-10-24):** 77,687 views · 3,174 likes · 90 comments

## Summary

Stylized foliage from start to finish: paint a leaf/plant PNG, build card-based bushes in Blender with smoothed normals, import as a MeshPart with a SurfaceAppearance for alpha, then make a full tree with the Sapling Tree Gen add-on. He uses Blender 2.9, so some steps have changed in current Blender (see below).

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- **Foliage texture:** paint a plant on a transparent background and erase/fade the bottom so cards blend into the ground. For tintable leaves, paint them **white** and add a slight **Gaussian blur**, then colour them in Studio.
- **Bush in Blender:** plane with the image texture → duplicate and rotate planes into a clump. Turn on **Face Orientation** and flip faces so all the blue sides point the same way.
- **Soft shading:** add a **Data Transfer** modifier copying **Custom Normals** from a UV sphere or plane around the bush (he also ticks *Auto Smooth* in 2.9), apply it, export **FBX**.
- **In Studio:** Import 3D → add a **SurfaceAppearance**: ColorMap = the texture, **AlphaMode = Transparency** (he tries Overlay first), and turn on **DoubleSided** on the MeshPart.
- **Black outlines on alpha edges:** he runs a downloaded *PixelFix* executable on the PNG. Not run here (see below).
- **Tree trunk:** **Sapling Tree Gen** add-on → *Japanese Maple* preset → Levels **1**, ~**16** branches, lower split angle, root flare, adjust radius scale, lower curve resolution → **Convert to Mesh**.
- **Trunk texture:** UV **Project from View**, then texture paint with a square brush (Tile, **Constant** falloff, Cavity mask).
- **Finishing:** two **PointLights**: bluish inside the canopy, leaf-coloured above. He moves parts with the **F3X** plugin.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **SurfaceAppearance AlphaMode:** values are **Overlay, Transparency, TintMask, Opaque**. Use Transparency for cut-out leaves; `Color` tints the ColorMap, which is why white leaves are useful. ✅
- **Texture maps** on meshes are limited to **1024×1024**. ✅
- ⚠️ **Blender 4.1+ removed the Auto Smooth checkbox.** Custom normals (like the ones from Data Transfer) are now used automatically; use *Shade Smooth by Angle* / *Smooth by Angle* if you need angle-based smoothing (Blender 4.1 release notes).
- ⚠️ **Sapling Tree Gen is no longer bundled** with Blender 4.2+. Install it from **Edit → Preferences → Extensions** (extensions.blender.org); it is community-maintained.
- ⚠️ **PixelFix** is a third-party executable linked in the video. It was **not downloaded or run**; only use it after checking it yourself.

## Chapters

- [0:00](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=0s) Create foliage texture
- [1:32](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=92s) Model foliage in Blender
- [3:56](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=236s) Import foliage to Roblox
- [6:06](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=366s) Create tree foliage
- [9:45](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=585s) Model the tree trunk
- [13:37](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=817s) Finalize tree in Roblox

## Keyframes

![[DatBoiEle-LrHxzOvF0kc-01.jpg|320]]
*[0:08](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=8s)*

![[DatBoiEle-LrHxzOvF0kc-02.jpg|320]]
*[4:04](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=244s)*

![[DatBoiEle-LrHxzOvF0kc-03.jpg|320]]
*[9:53](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=593s)*

![[DatBoiEle-LrHxzOvF0kc-04.jpg|320]]
*[13:45](https://www.youtube.com/watch?v=LrHxzOvF0kc&t=825s)*

## Related notes

- Art - Map Environment and Interior Design
- Art - Blender to Roblox Export Workflow
- Art - UV Unwrapping and PBR Texturing
- [[YouTube - Kingkade3D - Three Ways to Make Trees]]
- Skill - Blender and Model Making

Back to [[@DatBoiEle Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Create foliage texture**
>
> [0:00] Hello. Thank you for clicking on this video. [music] I'm very glad that you did. And in this video, I'm going to be showing you how I made all of this foliage, all this greenery and stuff. It's very relaxing here. Okay, I'm going to get straight into the tutorial. For the beginning of this tutorial, we're not actually going to start in Roblox Studio. Instead, I'm going to start in a drawing program. I'm going to be using Clip Studio Paint. Clip Studio Paint isn't free. So instead, you can use Photoia. No download and it's completely free. It's browser. So I'll leave a link in description for Photoia. But again, I'll just be using Clip Studio Paint cuz I like that and it's not that different. Now, first what you're going to need to do is just get like your plant. Maybe something like this. Okay, that let's just use this. I don't know how good this will look, but I'll just do it anyways for this tutorial. So just get something like this. I used a brush that I have from Clip Studio Paint. If you want to get something like this, try to find it in Google images, I guess. So like this is a pretty good one. I looked up stylized plant transparenc PNG on Google images. And I got something like this. So let's also use this as well. Okay. In Photoia, we're just going to
>
> [1:04] obviously delete its background. We want it transparent. Okay, there you go. I changed up the colors a bit so I can just adjust it on my own Roblox Studio. But yeah, something like this. Before you upload this, there's something you got to do. Get the eraser tool and then just like lower its hardness. Erase the bottom part like this. Just fade it in. You have to do this. Just trust me on this because if you don't then you're just going to have like some texture showing at the very tip of your plant. Just trust me on this. Just erase the bottom part like this. Now when you're done just export it and save it as a PNG. All right. Now we use Blender. Just
>
> **[1:32] Model foliage in Blender**
>
> [1:33] know I'm using Blender 2.9 in old version, but it doesn't matter what version you have. I don't think it'll be that. Anyways, now just get a plane mesh right here. And let's upload our plant image. So just go to UV editing and click over here this open button and open up our plant image. I'll just do the Clip Studio Paint one and then I'll do the other version later. Now, let's put the actual texture onto our plane. Click on the red circle, new, and then click on this yellow circle, image texture, and then click on this thing right here, and just open up the plant thing that we just did. Now, in order to see it, click on this arrow right here, and then just click texture. There you go. There's our texture. I know all this may seem like torture and it just takes too long, but the end result is actually worth it. I'm telling you, it's worth it. Now, what I do is just spam this plane around. So, like I want it to look like a plant. Right now, it just looks like a flat thing. So, I'm just going to duplicate this thing around and just try to get a plant shape. And also, what I'm going to do, click this arrow right here. And then click on face orientation. Now, you can see it's blue on this side, but on the other side, it's red. So, as you're duplicating this, make sure all the blues is facing one side and all the reds are facing the other side. So, like basically, if
>
> [2:36] you're going to be duplicating and rotating, don't make it so it's like this. It's red and blue. No, just have it so it's always the same blue side and always the same red side. Keep that in mind. So, anyways, let's continue spamming duplicates. All right. So, this is how mine looks like with the red and blue sides or whatever. But yeah, this is it. I'm actually going to turn it off. So, click this arrow here and then face orientation. Don't need it anymore. And honestly, I don't know why I even chose this plant. Um, I don't know what this plant texture even is. Uh, it doesn't even look like a a bush or plant or whatever. But, you get it. You get it. You're following the tutorial, so it still work. Now, what I'm going to do is just one more secret thing that I do. Click on add mesh and then plane. And then what I'm going to do is select our plant. Click on this wrench icon. Click add modifier data transfer. Click this eyropper. And then click on the plane over here. And then click this square next to face corner data and the arrow next to it. Custom normals. And then you have to do is click on this green triangle and then check this on if it isn't already. Now what this does is just flattens it. So like if I turn it off, this is how it was before and this
>
> [3:38] is it now. It just flattens it which I just I just like more. So I don't like these little shadows that are around. It's annoying. This is better. So now what we're going to do is click on the wrench icon again. Look at this arrow and then apply. Now we can delete this plane. And then now we can export this and upload it into Roblox Studio. So file, export, and I'll do FBX. Before I
>
> **[3:56] Import foliage to Roblox**
>
> [3:57] actually go into Roblox Studio, I'm going to do the other plan very quickly. There you go. Honestly, this one looks better than the Eclipse Studio Paint one, which is crazy. And I got this one from Google images. So, okay, let's export this one now. Ah, this build is beautiful. Just look at all the uh What are you Who Why are you here? >> I don't know. I was just wandering around. >> Well, get out of here. I'm recording a YouTube video. Oh. Uh yeah. Okay. Thank you for leaving. Can we just get back to the video? Please get back to the tutorial. Okay. Back in Roblox Studio. Just click import 3D and then open up the two plant things that we made. All right. These are both the plants. They both look different. I'll be showing you how to fix it. Let's start with this one. So, what we're going to do is just click on the plane and then go to properties and then copy its texture ID. Click the plus next to the plane and then just put in a surface appearance and then go to the surface appearance properties and then just paste what we just copied to color map and then just let it load. Let it load. Let it load. There you go. There's our
>
> [4:58] texture. But we want to get rid of the background. In order to do that, change overlay to transparency. Okay. Yeah. There you go. One more thing. If your plant textures have like annoying black outline on them, you got to use Pixelix. I'll leave a download link of Pixel Fix in the description below. Anyways, to fix the black outlines in your textures, all you got to do is just drag your texture to the Pixel Flick app. A pop-up will show. Just wait till it says you can get out of the pop-up. I know this thing looks kind of scary. It looks like it'll probably give you a virus, but trust me, it doesn't. It's completely fine. I hope so. It's fine. No, it's fine. All right, there. And now I can get out. Press any key to exit. So, I press anything and then boom. And then just re-upload the texture. So like this is how it was before and then this is how it is after. It just gets rid of the black outlines. If you want to keep the black outlines and then just then just skip that. But I don't really want them. So I'm just going to leave it like this. Oh, and lastly check double-sided. So the back side will also show. So that's that bush done. Let me do the same with this one now. And then boom. There's our plans or our bushes. I can now use them in my map. Like boom. Look at that. Oh, that's so good. That is so nice. Look at that. And then I'm going to put the other bush like right over here. Ooh, look at that. I like that. There you go.
>
> [6:02] There you go. So, as simple as that. That's how I make my foliage. It's so easy and nice looking. All right. Now,
>
> **[6:06] Create tree foliage**
>
> [6:07] I'm going to be showing you how people make those trees. You know, those specific stylized trees. I'm going to actually start out in Clip Studio Paint. I also show how to do it in Photoia later in the video. Just keep watching, please. I'm just going to use this leaf brush that I have and try and get my my leaf texture. Okay, maybe this will look interesting. I don't know. Oh, sometimes I just do something random and hopefully it will look good. Who knows? Anyways, let's just make this completely white and have a transparent background. Now, let's save this. Also, if you don't know how to make something like this, I'll show an easier way, I guess. In Photoia, just get the lassel tool. Just right click this right lassel tool and then just make like like leaf shapes. I'm holding down shift right now and I'm just making like shapes of a leaf, you know? I'm going really fast right now. I'm just going as fast as I can. Get all of them selected. Remember, hold shift while doing it. And then just get a brush and then just fill it all in. And then once you're done with your leaf texture, make this like uncheck the background so it's transparent. Select your leaf layer, hold control U, and then just make the lightness all the way up so it's white. You want it white. You want your leaves
>
> [7:09] to be white, not green. White. Remember that. Okay. Oh, and also you can make it slightly blurred to get it fluffy looking. So just go to filter, blur, gaj, and blur. And then just make it a bit blurry, not too much. And again for Photo Pia, it's the same thing. Filter, blur, gaj, and blur. Again, this makes it more fluffy looking your trees. Okay, back in Blender. Delete everything from there. I don't want it. Now, we're going to do the same thing in getting the plane and getting the texture on the plane. UV editing. Click this open button here and get your texture. Red circle, new yellow circle, image, this button, the texture, this arrow, texture, all that. We're just going to spam this and get a bush shape cuz it's flat right now. Also, yeah, again, I'm going to click this arrow base orientation and then try to get like the blue and red sides. Also, this part is important. I feel like most people miss this. just keep rotating like the the bush and make sure it's an overall shape of a circle. Like over here, it's not really circularish. So, I'm just going to select this part, maybe push it out so it's like this. Select this part, maybe push it out like this. Now, it's more like oval or circle or like Okay, there's my bush. This is
>
> [8:13] how it looks like. Okay, it was really quickly done. Now, there's two different ways where you change the normals. It just depends on what you want. So, we have this plane. We're going to do the same thing like we did earlier. So, select your bush, the wrench icon, add modifier, data transfer, ey drop, select the plane, this plane, the button right here, arrow, custom normals, this green triangle, normals, and then check auto smooth. And then boom, it's flat. Now, this is one thing you can do. Another way is I'm just going to duplicate this. Another way you can do it is instead of a plane, just delete this. We use a sphere. So, get add mesh UV sphere. Now, just put the sphere within it like this. Click on the bush. Click on add modifier data transfer eyrop and then select the sphere and then this button right here arrow and then custom normals and then this green thing right here and then make sure it's on. Now I'm just going to go back to the wrench and then apply the data transfer modifier. Now boom, you have two different ways of getting your your like normal shadows. Now just put both of this in Roblox Studio and it will look different. And then just you decide which one you want to use again.
>
> [9:15] Go back to Roblox Studio and click on import 3D and open up our bushes or leaves. And again they look weird. We have to do the same thing that we did earlier when we fixed these ones. Go to its properties. Copy it. Texture ID plus thing next to it. Surface. Oh. Oh. Oh my god. Not surface appearance. Select the surface appearance properties. Go. Paste it in color map. And then overlay to transparency. You get it right. Please say you get it now. And then boom. You can see how different it looks. This one I didn't show in the recording, but it was just another plane mesh, but it was a tilted plane mesh. It's not that interesting. Anyways, now before we
>
> **[9:45] Model the tree trunk**
>
> [9:45] continue further, let's get our tree trunk. So, what we're going to do is go to edit references and then click on add-ons and just search up sapling. And then you can just check it on if it isn't on for you. Also, again, I'm using Blender 2.9, so I don't know if anything's different, but I'm using this one. Now that you got your saplings turned on, we're actually going to go to add and then a curve and then saplings tree genen. Select that. Now, I'm going to show you the settings and to get something good cuz this is this is just a mess. So, what we're going to do is within geometry, click on load preset and then Japanese maple. Now we're going to just change this up a bit more. So switch from geometry to branch splitting. Now what we're going to do is just put levels to one. And then we're just going to lower down the top one over here, 16. And then you want the lower it is the less laggy your tree will be. Now what we can do is just over here split angle the 15 one. Lower it down to bring the like the branches a bit closer cuz I just want that. One thing I want to change is the size of the tree. So what I'm going to do is go to branch radius and then I'm going to make the root flare a bit thicker. So the the root is just bigger. And then
>
> [10:47] I'm going to make the radius scale a bit bigger. So the overall tree is just thicker. And then there you go. You can use something like this. This is pretty good. Oh, and lastly, just within geometry, lower down the curve resolution a bit. So it's also less laggy. Okay, that's my tree trunk. Now this is a curve. We have to make it an actual mesh. So select it, go to object, convert to, and then mesh. Now it's an actual mesh. Now let's actually texture paint this. We'll just do something simple. So just click on UV editing, click on image, new, and then I'm going to just put the star symbol and then two, which means multiply the textures by two. And then just name this uh trunk texture. Let's just get the base of our trunk color. Now what we do is press on the red circle, new yellow circle, image, this button, and then the tree trunk. So this is what we have so far. Not very good. We have to actually make this look better. What we can do first actually unwrap, go to wireframe, and then just select this bottom part right here. Go to an angle where it's like you're probably going to paint on. and then press U and then project from view. And you can just make this big right here in the corner. And then what you can do is go to select invert and then again go to this top view right here and then project from view. And then I'm
>
> [11:50] going to make this on this side of the UV. Now there you go. I basically just said project from view of just the tree trunk and then the actual branches. Again, probably a better way, but for this tutorial, let's just do this. Now you can go to texture paint. What I'm going to do is click on this button right here and then flat. So I just get it flat. And then what I just do then is click on this and then enable cavity so I can see the angles. We got to get a brush texture. So click on this right here. New open. I like using the square brush texture. I'll leave a a link in description of it. Click this button right here. Scroll down texture and then click tile and change it to hue plane. Change falloff to this constant button. And now if I like just paint. There you go. You can see it's painting. Now we get to texture painting. This part there's no really explanation. Just do it. We just texture paint now. So enjoy the time lapse maybe. [music] and there you go. Boom. Look at that.
>
> [12:59] That actually looks fire. That looks so good. Now, make sure that you save this image and then save it. Now, I'm just going to go to layout, click on this area right here, and then texture. And this is how it looks like. Like, h it's not really good looking. So, what we can do is I'm just going to duplicate this. Duplicate it. And then click on add mesh plane. And we're going to do the same thing, just flatten it. So we're going to click on this, the wrench icon, add modifier, data transfer, eyropper, the plane, this button, this button, custom normals, green triangle, normals, check autom. Now we're going to upload both both the non uh uh data transferred version and the data transferred version, and we're just going to see which one we like more. So let's upload them in Roblox Studio now. So import 3D.
>
> **[13:37] Finalize tree in Roblox**
>
> [13:38] So again, this is the nonflatted version with the data transfer, and this is the flatted version. So you can just determine which one you like more. Honestly, this one's looking way better. So I'm just going to use this one. One last tip, you can just bring in the texture within photo p. I didn't edit from there. Like for example, I want more contrast. So I'm just going to boost up the contrast here. So like that. Boom. I made it brighter and just made it so like it's just more higher in contrast. And boom, there it is. Re-uploaded. Just brighter and just better in contrast. And look at that. Look at that texture. We put our leaves on it. Oh yeah. If you want to change the color of them, just go to the surface appearance properties and then change the color right here. Now we just put this on the tree. There you go. Added the leaves on the tree. We got a tree texture. Nice looking. Now the for the secret ingredient. The secret step is adding in lights to it. Light points part here and just add a light point to it. So just click on the plus next to the part and look up the light point or point light is what it's called. I guess you can change the settings by clicking on it and then going to its properties. I'm just going to use the F3X plugin cuz I just like that more. We add two lights. One within here within shadow and one above it. So within the inside one, I'll just do like a bluish kind of
>
> [14:41] color almost purplish, light blue, whatever. This kind of color within the inside shadow. Now for above, you do the color of the leaves and make it pretty bright. There's your tree. That looks so good. I can also put it in my map. I mean, look at that. That's so good. Oh my god, that's actually way better than I expected. Now my map is complete. That looks so nice. I love that. All right, if you found this video helpful, please consider subscribing or at least leave a like. If you have any questions, tell me them in the comments and I'll try to respond. And that's it.
