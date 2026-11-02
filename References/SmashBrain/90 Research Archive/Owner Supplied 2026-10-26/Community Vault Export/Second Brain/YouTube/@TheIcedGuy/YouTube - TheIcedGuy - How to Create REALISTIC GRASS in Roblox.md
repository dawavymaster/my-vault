> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Create REALISTIC GRASS in Roblox"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-terrain, topic-modeling-blender, topic-map-building, topic-optimization]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=zMN_rP30H5Y
video_id: "zMN_rP30H5Y"
original_title: "How to Create REALISTIC GRASS in Roblox"
date: 2026-08-15
duration: "13:49"
duration_seconds: 829
views: 94546
likes: 3331
comments: 132
chapters: 5
quality: keep
quality_score: 31.3
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Create REALISTIC GRASS in Roblox

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=zMN_rP30H5Y) · 2026-08-15 · 13:49 · 94,546 views · 3,331 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-zMN_rP30H5Y-02_00026s_roblox-grass.jpg|480]]

## Summary

The video compares three ways to make grass:

1. **Terrain grass**: built in, animated and cheap, but uniform.
2. **3D grass meshes**: skipped because they lag.
3. **Decal-card grass clumps**: the main tutorial. He makes alpha-cutout cards in Photopea and Blender, imports them with `SurfaceAppearance`, and scatters them with the Brush tool.

It ends with optimization (no shadows, cheap collisions, occlusion and streaming). His demo field is about **1M triangles and about 30 draw calls**.

## Key steps

**Terrain grass**
1. Select **Terrain** and turn on **Decoration** (animated grass appears only on the **Grass** material).
2. Tune **GrassLength** and the grass colour in **MaterialColors**.
3. Wind comes from `Workspace.GlobalWind`. The **Wind** widget/dragger sets its speed, yaw and pitch.

**Decal grass cards**
1. In Photopea, make a **512 × 512** canvas with **4** grass cut-outs. Use **Color to Alpha** (opacity threshold ≈ 75) to remove the background. A later step gives the cards about 20% transparency.
2. In Blender:
   - make 4 planes, each rotated 90° and textured with one cut-out (Image Texture with alpha);
   - offset the top edges so they lean;
   - snap them together and join with **Ctrl + J**;
   - **double-tap G** (edge slide) to pull UV-edge bleed off the card edges;
   - export **FBX** with **Limit to → Selected Objects**.
3. In Studio, on the imported MeshPart:
   - **DoubleSided** on, **RenderFidelity Performance**;
   - **CanCollide, CanQuery, CanTouch and AudioCanCollide** off;
   - **CollisionFidelity Box**.
4. Add a **SurfaceAppearance**: ColorMap = the cut-out, **AlphaMode = Transparency**, plus a normal map from an online normal-map generator (strength ≈ 0.5). Make a few darker duplicates for variety.
5. **Brush tool** plugin: spacing **2-3**, radius about **16**, painting in clumps rather than an even carpet.

**Optimization**
- **CastShadow off** on every grass card.
- Hilly terrain hides distant grass through **occlusion culling**.
- His demo uses streaming with a **300**-stud radius, but he recommends keeping the **default**.

## Settings and values

| Object | Property | Value (as shown) |
|---|---|---|
| Terrain | `Decoration` | true |
| Terrain | `GrassLength` | to taste (docs: 0.1-1) |
| Workspace | `GlobalWind` | Vector3; sets speed and direction |
| MeshPart | `DoubleSided` | true |
| MeshPart | `RenderFidelity` | Performance |
| MeshPart | `CollisionFidelity` | Box |
| MeshPart | `CanCollide` / `CanQuery` / `CanTouch` / `AudioCanCollide` | false |
| MeshPart | `CastShadow` | false |
| SurfaceAppearance | `AlphaMode` | Transparency |
| Workspace | `StreamingTargetRadius` | default 1024 (recommended) |

## API check

- `Terrain.Decoration` currently animates grass on the **Grass** terrain material only, and `Terrain.GrassLength` takes **0.1-1** (Creator Docs). `Terrain.MaterialColors` is editor-only (not scriptable).
- `Workspace.GlobalWind` drives animated grass, dynamic clouds and particles that have `WindAffectsDrag`.
- `MeshPart.DoubleSided` / `RenderFidelity`, `CollisionFidelity` (on `TriangleMeshPart`), `BasePart.AudioCanCollide` and `SurfaceAppearance.AlphaMode` (Overlay is the default; use **Transparency** for cut-outs) are all current.
- The docs confirm that the engine does **frustum and occlusion culling** by default.
- The docs recommend the **default `StreamingTargetRadius` of 1024**, which matches his advice not to copy his 300.

> [!info] Promo
> He offers his grass assets for free in his Discord. Those assets were not reviewed for this note.

## Chapters

- [0:00](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=0s) Intro
- [0:18](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=18s) Roblox Grass
- [1:56](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=116s) 3d Grass
- [2:09](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=129s) Decal Grass
- [11:00](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=660s) Optimization

## Keyframes

![[theicedguy-zMN_rP30H5Y-02_00026s_roblox-grass.jpg|360]]
[0:26](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=26s)

![[theicedguy-zMN_rP30H5Y-03_00119s_3d-grass.jpg|360]]
[1:59](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=119s)

![[theicedguy-zMN_rP30H5Y-05_00207s.jpg|360]]
[3:27](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=207s)

![[theicedguy-zMN_rP30H5Y-06_00345s.jpg|360]]
[5:45](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=345s)

![[theicedguy-zMN_rP30H5Y-08_00621s.jpg|360]]
[10:21](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=621s)

![[theicedguy-zMN_rP30H5Y-10_00759s.jpg|360]]
[12:39](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=759s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Skill - Procedural Generation and Terrain
- Skill - Map Building
- Art - Map Environment and Interior Design
- Art - Asset Optimization
- Art - UV Unwrapping and PBR Texturing
- Reference - Performance Checklist
- [[YouTube - Kingkade3D - Three Ways to Make Trees]]
- [[YouTube - TheIcedGuy - How to make OPTIMIZED Realistic Trees for Roblox Games]]
- [[YouTube - RobloxCreators - Manage level of detail settings on Roblox]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=0s) Intro**
>
> Grass can make your game feel alive, make it feel real. But Roblox's grass kind of sucks. But what if it didn't? In this video, I will be showing you how to make realistic grass and optimize it to fit any game. Let's begin. Now, there's three main ways you can make grass. Let's start with the default
>
> **[0:18](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=18s) Roblox Grass**
>
> Roblox grass option. Okay, getting the default Roblox grass is pretty easy. Usually it's enabled already, but if it's not, you can go into this workspace tab, click on terrain, enable decoration. Now, if you don't see this, it's probably because the terrain material isn't grass. Now, if it's ground, leafy grass, stone, or anything, grass won't show up out of it. So, what you need to do is you need to make sure it's selected as grass right here. If you paint over it, then you can see grass is showing. Now, there are a couple of settings you can change with this grass, such as the grass length. This simply just changes the length of the grass. If you increase it, it'll be taller. At the highest setting, it will be pretty much the size of a character, but if you decrease the size to its smallest amount, it won't be above the legs of the character. Now, increasing or decreasing this will change the density of the grass blades.
>
> The smaller them are compacted it'll be, the larger the less compacted it'll be. Now, another thing you can do with this is change the grass color. And you can do this by going into this material colors here, finding what says grass, then if you alter this color, it'll change the material and the grass color. So, if you want it to be blue for some reason or anything like that, you just change it. And another thing you can do is change how the wind affects it. So, if you go into this tab, search up wind direction, you'll get this. The speed controls how fast the wind is flowing. The yaw changes the angle at which it flows, and the pitch changes if it's flowing upward or downward. And this wind feature is really the main benefit of using Roblox grass, cuz it's just really hard to replicate this kind of wind motion. Now, the next type of grass
>
> **[1:56](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=116s) 3d Grass**
>
> is 3D grass. In simple terms, this is just a high-fidelity modeled grass with each blade being an actual part. We'll be glossing over this because it tends to be rather laggy.
>
> **[2:09](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=129s) Decal Grass**
>
> So, that leaves one option left, which is decal grass. And it's quite simple to make, actually. Okay, to begin, just open up a new Chrome tab, and then just search up grass image. Then, what you should be looking for is images that look like this, where it's grass in a transparent background. I would recommend getting four different images, all that are somewhat similar to each other, so we can use it for extra variation. Once you get your four images, go into a photo editing program. I'm using Photopea. It is free, so you should use it. I'm going to do new project and set the width and height to 512. Then, what I'm going to do is I'm going to drag in the images I just saved. And when you're dragging in your images, make sure you scale your grass a little bit smaller. That way, it's not so close to the top of the texture. And make sure that this image is transparent. So, just drag in each of your grass images you saved.
>
> Now, if one of yours doesn't have a completely transparent background like this, what I usually do is I bring in a black rectangle, send it to the background, then I click on the image, then I click on this little search icon, then I type in alpha and select color to alpha, then I set this color right here to white, and I decrease this opacity threshold just until you start seeing little bits of white right here. So, I think 75 works. Then, increase this transparency threshold a little bit, just so there's no nothing in the background. I'd say around 20% works. Then, you can just go back and tweak these a little bit more if you need. Then, when you're done with that, make sure the transparency works. Here, it's a little too transparent, so you can just go back here and tweak it a little bit more. And if there's adequate room next to the image, you can always scale it up a little bit. Then, once you have your four images all done and ready to go, you can just export them out from Photopea and just save it and then we'll go into Blender.
>
> If you wanted to spare some time and not go through this hassle, then you should join my Discord server and pick up some of my pre-made grass assets for free. And while I have your attention, if you found this video or one of my other tutorials helpful, then consider helping me reach my goal of 10,000 subscribers by the end of the year. Also, if you're on mobile, I think there's a high button that helps this video in the algorithm someway. So, maybe try that. Okay, back to the video. Now, once you're in Blender, you can press shift A to bring up this menu, go into mesh, add in a plane, rotate it 90°, then once you have this image here, go into the shading tab, then select new, do shift A, type in image, select an image texture, click on the open tab, then click on one of those grass assets you saved previously. It doesn't matter which one right now. Then, plug the color into color. If you really wanted to, you could plug the alpha into alpha, but you don't need to do that right now.
>
> Then, once you have this image, you can rotate it, you can duplicate it by pressing shift D, and just keep doing this to add some randomness to your grass clump. Now, this is a little bit too dense, so you can always just move it around. You can press A to view everything at once, that highlights everything. It just helps viewing a little bit more. So, just spread this out a little bit, make it even. And once you have a grass clump that looks adequate, once you have something that looks good, what I recommend doing is selecting all these and selecting the top edge and just bringing it across slightly. This will add some more depth and won't make it look flat when viewing from above. So, just drag these randomly across, just fill it in a little bit. And then once you have something that looks like this, you're doing pretty good. Next, what you want to do is randomly scale these. So, just select random planes and size them a little bit differently.
>
> You don't want any really small cuz that'll just look weird and yeah. So, just scale them randomly. And another tip you can do is go right up to here, select the snapping icon, and make sure it's selected on edge. Then, when you drag it, you can snap everything down to the same edge, so everything's even. Select all of them, then click on one of the center ones and do Ctrl J to join them as one model. And that's the main way you make decal grass. There are some other ways you can do it like these. This one simply follows the same procedure as the first one, but it simply has a couple more loop cuts to add some more depth. Now, the downside with using this is that it's a lot more vertices, a lot more triangles, so it does cause more lag. And it doesn't look that much better. And another way you can do it is by creating clumps of grass like this and then spreading this around. Now, this has a benefit of adhering to the terrain a little more closely, but it can be a little bit too uniform.
>
> But, the main downside is that it creates a whole lot more objects than the other one. And Roblox Studio just lags simply by having more objects, even if it's the same triangle count. So, just be aware of that. Now, another thing you should do is select all of these top vertices and double-tap G to slide them down a little bit. Now, you do this to prevent image bleeding into the top. And you can also do this for the bottom, too, just a little bit. Make sure they all line up still. Anyways, anyways, anyways, once you have this Anyways, once you have this clump finished, anyways, once you have this object finished, you should select it, go into file, export FBX, and just save it as something you'll remember. Then, make sure you do limit to selected objects, export FBX. Then, you can go into Roblox Studio. Okay, once you get into Roblox Studio, you should go into the home tab and press import, find the model you just saved, then just simply import it.
>
> Now, if it imports and it's way too large, you can simply just scale it down and make sure you name it something you remember. Go into the mesh and select double-sided. This way you can actually see it. Then go into the render fidelity, set this to performance, set the can collide to false, set the can query to false, set the can touch to false, set the audio can collide to false, set the collision fidelity to box. This just helps with performance. Then what you want to do is just make sure it's the right size. Then go into the mesh plane, add in a surface appearance, click on the color map, and add in one of the textures you saved. Once you do this, set the alpha mode to transparency, and then it should be basically finished. Now, another thing you can do is adding in a normal map. Now, in order to do this, go back into Google and search up normal map generator. I recommend using this GitHub one.
>
> We'll select one of the textures you created, and I recommend setting the strength to 0.5 and the blur sharp to -1. Then just download that normal texture and add it in here. And this will simply just add in just a little bit more depth to it. So, yeah, now you can just duplicate this model, go into the surface appearance, and change the color map to each new texture you created, and just repeat the process. Once you're done, you should have four different objects for the four textures you saved. And now it's time for actually scattering these objects. And the way I recommend doing this is through this plugin called brush tool. Now, I'll link this in the description. Now, before you add these brushes to the brush tool, what I recommend doing is duplicating them and going into the surface appearance and decreasing the color just a little bit so it becomes slightly darker and just adds a little bit more variation to the models.
>
> Make sure you name these all differently so you don't get confused. Then simply add them all to the brush. Then the radius increases and decreases the size of which it'll be scattered. So, if you set this really small, it'll be a very fine brush. Set it really large, it can go across massive areas. The spacing determines how many objects will be scattered in the radius. So, if you set this really low, there will be a lot. If you set this really high, there will be barely any. So, what I recommend doing is setting the spacing to two to three and the radius to 16. If it's larger than 16, it usually doesn't fill in as well and there'll be little gaps in the area. Now, you simply just scatter it all around. Now, depending on how good your PC is, this could cause a whole lot of lag. So, just be cautious of that because you are, in fact, placing hundreds of assets. But, it is a quick way to create really nice-looking grass.
>
> Now, one thing I recommend is not evenly distributing every type of grass at once like this because this isn't realistic. But, what I do recommend you do is creating different groups that you'll scatter separately. Now, what I mean by that is enabling three different grass particles and just going around adding little random strokes like this. And you'll slowly fill in with the different types of grass. You fill in all of these empty gaps. Then, once you're done doing the first part, disable it and select the next grass you want to scatter randomly. You just want to fill in all of these little gaps. And then, finally, go in with your last little selection and fill in every little last gap. And by doing this, you just create natural little spots where different vegetation grows, which does reflect real life more closely. And that's the basics of creating nice grass in Roblox.
>
> **[11:00](https://www.youtube.com/watch?v=zMN_rP30H5Y&t=660s) Optimization**
>
> So, to start off, one of the quickest way to improve performance is by disabling the cash shadow property. Now, you can hardly notice whether it's on or off. Makes a very minimal difference and it creates a much more performant experience if you disable all of the cash shadows with all of these thousands of grass parts. So, that's the first thing I recommend doing. The next thing I recommend doing is when you're creating your terrain, make sure it's very hilly. Now, the reason for this is because Roblox has a built-in occlusion culling feature. And that means, if I just go into wireframe, all the objects hidden behind something are automatically removed from the scene. So, if you naturally have a very hilly scene, then objects will be hidden automatically. But if you have a very flat scene, you'll be able to see all of the parts, which will be very laggy. But if you have a very hilly scene, everything behind will be deleted.
>
> That's just a quick way to optimize and have a just a more interesting-looking scene. Now, the next thing you can do is adding in different objects into the scene that will also take advantage of this occlusion culling feature. So, like with the hills, if you have a simple object in front of something, it will delete everything that's behind it. Now, good examples of this are trees and buildings. So, if you have a very thick forest, a lot of those trees will cover up a decent amount of grass. And of course, with buildings, they take up a whole lot of space, so everything behind them will be culled out. So, while it might be nice to have an open field, it would be better to spread random objects throughout it just to increase performance a little bit. Now, another way to increase performance is using the streaming function built into Roblox. Now, what this means is that around the character, it will stream in items in a set radius.
>
> So, the larger this number, the further things will render. And the smaller this number, the closer it will be to the character. So, if you, for instance, set this to like 300 and then test it real quick. So, as you can see here, only objects that are 300 studs away from me are loaded in. And when I walk around, you'll see things start to be streamed in. It's a little bit glitchy right now, but that's another way to increase performance. But I personally wouldn't tweak this that much. I would just leave it at what it was before. Now, ultimately, having this many objects will cause lag. And it's really up to you to determine how many parts and objects you want in your scene. You You always decrease the density while brushing the grass around, and that will help with the lag quite a lot, but it is just a give and take. You have to decide how large you want the scene to be, and if you want grass over every single part.
>
> Now, this entire scene is only a million triangles, which in, you know, the grand scheme of things isn't that much. It's only 30 draw calls as well. So, just be aware of that. Yeah.
