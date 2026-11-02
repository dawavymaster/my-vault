> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make UGC in 2025 - Santa Hat"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, business-growth, topic-avatar-characters, topic-modeling-blender, topic-monetization, topic-publishing-growth]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=PsDoJOCogrY
video_id: "PsDoJOCogrY"
original_title: "How to Make UGC in 2025 - Santa Hat"
date: 2025-12-08
duration: "11:31"
duration_seconds: 691
views: 1859
likes: 81
comments: 8
chapters: 7
quality: keep
quality_score: 34.4
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make UGC in 2025 - Santa Hat

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=PsDoJOCogrY) · 2025-12-08 · 11:31 · 1,859 views · 81 likes

> [!warning] Staleness check
> This video is 320 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[theicedguy-PsDoJOCogrY-01_00006s_introduction.jpg|480]]

## Summary

He makes and publishes a **rigid UGC hat** (a Santa hat) end to end:
- Blender modeling with Subdivision and Displace for the fur;
- optimization under the **4k-triangle** limit;
- texturing in Blender or Substance Painter;
- fitting with the **Accessory Fitting Tool**;
- a custom thumbnail with the **UGC Custom Thumbnail Tool**;
- uploading and publishing.

Some of the fee and texture claims are now **out of date**; see the API check.

## Key steps

1. **Setup:** import a Roblox rig into Blender with 2 reference images.
2. **Blockout:**
   - a circle, extruded and scaled along an axis (**S + axis**), with Auto Smooth and manual loop cuts;
   - a cylinder with the top and bottom deleted, closed with **Grid Fill**;
   - **Subdivision Surface** plus a **Displace** modifier with a Clouds texture for the fur, then apply both;
   - **Ctrl + A** to apply scale.
3. **Keep two copies** (high and low) if you'll bake.
4. **Optimize under 4k tris:**
   - delete hidden faces;
   - **Alt**-click a loop and dissolve it;
   - **Ctrl + Numpad +** grows the selection;
   - **LoopTools → Circle** to round loops;
   - check **Face Orientation** and flip any red faces with **Alt + N**.
5. **Texture in Blender:** join the parts (Ctrl + J), use a "Roblox color board" palette image as Base Color, and place each part's UVs on a colour with **Project From View**.
6. **Or texture in Substance Painter:**
   - auto-unwrap with the Roblox SurfaceAppearance template;
   - bake and apply a smart material;
   - light and dark dirt-mask variants, with manual shading on the brim;
   - he uses a **Baked Lighting** filter to bake normal, roughness and metal detail into the colour map, then exports colour only.
7. **Studio:**
   - scale the hat down before export, then import it;
   - add an R15 rig (Load Character Lite or Moon Animator);
   - **Avatar → Accessory Fitting Tool**: type **Hat**, fit it to the head, choose **"Generate Legacy Part Accessory"** (as shown), and apply.
8. **Fix the fit:** adjust the Handle's mesh scale and the **HatAttachment `CFrame`** (not WorldCFrame). Test in both R6 and R15 games.
9. **Thumbnail:** use the **UGC Custom Thumbnail Tool** plugin to frame it. Get this right first, because **you can't change the thumbnail after upload**.
10. **Upload:**
    - list it as an avatar item, type Hat, owned by you or your group;
    - he turns off the AI data-sharing option;
    - pay the upload fee, then in Creator Hub set **up to 5 tags**, the title, description and price (he recommends the **price floor**), and publish.

## Settings and values

| Step | Value (as shown) |
|---|---|
| Fur | Subdivision Surface + Displace (Clouds texture), applied |
| Budget | ≤ 4,000 triangles (rigid accessory) |
| Loop rounding | LoopTools → Circle |
| Flip normals | Alt + N |
| Fitting | Accessory Fitting Tool → Hat |
| Fit tweak | Handle mesh scale + `HatAttachment.CFrame` |
| Upload fee (his claim) | 750 Robux; see the API check |
| Publish (his claim) | 1,500 Robux |

## API check

- **4k triangles** is confirmed: rigid accessories can't exceed 4k triangles (Creator Docs, rigid accessory specifications).
- **The thumbnail can't change after upload**: confirmed ("Once you upload an asset, you can't modify or change an asset's thumbnail"). Custom thumbnails must be made before publishing.
- **Upload fee (out of date):** the current docs list **80 Robux per submission**, or **500 Robux** for items with an emissive mask, plus **government-ID account verification**. The video says 750.
- **Publishing advance:** **1,500 Robux** for a non-limited Hat is confirmed. It is refundable through publishing-advance rebates.
- **"Roblox only uses the colour map" is out of date:** current texture specs allow PBR SurfaceAppearance maps on rigid accessories, with a **256×256 budget for non-albedo maps** and colour textures up to 2048². Baking lighting into the colour map is a style choice, not a requirement.
- **"Generate Legacy Part Accessory":** this option isn't named in the current Accessory Fitting Tool docs, so the label may have changed. The AFT builds the `Accessory` hierarchy and attachments automatically.
- LoopTools is an **extension** in Blender 4.2+ (Get Extensions), not a built-in add-on toggle.
- The 5-tag limit, the price floor and the data-sharing toggle are from the video and weren't verified here.

> [!info] Self-promo
> Mid-video, he advertises paid hat commissions through his UGC group. The contact details are left out of this note.

## Chapters

- [0:00](https://www.youtube.com/watch?v=PsDoJOCogrY&t=0s) Introduction
- [0:21](https://www.youtube.com/watch?v=PsDoJOCogrY&t=21s) Modeling in Blender
- [2:29](https://www.youtube.com/watch?v=PsDoJOCogrY&t=149s) Preparing for texturing
- [4:30](https://www.youtube.com/watch?v=PsDoJOCogrY&t=270s) Texturing in Blender
- [5:40](https://www.youtube.com/watch?v=PsDoJOCogrY&t=340s) Substance Painter tutorial
- [8:59](https://www.youtube.com/watch?v=PsDoJOCogrY&t=539s) Importing to Roblox Studio
- [10:06](https://www.youtube.com/watch?v=PsDoJOCogrY&t=606s) Uploading and publishing

## Keyframes

![[theicedguy-PsDoJOCogrY-01_00006s_introduction.jpg|360]]
[0:06](https://www.youtube.com/watch?v=PsDoJOCogrY&t=6s)

![[theicedguy-PsDoJOCogrY-02_00029s_modeling-in-blender.jpg|360]]
[0:29](https://www.youtube.com/watch?v=PsDoJOCogrY&t=29s)

![[theicedguy-PsDoJOCogrY-03_00157s_preparing-for-texturing.jpg|360]]
[2:37](https://www.youtube.com/watch?v=PsDoJOCogrY&t=157s)

![[theicedguy-PsDoJOCogrY-04_00278s_texturing-in-blender.jpg|360]]
[4:38](https://www.youtube.com/watch?v=PsDoJOCogrY&t=278s)

![[theicedguy-PsDoJOCogrY-06_00547s_importing-to-roblox-studio.jpg|360]]
[9:07](https://www.youtube.com/watch?v=PsDoJOCogrY&t=547s)

![[theicedguy-PsDoJOCogrY-07_00614s_uploading-and-publishing.jpg|360]]
[10:14](https://www.youtube.com/watch?v=PsDoJOCogrY&t=614s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- [[YouTube - Kingkade3D - Make and Sell UGC Accessories]]
- [[YouTube - RobloxCreators - How to make a bag on Roblox]]
- [[YouTube - RobloxCreators - How to create shoes for Roblox (using auto setup!)]]
- TikTok - dminer_rbx - AI UGC Accessory with Nilo
- Art - Rigging and Animation for Roblox
- Skill - Blender and Model Making
- Commissions and Freelancing
- [[YouTube - TheIcedGuy - How to UV Unwrap Anything in Blender]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=PsDoJOCogrY&t=0s) Introduction**
>
> Do you want to learn how to make your very own Roblox UGC hat and make thousands of Robux in a single day? Well, look no further because in this video you'll learn how to model, texture, and upload your very own UGC. All you need is Blender. And if you really want, you can also use Substance Painter because I go over how to make the texture in both programs. So stay tuned. Now, enough wasting your time. Let's boot up Blender and begin. To
>
> **[0:21](https://www.youtube.com/watch?v=PsDoJOCogrY&t=21s) Modeling in Blender**
>
> start, I import a Roblox rig and a couple of references. I would recommend at least two references, preferably with different perspectives. Then press shift A and drag in a circle. Using this extrude and do a rough block out of the hat. Try to keep the proportions and rotations accurate. Remember that this doesn't need to be perfect yet. It's just a block out. So, we'll add more details to it later. Also, the time-lapse speed is at 400% for anyone who's wondering. Now, I add a shade auto smooth modifier and turn up the angle slightly so it becomes smooth. Then, I noticed that the width of the hat was slightly messed up, so I adjusted it along an axis. You can do this by pressing S for scale and pressing one of the axis keys XYZ. After that, I tried beveling the edge loops, but since it causes too many weird errors, I decided to smooth it out manually by adding loop cuts and slightly adjusting the position and scale.
>
> If you get a weird shading around the center, it's because there are too many different loop cuts in space. So, just try to spread them out while maintaining the original shape. Most of the time, modeling was just tweaking the shape. So, take your time and make something that you're happy with. When you're done, add a cylinder and scale it to the reference size. Then delete the top and bottom faces because we're going to replace it with the grid fill. This will help with the topology when we add a subdivision surface modifier. And adjust the grid fill so that it fits the cylinder. Then add a couple loop cuts into the cylinder so it creates a little better topology as well as scaling it down to make it a little less flat. As a quick tip, topology are faces and vertices that make up the surface of the mesh and it should usually be squares of about the same shape. This helps for shading and adding modifiers in the future.
>
> Anyways, shade smooth and add a subdivision surface modifier. And if you use substance painter to texture, add another subdivision surface modifier. And now it should be slightly round at the edges. Now we want to add the random fluff type effect. And we do this through a displacement modifier and set the texture to clouds. And also make sure to apply the scale of the object by pressing Ctrl+ A. Then turn down the displace modifier strength until it looks good to you. Remember, you can only learn by doing, not copying. So, try to not absolutely follow exactly everything I show. So, you can become independent and grow on your own. Now,
>
> **[2:29](https://www.youtube.com/watch?v=PsDoJOCogrY&t=149s) Preparing for texturing**
>
> if you're using Substance Painter to texture, duplicate this model and press H to hide it. Because if you have Substance Painter, we'll be baking in details of the higher subdivided model into the lower one. If you're using Blender to texture, you don't need to do this. Then make sure the modifiers you have on the shown model are one subdivision surface and one displacement map and then apply both. All right, now is a good time to do a little optimization. Because Roblox UC limits hats to 4,000 tries, we will be removing some faces that won't be seen. Also, to select the surrounding faces like I am, press control and the plus key. Now it's time to make that little puff ball. So add in a UV sphere and add another displacement and subdivision modifier. Adjust it until you think it looks good. If you have Substance Painter, do the same process of having one model of one subdivision modifier and another with two subdivision modifiers for detail baking.
>
> Now, the main model is basically finished. So, if you're still above the 4K tri limit, delete some hidden faces. And if you're still above at this point, then dissolve some edge loops by alt clicking on an edge. By the way, you can press 1, two, or three to change between vertex, edge, and face select. At this point, I still didn't love the shape of the hat, so I tweaked it again. Now, if you're using Substance Painter, make sure the two models are still in the same place and have the same rotation. And again, if you're texturing in Blender, then you can ignore this. Finally, you can delete some of the bottom faces and turn it into a circle by right-clicking and using the loop tools. You can enable loop tools by going into edit, preferences, then add-ons or extensions, I forgot, and searching loop tools and enable it. Then, extrude it up and press F to fill it in. And since 99% of players won't see this, it doesn't need to be that pretty.
>
> Also go and enable face rotation and flip any red faces by pressing Alt N. Then you can rotate and scale it to however you want it to look. This video is brought to you by me and my own UGC group. We create highquality and realistic hats and you can commission your own accessory for $40. Just message me on Discord. This is the best way to support the channel. So thank you. And back to the video. And finally, it's
>
> **[4:30](https://www.youtube.com/watch?v=PsDoJOCogrY&t=270s) Texturing in Blender**
>
> time to texture in Blender. Any Substance Painter users, you can skip a little. So apply all of the modifiers on each object and join them together by pressing CtrlJ. Then go into the shading tab and add in an image texture. I found the one I used here by simply searching up Roblox color board and then save the image. Then plug this image into the base color. After that, go into the UV editing tab and click here for a full tutorial on how to UV unwrap. If nothing pops up, it's because I haven't made the video yet, so you should subscribe to be notified. Now, select the red part of the hat. You can select the entire part by pressing L. Then press U to unwrap and select project from view. When doing this, make sure you are locked on an axis. You can do this by pressing the gizmo using the number pad or by rotating the screen and pressing control, which is what I do. Then drag this UV into the desired color.
>
> The larger you make it, the more pronounced the gradient will be. Once you're happy with the color, then you can select the two white parts and do the exact same thing. And good job. You just made your very own Santa hat UGC. You can do any touch-ups if you want it to look better. And any Blender users, you can skip a little to the uploading process because now it's time to show how I texture it in Substance Painter. Now, you can UV
>
> **[5:40](https://www.youtube.com/watch?v=PsDoJOCogrY&t=340s) Substance Painter tutorial**
>
> unwrap this if you want, but I'm going to be using the auto unwrap in Substance Painter. This next step is very important. Select the lower detail mesh and upload it as Santa hat low. Then select the higher subdivided meshes and upload it as Santa hat high. So, just to reiterate, you want to upload the lower subdivided model separately from the higher subdivided model, and the red part should be the same on both. It's just the white fluff parts that have different subdivisions. Now is the fun part, and I encourage you to experiment on your own and create your own unique textures. All right, now that you're in Substance Painter, select the Roblox surface appearance template and import the low mesh with auto unwrapping enabled. Then, go into the baking tab and select the highdeinition mesh. Here you can adjust the masks for your distance if there are any red spots. And boom, you just baked in a normal map.
>
> Now is the fun part, and I encourage you to experiment on your own and create your own unique texture. To start, I drag on a smart material because it has multiple editable parts that I can tweak. Now is a good reminder that Roblox usually only uses the color map. So you can't do any fancy roughness or metal maps unless you do a special trick. To do this trick, add a filter to your texture folder and add a baked lighting environment. Then go to the asset tab and bring in a preset to the environment map. And now you have baked in any normal, roughness, and metal details automatically. If you want to learn more about material baking, watch this video. And if nothing popped up, then I haven't made the video yet. So now, basically, just copy your reference. I personally made two separate material folders for the red and white parts. Now, Santa hats don't really have a strong texture, so I go through and remove a good amount of the detail so it looks more smooth.
>
> I'll let the time lapse play for a little. Also, you can click on this icon for a lot of extra free substance materials. I end up restarting my texture, but the process is still the same. Also, I know I glanced past a lot of texturing details, but I will be making a whole Substance Painter to Roblox tutorial, so stay tuned for that. Also, if your color appears to be washed out, then increase the roughness and it will be better. Here is a useful trick that I use in all of my models. In real life, most of the time a color isn't perfect throughout an entire object. There are usually darker or lighter spots from sun exposure or other things like that. So, I create two extra versions of the base material, one lighter and one darker. Then, I plug in a dirt or dust smart mask into these and it creates little darker and lighter spots. The trick is being incredibly subtle so it doesn't stick out. Then I thought about adding some subtle scratches, but I eventually removed them later.
>
> Now it's time for a little bit of manual shading. Substance Painter is great for smart masks and automatic workflow, but sometimes doing things manually can really elevate a texture. So around the brim of the hat, I add a path. Then I turn the brush into something a little less perfect and darker. Then I turn down the flow so it's barely visible. So it creates a nice little gradual shadow. And if you want to keep adding details, I encourage you to do so, but I'm done for now. So, rename your texture and export only the color map as well as a mesh from Substance Painter. Then, import the mesh into Blender and drag in the texture and hook it up into the base color and then
>
> **[8:59](https://www.youtube.com/watch?v=PsDoJOCogrY&t=539s) Importing to Roblox Studio**
>
> you're done. Now, before uploading it to Roblox, make sure everything looks good. Then, scale it down a lot and export the file again. Trust me, this will save you. Now, hop into Roblox Studio and import the model. It will probably show up as grouped object, so ungroup it and rename the part to Santa hat. Now add in an R-15 rig. I use Moon Animator for this, but you can use load character light linked in description. All right. Now select your Santa hat mash and go into Roblox's avatar accessory option. Press next and set the accessory as a hat and hit next. Now you want to ignore the rig in the works place and instead look at this one. Scale and adjust it to fit the head. Change it to generate legacy part accessory and apply it. Now select this accessory and paste it into your rig. If it doesn't fit properly, this is what you do. Go into the handle part and use the mesh property to size it up or down.
>
> And go into the hat attachment part and use the C frame, not the world C frame, but the regular C frame. And manually adjust the position and orientation to what you want. Now, I know that there are probably better ways to do this, but using this method, I've never got a wrong size or position. So, this is what I prefer. So, once your hat is at the perfect location, it's time to make a thumbnail for it. For this, you
>
> **[10:06](https://www.youtube.com/watch?v=PsDoJOCogrY&t=606s) Uploading and publishing**
>
> need the UIC thumbnail plugin, which is also linked in the description. Now click on the accessory and click on the plugin and use the studio movement to adjust the camera. When you're happy with the alignment, press accept. Now this is very important. Currently you cannot change the thumbnail after uploading. So if you have a bad thumbnail, you won't get any sales. So it's critical that you're happy with how it looks. So when everything's good, upload the accessories to Roblox. You can change the title and description and list it as an avatar item. Then set it as a hat and make the creator yourself or whatever group you want to own it. Then turn off data sharing because you don't want AI taking your job. Then submit it for 750 Robux. It can take a couple minutes, but you should see it in your inventory soon. I highly suggest testing it in both R six and R15 games before fully uploading it.
>
> Once it's good, go into the Roblox create page and select your group. Then go into creations and go into avatar items and find your hat. Then you can set up to five tags and change your title and description. And you can also set the price. I recommend setting it to the price floor because if it's any higher, customers will probably buy something else. Then upload it for 1,500 Robux and you just made your very own UGC. Congratulations. Now you should go tell all your friends and guilt trip them into buying it. If you have any questions or encounter any issues, please comment below and I will try to answer them as soon as I can. Thanks for watching and subscribe if this was helpful. Goodbye.
