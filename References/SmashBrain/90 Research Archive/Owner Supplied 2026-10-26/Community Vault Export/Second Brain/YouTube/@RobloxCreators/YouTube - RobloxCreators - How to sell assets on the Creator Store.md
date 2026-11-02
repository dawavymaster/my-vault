> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to sell assets on the Creator Store"
tags: [source/youtube, type/freelancing, lesson/video, guide, business-growth, art-assets, topic-monetization, topic-studio-workflow]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=qNocmxFyfxs
video_id: "qNocmxFyfxs"
original_title: "How to sell assets on the Creator Store"
date: 2026-04-17
duration: "6:31"
duration_seconds: 391
views: 7137
likes: 216
comments: 31
chapters: 5
quality: keep
quality_score: 25.5
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to sell assets on the Creator Store

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=qNocmxFyfxs) · 2026-04-17 · 6:31 · 7,137 views · 216 likes

> [!warning] Staleness check
> This video is 190 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators-qNocmxFyfxs-02_00093s_importing-assets.jpg|480]]

## Summary

The official walkthrough for **selling assets on the Creator Store**.

Before you start:
- Follow the Community Rules, Terms of Use and DMCA.
- Paid assets must be **owned and uploaded by an individual**, not a group.
- Scripts face extra restrictions.
- Set your account's **asset privacy** to *Restricted*, so only people you grant (including buyers) can use your uploads. *Open use* lets anyone use them.

The steps:
1. Import the model (OBJ, FBX or glTF) with Creator = **Me**, and anchor it if it needs no physics.
2. Add a **SurfaceAppearance** for PBR maps.
3. Organise packs by destination service with a ReadMe script.
4. Frame a custom thumbnail with a `ThumbnailCamera`.
5. **Save to Roblox**.
6. Finish the store page on the Creator Dashboard (description, preview video and images, up to 3 social links, Try in Roblox) and toggle distribution with a USD price.

Free assets are fair use for Roblox AI training. Paid assets can opt out of data sharing.

## Key steps

1. Set account uploads to **Restricted** before uploading anything you plan to sell.
2. **Home → Import 3D**. Keep defaults, set **Creator: Me** (community-owned assets can't be sold) and **Anchor** for static props.
3. For PBR, insert a `SurfaceAppearance` under the MeshPart and set the ColorMap, MetalnessMap, NormalMap and RoughnessMap (plus emissive). Pick an `AlphaMode`:
   - **Overlay**: colour map over the part colour;
   - **TintMask**: recolourable;
   - **Transparency**: foliage-style cut-outs.
4. Packs: one root folder named after the pack, with subfolders named for where things go (Workspace, ServerStorage, ServerScriptService). Add a `ReadMe` Script whose whole body is a block comment with setup instructions.
5. Thumbnail: frame the viewport, copy the Workspace Camera into the model and rename it `ThumbnailCamera`.
6. Right-click → **Save and Export → Save to Roblox**. Choose Development Item, the Model type and Creator: Me.
7. On the Creator Dashboard, write the description, add previews, link a DevForum thread and set up **Try in Roblox**. Then enable **distribution on the Creator Store**, pick a preset USD price (or free) and choose data-sharing.

## Code and settings

```lua
--BLASTER PACK – setup
  1. Move the "ServerStorage" folder's contents into ServerStorage.
  2. Move the "ServerScriptService" folder's contents into ServerScriptService.
  3. Place the spawn nodes from "Workspace" wherever blasters should appear.
```

| Price limits (docs) | Min | Max |
|---|---|---|
| Models | $2.99 | $49.99 |
| Plugins | $4.99 | $249.99 |

## API check (Creator Docs, 2026-10-24)

- `SurfaceAppearance.AlphaMode` with `Enum.AlphaMode` Overlay, Transparency and TintMask is current (there's also Opaque).
- The Creator Store docs confirm a Stripe seller account, the model and plugin USD price ranges above, and the moderation and IP rules.

## Chapters

- [0:00](https://www.youtube.com/watch?v=qNocmxFyfxs&t=0s) Intro
- [1:25](https://www.youtube.com/watch?v=qNocmxFyfxs&t=85s) Importing assets
- [3:12](https://www.youtube.com/watch?v=qNocmxFyfxs&t=192s) Making an asset pack
- [4:24](https://www.youtube.com/watch?v=qNocmxFyfxs&t=264s) Publishing assets
- [4:57](https://www.youtube.com/watch?v=qNocmxFyfxs&t=297s) Managing assets

## Keyframes

![[robloxcreators-qNocmxFyfxs-02_00093s_importing-assets.jpg|360]]
[1:33](https://www.youtube.com/watch?v=qNocmxFyfxs&t=93s)

![[robloxcreators-qNocmxFyfxs-03_00200s_making-an-asset-pack.jpg|360]]
[3:20](https://www.youtube.com/watch?v=qNocmxFyfxs&t=200s)

![[robloxcreators-qNocmxFyfxs-04_00272s_publishing-assets.jpg|360]]
[4:32](https://www.youtube.com/watch?v=qNocmxFyfxs&t=272s)

![[robloxcreators-qNocmxFyfxs-05_00305s_managing-assets.jpg|360]]
[5:05](https://www.youtube.com/watch?v=qNocmxFyfxs&t=305s)

## Related

- Channel: [[@RobloxCreators Profile]]
- [[YouTube - RobloxCreators - What's the Creator Store]]
- TikTok - dminer_rbx - What Too Many Toolbox Models Do to Your Game
- Commissions and Freelancing
- Art - Asset Optimization
- Art - UV Unwrapping and PBR Texturing
- Skill - Monetization

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=qNocmxFyfxs&t=0s) Intro**
>
> Hello. This video will show you how to sell assets and manage them on the Creator Store. We'll cover importing assets to Studio, publishing your assets, and managing your assets. Before we continue, there are a handful of asset restrictions you should be aware of before uploading to the Creator Store. First, every asset that you sell on the Creator Store must adhere to the community rules, terms of use, and Digital Millennium Copyright Act. If any asset breaks these rules, the asset and your account may be subject to moderation. For paid content, you cannot distribute and price group owned assets. Paid content must be owned and uploaded by an individual account. The Creator Store also restricts certain scripting behaviors to ensure asset safety. It's a lot, so you can pause the video to read more. If you plan on selling your assets, you'll also need to opt into asset privacy. This lets you control how other creators and experiences can use and distribute your development assets on Roblox.
>
> Assets can have one of two access privacy settings. Restricted, where creators or experiences can only use the asset after the asset owner grants permission. This also includes customers who have purchased your content. And open use, where any creator or experience can use the asset no matter how they received it. Remember to set your account uploads to be restricted if you plan to sell the content you upload. Every asset you make from models to images to mesh parts will automatically be set to open use or restricted based on your account's privacy settings.
>
> **[1:25](https://www.youtube.com/watch?v=qNocmxFyfxs&t=85s) Importing assets**
>
> So, with that out of the way, you're finally eligible to start importing your assets. All Creator Store listings can be imported or created using Roblox Studio. If you don't already have Studio installed, navigate to the Creator Hub and click the Studio link in the bottom left corner. When importing 3D assets to Studio, there are three main file types supported: OBJ, FBX, and glTF. To begin importing your model, click the import button located under the Home tab on the top bar. The preview window will then appear with multiple options for you to choose from. For the sake of this tutorial, we'd recommend using the Studio default settings for most options. However, it is important the creator setting is set to me in order to be able to sell an asset, as assets listed under a community cannot be sold on the Creator Store. If your asset will not need physics, we also recommend setting anchor to true so that the asset stays in place at runtime.
>
> Now, if your asset only had a color map, it likely looks perfect already. But what if you intend for it to use PBR materials? You will need to add a surface appearance to the object. You can do this by opening the insert object window, selecting the mesh, and then searching for surface appearance in the object window. Click once and the object will be added to the mesh you have selected. Now, in the Properties window, you'll be able to add a color map, emissive mask, metalness map, normal map, and roughness map to your mesh. There are also three alpha modes available. Overlay, tint mask, and transparency. Overlay does as its name suggests, overlaying the color map on top of the underlying part color based on the map's alpha channel. Tint mask uses the color map's alpha channel to control the amount of surface appearance color tinting, allowing for one texture to be recolored in multiple different ways.
>
> And transparency uses the color map alpha channel to control the transparency of the surface, useful for objects like foliage.
>
> **[3:12](https://www.youtube.com/watch?v=qNocmxFyfxs&t=192s) Making an asset pack**
>
> Now, let's talk about file structure. If you plan on uploading multiple assets in a single pack, you should first arrange your file structure in a way that will make sense to other developers. The Creator Store has a few community norms that can help make this process easier for you and your customers. Here, I have a pack of blasters that has a handful of objects that need to go into Server Storage, as well as a script to spawn them that needs to go into Server Script Storage, and the nodes which go into Workspace. So, first I'm going to set up a folder with the name of the pack. Then I'm going to create three subfolders titled Workspace, Server Storage, and Server Script Storage. Then I'm going to place each of the finished assets into the respective folders they belong in. Then I'm going to add a blank script, name it ReadMe, and open it. I put an open comment bracket and give a brief instruction to the user who purchased the pack on how to set it up properly.
>
> Then put a close bracket and also close the script. Now, this pack is almost ready to be uploaded, but it'd be nice if we had a custom thumbnail to really make the asset look their best. To do this within Studio, position your camera in the viewport exactly how you'd like it to frame the model. Then copy and paste the camera object located in Workspace into the model and simply rename it thumbnail camera, and you're done. The default thumbnail on the website will now match what you created in Studio.
>
> **[4:24](https://www.youtube.com/watch?v=qNocmxFyfxs&t=264s) Publishing assets**
>
> Now, we're ready to publish this pack to the store. Doing so is super easy. In the Explorer window, we'll find our object, or in this case, my whole folder, which includes my entire file structure. Right-click on it, navigate to Save and Export, and click Save to Roblox. Give it a name and description, as well as select development item. Choose whether it is a model or an animation, and once again, ensure the creator is set to me to ensure you can list the asset for sale. Now, if the asset is successfully created, we can use the link provided in the window to finalize the settings and list it for sale via the Creator
>
> **[4:57](https://www.youtube.com/watch?v=qNocmxFyfxs&t=297s) Managing assets**
>
> Dashboard. Once you're on your assets dashboard page, you'll be able to access many more features than what was available in Studio. Firstly, it's important to build a captivating store page for your asset that makes sure no questions your customers have go unanswered. So, make sure to write a good description if you didn't already when publishing. You can also upload a preview video or additional preview images that will help potential customers understand exactly what they're purchasing. If you have any social links, like a DevForum thread for customers to discuss and leave feedback for your content, you can add up to three here. We recommend setting up a tried Roblox preview, which can either use a Roblox provided default experience or a custom experience you have made tailored to your asset. This will allow users to see and try out the assets exactly as they operate in the engine. Finally, it's time to list your assets for sale.
>
> At the very bottom of the dashboard, you'll see an option to enable distribution on the Creator Store. Click the toggle, and then you'll see new options for US dollar pricing, as well as data sharing. To set a price, you'll be able to choose from multiple preset options on the drop-down menu. Or, if you choose, you may leave the item available for free for users, which may be good for preview and demo packs of larger systems you wish to sell. It is important to note all free assets are fair use for AI training with Roblox. However, paid assets may choose to opt out of data sharing. Now that you know how to sell assets on the Creator Store, we can't wait to see where your creativity takes you.
