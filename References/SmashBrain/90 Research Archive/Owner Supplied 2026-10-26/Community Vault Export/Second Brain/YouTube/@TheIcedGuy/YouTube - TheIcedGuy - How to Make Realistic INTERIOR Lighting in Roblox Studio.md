> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make Realistic INTERIOR Lighting in Roblox Studio"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-interior-design, topic-lighting-atmosphere, topic-map-building]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=rewH2lXBYAk
video_id: "rewH2lXBYAk"
original_title: "How to Make Realistic INTERIOR Lighting in Roblox Studio"
date: 2026-07-07
duration: "3:59"
duration_seconds: 239
views: 17978
likes: 1050
comments: 51
chapters: 0
quality: keep
quality_score: 19.6
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make Realistic INTERIOR Lighting in Roblox Studio

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=rewH2lXBYAk) · 2026-07-07 · 3:59 · 17,978 views · 1,050 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-rewH2lXBYAk-01_00029s.jpg|480]]

## Summary

A 4-minute workflow for a **realistic interior room**:

1. Gather references.
2. Block out the room.
3. Add props (modelled, or from Sketchfab or the Toolbox) with PBR MaterialVariants.
4. Tune the lighting and post effects.
5. Add **many shadowed lights**.
6. Fake contact shadows and bounce shading with **gradient decals** on transparent parts.
7. Finish with a beam for a volumetric shaft.

Roblox has no bounce lighting, so much of the realism is painted in by hand.

## Key steps

1. **References:** search Unsplash for interiors and collect them in **PureRef**.
2. **Blockout:** use simple parts for scale and layout, with quick basic materials. Keep it fast.
3. **Props:**
   - model the hero objects yourself and get the rest from Sketchfab or the Toolbox;
   - texture them, or apply a **PBR MaterialVariant** made from AmbientCG or Poly Haven maps;
   - **optimize** downloaded models in real games.
4. **Base lighting:**
   - tweak the Lighting defaults, then add **Bloom** and **ColorCorrection** (a little tint and contrast);
   - for softer shadows, add **Clouds** and raise **Cover** and **Density**.
5. **Lights:**
   - many parts with **SpotLights** at slightly different angles, all with **Shadows** on, for richer shadow shapes;
   - light should come from where it would really be emitted;
   - a corner lamp gets several Point and Spot lights rather than one PointLight, for a nicer falloff.
6. **Clutter:** lots of small props make the room feel lived-in. Artistic liberties beyond the reference are fine.
7. **Fake shadows:**
   - search the Toolbox for a white **gradient** decal: circle gradients for objects, line gradients for walls;
   - put the decal on a **transparent** part, colour it dark, and tune the decal **Transparency**;
   - place them in corners and creases, under objects, and under each table leg, stretched to match the light direction;
   - for square objects (paintings, TVs), use a "square glow" decal.
8. **Volumetric touch:** a **Beam** light shaft (see the volumetrics note).

## Settings and values

| Element | Setting (as shown) |
|---|---|
| Soft shadows | Workspace → Clouds, raise `Cover` and `Density` |
| Key lights | Many SpotLights, `Shadows` on, varied angles |
| Lamp falloff | Several PointLights + SpotLights per lamp |
| Fake shadow | Gradient Decal, dark `Color3`, tuned `Transparency`, on a Transparency 1 part |

## API check

- `SpotLight` / `PointLight` `Shadows`, `Decal.Color3` / `Transparency`, `BloomEffect` and `ColorCorrectionEffect` are current.
- **Clouds** (`Cover`, `Density`) are a Workspace child in current Studio.
- His exact light values appear only on screen and aren't in the transcript.

## Chapters

_No chapters on YouTube. Timestamps for the keyframes are below, and the transcript is split into 5-minute parts._

## Keyframes

![[theicedguy-rewH2lXBYAk-01_00029s.jpg|360]]
[0:29](https://www.youtube.com/watch?v=rewH2lXBYAk&t=29s)

![[theicedguy-rewH2lXBYAk-02_00089s.jpg|360]]
[1:29](https://www.youtube.com/watch?v=rewH2lXBYAk&t=89s)

![[theicedguy-rewH2lXBYAk-03_00149s.jpg|360]]
[2:29](https://www.youtube.com/watch?v=rewH2lXBYAk&t=149s)

![[theicedguy-rewH2lXBYAk-04_00209s.jpg|360]]
[3:29](https://www.youtube.com/watch?v=rewH2lXBYAk&t=209s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Skill - Interior Design
- Art - Map Environment and Interior Design
- Art - Lighting and Post-Processing
- Art - UV Unwrapping and PBR Texturing
- [[YouTube - TheIcedGuy - MASTER Roblox Lighting With This Video]]
- [[YouTube - TheIcedGuy - 5 Building Tips to Transform Your Roblox Games]]
- TikTok - dminer_rbx - What Too Many Toolbox Models Do to Your Game

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=rewH2lXBYAk&t=0s) Part 1**
>
> So, you want to learn how to make realistic interiors in Roblox Studio. Well, in this video, we will be going over how to create the props, set up the scene, and master the lighting so you can turn your builds from this into this in no time. Before you begin any project, you should compile a few references. So, I went on Unsplash and just searched up interior and found a couple of images that inspired me, particularly this one. Also, I would recommend using Pure Ref to compile all of these images easily. Once I have the concept of what I want to build, I begin blocking up the main shapes and objects with simple parts. This will help with the sizing of the build and can help with cohesion later on. Remember, block outs don't need to be that detailed and shouldn't take too long. You could also add some basic materials to help visualize the scene. Once I have the basic layout completed, I'll start compiling the objects for the scene.
>
> You can either model them yourself or you can download them on different 3D websites. If you find a good model in the Roblox toolbox, you can use that, too. I started off by modeling the main objects myself so I could get a more exact result. This did take a considerable amount of time, though. Now is also good time to refine the room shape and make a somewhat final layout. For objects that you model, you can either texture them yourself or add a PBR material variant to them. I recommend finding these materials on AmbientCG or Poly Haven. At this point, I'll begin to work on the lighting. I start by tweaking the default lighting settings, and this is what I used in the end. Then I add in some effects such as a bloom and color correction. Adding a little bit of tint and contrast in color correction can make the builds look so much better. Also, for a quick tip, you can add clouds and terrain and increase the cover and density to create much softer shadows.
>
> Combining this with a regular light shadow property can get interesting results. Now, unfortunately, the regular Roblox lighting isn't that powerful, so it needs some assistance to get great-looking results. So, I add in a lot of parts with spotlights, all oriented and positioned slightly differently. Make sure the shadows are enabled, and these are the settings I used for most of the lights. This will create more interesting shadows and adds more depth to the scene. It's also important to add light to the scene where it would logically be emitted, such as that lamp in the corner. Instead of adding a singular regular point light, I add in several point and spotlights to create a nice looking balance and falloff. Next, I add in a bunch of smaller random objects to help populate the scene and make it feel more full. All of these models came from online 3D stores, particularly from Sketchfab, all for free by the way.
>
> Also, when you're downloading models, make sure to optimize them so the game isn't needlessly laggy. However, since this is just a single room showcase, I just left the models alone. Now, a lot of these objects were not in my reference, but it's okay to take artistic liberties sometimes, and adding more objects and detail is a great way to add more realism. Now, we need to work on the shadows. Because Roblox doesn't have advanced shadows and bounce lighting, we have to do some manually. To make custom shadows, just search gradient in the toolbox and grab a white gradient. Use circle gradients for objects and normal line gradients for walls. Put the decal on an object and make sure the object's transparent. Then, make sure the decal is a dark color and increase or decrease the transparency accordingly. After that, simply place the shadow where it would logically go. Make sure to account where the light is casting from.
>
> Using good references will help a lot in this. Now, I will start by adding the wall, ceiling, and floor shadows. For this, I basically just put it in the corners and the creases. Then, I work on the object shadows, for which I just place the decals under the objects. Make sure to stretch it to fit the light. Now, for tables and such, I put a decal under the main object. Then, I place shadows under each leg. For square objects, such as the paintings or TV, you can search up square glow and use that as a decal image. The last thing I add is a simple volumetric type light, which really is just a light beam with these settings. If you want me to do a full tutorial on the different types of light beams, let me know. So, that's how I turned this Roblox scene into this. It would help a ton if you subscribed or liked this video if it actually helped you. Make sure to comment any questions or video ideas you have.
>
> Goodbye now.
