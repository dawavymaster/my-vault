> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Easily Create Professional Roblox Models"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-modeling-blender]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=T0r_3uo6yQI
video_id: "T0r_3uo6yQI"
original_title: "How to Easily Create Professional Roblox Models"
date: 2026-06-30
duration: "8:37"
duration_seconds: 517
views: 16440
likes: 578
comments: 25
chapters: 0
quality: keep
quality_score: 18.7
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Easily Create Professional Roblox Models

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=T0r_3uo6yQI) · 2026-06-30 · 8:37 · 16,440 views · 578 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-T0r_3uo6yQI-01_00064s.jpg|480]]

## Summary

The full **Blender → Substance Painter → Roblox Studio** pipeline, shown on a fantasy sword:
- model it (extrude, loop cuts, inset, bridge);
- UV unwrap;
- export FBX;
- texture it in Painter with the Roblox SurfaceAppearance template;
- export the maps;
- re-link them in Blender;
- import into Studio, with fixes for scale, missing SurfaceAppearance and flat-looking metal.

The presenter introduces himself as "Black Eyes".

## Key steps

1. **Model:**
   - extrude edges along the blade outline and fill faces;
   - **loop cuts** for the inner bevel shape;
   - **inset** and **Bridge Edge Loops** for the ring;
   - clean the topology so the shading is smooth.
2. **UV:**
   - mark seams on sharp edges and natural breaks (**Select Sharp Edges** speeds this up);
   - check the normals and delete hidden or unneeded faces;
   - **apply scale**;
   - check with a UV-grid image and add seams to pack better.
3. **Export** the selected objects as **FBX**.
4. **Painter setup:** File → New → choose the FBX, template **"Roblox surface appearance"** (as named in the video). Use auto-unwrap only if you didn't unwrap in Blender.
5. **Bake** the mesh maps with **anti-aliasing supersampling 16×**.
6. **Texture the blade:**
   - brushed-metal material in **triplanar** projection, rotated 90° so the brushing runs along the blade;
   - hand-painted edge damage;
   - **dirt generator** for colour variation;
   - metal edge wear;
   - a **clouds fill in a black mask** to break up the uniformity;
   - a gradient so the blade is lighter at the top;
   - **curvature** with a separate **Blur filter** instead of the generator's own blur;
   - a detail-scratches fill layer with height.
7. **Handle:** leather, a dirt generator, grunge, and a scratches fill in a mask with height.
8. **Export textures** (all maps).
9. **Blender re-link:** in the Shading tab, select the Principled BSDF and press **Ctrl + Shift + T** (Node Wrangler's Principled texture setup) to wire up all four maps. Export FBX again.
10. **Studio:**
    - **File → Import** the FBX;
    - if it's huge, scale it down in Blender or Studio;
    - metal looking flat usually means **`Lighting.EnvironmentSpecularScale` = 0**, so set it to **1**;
    - if a part has no SurfaceAppearance, add one and set ColorMap / MetalnessMap / NormalMap / RoughnessMap by hand;
    - copy it and use **Paste Into Selected** to apply it to the other parts.

## Settings and values

| Step | Setting (as shown) |
|---|---|
| Painter template | "Roblox surface appearance" |
| Bake | Anti-aliasing: Supersampling 16× |
| Metal projection | Triplanar, rotated 90° |
| Curvature | Blur via a separate **filter**, not the node's blur |
| Blender textures | Ctrl + Shift + T (Node Wrangler) |
| Studio metal fix | `Lighting.EnvironmentSpecularScale` = 1 |

## API check

- `Lighting.EnvironmentSpecularScale` (specular light from the environment) is current; 0 kills environment reflections on metal, as he says.
- `SurfaceAppearance` ColorMap, MetalnessMap, NormalMap and RoughnessMap are current. The Studio 3D Importer supports PBR textures on FBX.
- **Ctrl + Shift + T** needs the **Node Wrangler** add-on enabled.
- The Painter template name is as shown in the video and was not verified against Adobe's current template list.

## Chapters

_No chapters on YouTube. Timestamps for the keyframes are below, and the transcript is split into 5-minute parts._

## Keyframes

![[theicedguy-T0r_3uo6yQI-01_00064s.jpg|360]]
[1:04](https://www.youtube.com/watch?v=T0r_3uo6yQI&t=64s)

![[theicedguy-T0r_3uo6yQI-02_00193s.jpg|360]]
[3:13](https://www.youtube.com/watch?v=T0r_3uo6yQI&t=193s)

![[theicedguy-T0r_3uo6yQI-03_00323s.jpg|360]]
[5:23](https://www.youtube.com/watch?v=T0r_3uo6yQI&t=323s)

![[theicedguy-T0r_3uo6yQI-04_00452s.jpg|360]]
[7:32](https://www.youtube.com/watch?v=T0r_3uo6yQI&t=452s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - Blender to Roblox Export Workflow
- Art - UV Unwrapping and PBR Texturing
- Skill - Blender and Model Making
- [[YouTube - Kingkade3D - Model a Low-Poly Gun in Blender]]
- [[YouTube - RobloxCreators - How to not hate editing your 3D models on Roblox]]
- [[YouTube - TheIcedGuy - How to UV Unwrap Anything in Blender]]
- [[YouTube - TheIcedGuy - How to Make Stylized Rocks in Blender & Substance Painter]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=T0r_3uo6yQI&t=0s) Part 1**
>
> My name's Black Eyes, and I believe you can become a better developer. And in this video, you'll be learning about a Blender to Substance Painter to Roblox Studio workflow. We will be going over how to model and export from Blender, how to import, texture, then export from Substance Painter, and how to get that finished product into Roblox Studio so you can start making professional-looking games in no time. So, to start, I'm just going to model a quick little sword. Boom, this will do. Nice and simple. This is not a modeling tutorial. So, here I'm just extruding out the edges to follow the blade shape. Then I just extruded those faces and brought them together to create faces. Now I add in a loop cut and adjust those to fit that inner shape of the blade. Now I'm just cleaning up some of the topology to make the shading look better. Just making sure it looks good. Now I'm going to start on the guard and the handle.
>
> Just doing some basic shapes. Just a rough little block out. Now I'm doing this little bit, adding some loop cuts, and arranging them around the curve. Now I'm doing this like gem part. I don't really know what it is, but it looks pretty cool. So, I just extrude out, add some loop cuts, and then adjust the curve accordingly. Next I adjust the shape so it fits better. I was stuck on here for a little bit. I just extruded out so it lines with the blade better. Now I'm just adjusting these points to create a better-looking curve. A lot of modeling is just extruding and adjusting until it looks good. Then I duplicate it and raise it, make it a little bit smaller so it fits around it. Then I start on the little ring thing. So, I just bring in a cylinder, inset the faces a little bit, delete the inside one. I don't know what I was doing there, but inset it, bridge the edge loops, select the faces.
>
> Actually selected the wrong face, but I didn't notice that until I started texturing. Then I just adjust the size, the width of it, so it fits better. Next, I'm going to start on the detail of the guard bit. Just inset the face, make sure it looks fine. Adjust the width a little bit. Give it a little curve, so that looks good. Then I try insetting these faces. I struggled with this little bit. I'm not quite sure why. So, I had to adjust the vertices manually, but you know, that's fine. Next, I start on the actual handle bit. Just extruding random parts, insetting them a little bit to make it a little more interesting to look at. Then I just add in a cube, add some loop cuts, extrude a little bit, adjust it for these weird little parts, and yeah, that's about it. Next is UV unwrapping. Now, I have a complete tutorial on UV unwrapping that you should go watch. So, I'm just going to go quickly over this.
>
> Basically, just add seams to all of the sharp parts and where seams would logically fit. So, there's not much to talk about over this part. You can select all sharp edges to make this process a little faster. Also, when you're adding UVs, it's a good time to make sure all the normals look right, and also to delete any unneeded faces, so the texture just looks a little bit better. Now, to make sure the UVs look good, I just plug it in a UV image. Make sure to apply the scale on all the objects. Add a couple more seams to pack in the UV. And fix any bugs that there might be. Okay. Now that I have my model all done and UV unwrapped, I'm going to export FBX. Select the objects. Type in the name. I'll just do cool sword. Then just export FBX. All right, once you open up Substance Painter, go up to file, click new. Select the FBX. Make sure the template is Roblox surface appearance. Then you can leave all these the same.
>
> You can also auto unwrap if you didn't unwrap it in Blender, but since I did, I'm going to leave that blank. Now, just bake the material. I usually add super sampling 16x to anti-aliasing. Then, when you're done, I'm just going to quickly texture this. Nothing fancy. Just going to search for metal texture. Now, since this brushed is the wrong way, I'm going to just going to do triplanar projection. Rotate that 90°. Just going to speed it up and talk over what I'm doing. So, I just dragged on a regular old brushed metal material, and then I just put on some simple materials as placeholders. Next, I add in a little bit of edge damage manually because I like doing it manually. I think it leads to a more controlled and better look. Next, I add in some color variation from dirt generator. Next, I go into adding some details on the curves, which is just the sharp parts, basically. I add in a little bit of metal edge wear.
>
> Something you should try to do is add in some way to break up the material so it's not as uniform. The way I typically
>
> **[5:00](https://www.youtube.com/watch?v=T0r_3uo6yQI&t=300s) Part 2**
>
> do that is adding a clouds fill layer, and then setting that to the black mask. Next, I add in a gradient just to add some more uniqueness to the blade. I also think it looks pretty cool to have it lighter at the top just to have that subtle fade. Now, I add in a curvature. Now, a good tip is to not use the blur on the curvature node. Instead, add in a filter and add a blur there. That way it's more uniform and fits around the edges better. It's important to note that Substance Painter is so powerful because of its ability to layer different things. Make sure you take that into account when you're making your textures. Now, I add in some detailed scratches. This adds some good variation. Adds more character to the blade. Then, I move on to the handle. Just wrapping some leather around it. Create a cool little effect. Also, I'm skipping over the guard and the gem part because that I basically got lazy and just copied the blade texture over and changed a couple things.
>
> So, you don't really need to see that. But, for the handle, starting up the leather, adding a little dirt generator, add some grunge to it cuz grunge always looks pretty nice. Then, I'm going to add in some scratches, so I put in a light material, then I put in a generator in the mask, set that to scratches. Actually, a fill layer, not a generator. And then, just tweak it, add some height to it so it looks 3D. Then, I tweak some more things, add some color variation, make sure it just gets a little more detail. Then, yeah, that's my process. Okay, once the texture's finished, what I tend to do is just name it right here. Name it sword or something. And then, once you do that, just go to file, export textures, make sure all of these are checked, and then just export. Then, you can go back into Blender, open up your sword model, then go into shading, delete that, then you can press control shift T, find your textures, all four of them, and paste them in like that.
>
> Now, you have your textured sword. Now, to get it into Roblox Studio, what I typically do is just export FBX, selected images, then export FBX. Now, it's time to go into Roblox Studio. Let's open up a new experience. What I typically do is go into file, import, select sword, and you can see it here. Make sure everything looks good. These are all the parts. You can also merge these in Blender if you want to just be one object. And then, just import. There's a pretty good chance that the sword will be massive. If that happens, you can scale it down in Blender, or you can just scale it down in Studio if you don't mind. But, yeah, and here it is in all of its glory. Here's another tip if the textures look weird or the metal looks weird, it's probably because you have the environment specular set to zero. So, if you increase this to one, you'll get nice-looking reflections on it. So, yeah, there's just a little tip for you.
>
> Also, if the textures don't load with the model, like you don't get a surface appearance in one of the objects, and the sword just looks blank like this, what you can do is just add in a surface appearance, then plug in all the texture maps that you exported from Substance Painter. You can do it just by going in a surface appearance, add image, choose file, find where you exported, type in the name, and then just plug the color map into the color map, the metalness into the metalness map, and so on so forth. Then, once you import all of these, if all of these objects use the same texture, you can just copy the surface appearance and paste into selected, then everything else will be textured. If you have any questions or possible video ideas, please comment them below. Anyways, goodbye now.
