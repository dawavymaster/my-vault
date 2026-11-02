> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to make OPTIMIZED Realistic Trees for Roblox Games"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-modeling-blender, topic-optimization, topic-map-building]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=B5wgRqgJbGU
video_id: "B5wgRqgJbGU"
original_title: "How to make OPTIMIZED Realistic Trees for Roblox Games"
date: 2026-07-14
duration: "15:20"
duration_seconds: 920
views: 19876
likes: 1002
comments: 41
chapters: 6
quality: keep
quality_score: 28.0
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to make OPTIMIZED Realistic Trees for Roblox Games

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=B5wgRqgJbGU) · 2026-07-14 · 15:20 · 19,876 views · 1,002 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-B5wgRqgJbGU-01_00008s_generating-the-tree-mesh.jpg|480]]

## Summary

He builds realistic **trees under 3k triangles** for Roblox:
- generate the trunk with Blender's **Sapling Tree Gen** extension;
- make leaf cards from cut-out textures;
- scatter the leaves with a **Hair particle system** driven by a vertex group;
- make the particles real, then decimate and clean up;
- import with **SurfaceAppearance** leaves and a **MaterialVariant** bark;
- paint the trees into the map with the Brush tool.

## Key steps

1. **Install Sapling:** Edit → Preferences → **Get Extensions** → "Sapling Tree Gen". Then **Shift + A → Curve → Sapling Tree Gen**. If the settings panel closes, **F9** reopens it.
2. **Tree settings:**
   - start from the **White Birch** preset;
   - Geometry: bevel resolution 1, curve resolution 2 (low poly);
   - Branch Splitting: levels 1-2, with branch growth and vertical attraction to shape the crown;
   - root flare;
   - ≥ 30 branches;
   - change the random **seed** for variations, and save your own preset.
3. **Convert:** **Ctrl + A → Visual Geometry to Mesh**. In Edit Mode, circle-select the branch tips and assign them to a **vertex group** for leaves.
4. **Leaf texture:** in Photopea, a **1024²** sheet with four **512²** branch cut-outs on transparency. In Blender, a plane with an Image Texture using alpha. **Double-tap G** to slide the edges in so there's no bleed.
5. **Leaf particles (Hair):**
   - **Render As: Object** (the leaf plane);
   - Advanced → Rotation, orientation **Global Z**;
   - scale randomness ≈ 0.6;
   - **Density** from the vertex group, weight-painted at 0.5 / 0.1;
   - he uses **4 systems** with counts of 150 / 50 / 75 / 75 and scale ≈ 0.5.
6. **Bake down:**
   - Object → Apply → **Make Instances Real**, then join;
   - delete leaves poking through;
   - trunk **Decimate** ratio ≥ 0.6;
   - leaves: Mesh → Clean Up → **Degenerate Dissolve** (≈ 0.25) and **Delete Loose**;
   - target **< 3,000 tris**.
7. **Export** FBX and import into Studio.
8. **Leaves:** a SurfaceAppearance with the cut-out as ColorMap, **AlphaMode Transparency** and a normal map.
9. **Bark:** a **MaterialVariant** made from a 1K PBR set (AmbientCG or Poly Haven), with **MaterialPattern Organic** and tiling (StudsPerTile) adjusted.
10. **Collisions:**
    - leaves: CanCollide off and **CollisionFidelity Box**;
    - trunk: default;
    - **RenderFidelity Performance**.
11. **Under-glow fix:** if the leaf undersides glow, add a white roughness map (fully rough).
12. **Placement:** the **Brush tool** with random scale 0.8-1.2.
13. **Roots:** extrude vertices and add a **Skin** modifier. In Edit Mode, **Ctrl + A** scales the skin radius.

## Settings and values

| Stage | Setting (as shown) |
|---|---|
| Sapling preset | White Birch, branches ≥ 30, levels 1-2 |
| Leaf texture | 1024² sheet, 4 × 512² cut-outs |
| Hair systems | 4 × (150 / 50 / 75 / 75), scale 0.5, random 0.6, Global Z |
| Decimate trunk | ratio ≥ 0.6 |
| Leaf cleanup | Degenerate Dissolve 0.25, Delete Loose |
| Budget | < 3k triangles per tree |
| Studio leaves | SurfaceAppearance AlphaMode Transparency · CollisionFidelity Box · CanCollide false |
| Bark | MaterialVariant, MaterialPattern Organic |

## API check

- `SurfaceAppearance.AlphaMode` (Transparency / Overlay, plus others), `MaterialVariant` (BaseMaterial, ColorMap, NormalMap, RoughnessMap, MetalnessMap, **MaterialPattern**, **StudsPerTile**), `TriangleMeshPart.CollisionFidelity` and `MeshPart.RenderFidelity` are all current.
- Sapling Tree Gen is now a Blender **extension** (4.2+), not a bundled add-on. The Blender names are as shown in the video.

> [!info] Promo
> He plugs his Ko-fi asset store.

## Chapters

- [0:00](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=0s) Generating the tree mesh
- [2:55](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=175s) Creating and texturing leaves
- [6:21](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=381s) Setting up leaf particles
- [9:38](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=578s) Finalizing and optimizing
- [11:42](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=702s) Roblox Studio integration
- [13:59](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=839s) Root creation and variations

## Keyframes

![[theicedguy-B5wgRqgJbGU-01_00008s_generating-the-tree-mesh.jpg|360]]
[0:08](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=8s)

![[theicedguy-B5wgRqgJbGU-03_00389s_setting-up-leaf-particles.jpg|360]]
[6:29](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=389s)

![[theicedguy-B5wgRqgJbGU-04_00586s_finalizing-and-optimizing.jpg|360]]
[9:46](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=586s)

![[theicedguy-B5wgRqgJbGU-05_00710s_roblox-studio-integration.jpg|360]]
[11:50](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=710s)

![[theicedguy-B5wgRqgJbGU-06_00847s_root-creation-and-variations.jpg|360]]
[14:07](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=847s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Skill - Blender and Model Making
- Art - Blender to Roblox Export Workflow
- Art - Asset Optimization
- Art - UV Unwrapping and PBR Texturing
- [[YouTube - Kingkade3D - Three Ways to Make Trees]]
- [[YouTube - TheIcedGuy - How to Create REALISTIC GRASS in Roblox]]
- Reference - Performance Checklist

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=0s) Generating the tree mesh**
>
> This is how you can quickly make optimized realistic trees in Blender. Let's begin. Okay, to begin you can delete all these. Let's go up to preferences. Going to get extensions, search up tree, then install the sapling tree generator. Then make sure it's enabled in the add-ons. Then when you press shift A, go to curve, you should see sapling tree gen right there. Now, there's a lot of settings that you can change that will affect it drastically. But make sure you do not click off this menu like click onto this cuz then you can't bring it back up unless you press F9 and it'll bring it back up, but I would just recommend not clicking off of it. Now, to begin I would go into a preset one such as white birch. I would just start with this. Make sure in geometry you decrease these resolutions a bit because it can be pretty dense to start out. I typically have one bevel and two curve to begin. Then you can go into branch splitting.
>
> The base splits are how many split at the base. Then levels are how many times it splits moving out the tree. You should really only have it set to one or two. For now, you can always go back and tweak it. Now, for the branch growth, this one affects how long the trunk is. So, if we go back to branch splitting set to zero, this is how long the trunk is and this one's how long the branches are. So, when you're creating a tree like this, I would recommend having more branches than you think you should. You can always go back and delete them. It'll help with setting up leaves, so you know, just trust me on that. Then you can go to vertical attraction. This increases or decreases how the gravity affects it. This as well as the downward angle affects how it goes. Like that, so you can tweak these to get a different effect and see how it looks. Then you can go to branch radius and just tweak the ratio.
>
> Usually it's pretty good as the default. Maybe just increase it slightly and increase the root flare a little bit. Now, to decrease this triangle count even more, you can go to growth. You can go to branch splitting, decrease this curve resolution quite a bit. I would recommend setting it to eight there and about four there. Then you can decrease the amount of branches as well. Usually you don't want any less than 30 to begin. You can go ahead and tweak these settings and once you have something good that you like, you can go back to geometry, set a name right here. You can set it to tree. I'll just name it tutorial tree. Then you can do export preset and you can load in that tree anytime you want. Yeah, then you can play with the random seed and quickly create just lots of different variations of trees. So once you do have something good that you like, I would recommend something that looks similar to this.
>
> What you can do now is just do control A, visual geometry to mesh. This just turns it from a curve into an actual mesh. Then what you should do is get the circle select, increase the radius a bit and select all of the edge branches. Going into wireframe view will help a lot in this. So just go around, select all the branches. It doesn't need to be that precise and even. Just something like that will do. And then go into vertex groups and add a vertex group and click assign. You can name this. I'm just going to leave it as group. Next
>
> **[2:55](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=175s) Creating and texturing leaves**
>
> we're going to start on making the leaves. So for this, add in a plane. Sorry to interrupt, but did you know that not even 3% of people watching are subscribed? So if you find this video helpful, it would mean a lot if you could press that button. Okay, back to the video. Scale it however you want. Then to find the leaf, you can go into Google. You can just search up branch texture. Go into images and then just download any of these. I would recommend downloading four textures and have it be a leafless branch like this. Then go into a photo editing software. I'm going to be using Photopea. Select new project. Make sure it's set to 1024 by 1024. Click to create. Then you can drag in your images. Make sure they're 512 respectively. Just put them into each corner. If they're too big, you can always scale them down. Okay, something like this works. Make sure they're transparent as well. Now depending on how optimized and how low triangle count you want your finished product to be, you You skip this step and just use these as your textures, but what I'm going to do is just decrease the size of these and multiply them multiple times.
>
> That way it looks like there's multiple branches strung across, so it looks more detailed. But it will result in lower quality textures, so I'm just going to Okay, now I'm done. Now, the reason I did that is because since there's four textures on these, it requires four times less the parts required to show this much detail. A lot of the texture quality does get lost, so you know, it's a balance you have to maintain. Now, it's also important to make sure that these textures fit somewhat. Now, what do I mean by that? This texture is a little more saturated than that one, and this one's a little more cool than that one. So, what you could do is just decrease the contrast a little bit, change the color, change the saturation a little bit, you know, just something like that. So, it fits a little closer. But you know, that's of course your preference. So, once you have all of this whole done ready, you can just export as PNG.
>
> Then you can go back into Blender. Now, select your plane, go into the shading tab, then select new, bring in an image texture, open up that file you just saved, plug the color into color, the alpha into alpha, bring up the roughness. There you go. Now, go into UV editing and just make sure that these fit onto the plane. Something like this will work. Make sure there's no overlapping bits like that. Now, you can always do double tap G and just drag it up a little bit. Something like that works. Now, it's important to double tap G instead of just moving it, cuz that will distort the texture. By double tapping G, you maintain the texture and you can move the vertices. That's just a quick little tip. Now, what you can do is add in some loop cuts like that. Let's go back to layout mode, and then just give it some depth. Just play around with it a little bit. Doesn't need to be even or anything and shade smooth.
>
> That just gives it some depth. Make sure the origin is in the center of it like that. Okay. Now, duplicate this four times for each of the textures you have. Go back to UV editing then just place it over the texture like that. Get the seams a little bit closer. Something like that will work. And just do that for each texture. There you go. Something like that will work. And now we can just add a quick little temporary material here. Just change the base color to brown. Okay. Now, what we're
>
> **[6:21](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=381s) Setting up leaf particles**
>
> going to do is we're going to add in a particle system. Go into your particles right here. Click on this. You can name this to anything you want. I'll just name it to tree one or leaf one would work better. Set it to hair. Set this number to 10 for now. Make sure you click on advanced. Go to rotation. Set this to global Z. You can leave these be for now. Go into render. Render as object. Select your leaf. There you go. You can see it up there. Now, for scale randomness, I typically do 0.6. Just increase the scale a whole lot. Make sure you apply these rotation and scales. Also, make sure you save your file. I'll just name this to tree test. Now, if these aren't oriented properly, you can always rotate these as so. Just so it's facing downwards like this. Something like that works. Okay. Now, you can go increase randomize a little bit. Increase your inner phase a little bit. I wouldn't recommend changing the phase at all.
>
> Just leave it at zero. Next, we're going to go into the vertex groups. For density, just select the group. Now, you can crank up the number. You can increase the randomize and makes it more fluffy like that. You can leave it be. I like having it pointing down a little bit more. So, leave it like that. Then, what I typically do is just refine this vertex group a little bit. So, go into weight paint like this. Set the weight to 0.5. Then, go around all these branches like this. Doesn't need to be perfect or anything. You just want there to be more leaves at the end and less fading into the trunk. And then you can set the white paint to zero for the trunk. Go up like that. Do something like that. Then enable it again. I'd say that looks a little bit better. Honestly, what you could do is set this to 0.1 and just increase it like that. That way there's even less clumped up in the middle and I think that looks better.
>
> Okay. Next, to get some variety in label this leaf one and duplicate it. Label this leaf two. Duplicate it. Label this leaf three. Duplicate it and label this leaf four. Now you should have four of these and add in four particle systems. Make sure these all line up. Third system for the third leaf. Fourth system for the fourth leaf. First system for the first leaf. Then what you can do is go into the systems and then just change the object. For the second system, I'll be selecting this. Boom. For the third system, I'll be selecting the third texture. For the fourth system, I'll be selecting the fourth texture like that. Then if it looks like this, go into density. Select your vertex group again. And there you go. Now, what I typically do is have one leaf show up a whole lot more than the others. So for that, I will use this one. Set the number to this to about 150 to begin with. For this branch, you want this to be really low.
>
> Just set it to 50 like that. And for this one, you can just set it to like 75 will work. This one, just set it to 75 again. And look at it with all of them. Now, I would increase the scale. Scale to 0.5 for all of them. Just play around with the particle settings until you get something that looks good. While this time lapse plays, I wanted to let you know that I will be selling these tree assets and much more on my Ko-fi shop. So if you don't want to go through the hassle of making these, you can always purchase them. It helps support the channel, too. Anyways, back to the video. Okay, I think this looks pretty good. Good enough. What I'm going
>
> **[9:38](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=578s) Finalizing and optimizing**
>
> to do is just shift duplicate this, move this off just in case I want to use it for something, hide that, and select the tree, select make instances real, then you can click on the stump itself, then visual geometry to mesh. Now, what you need to do is select all of these base textures, duplicate them, select all these leaves, unselect the trunk, just click on one, control J to combine them all, and delete all of these. Now, you have the leaves and you have the trunk. Now, I typically do is delete these branches that are poking out a little bit. So, to do that, just get the circle select, and then just select all of these that are poking out a little bit. You can select more at the top since most people won't see that, and less at the bottom because that will be more noticeable. Select all of them. Something like this will do. Then, just delete them all. If parts sticking out like this, just move it into the leaves so it's less noticeable.
>
> Decrease the scale maybe, like that. You always go in and tweak it a little bit more, up to you, of course. Then, what you can do is further optimize this since 5K triangles is a little bit too much. Go into the stump, add on decimate modifier. I typically don't go any lower than 0.6. That decreases it quite a lot. Then, what you can do is go into the leaves, select everything, go into mesh, clean up degenerate dissolve. Increase this so it deletes all of those little faces. Once you see some big changes, you should stop. Do 0.25. some. Then, you can go into mesh, clean up, delete loose, then it removes all the vertices left over. Now, you typically want it to be below 3,000 triangles. Right now, it's at 3,700. So, what you can do is select the leaves, add a decimate modifier, and just decrease it until the model's at 3,000. Of course, you can have it higher if you don't really care about that, but I don't think it makes a significant enough impact, and destroying 700 triangles makes a significant impact on performance when you have massive forests.
>
> Okay, now once you have this all done, you can select it, click on export FBX, select the objects, then export FBX. Then you can go into Roblox
>
> **[11:42](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=702s) Roblox Studio integration**
>
> Studio, go into any random place, select import, find your model, and then just import it. Once it imports, you can scale it down, go into your leaves, copy that texture ID, add in a surface appearance, paste that texture ID into color map, make sure the alpha mode set to transparency, then it loads in. Now another trick you can do is add in a normal map. Search up normal map generator, load in your original texture, increase the bias as much as you want, save it, import the normal map into the surface appearance. That just adds just a little bit more depth to it. See, it just adds a little bit more depth to it. Now for the trunk, what I would suggest doing is creating a material variant from a PBR texture. Now to do that, you can go back to Google, search up AmbientCG. You can use this or Poly Haven, those are the two websites I suggest. Search up bark, any of these will do, download a 1K, unzip the file, go back into Roblox Studio, click on material, material manager, add material variant.
>
> For color, find your color map. For normal, find your normal map. For roughness, find your roughness map. Apply it to the tree. Make sure this is set on organic. You can increase or decrease the tiling as you see fit. Now to optimize this for games, what I would suggest doing is click on the leaves, disable all of these collisions, make the collision fidelity set to box, and then for the stump, you can disable all of these if you don't need them, and keep the collision fidelity set to default. Now to create massive forests easily, I would recommend using the brush tool, add your brush, increase the spacing and the radius quite a bit, make the rotation random, make the scale random, I'm this to about 0.8 and 1.2. Make the orientation up and just spread it all around. If you see a weird little under glow to the leaves, what you can do is just go into toolbox, go into decals, search up white, select this copy asset ID, then go into your roughness map, paste that in, then you'll see it go away.
>
> Also, make sure the render fidelity is set to performance for both the trunk and the leaves because there's thousands of trees in a forest, you want to make sure that they're as optimized as possible so you can massive forests that look good.
>
> **[13:59](https://www.youtube.com/watch?v=B5wgRqgJbGU&t=839s) Root creation and variations**
>
> Now, to get roots, what you can do is just add in a plane, go into edit mode, merge at center so you can just get a vertice. Push these vertices out a little bit, feel like this, make it go down. Something like this will do. Then you can add in a skin modifier and then if you really wanted to, you could add in a subdivision surface. You can press control A on a vertice and it will increase the thickness. Then just something like this will do. You can obviously make this look better. Supply these, shade smooth, decimate it. Okay, this kind of looks terrible but if you spent more time at it, it can look better. Anyways, now the good thing about this method is that you can easily make a lot of variants from it. So, really all you need to do is add in another sapling tree, select your preset, change the seed, copy the material, make sure you apply this, then do your particle things. All the particles that have been saved from the previous version, only thing you have to redo is selecting the vertices, which is really not that difficult.
>
> Do it in about 30 seconds. Honestly, closer to 10 seconds. Just something like that will work. Go to vertices, vertex groups, add group, assign, then go into select the density for each group, then just reselect all of these objects. There you go, you have another tree in less than a minute. Now, I hope this tutorial helped you. Goodbye now.
