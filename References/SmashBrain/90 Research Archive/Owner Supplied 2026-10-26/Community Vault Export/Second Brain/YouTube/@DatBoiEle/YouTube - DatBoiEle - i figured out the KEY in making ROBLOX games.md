> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "i figured out the KEY in making ROBLOX games"
tags: [source/youtube, lesson/video, art-assets]
creator: "@DatBoiEle"
channel: "DatBoiEle"
platform: youtube
url: https://www.youtube.com/watch?v=gm9oRyYl0Jc
date: 2026-02-18
upload_date: 2026-02-18
created: 2026-10-24
duration: "16:50"
views: 33526
likes: 1561
comments: 105
video_id: "gm9oRyYl0Jc"
transcript_source: "youtube auto-captions"
---

# i figured out the KEY in making ROBLOX games

From [[@DatBoiEle Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=gm9oRyYl0Jc) · 2026-02-18 · 16:50

**Stats (as reported by YouTube, captured 2026-10-24):** 33,526 views · 1,561 likes · 105 comments

## Summary

He tries Substance Painter for stylized Roblox assets: a rock texture built from fill layers, grunge masks and mesh-map generators, then a blocky stylized terrain modelled in Blender, textured the same way and imported as MeshParts. Conclusion: the paid app helps but you don't need it. **Sponsored:** the intro is an ad for DM Productions; the promo code was left out.

## Key numbers and steps

*Steps and settings as taught by the creator in this video; corrections are in the next section.*

- **Bake first:** in Substance Painter, bake the mesh maps (he uses 4K) before anything else, or the generators don't work.
- **Base:** fill layer with a base colour.
- **Variation:** second fill layer with a black mask + a grunge mask ("BnW" type); adjust balance/contrast; add **Blur Slope** and **Sharpen** filters for a painterly look.
- **Grass on top:** fill layer, black mask, **Light** generator (colour on upward-facing areas).
- **Shadows:** **Ambient Occlusion** generator. **Highlights:** **Curvature** generator on the edges.
- **Hand paint** over it with a square brush, then export **base colour only**.
- **Terrain in Blender:** blocky boxes → bevel (**Ctrl+B**, vertex bevel **Ctrl+Shift+B**) → merge vertices **M → At Center** → **Smart UV Project** → FBX.
- **In Studio:** import, add a **SurfaceAppearance** and set its ColorMap (he says "surface GUI" but means SurfaceAppearance). A flat-normals version via Data Transfer looks stylized but goes dark when rotated.

## Verified against docs (create.roblox.com / docs.blender.org, 2026-10-24)

- **SurfaceAppearance** takes **ColorMap, NormalMap, RoughnessMap, MetalnessMap** (plus emissive); he only uses ColorMap. Roblox normal maps must be **OpenGL tangent-space**. ✅
- **Resolution:** baking at 4K is fine inside Painter, but **texture maps on meshes are capped at 1024×1024** in Roblox, so export at 1024 or smaller. ✅
- Bevel, Merge and Smart UV Project are standard Blender operators. ✅
- Substance Painter is a paid Adobe app; the price he mentions (~CA$260) is his own figure, not checked.

## Chapters

- [0:00](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=0s) Introduction
- [1:06](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=66s) Buying and learning the basics
- [2:21](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=141s) Stylized rock texturing
- [4:20](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=260s) Detailing and hand painting
- [6:23](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=383s) Exporting to Roblox
- [8:00](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=480s) Modeling stylized terrain
- [10:22](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=622s) Texturing the terrain
- [12:29](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=749s) Advanced terrain detailing
- [14:01](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=841s) Final import to Roblox
- [16:09](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=969s) Is it worth it?

## Keyframes

![[DatBoiEle-gm9oRyYl0Jc-01.jpg|320]]
*[2:29](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=149s)*

![[DatBoiEle-gm9oRyYl0Jc-02.jpg|320]]
*[6:31](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=391s)*

![[DatBoiEle-gm9oRyYl0Jc-03.jpg|320]]
*[8:08](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=488s)*

![[DatBoiEle-gm9oRyYl0Jc-04.jpg|320]]
*[12:37](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=757s)*

![[DatBoiEle-gm9oRyYl0Jc-05.jpg|320]]
*[14:09](https://www.youtube.com/watch?v=gm9oRyYl0Jc&t=849s)*

## Related notes

- Art - UV Unwrapping and PBR Texturing
- Art - Blender to Roblox Export Workflow
- Art - Map Environment and Interior Design
- Skill - Blender and Model Making

Back to [[@DatBoiEle Profile]]

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> **[0:00] Introduction**
>
> [0:00] Substance Painter, the app that everyone has been telling me to justify, cuz it'll be life-changing and it'll make my process so much faster. And what does that even mean? Do you guys think I build slow? Like, huh? Also, this video is sponsored by DM Productions. If you're ever struggling in making assets or like you just can't follow the tutorial, you can just skip it and buy assets or an entire map from DM Productions. They have Roblox maps, tons of different asset packs, some bundles, or some fully scripted Roblox games right here, all within the DM Productions website. So, go ahead and check out their store. And before you make a purchase, remember to use the code [promo code removed] for 25% off of any order. Thanks again, DM Productions for sponsoring. Going back to the video, what's the key in making Roblox games look good? Cuz right now, I've only been using Blender, and people say it's strange that I just use Blender to texture paint. It's like cuz it's like it's not like the industry norm and it's it's getting kind of annoying so I understand. So I think it's time I figure out and use Substance Painter and maybe then I'll find the key into making Roblox builds.
>
> [1:02] >> Hey guys and welcome back. I'm going to be trying to learn [music] Substance
>
> **[1:06] Buying and learning the basics**
>
> [1:06] Painter. >> Now let's bring our model into Substance Painter. >> Now this is going to help me get up to the next level. >> That was over that was a little over simulated. Um if you don't know what Substance Painter is, it's it's basically the texture painting app. It's basically like the the Photoshop for 3D assets. Like, it has layers, tons of free assets and brushes. I can easily make my process and texturing so much easier. So, it's crazy to think that I haven't even got Substance Major yet. It's so incredible. I can't believe I haven't thought of just getting it. All right. So, why am I still yapping here? Let me just get it then. All right. Let me download it. All right. Are you kidding? Substance Painter is $260. Canadian dollars. Is it really that much? That is so much. I How am I going to get that? Do I even have the money for that? Do I do I even make enough on YouTube to make to get something like that? The answer is yes. Let's buy it. Jing buy. Oh my god. Now I have Substance Painter. This is so cool. All right. The first thing I want to make is stylized terrain. They look cool as heck. And you know, I'm going to want to make something like this for my builds.
>
> [2:09] So, let's figure out how with Substance Painter. Now, before I get into that, I have to figure out how to use this app. So, let me just follow this tutorial and I'll tell you what I learned and then I'll get into the good stuff.
>
> **[2:21] Stylized rock texturing**
>
> [2:21] Okay, after several hours, I think I think I got it. So, let me just open up a sample model if it will load. Hello. Hello. There you go. Okay, so there's my frog. Now, we're going to do something called like procedural texturing where it basically textures it for you. Let me show you. So, basically, again, I'm just going to cover how to use this app and show how people make anime/stylized Roblox maps. So, if you're curious how they do it, I'll cover it now. What I'm going to first do is just delete everything here and then change material to a base color. Now, we actually texture this. So, to not bore you, I'm going to like quickly go over this or I'm going to try to go quickly. So, just get a filled thing right here. We're going to make this a rock texture. So, let's get the base color of a rock texture. Uh, I think that is good. Let's do that color for the base of the rock. Now, we're going to add some color variation. In order to do this, it's easy. We're going to add another one of the fill. And then, we're going to look up B and W like the car. Click on this texture right here. Click on that and drag it right onto that thing. Did you get it? Okay. Now we're going to lower its balance and increase its contrast. Something like that. Then we're going to select the color right here. I mean the circle right here. Change its color to like a darker color of the original that
>
> [3:24] we had. So maybe something like that will look good. We're going to click on this right here. Right click it. Uh add filter. Click on this. And then add a blur slope. And then this just adds like a this just adds like a cartoonish filter just to make it more stylized looking. And that looks pretty nice. And now what I'm going to do is just going to hold alt and then duplicate this. Select this right here, the BMW car or whatever. And then change the scene. So click random. And then I'll just leave it like that. Select this. I'm going to put underneath it. Then I'm going to change the color. Make it like the default original color. But then I'm going to desaturate it. Something like that. So boom. There you go. You just add some like color variation. Actually, I forgot some filters. Let's add another filter. Let's do a direction filter. So that's basically what Substance Painter really is. You just do a bunch of these stuff and like adding filters, adding overlays within it. So I just added a blur filter. Now I'm going to add another filter over this and let's add the sharpen one and then increase that sharpen. Now it looks like it's painting strokes. It's just a bunch of that within Substance Painter. And that's called procedural texturing, I think.
>
> **[4:20] Detailing and hand painting**
>
> [4:20] Okay. And then boom, there's like our base done. A base of the rock done. Now I'm going to add grass on top of it. And guess what? It's going to be so easy. Watch this. We add another one of these bucket things right here. I'm going to put it above. We're going to add in a black mask to it. Add a generator. And then we're going to add a light generator to it. Position it so it's only hitting the top. change its settings here a bit and then we're going to make it a green color and boom. You can see it's like grass on top of it. So easy. Now we know how those styabs devs make their builds. It's literally it's done for them. What the hell? That is so nice. And then I'm going to duplicate this and just do it again, but get a lighter color of the of the grass. Just like that. Okay, I feel like one thing that I'm missing here is like the shadows. Like the dark areas aren't really dark enough. And it's a good thing that this app has that for you to get the shadows. Watch this. Add another one of these. Let's add a black mask to it. And now as I add another generator, but this time we're going to do ambient occlusion. Select false. And then you just change up the setting, change the color. So let's select this. And let's get that shadow color that we want. And then boom. Like the shadows already done for me. Lastly, let's do the highlights, which is everything is the exact same,
>
> [5:22] but instead of using ambient occlusion as a generator, we're going to use curvature. Okay. And that's pretty much it. And also, if you're wondering, if you're like doing this on your own and you're wondering why aren't the curvature and the ambient occlusion working for my model, I'll get to that cuz there's actually something you're supposed to do beforehand for it to work. The reason why I didn't show this step is because this Toad sample already done it for us. Now, honestly, I want to show off like the best part within this app. Like, not just that it made all of these like textures for me right away, but I can also go over it all and hand paint it. So, like I can click on this right here and then add in some changes that I want myself. Like I feel like this area, it's a bit like not good. So, I just want to cover it a bit, just a little less. Or like I didn't do shadows good enough. So, I'll put my own shadow right there. Maybe like a a softer shadow right here. Some stronger highlights like right here or something. Add some like light to the bottom of the ball like that. Maybe some green to the bottom of it. And yeah, there you go. There's like me hand painting over it, which is basically hand painting everything [music] over. I just use the colors that I already made here and I just go over them and just make everything more defined and just better looking. And then boom, this is the finalized final result. So again, very
>
> **[6:23] Exporting to Roblox**
>
> [6:24] quickly, get your base color, add some variation colors like that, those two, and then add some grass on top, and then add some more lighter grass on top, and then add your shadows, and then add the highlights, and then paint over everything manually to just make it look better looking. And then that's it. That's literally my process so far from what I learned with Substance Painter. Now, let me export this to Roblox Studio now. So, file, export textures, select Toad right here, or whatever your thing is named. And then you can select what you want to export. I'm just going to export the color which is just like the this part right here. So, I'm just going to do the base color. Now, export. Also, I don't really have the mesh of the toad. So, I can do export mesh here as well. Okay. Now, we just import it into Roblox Studio. Okay. Let it load. Okay. There you go. The the texture didn't load. Whatever. I'll just add it in myself. So, add in a surface appearance within it. Go to properties and just upload the color map, which is just the texture we save. There you go. The base color. Create. And there you go. There's like the model already textured and looking nice. Also, why the hell am I in like R six animation when I'm in R15? What is this? an update. Anyways, there you go. There's like the texture all done. It looks so good. Looking nice. Look at that. And this didn't even take
>
> [7:27] me that long. And it looks so good. Dang. Substance Painter is really the key. Substance Painter is the key. Now that I just covered the basics and fundamentals on how to use Substance Painter, that's all we need to know on how to make something of our own. I'm going to go ahead and create some stylized terrain just like how those anime/ stylized Roblox games do. following the same similar steps I did with this frog here and you know the same layers and stuff and let's see how it goes. Let's see how it turns out. So, I'm going to try to recreate this with only Substance Painter. I don't think it's even possible. Let's just see. Now,
>
> **[8:00] Modeling stylized terrain**
>
> [8:00] I'm going to start out in Blender and I got to make my actual like rock shape, my terrain shape. Now, um I'm pretty sure people use ZBrush to like sculpt their terrain using different brushes that they have, but I don't have ZBrush. That's like another That's like another $800 that I have to spend, which I don't want to do. I already spent about $300 on Substance Painter. I'm not going to spend another on ZBrush. Uh, who do you think I am? You think I'm Mr. Beast? I don't have that kind of money. So, yeah, we're just going to just do this. What am I making? I don't like this. Let me start over. Actually, what I'm going to do is I'm going to do like a rough shape, which is just squares or rectangles for like my rock and my terrain. So, like there, that's like step one, just getting the boxes. And then step two is I actually just shape it to like an actual triangle like mountainous shape. Just like that. Just get these double tap R and rotate it or just press R once. Make them all facing upwards like an actual like hill or mountain. I think I make like a I make like a mini mountain. That's what I'm trying to do right now. All right. And now that's step two.
>
> [9:05] Trying to get that terrain shape that you want. Almost getting there. And then now step three, you got to use these different tools [music] to make your rock just look better or your terrain look better. So the different tools that I use is like press an edge, press Ctrl +B, or select a verticy and press control shiftB to get like that. And then the other thing you can do is select two vertices, press M, and then click center or the other ones. So all of those different tools, try to use all of them that you can to make this look better and less boxy looking. and boom, there you go. Now it looks less blocky, more rock looking, which is pretty good. I like that. And I could have skipped all of that with just some ZBrush brushes, but I don't have ZBrush. And maybe I could have used some Blender brushes as well within the sculpting mode, but I don't have that. So, we're just going to leave it like this. And this looks pretty nice. I like this. Now, one last thing I actually like
>
> [10:06] doing is checking this on, selecting vertices, and then I like just for some reason just changing up the shape a bit, making it more interesting. See, now that looks way cooler than what we had before. It's just nicer looking. Okay. All right. There you go. There's like my rock texture all made. Pretty interesting looking. Pretty cool looking. Before we actually export, we
>
> **[10:22] Texturing the terrain**
>
> [10:23] have to UV unwrap it. So, just select it. Actually, just go to UV editing, then select your object, switch to edit mode, and then press A and then U and then click smart UV project. and okay. And there you go. Now it's unwrapped. We're just going to do that. Now we can click on file, export, and save as an FBX. Now, back in Substance Painter, let's open it up. So, file, new, and then select, and then open up our terrain that we made in Blender. And we can do in 2K uh as a resolution. Then, okay. Now, we just do the same similar steps that we did with the frog. Really remember to switch the material to base color. And then, now we just again do what we did with the frog. Base color, some color variation. Now, as you can see, when I add light, it doesn't really do it right. That's because we didn't like bake the actual mappings that it needs in order to do the light and stuff. So, basically, what we have to do is click on this little croissant right here. Now, once you're here, just click on here and just do let's do 4K. That's it. Make sure all of these are just checked on. It's fine. We can leave them on. Then, just click bake selected textures. And then just let that load. Now, it has all of these mappings to now be able to use the light generator
>
> [11:26] lights. And there you go. As you can see, now the light is actually working. change its color. And that's pretty much it for the grass. We're going to again hand paint over everything to make it look better. Now, some ambient occlusion. There you go. Just change the color. Now, I did a little trick here and added two light generators, one on the left and one on the right to act like shadows to [music] add more dimension to the actual terrain. You know, little tricks like that using a light generator. You can also just figure out and use other generators to get cool tricks like this. But yeah, I did that. And yeah, that is basically it for the procedural generating. Now, we just paint over everything. Or you can just leave it here if yours turns out really amazing and doesn't have any thing wrong with it. But for me, I'm always going to hand paint it. Also, I just look up square and I go to this one, click on this square brush, and then I uncheck this, check this on, put this all the way down, and then to change the color, of course, just go down here, right here, and then boom, just start texturing now with your digital pen. So, yeah. Now, I'm just going to do a cleanup of it. So, I'm going just do a speed paint of this so you can see the cleanups that I do in case you're confused.
>
> **[12:29] Advanced terrain detailing**
>
> [12:41] Oh, I almost forgot adding curvature. Curvature is the one that really makes it look like a rock. Let me add curvature. What am I doing here? Curvature is basically like the highlights. Yeah, curvature is the thing to add to make it look like a rock shape. And I I almost forgot it. Okay. All right. That's basically the paint over done. So now, one last thing you can do, you can go to these brushes here and then just add something to just make it better looking. Like for example, to make the rock look rough. You can add some of these like splotches. Maybe it will help out. It's subtle, but uh it could make it look rougher. Or just get like random brushes like this one and just do a subtle like stroke just so it looks more rough. the rock. And then for like a stylized look, you can also add like these scratches just to make the again make the rock look sharper or something. And you can also add that little like line thing on the grass here. There's also this like leaf brush that you can just use on the actual grass itself. All right. Okay. I think that's it. So like the final step is basically just
>
> [13:43] adding effects from the different brushes that you have for free. And this is without those effects and this is with those effects. You can see there's little things making the rock look even rougher. I'm adding some little blue leaves on top of the grass. Oh, was the final step. And that's pretty much it. There's my terrain. Now, we just upload this to Roblox Studio. So, file, export
>
> **[14:01] Final import to Roblox**
>
> [14:02] textures. You can do the normals and roughness. I didn't touch that though cuz I didn't want to go too advanced with this one. I'm just going to do the color map. Also going back to Blender, you can upload it like this or you can do a different version where you just add a plane mesh and then basically we're just going to select your terrain. Go to this wrench icon, add modifier, and then we're click data transfer, select the select the eyropper, then the plane right here, the flat plane check button right here, and then custom normals, green triangle normals, and then check this on if it is if it isn't. And then that is done. And now you can just apply the modifier, delete the plane, and now you basically have like a flat version with no shadows and stuff, so it looks more flat and cartoonish. Or you have this version. And yeah, basically you have two different versions that you can upload and put on the texture and see which one you like more. So let's export both of these to Roblox Studio. Okay, we just export both of them. Let's make this smaller. And again, the texture didn't load. We'll just add it on ourselves. So surface GUI and then just upload the color map. We just let it load. There you go. There's our terrain. Now I'm going to do it to the other one. Now again, they look basically the same. The flat version and
>
> [15:05] the not flat version. The only issue is with the flat version is when you rotate it like this, it gets dark, which is weird. The unflat version won't do that. So yeah, you can choose either way. The one we just flattened it with the shadows or the non-flatted version. This one looks good. I like this one. But yeah, now we can have this with our build. Hell yeah. There you go. That looks so cool. All of that and it's in Roblox. Like imagine if my character wasn't standing there. Now, I also just add in some like foliage that we have or that I have. And boom. There you go. Something like that. Like now that doesn't even feel like Roblox. That is so nice. Look at all that. So that's how they do it. That's how you do it. That's the key to building amazing in Roblox and making this stylized kind of stuff. You need substance pain. I guess that's the that's the what everyone was missing. And if you're wondering where do I get this kind of foliage that you have? Well, I'm actually selling my foliage right here in my Kofi. I'm going to leave a link in the description of where you can get my foliage along with our sponsor of the video, DM Productions, where you can also get different kind of
>
> [16:07] assets. Okay, there you go. I finished it off. That is it. So, there you go. I
>
> **[16:09] Is it worth it?**
>
> [16:11] know I'm making it sound like Substance Painter is the key or the secret in making your games look nice, but maybe I'm just wrong. It's not really the key. It's really just something you get if you want to level up your skills in modeling or building a Roblox Studio. Regardless, you could still get amazing stylized maps by just getting assets from the toolbox or some websites. So, what is the answer to the key of making amazing builds? At the end of the day, you don't really need to buy an expensive app to make stylized stuff. People usually just find assets anyways. Or you could really just do it all in Blender like I did. If you like this video, please consider subscribing or at least leave a like. And that's it. Bye.
