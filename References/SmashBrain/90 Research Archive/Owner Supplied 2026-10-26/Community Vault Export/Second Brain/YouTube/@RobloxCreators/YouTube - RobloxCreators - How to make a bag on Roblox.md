> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to make a bag on Roblox"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-modeling-blender, topic-avatar-characters]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=3DwmBNtf7rY
video_id: "3DwmBNtf7rY"
original_title: "How to make a bag on Roblox"
date: 2025-10-29
duration: "15:56"
duration_seconds: 956
views: 87108
likes: 1007
comments: 72
chapters: 28
quality: keep
quality_score: 26.8
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to make a bag on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=3DwmBNtf7rY) · 2025-10-29 · 15:56 · 87,108 views · 1,007 likes

> [!warning] Staleness check
> This video is 360 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators-3DwmBNtf7rY-02_00071s_the-cup-intro.jpg|480]]

## Summary

UGC creator Evon (Vogue Brunette) builds a **rigid hand-held accessory**: a "boat-kin" Birkin-style purse with a pumpkin-spice-latte cup charm. The pipeline goes Blender modeling, then UV and Photoshop texture, then FBX, then Studio's **Accessory Fitting Tool**, then a StarterCharacter test.

The low-poly habits she uses:
- the cup is one cylinder with insets and extrusions;
- auto-smooth instead of subdivision;
- chain links are 6×6-segment tori;
- the "PSL" text is converted to a mesh and given volume;
- the purse is a cube with loop cuts and inset/extruded "wings";
- the handles are curves.

Stay within the **4k triangle** budget. Check the scale against the mannequin before texturing.

## Key steps

1. Gather Studio, the Roblox reference mannequins, Blender and Photoshop. Selling needs Robux for the upload fee and a publishing advance, so practise first.
2. Add a reference image with **Shift+A → Image → Reference**.
3. **Cup:** a cylinder in wireframe (Z). Scale the bottom in (S), inset the top twice (I), then extrude up (E, Z) through cup and lid. Dissolve edges and delete faces for the mouth hole. **Shade Auto Smooth** saves triangles versus Ctrl+3 subdivision.
4. **Cozy:** a 64-vertex circle. E, Z down, scale the bottom, then **Alt+E** extrude along normals for thickness. Click the collection first to avoid accidental parenting.
5. **Chain:** a torus with **major/minor segments = 6**, then Shift+D, G, X, R repeated. **Text:** convert to mesh and extrude, since Roblox meshes can't have zero volume. Join with **Ctrl+J**.
6. **Purse:** a cube with loop cuts matching the panels (Ctrl+R), shaped with G and S. Tilt with Ctrl+T, inset and extrude the wings, merge vertices with M, and slide edges with G G. Don't over-detail.
7. **Handles:** plane → delete an edge → bevel (Alt+B) → convert to curve. Set depth and resolution and **fill caps**, shade smooth and bend as a Bezier, then convert back to mesh and join.
8. **Scale check** against the imported mannequin. Check the triangle count and holes, then **Save As** a new file.
9. **UVs:** finalize first, then **U → Smart UV Project**. Keep metal and fabric islands separate. Export the UV layout PNG at 0 fill opacity.
10. **Texture** in Photoshop, organized in layers. **Hide the UV layer** and export a PNG of **≤ 1024×1024**. Wire it as Image Texture → Base Color and preview.
11. **Export FBX** with embedded textures (or glTF). Then Studio **File → Import 3D**.
12. **Avatar tab → Accessory Fitting Tool**: Asset type **Accessory**, pick the left or right **grip** attachment, adjust the fit, then **Generate MeshPart Accessory**.
13. **Test:** Rig Builder rig + accessory, rename it `StarterCharacter`, put it in **StarterPlayer**, Play, then Shift+P for free cam.

## Code and settings

| Spec | Value |
|---|---|
| Triangle budget | 4k (rigid accessories) |
| Texture | ≤ 1024×1024 PNG |
| Chain torus | 6 major / 6 minor segments |
| Export | FBX with embedded textures (or glTF) |
| Test character | Model named `StarterCharacter` in StarterPlayer |

## API check (Creator Docs, 2026-10-24)

- The rigid accessory spec caps them at **4k triangles**.
- The Accessory Fitting Tool docs confirm the **Accessory** (rigid) type and the **Generate MeshPart Accessory** button. The tool creates the `Accessory` hierarchy and the required attachments.
- A `StarterCharacter` model in `StarterPlayer` replaces the default character, which is standard behaviour.

## Chapters

- [0:00](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=0s) INTRO
- [0:31](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=31s) What you'll need
- [1:06](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=66s) THE CUP: Intro
- [1:25](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=85s) THE CUP: Reference Image
- [1:54](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=114s) THE CUP: Modeling the base + lid
- [3:44](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=224s) THE COZY
- [4:39](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=279s) THE CHAIN + PSL
- [4:56](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=296s) THE CHAIN + PSL: Modeling the chain
- [5:24](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=324s) THE CHAIN + PSL: Modeling the "psl"
- [6:00](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=360s) PURSE BODY
- [6:29](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=389s) PURSE BODY: Reference Image
- [6:43](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=403s) PURSE BODY: Modeling the purse
- [8:02](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=482s) FABRIC + HANDLES
- [8:20](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=500s) FABRIC + HANDLES: Modeling fabric and details
- [8:35](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=515s) FABRIC + HANDLES: Modeling handles
- [9:30](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=570s) FABRIC + HANDLES: Final merge check
- [9:44](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=584s) FABRIC + HANDLES: Scale check
- [10:00](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=600s) FABRIC + HANDLES: Final vertice/general check
- [10:20](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=620s) FABRIC + HANDLES: Save as a different file name
- [10:26](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=626s) UV UNWRAP + TEXTURE
- [11:16](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=676s) UV UNWRAP + TEXTURE: Export UV Layout Settings
- [11:27](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=687s) UV UNWRAP + TEXTURE: Texturing in Photoshop
- [12:16](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=736s) UV UNWRAP + TEXTURE: Importing Texture Image into Blender
- [12:59](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=779s) UV UNWRAP + TEXTURE: Export blender file settings
- [13:37](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=817s) UPLOAD TO ROBLOX STUDIO
- [14:13](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=853s) UPLOAD TO ROBLOX STUDIO: Turning it into an accessory
- [14:50](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=890s) UPLOAD TO ROBLOX STUDIO: Testing the accessory
- [15:29](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=929s) OUTRO

## Keyframes

![[robloxcreators-3DwmBNtf7rY-02_00071s_the-cup-intro.jpg|360]]
[1:11](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=71s)

![[robloxcreators-3DwmBNtf7rY-04_00304s_the-chain-psl-modeling-the-chain.jpg|360]]
[5:04](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=304s)

![[robloxcreators-3DwmBNtf7rY-05_00393s_purse-body-reference-image.jpg|360]]
[6:33](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=393s)

![[robloxcreators-3DwmBNtf7rY-07_00574s_fabric-handles-final-merge-check.jpg|360]]
[9:34](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=574s)

![[robloxcreators-3DwmBNtf7rY-09_00679s_uv-unwrap-texture-export-uv-layout-setti.jpg|360]]
[11:19](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=679s)

![[robloxcreators-3DwmBNtf7rY-11_00861s_upload-to-roblox-studio-turning-it-into-.jpg|360]]
[14:21](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=861s)

## Related

- Channel: [[@RobloxCreators Profile]]
- [[YouTube - RobloxCreators - How to create shoes for Roblox (using auto setup!)]]
- Art - Blender to Roblox Export Workflow
- Art - UV Unwrapping and PBR Texturing
- Skill - Blender and Model Making
- Extras - Avatar Characters
- Video - SmartyRBX Ultimate Blender Modeling Guide

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=0s) INTRO**
>
> Hi hi, Evon here, aka Vogue Brunette. Okay, besties, fall has officially arrived, and obviously I had to make something pumpkin spice coded. Meet the pumpkin spice latte charm that comes with its own little cup cozy, and it's connected to the super trendy boat kin, aka boat and tote meets birken. In this video, we're going to break down how I made every piece, and hopefully it sparks your own cozy fall core creativity. Before we even touch blender, let's talk survival kit. You're going to need Roblox Studio, Roblox
>
> **[0:31](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=31s) What you'll need**
>
> reference mannequins downloaded, links in the description, Blender for 3D modeling, Photoshop for texturing, basic understanding of Blender, Photoshop, and Roblox Studio, time and patience, because yes, we're modeling a pumpkin spice latte charm, and it's going to test your patience more than waiting for your order at your local coffee shop. Oh, and if you want to upload your assets to the marketplace to sell, you'll need Robux for an upload fee and a publishing advance, but I recommend you practice and create a few assets first before you try to sell them. Check out the description for more info on selling your creations. Step one, the
>
> **[1:06](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=66s) THE CUP: Intro**
>
> cup. We're making the PSL cup and lid. Don't panic, it's actually super easy. We're literally starting with a single cylinder and doing a few basic extrusions and insets to turn it into our not so basic cup. In a new Blender project, start in object mode and add your inspo photo to use as a reference
>
> **[1:25](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=85s) THE CUP: Reference Image**
>
> point. I know, I know, adding images in Blender can feel spooky if you've never done it before, so here's the cheat sheet. In object mode, press shift and A. Select image, then select reference. Then scale, move, and position it where you need it. For a fun shortcut, you could press option and R to auto adjust it, and then press R, X, and 90. It's basically stuck on your screen like a post-it. Then add
>
> **[1:54](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=114s) THE CUP: Modeling the base + lid**
>
> mesh, select cylinder, and this is the base of our cup. Basically, your cup and lid will be one object, not two. Now, hop into edit mode, change your view to wireframe so you can see through the mesh. This also helps with selecting all the vertices, not just the front and back or sides. Remember, this is a 3D object. Select the bottom vertices, hit S for scale, and bring that in. That's how we get the cup shape started. Scaling lets us make the bottom smaller and top wider, so it looks more like the actual cup. Then, switch from vertex to face mode. Select the top circle, press I to inset a new face, and do that twice. Each I creates another ring inside the circle, which helps when you start extruding. Now, hold shift and option, select the innermost ring, and press E and Z to extrude up. Think of extruding like pulling clay upward. You're literally growing the object in 3D space. After you've created the cup, continue working up and create the lid.
>
> Repeat this until you've got your PSL cup shape. To insert the mouth hole, we're going to switch to edge select while still in edit mode. Dissolve two edges, or what seems right to you and your scaling. Right click, dissolve edges. We're going to switch to face select and select the portion with the dissolved edges, then right click and delete face. Ta-da! You now have a cup and a lid. In object mode, press A to select everything, then quickly add a subdivision modifier with control and three to add some smoothness. Also, if you want to save on triangles, don't use the subdivision modifier and just right click and shade auto smooth instead. You kind of get the same effect. Step two, the cardboard cozy. Okay,
>
> **[3:44](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=224s) THE COZY**
>
> let's give our PSL that cardboard cozy moment so she's not burning anyone's digital fingers. We'll create the basic cozy shape and then extrude to create the cardboard effect. But important, very very important, click back on your collection file box on the right panel or Blender might parent your objects together by accident. We don't want that mess. Now hit add, select mesh, and click circle. And set your vertices to 64 for that round smooth look. In edit mode, press E and Z to pull the circle down. Then S to scale the bottom in and that gives a little curve, like an actual sleeve. To make the cozy realistic like cardboard, we're going to switch to face select, press Alt and E to extrude the faces along normals and boom, we have our cardboard cozy. Step three, the
>
> **[4:39](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=279s) THE CHAIN + PSL**
>
> chain and PSL. This next step is where we're getting fancy. We'll be creating the chain and PSL letters. The chain is a torus we're duplicating and for the text we'll start with a text object and convert it into a mesh so it actually works in Roblox. Okay, so to start we're going to go to add, mesh,
>
> **[4:56](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=296s) THE CHAIN + PSL: Modeling the chain**
>
> torus, all while in object mode, then change major and minor segments to six. Fewer segments equal fewer triangles equal better for Roblox. We're going to hit Shift and D to duplicate, G and X to move it along, and R to rotate. We're going to do this until you've got your full chain and remember each torus is like the one link in your charm chain. Then add text.
>
> **[5:24](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=324s) THE CHAIN + PSL: Modeling the "psl"**
>
> Okay, so we're going to go back to add in object mode. We're going to hit text in edit mode again. We're going to change the letters to PSL. Back in object mode, we're going to right click on it, convert to and then select mesh. In edit mode again, click on the PSL, A to select all, E and Z to extrude and add volume. Fun fact, you cannot have zero volume meshes in Roblox. We can join the chain in PSL by right-clicking on both items and then hitting control and J. This will help us move the items easier when placing them on our purse later. How I made a purse. This one's a
>
> **[6:00](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=360s) PURSE BODY**
>
> bit more advanced, but you've already survived the PSL charm, so you're ready for Blender freestyle 101. We're making the purse next. I went with a Birkin because honestly, it's giving chic but casual vibes and it's totally breaking the internet over on Fashion Tok. But, you can totally apply these steps to any purse style you want to create. Here's my strategy for tackling the purse. We're going to break it into two parts. First, we make the shape of the body of the purse itself, and then we tackle the
>
> **[6:29](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=389s) PURSE BODY: Reference Image**
>
> fabric and handles. Step zero is going to be importing our inspo photo into Blender. We're going to do the same steps we did earlier when we imported our cup reference image. So, in object mode, add image, reference, and scale accordingly. Okay, so step
>
> **[6:43](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=403s) PURSE BODY: Modeling the purse**
>
> one, we're going to make the body of the purse. In object mode, go to add mesh, cube. Um in edit mode, we're going to use control and R for loop cuts. Match how many sections your purse has. For example, mine has five panels on the front, so I did four cuts. Then with G, we're going to grab and S to scale. Drag these vertices to match the shape of your purse. Even though you're working on a 2D image, think 3D, length, height, and depth. And if something looks off, hit control and T to tilt. Now press I twice to insert smaller faces, and then E to extrude outward. That's how I made the purse's wings. If points get weird, press M to merge vertices. And if you ever need to slide edges cleanly, double tap G. Here's the deal with shaping. Yes, getting your purse's shape right is super important because it's way harder to fix later, but don't go crazy adding tiny details or extra vertices. Remember, we have a 4K triangle limit.
>
> Trust me, this is how your model turns into a spaghetti nightmare and your topology cries. And half of the stuff you worked on won't even be visible in the final accessory when someone's wearing it in Roblox. So, once you're happy with the basic shape, take a deep breath, pat yourself on the back. Now, let's move on to the fun stuff. The fabric and the handles. Step
>
> **[8:02](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=482s) FABRIC + HANDLES**
>
> two, fabric and handles. In this next section, we'll be adding all the extras that make the purse pop. We're talking little things like the fabric lining, the metal insets, and of course, the handles. So, your avatar can actually hold and show off your masterpiece. For fabric or
>
> **[8:20](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=500s) FABRIC + HANDLES: Modeling fabric and details**
>
> metal details, just add mesh plane. And you know the drill, GSE your way into shape.
>
> **[8:35](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=515s) FABRIC + HANDLES: Modeling handles**
>
> For handles, start with another plane. Delete one edge, bevel or option and B to round it out. Then convert it to a curve under object mode. In this right panel, under geometry, bump up the depth and resolution, then check fill caps. We're going to right-click and shade smooth. Remember, this helps save triangles or you could control three if you don't care about triangles. Duplicate it, adjust, and if it looks stiff, convert it to Bezier curve in edit mode. Now, you can bend it more naturally before converting back into a mesh. Keep in mind that adding curves can increase your vertice count, and we only have so many to work with if we want to upload the accessory to Roblox. AKA, we only have 4,000. Now, it's time to join our handles with the main body of the purse. Super easy. Just right-click everything you want to merge and hit control and J. Remember when we
>
> **[9:30](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=570s) FABRIC + HANDLES: Final merge check**
>
> did this earlier with the cup and charm? Yeah, we're doing the same thing again, but this time we're attaching everything to the purse, so it's one big happy accessory family. Now, let's make sure the scale isn't giving giant tote bag energy. We're going to import the Roblox
>
> **[9:44](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=584s) FABRIC + HANDLES: Scale check**
>
> model as a mannequin and scale your item so it fits exactly how you'd want it to look in studio. It's way better to fix proportions here before we move on to texturing or exporting chaos. And just like that, we've got our charm and purse, and honestly, it looks amazed.
>
> **[10:00](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=600s) FABRIC + HANDLES: Final vertice/general check**
>
> Before we jump into texturing, now's a perfect time to do a quick check. Make sure you're under the vertex limit, there aren't any weird holes, and everything looks like it actually belongs together. Trust me, trying to fix this later on is a no-no, so double-check now. Pro tip, save this as a different file name in case something does go wrong,
>
> **[10:20](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=620s) FABRIC + HANDLES: Save as a different file name**
>
> there isn't too much command-Z going on in the future. Okay, UV unwrap and
>
> **[10:26](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=626s) UV UNWRAP + TEXTURE**
>
> texture time. It's time to add some texture to our model. As always, this is two parts, UV unwrapping and actually creating the 2D texture. We'll be doing the UV unwrapping in Blender and creating the 2D texture in Photoshop, but you can use any image editor to do that, really. All right, besties, UV time. This is how you tell Blender where your texture will go. Think of it like laying your 3D object flat, like a pattern before sewing, if you sew. Switch to the UV editing panel on the right, select your object and press A, then U, Smart UV Project, and Unwrap. You'll see your flat mesh on the left. That's your map. You can drag pieces around based on what color or texture you want each part to have. Pro tip, keep your hardware or metal parts together and your fabric parts separate.
>
> **[11:16](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=676s) UV UNWRAP + TEXTURE: Export UV Layout Settings**
>
> We're going to export your UV layout as a PNG with the fill opacity at zero. We're going to make sure your mesh is finalized before UV unwrapping or you'll cry later. Texturing in Photoshop. Now
>
> **[11:27](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=687s) UV UNWRAP + TEXTURE: Texturing in Photoshop**
>
> that we exported a map of how the surface of our 3D item looks, we can create the textures for it. Import that UV layout into Photoshop and keep it at the top. You can either paint it by hand or layer images like I do. Keep things organized in folders, every new change, new layer. When done, hit hide the UV layer before exporting as PNG or it'll literally paint black outlines on your model. We're going to need to keep the file within 1024 by 1024 resolution because Roblox Studio will not take larger textures. Okay, add texture and export. Now that we have our texture image as a PNG, let's pop it into Blender to see how it looks. To do this, in Blender, we're going to select your purse object. The object has to be selected or you'll modify the wrong object, aka you won't see the graph
>
> **[12:16](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=736s) UV UNWRAP + TEXTURE: Importing Texture Image into Blender**
>
> nodes. Navigating to the shading tab, press shift and A, select texture, and add an image texture. In the new image texture node, click the folder sign to import your image texture. Connect the color port to the base color port of your object. Switch to material preview by pressing Z to see your texture in Blender. Or, you can always click on the material preview button on the top right. If everything's looking good, amazing, go ahead and export both of them together. If not, no stress, just hop back into Photoshop and Blender and tweak things until they look right. Fun fact, literally everyone has to redo this step a few times, if not a hundred times, and it's totally normal. Perfection in Blender is basically a myth. Then,
>
> **[12:59](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=779s) UV UNWRAP + TEXTURE: Export blender file settings**
>
> export the file. You can hit file, export as FBX or glTF. Big big big big big bonus, FBX or glTF will automatically package textures so you won't have to do that manually later. In this case, let's export an FBX with the following settings to make sure we're embedding our textures. That's it. Make sure you save your file somewhere you won't lose it. And honestly, here's the real talk, 99.9% of the time your texture will not look perfect the first time. You'll probably hop between Photoshop and Blender a few times, tweak, check, cry a little, tweak again, until it finally looks right. That's just the UGC life. Upload to
>
> **[13:37](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=817s) UPLOAD TO ROBLOX STUDIO**
>
> Roblox Studio. Okay, we're so close to being done. All that's left is getting our purse into studio and turning it into an actual accessory. So, let's get to it. First, we're importing the model. In studio, go to file, import 3D, and select your FBX file. You should see your textures pop up automatically in the preview. If they don't, no stress. You can add them manually later, too. If everything looks good, hit import. It might take a few seconds, but your purse should show up in the workspace. Now for the fun part. We're turning this into an actual accessory. Go to the
>
> **[14:13](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=853s) UPLOAD TO ROBLOX STUDIO: Turning it into an accessory**
>
> avatar tab, click the accessory tool. With the accessory fitting tool opened, select your model and press next. Set the asset type to accessory. We're going to select left grip or right grip, basically whichever you want it on. In the next screen, you'll see your purse in the little preview widget box. It might look sideways or kind of weird, but don't panic. That's normal. Just use the move, rotate, or scale tools until it fits how you want it. It'll look fine once it's generated, I promise. Then press generate mesh part accessory when you're ready. And boom, you officially have an accessory sitting pretty in your workspace. Okay,
>
> **[14:50](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=890s) UPLOAD TO ROBLOX STUDIO: Testing the accessory**
>
> testing time. Time to test it out and see if our little PSL charm bag actually behaves like a real accessory. So, here's the quick way to do it. We're going to go to avatar, rig builder, and add a rig. This is basically your test mannequin. Then copy your accessory into that new rig model. Rename the rig to starter character. That just tells Roblox, "Hey, this is our player now." Next, drag starter character into the starter player folder, and then hit play to test it out. Pro tip, press shift and P to go into free cam mode so you can zoom around and see your item from every angle like a proud little UGC parent.
>
> **[15:29](https://www.youtube.com/watch?v=3DwmBNtf7rY&t=929s) OUTRO**
>
> And that's it. You just made a full 3D pumpkin spice latte charm and boat cam purse. Was it easy? No. Was it cute? Absolutely. Honestly, I'm kind of obsessed with how it turned out. So now I need to know, what other fall accessories should we make in Roblox next? Drop your ideas in the comments and maybe your inspo will be my next chaotic project. Until next time, you can binge these other UGC toots. Ta-ta.
