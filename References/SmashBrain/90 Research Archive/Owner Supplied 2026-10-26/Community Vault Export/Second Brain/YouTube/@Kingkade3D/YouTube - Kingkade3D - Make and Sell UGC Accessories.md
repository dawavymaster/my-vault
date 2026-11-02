> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Make and Sell UGC Accessories"
tags: [source/youtube, lesson/video, type/technique, guide, topic-avatar-characters, topic-modeling-blender, art-assets, business-growth]
creator: "@Kingkade3D"
platform: youtube
url: https://www.youtube.com/watch?v=Lmnpzo--qdg
video_id: "Lmnpzo--qdg"
original_title: "How To Make UGC Accessories In Roblox"
date: 2026-08-09
duration: "10:04"
views: 5871
likes: 134
comments: 11
chapters: 7
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Make and Sell UGC Accessories

From [[@Kingkade3D Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Lmnpzo--qdg) · 2026-08-09 · 10:04 · 5,871 views · 134 likes

> Reviewed 2026-10-24: recent (under 12 months old) and still accurate for current Studio, apart from the caveats below.

## Summary

An end-to-end walkthrough for turning Blender meshes into Marketplace back accessories: import FBX, fit on an R15 dummy, convert with an accessory-creator plugin, test-wear in Play mode, frame the catalog thumbnail, upload (80 Robux) and publish at the price floor (1,000 Robux publishing advance for back items). The fees and price-floor mechanics were checked against the current Creator Hub docs.

## Key steps and settings

1. **Mesh:** model in Blender, export **FBX** (keeps the texture; OBJ also works), Studio → Import, size it.
2. **Dummy:** Avatar/Plugins → **Rig Builder** → R15 Block rig (R6 won't work). Place the mesh where it would be worn; stack variants in the same spot so they all fit at once.
3. **Convert:** use an accessory creator plugin (the video uses a free "Asset Creator"; Studio's built-in **Accessory Fitting Tool** does the same job). Choose Accessory → the part → the dummy → attachment (BodyBackAttachment for back items, Hat, Hair, WaistCenter…) → Classic → it creates the Accessory.
4. **Test-wear:** put accessories in ReplicatedStorage, Play, delete your current accessories in Workspace, then drag one onto your character. If it's misplaced, move the **Attachment** inside the Handle rather than redoing it.
5. **Thumbnail:** a UGC thumbnail plugin (a free one was used; a popular paid one costs $20) frames the catalog icon; copy the thumbnail config and *Paste Into* the other variants, then Accept each.
6. **Upload:** right-click → Save and Export → **Save to Roblox**. Add a name and description, Content type = Avatar item, Asset category = Back accessory, Creator = you or your group. Validation flags meshes that are too big or small. Upload fee: **80 Robux**.
7. **Publish:** after moderation, Creations → Avatar items → Accessories → item → Non-Limited. The price must be ≥ the **dynamic price floor** (140 Robux for back items in the video); set Amount Above Floor to 0 to sit on the floor. Publishing advance: **1,000 Robux for back items, 1,500 for hats**. It's refundable as sales come in.
8. **Only for yourself?** You keep uploaded items without publishing, so it's 80 Robux and no publishing advance.

## Caveats and checks

- Requirements the video skips: government-ID verification to upload; to publish and keep items on sale you also need 2-step verification and Roblox Plus or Premium 1000/2200.
- Fees and price floors change a few times a quarter. Check Creator Hub → Marketplace fees before budgeting.
- Designs must be original. Parody logos of real brands or other games can be moderated or taken down.

## Keyframes

![[kingkade3d-Lmnpzo--qdg-01_00008s_preparing-the-mesh.jpg|360]]
[0:08](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=8s)

![[kingkade3d-Lmnpzo--qdg-03_00126s_setting-up-assets.jpg|360]]
[2:06](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=126s)

![[kingkade3d-Lmnpzo--qdg-04_00230s_testing-the-item.jpg|360]]
[3:50](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=230s)

![[kingkade3d-Lmnpzo--qdg-05_00294s_configuring-thumbnails.jpg|360]]
[4:54](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=294s)

![[kingkade3d-Lmnpzo--qdg-06_00348s_uploading-to-roblox.jpg|360]]
[5:48](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=348s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=0s) Preparing the mesh
- [0:45](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=45s) Rigging the accessory
- [1:58](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=118s) Setting up assets
- [3:42](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=222s) Testing the item
- [4:46](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=286s) Configuring thumbnails
- [5:40](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=340s) Uploading to Roblox
- [6:57](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=417s) Publishing and pricing

## Related

- Channel: [[@Kingkade3D Profile]]
- [[YouTube - Kingkade3D - How to Advertise Your Roblox Game]]
- [[YouTube - Kingkade3D - Three Ways to Make Trees]]
- [[YouTube - Kingkade3D - Fisch and Forge Style Low-Poly Map]]
- [[YouTube - Kingkade3D - Model a Low-Poly Gun in Blender]]

**In the vault:**

- d_rigid_accessory_pipeline
- TikTok - dminer_rbx - AI UGC Accessory with Nilo
- Art - Blender to Roblox Export Workflow
- Skill - Blender and Model Making

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "screen UI" = ScreenGui, "start UI" = StarterGui, "Fedorka" = Fredoka). Third-party names and links are removed; sales and membership plugs are kept only as spoken._
>
> **[0:00](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=0s) Preparing the mesh**
>
> This is how to make UGC items in Roblox. So firstly, what you need to do is crack open Roblox Studio and import your mesh. If you haven't created a mesh, I recommend using Blender just because it's completely free and pretty easy to use and I uploaded a whole bunch of videos. But anyway, I made six bottle caps right here which all have a design on them. So we have Blocks Ed which is Brew Blocks Ed Cola, a hamburger, and just a few other things. So I selected these and I went ahead and exported them as an FBX. You can do an OBJ if you want. I would recommend FBX just because it keeps the texture on there. Anyway, once you export them, open up Roblox Studio, click import, and import them into the game, and then size them down or whatever you need to do. Well, once we're in Roblox Studio and we have all of our meshes right here, we're ready to start making our UGC item. So go over to
>
> **[0:45](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=45s) Rigging the accessory**
>
> the plugins tab at the top and open up Rig Builder. I believe this is one of the plugins that everyone spawns with. If it's not, please let me know down in the comment section below, but I'm pretty sure everyone automatically has this plugin. But if you don't, just go over to plugins and look up Rig Builder. And we'll just crack it open and we want to spawn in an R15. If you spawn in an R6, it's not going to work. So click R15, spawn in a block rig, and then it will spawn in a dummy such as this one. So let's go and toss him right there. And now we want to grab our mesh and we want to place it on him as if he were wearing it. So I have all my bottle caps right here and I stacked all of them right on top of each other because they're all going to be in the exact same position. So instead of having to place every single one, I just stacked them on top so I can place all at once. So anyway, we're going to smack it right here, right in the middle of the back because I do want this to be a back accessory. But if you wanted it to be like a hat accessory, you can also do that or anywhere else you want it to be. This is just over here, I made these same bottle caps into a hat accessory and I just placed it on his head. But since I already did that, I want this one to be on the back. Let's also try to make sure it's perfectly centered because if it's not, then it's just going to kind of look goofy. But there we go. I think that should be good. So once again, we're just placing it on him as if he were wearing it. And now once we have it on there, we're going to need
>
> **[1:58](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=118s) Setting up assets**
>
> two plugins. So, open up plugins over here and you're going to need the asset creator plugin and the UGC thumbnail tool. If you don't have them, just go over to the toolbox, click plugins, and search up asset creator. So, this is the one that I'm using right here. And then for the UGC thumbnail tool, I'm going to be using this one. Most people do use this one, but it does cost a whole $20. But this one right here is free and it works pretty much the same. So, we're going to be using the free one in this video. But anyway, once we have everything ready, we're going to click on the asset creator. We're going to click on accessory, click next, and now we're going to click on the part that we want to become the accessory. So, let's click on this one, click next, then we're going to click on the dummy, click next once again, and then we're going to click on the attachment of where it is. So, since this is a back accessory, we're going to click on body back. If it was a hat accessory, we would click hat. If it was hair, we would click hair. Or if it was like a belt, we would click waist center and then so on. But for now, we're going to click body back, click next. For intended character type, we're going to click classic, then click next again, and then next one more time, and it will duplicate it, make it an accessory, and it will teleport 10 studs up, which in some cases, it might kind of resize it and make it like a little bit bigger. But we can always change that later on. Anyway, I'm just going to do that for the rest of the accessories now. And there we go, we did for all four bottle caps. I didn't do it for these two right here just because they're not as good. And it does actually cost Robux to upload these, which we'll look at in just a second. But anyway, once we have all of them, we're just going to select them and I'm going to move them down just to make sure that they're the same size still. And yep, they're still pretty much the same size. Also, for these, I'm just going to quickly rename them and I'm just going to rename them bottle cap back. Renaming them inside Roblox Studio doesn't really do anything. Like it's not really that important. But anyway, once we have them, I'm going to drag them, move them into replicated storage,
>
> **[3:42](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=222s) Testing the item**
>
> and now we're going to click test because we want to make sure that they fit properly before we actually upload them. Anyway, once we're testing, we're going to click on this button right here right next to the stop button, and know, keep the game running, but now our character will be there. So, now let's open up workspace. Let's click on our character, and I'm just going to delete all the current accessories. So, all these ones completely deleted. And now we're going to crack open Rep Kids Storage. I'm going to grab one of the bottle caps and drag it onto my character, and then it will place as if it were an accessory. And there we go. I think I am liking that. We can also click this button again to jump back into the game, and this is what it would look like. And we're just checking to make sure that's well placed. And yeah, I think that I'm liking that. If you don't like how it's placed, instead of redoing this all over again, you can actually just open it up, open up the handle, and then click on the attachment itself. This is this one over here. This is a hat attachment. So, this is where it's resting on the head, and you can either move this up or down. So, if I were to move this up, then it would be more inside the head. If I were to move it down, it would be more away from the head. So, you can always mess with that a little bit. But anyway, before we upload this, there's one more thing we need to do, and that is the UGC
>
> **[4:46](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=286s) Configuring thumbnails**
>
> thumbnail. Because right now, if we just save this to Roblox, this is what the thumbnail would look like, which no one is clicking on that. Because you don't even know what this is, and that is what the UGC thumbnail tool is going to allow us to do. So, click on your accessory, open up the UGC thumbnail tool plugin, and it will basically show us what the thumbnail would look like. So, let's just control it a little bit, and let's back it up. We can also turn down our movement speed to be a little bit more precise, and I think like right there is good. So, once we have it, we just click accept, and now we have that. And just to copy the exact same position for all the rest, I'm going to copy this right here, the thumbnail configuration, and I must select the other backpacks, right click, click paste into selected. But we're not done just yet, because we can't just paste these inside. We actually have to open it up again, click accept, and then just do that for the rest. So, click accept, and then this one accept as well. And there we go. Now the thumbnail is in the exact same position for all of them. And now at
>
> **[5:40](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=340s) Uploading to Roblox**
>
> this point, we're ready to publish them to Roblox. So, go to your accessory on the right, and we're going to right click it, go down to save and export, and then click save to Roblox, and it will show you all the information. So, this is what the thumbnail would look like right here. So, if someone were scrolling through the catalog, this is the icon that would pop up, and they would decide if they want to buy it. So, anyway, let's go and name it, and I think this is pretty much good. I could add like backpack or something, but I think this is just fine. And also, we are required to add a description. So, I usually just put this because no one really reads that anyway. And now for content type, we're going to click after item. And now for asset category, we got to choose what type of accessory it is. So, this one is a backpack. So, we're going to click on back accessory. For the previous one, it was a hat, so I clicked on hat accessory, and it would just check everything to make sure it's good. If your mesh is too small or too big, a little thing will pop up. But as you can see, validation succeeded. And for creator, this is basically who's going to show up underneath. It's either going to label you as the creator or somewhere else. So, instead of me, I'm actually going to label it under one of my groups. So, [creator's group]. And then for data sharing, I usually just keep that on. And now it's going to cost 80 Robux just to upload it to Roblox. This is not the final fee, though. This is just to upload it to Roblox. And there we go, we submitted it. So, let's go and click close, and I'm just going to do that for the other three. And now once we have them all uploaded, we want to jump back over to
>
> **[6:57](https://www.youtube.com/watch?v=Lmnpzo--qdg&t=417s) Publishing and pricing**
>
> Roblox. So, if it's under you, you can just click your avatar. But since I put it under my group, I'm going to click [creator's group]. And now we're going to click on creations, and we're going to go down to avatar items, go to accessories, and then filter your accessories. So, these are the hats that I made. So, I have them all labeled as 95 Robux. That's actually the lowest they can be. But anyway, we made a back accessory. So, let's click on this. Let's go to back, and these are all the new accessories we just made. So, we actually can't publish them just yet because they need to be approved by moderation, but that usually happens pretty quickly. Like it doesn't take that long. And speaking of ready, it looks like this one is already approved, which is perfect for us. So, once it is ready, we can crack this open, and we can mess with all of this stuff right here. So, we're going to choose the name, the description, and for availability, we're just going to choose non-limited. You choose limited if you want, but just letting you know, it is a lot more pricey. But anyway, we're going to be looking at the non-limited items. This is what you usually see, and it is a lot cheaper. So, for non-limited items, there are some important things to see, such as the current price floor. So, the current price floor for a back accessory is 140 Robux, meaning that it can't be any lower than that. So, 140 Robux is the lowest this can be, which kind of stinks because that's pretty pricey just for this back accessory. You are able to increase this, so if we wanted 200 Robux, we could change this to like 60, so it's 60 Robux above the price floor. So, now the item price is 200. But I usually just leave that zero because I want it as cheap as possible. And wait to publish this, it is going to be 1,000 Robux. So, let's go ahead and pay and publish. And publishing unsuccessful. All right, well, I probably just need to refresh the page. And there we go, I refreshed it. So, let's go and scroll up and down. Everything looks good. Let's pay and publish. So, now this one is available on Roblox. And also, I believe certain accessories do cost more to publish because whenever I was publishing my hats yesterday, these cost 1,500 Robux to publish. But the back accessories only cost 1,000. And also, just a heads up, you only have to pay this if you want other people to be able to buy it. If you're just making this for yourself, you do not need to pay this fee. Because if you go over to Roblox, we can go over to our avatar, and right here we actually have all the accessories we made. Because once we upload them, they automatically go into our inventory, so we automatically have them, and we only have to pay that like 1,000 Robux fee if you want other people to be able to buy them. So, if you're just making accessories for yourself, you only need to pay that 80 Robux instead of that whole 1,000. But anyway, there we go, all the accessories are now available to be purchased. And also, if I go over to my Roblox group, they will be labeled underneath. So, this is the group if anyone wants to join, [creator's group]. But anyway, if you go over to the store now, it will show all of our items. So, since I do have Roblox Plus, I do get a bit of a discount. As you can see, all of our items are right here. We can click on any one such as the Blocksade, and we can go ahead and check them out. So, anyone can go ahead and buy this now, and we can of course try it on just to see how it would look on our character. And to be honest, that doesn't look that bad. I kind of like that. But anyway, that's how you make UGC items in Roblox Studio. Though, if this video helped you out, please make sure to smash that subscribe button, and I'll see you all in the next video.
