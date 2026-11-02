> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to EASILY Make Realistic Nature Scenes in Blender"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-thumbnails-marketing, topic-modeling-blender, topic-lighting-atmosphere, topic-terrain]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=39New1807eQ
video_id: "39New1807eQ"
original_title: "How to EASILY Make Realistic Nature Scenes in Blender"
date: 2026-04-07
duration: "8:27"
duration_seconds: 507
views: 4404
likes: 190
comments: 13
chapters: 6
quality: keep
quality_score: 23.5
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to EASILY Make Realistic Nature Scenes in Blender

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=39New1807eQ) · 2026-04-07 · 8:27 · 4,404 views · 190 likes

> [!warning] Staleness check
> This video is 200 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[theicedguy-39New1807eQ-02_00077s_terrain-and-environment-base.jpg|480]]

## Summary

A Blender **Cycles nature render** (forest, lake and mountains) from composition to a Photopea grade. It is **not in-engine Roblox work**, but the methods carry straight over to Roblox GFX, thumbnails and key art:
- scatter assets with **Botaniq** or alternatives;
- sculpt the terrain;
- set up a simple water shader;
- add Sketchfab mountains and an emissive sky plane;
- add volume fog;
- grade with a "Max Hay-style" Photoshop/Photopea routine.

Two of the tools are **paid add-ons**.

## Key steps

1. **Composition first:** set up the camera early, using references gathered in PureRef or Unsplash.
2. **Viewport:** a rendered **Cycles** view with reduced samples to cut lag. Save often.
3. **Temporary light:** a PSA sky/atmosphere add-on ("PSA" in the captions, probably *Physical Starlight and Atmosphere*), replaced later with custom lighting.
4. **Terrain:** a heavily subdivided plane, sculpted.
5. **Water:** a plane with low roughness and high transmission. Later, plug a Noise texture into **Bump**.
6. **Ground:** a grass texture from the BlenderKit library.
7. **Assets:**
   - **Botaniq** (paid, about $50 for his version) gives plants and a curve or snap-to-surface scatter tool;
   - he names **GScatter** and **Arborea** as alternatives.
8. **Background:**
   - Sketchfab mountains;
   - raise **Clip End** (≈ 20,000) on both the viewport and the **camera** so distant objects render;
   - an emissive sky image plane behind everything.
9. **Fill gaps:** place bushes and grass only where the camera sees gaps, putting the 3D cursor with **Shift + right-click**.
10. **Lighting:** a Sun lamp plus a Poly Haven **HDRI**. Apply scale (Ctrl + A) before scattering.
11. **Fog:** a volume cube with **very low density**; he also uses Alt Tab **Easy Fog 2** (the paid version, about $30). Use low-sample test renders.
12. **Colour and compositor:** **Filmic**, look Medium High Contrast; a **Glare** node.
13. **Photopea grade** (his take on a Max Hay tutorial):
    - a duplicate blurred layer on Screen at low opacity;
    - Curves;
    - lens dirt on Screen;
    - Camera Raw;
    - grain;
    - a vignette;
    - a Color Lookup LUT at reduced opacity;
    - final Curves.

## Settings and values

| Step | Setting (as shown in Blender) |
|---|---|
| Distance | View + Camera **Clip End** ≈ 20,000 |
| Water | Roughness low, Transmission high, Noise → Bump |
| Fog | Volume cube, density very low |
| Colour | Filmic, Medium High Contrast |
| Cursor placement | Shift + right-click |

## API check

There are no Roblox APIs; this is a Blender render workflow. The add-on names are as heard in the captions, and "PSA" wasn't verified.

> [!info] Paid tools
> **Botaniq** (about $50) and **Easy Fog 2** (about $30 paid) are commercial Blender add-ons; he names free alternatives for scattering. Neither was reviewed for this note.

## Chapters

- [0:00](https://www.youtube.com/watch?v=39New1807eQ&t=0s) Initial composition setup
- [1:09](https://www.youtube.com/watch?v=39New1807eQ&t=69s) Terrain and environment base
- [2:28](https://www.youtube.com/watch?v=39New1807eQ&t=148s) Detailing and backgrounds
- [4:14](https://www.youtube.com/watch?v=39New1807eQ&t=254s) Foliage and scene refinement
- [5:56](https://www.youtube.com/watch?v=39New1807eQ&t=356s) Lighting and final polish
- [7:22](https://www.youtube.com/watch?v=39New1807eQ&t=442s) Post-production workflow

## Keyframes

![[theicedguy-39New1807eQ-02_00077s_terrain-and-environment-base.jpg|360]]
[1:17](https://www.youtube.com/watch?v=39New1807eQ&t=77s)

![[theicedguy-39New1807eQ-03_00156s_detailing-and-backgrounds.jpg|360]]
[2:36](https://www.youtube.com/watch?v=39New1807eQ&t=156s)

![[theicedguy-39New1807eQ-04_00262s_foliage-and-scene-refinement.jpg|360]]
[4:22](https://www.youtube.com/watch?v=39New1807eQ&t=262s)

![[theicedguy-39New1807eQ-05_00364s_lighting-and-final-polish.jpg|360]]
[6:04](https://www.youtube.com/watch?v=39New1807eQ&t=364s)

![[theicedguy-39New1807eQ-06_00450s_post-production-workflow.jpg|360]]
[7:30](https://www.youtube.com/watch?v=39New1807eQ&t=450s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - Icons Thumbnails and Logos
- Thumbnails and Icons
- Skill - Blender and Model Making
- [[YouTube - TheIcedGuy - How to Make Realistic Roblox GFX in Blender]]
- [[YouTube - TheIcedGuy - How to make OPTIMIZED Realistic Trees for Roblox Games]]
- Video - Blender Guru Beginner Blender Tutorial 2026 (Donut)

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=39New1807eQ&t=0s) Initial composition setup**
>
> So, you want to make a scene just like this in about 2 hours. Not a problem. Let's begin. First, start with a plane. Then I drag in some trees to estimate the size of the plane. Personally, I use the Blender add-on called Botanic, mainly because it has great assets and a good curve tool, as well as being pretty easy to use. After that, I add a camera and tilt it a little so I can build a composition around it. Make sure to get good references for the scene you want to build. A good website for that is called Unsplash. I drag the images I get into an app called PureRef. I'll leave a link to both of these in the description. Now, I arrange the foliage using curve tool from Botanic. This way I get a minimal amount of assets while still covering the scene. You could use a particle emitter to scatter the trees around, but I like using the curve tool. Now, I'm going off of this main reference image.
>
> It has a nice river snaking around the trees with overgrown foliage, as well as the ground around it being a steep incline into the river. This is good because it will hide the background while still making it look full with less assets needed. Also, these are the final camera settings I used, but I only enabled depth of field later so I can get a clear viewport image. When I'm done with the basic tree
>
> **[1:09](https://www.youtube.com/watch?v=39New1807eQ&t=69s) Terrain and environment base**
>
> layout, I will start working on the terrain. But first, I set up the viewport for a rendered Cycles view. Here are the settings I used to decrease lag. Then I use a PSA atmosphere add-on for quick temporary lighting. I will do my own custom lighting later. Also, make sure to constantly save because nothing's worse than crashing. Now, for this terrain, I add a lot of subdivisions onto the plane and then sculpt in the detail. It doesn't need to be that pretty. I personally only spent about 5 minutes on it. It just needs to convey some natural hills and valleys. Also, it's very important to keep in mind the scale of the scene when you're sculpting. I make sure to have a relatively steep drop for the water and have the elevation increase the further out in the scene. This way it fills the background more, which I think looks better. Now, Botanic has a snap to surface tool, which is very useful in this circumstance.
>
> That's another reason why I recommend Botanic. It's because it makes my workflow much easier. Now, it is pretty expensive with the version I use being $50. So, if you can afford that, that's great. But if not, I would just wait for a sale or to use something else. G Scatter is also good and I've heard Arboria is another good option. Then I add a plane for water. For a temporary material, I just turn down the roughness and turn the transmission up for a temporary texture. Then I fix the sculpt a little to fit the foliage.
>
> **[2:28](https://www.youtube.com/watch?v=39New1807eQ&t=148s) Detailing and backgrounds**
>
> Now, for the grass texture, remember that simple is good. Try to not have it be visually repeating and overall, it's not super important what texture you use because most of it will probably be hidden by 3D grass. I personally spent a long time looking for a texture, much longer than I should have. And for this, I use the free add-on called BlenderKit. It has lots of models and textures and much more. Link in the description. Now, if you do select a texture that repeats, there's a great video by Ryan King Art that goes over how to fix this. Now, I just do a quick tweak and change the color management to filmic and set medium high contrast. After that, I extend the water a little bit so it's almost like a lake and that's also fills in the background. Now, I import mountains from Sketchfab as a main background source. Now, if you can't see far away in the viewport, you can extend the end setting in the view tab.
>
> You also have to do this for the camera. I set it to about 20,000. Now, there's nice reflections from the mountain on the camera. Also, make sure the mountains are massive and very far away so it has about the proper scale. This will help with some of the atmosphere effects. For the sky, I use a plane with an image plugged into it. I found the sky image on Unsplash. You could also use an HDRI, but I personally find I have more control with just image planes. Now, for the texture, plug the image in and give it a little emission. Originally, I wanted it to be a nice sunset scene, but I changed it because I couldn't do that well. Once again, I'll redo the lighting later. Now, I add in a cube, which will be the volume. And for that, these are the settings I used. After that, I tweak some export settings and this is what I ended up using at the very end. For now, I did a test render to see what it's looking like.
>
> For test renders, I typically make the samples very low so it doesn't take forever. Now, the scene's starting to come together, but it's still missing many things. Now, we
>
> **[4:14](https://www.youtube.com/watch?v=39New1807eQ&t=254s) Foliage and scene refinement**
>
> start on the riverside with the overgrown bushes. I once again use the curve tool from Botanic to quickly spread around multiple bushes. Also, if you want a full Botanic tutorial, just let me know. I'm going to speed this process up a little. And while this goes on, you should comment any Blender tutorials or videos you want to see. Also, I was thinking about linking this Blender file, but I'm not sure if that's fine with the add-ons I used. So, if any of you know about that, please let me know. For the curve I'm placing around the riverbank, I make sure to have it overgrown and messy, but also leave some empty spots because it doesn't make sense to have it all filled up with the same shrubbery. Now, I do the other side. After that, I set up some grass assets into a curve. It's good to have some height and plant variation, but don't do too much because it will make the scene look messy and incohesive.
>
> I typically suggest having only one flower type unless you're having a field or a meadow. Now, because having thousands of grass assets causes a lot of strain on the PC, I make sure to only place it in the empty spots of the scene. This is another good reason why you should set up the larger parts before the smaller parts, such as having the trees and bushes in place before placing the grass because then you'll know where to place it and where to not. And this can help greatly with lag. A good way to locate the empty spot is to look in camera view and press shift and right click to move the global cursor and place the grass in only those areas. That was another reminder to save because Blender tends to crash a lot, or at least I crash a lot while placing these grass assets. Once I think that starts to look good, I'll add in another volume to the mountains. After that, I'll do another test render.
>
> I think it's definitely starting to look better. Although, the lighting is certainly a little dull. In my reference images, there's much more color and the shadows are much harsher. So, now I'm going to restart the
>
> **[5:56](https://www.youtube.com/watch?v=39New1807eQ&t=356s) Lighting and final polish**
>
> lighting, but before that, I have to make sure I crash 20 times. To start, I remove all the background lighting. Then I added in a sun. These are the final settings I used with a slight orientation into the camera. Next, I add in an HDRI. This helps with some of the background light. I found mine on Poly Haven. While I'm using their paid add-on, you can find many for free on their website. Also, make sure you angle the HDRI to fit the lighting on the image plane. Next, I start on making the water texture. For this, I followed a video by Stash. The basic material was simply just a noise texture into a bump node, then plugged into the normal. Then again, turn the roughness down and then transmission up. Then I did some volume type stuff and this is the final material I used in the end. Getting a properly scaled ripple is very important. If you have issues with your texture, make sure to control A and select scale to apply the scale.
>
> Now, with the main scene done, it was time for just little touch-ups, such as adding volumes and fog. The way I got some interesting fog is using the Alt-Tab Easy Fog 2 add-on. It does have a free version, but I'm using the $30 paid version with all of their assets. Now, when adding a volume, make sure to keep the density very low. I do a couple test renders to see how it looks and then I tweak it a little. Now, it's time for the Blender compositing. I usually just copy and paste these nodes that I use for every scene and then adjust the glare accordingly. I tried adding a little boat as a point of interest. It probably could have worked, but I'm not the greatest so I ended up deleting it in
>
> **[7:22](https://www.youtube.com/watch?v=39New1807eQ&t=442s) Post-production workflow**
>
> the end. Now, we're left with the final render, but it's still not done because it's time for everyone's favorite part, the post-editing compositing workflow thing. Now, I personally do this in Photopea because I can't afford Photoshop, but either way, I'm basically copying this Max Hay video. So, if you use Photoshop, then just follow this. But if you're using Photopea, you can stay around, I guess. Now, I'll show my process. You ready? Duplicate image, add blur, decrease opacity, set to screen display. Add adjustment curve layer, slide middle down a little. Drag lens dirt overlay, link in description, set to screen display. Add raster mask. Add a brush falloff and opacity. Color overlay areas. Duplicate all layers and merge, convert to smart image, and add a raw camera filter. Increase exposure, increase contrast, increase highlights, decrease shadows. Leave white because image is nearly overexposed.
>
> Decrease blacks, increase texture and clarity. Increase vibrance and saturation. Add sharpen effect. Drag film grain overlay, link in description, set to screen overlay. Decrease opacity. Drag in vignette, decrease opacity. Add color lookup adjustment layer. Change LUT, decrease opacity. Add curves adjustment layer. Adjust slightly. And you're done. Now, this is the before editing and after. If you have any questions or suggestions, please comment. That's all for me today. Goodbye now.
