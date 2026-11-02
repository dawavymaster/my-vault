> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to polish a 3-lane FPS map on Roblox"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-map-building, topic-lighting-atmosphere, topic-game-design]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=-Q9mg1hyqMY
video_id: "-Q9mg1hyqMY"
original_title: "How to polish a 3-lane FPS map on Roblox"
date: 2026-02-23
duration: "11:28"
duration_seconds: 688
views: 4420
likes: 186
comments: 38
chapters: 15
quality: keep
quality_score: 19.2
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to polish a 3-lane FPS map on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=-Q9mg1hyqMY) · 2026-02-23 · 11:28 · 4,420 views · 186 likes

> [!warning] Staleness check
> This video is 243 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators--Q9mg1hyqMY-03_00059s_color-coding-the-map.jpg|480]]

## Summary

Jalapeno (Roblox) takes the gray-boxed 3-lane FPS map from the previous video to a polished build. The order is:
1. materials;
2. team color coding;
3. wall trim and alternate wall panels;
4. modular doors and windows plus an outer façade;
5. cutting distracting pieces (scaffolding, busy spawns);
6. lighting (golden-hour outside, cool sci-fi blue inside);
7. swapping in final props through **Packages**;
8. extra props to break repetition;
9. environmental storytelling and out-of-bounds dressing (city buildings and fake fog) so the map feels like part of a bigger world.

The underlying principles: avoid repetition because the brain spots patterns, and keep visual noise low so younger players focus on the objective.

## Key steps

1. **Materials:** apply custom MaterialVariants (ribbed concrete, metal tiles from Roblox templates, stored in MaterialService) to floors, then walls.
2. **Color-code** each team's side consistently. Fix misaligned corners and Z-fighting as you go.
3. **Trim:** top and bottom wall trims (from the Laser Tag template), cover imperfect joints with supports, round the 90° corners, and mix in alternate wall panels for variety.
4. **Doors and windows** from modular pieces. Vary the glass sizes and rotation. Build an exterior façade.
5. **Cut** whatever distracts: exterior scaffolding, over-detailed spawn rooms.
6. **Lighting:** a city-template skybox tuned to golden hour. Adjust `Ambient`, `OutdoorAmbient` and `ColorShift_*` for a cool interior. Scale template lights into evenly spaced wall lights, alternating sides, with small blue accent lights.
7. **Packages:** align final geometry to each placeholder, parent it into the package model, delete the old pieces and publish. Then right-click → **Package options → Update all packages**. Position and scale tweaks don't trigger package updates.
8. **New props:** planters between lights, sci-fi backdrops with varied rotation and colour, fake doors cut into the trim, accents in elevator shafts, pillars for cover, a unique cafe wall texture.
9. **Storytelling:** repairs (fallen ceiling tile, exposed wires next to the ladder) and spilled food in the cafe.
10. **Finishing:** union the ceiling and floor for seamless materials and set **precise collisions**. Put city buildings and fog parts outside the windows and extra buildings on top for height.
11. Keep testing and iterating.

## Code and settings

| Area | Setting / technique |
|---|---|
| Custom materials | MaterialService → MaterialVariant on the part's Material |
| Mood | Lighting `Ambient` / `OutdoorAmbient` / `ColorShift_Top` / `ColorShift_Bottom` + Sky |
| Prop swap | PackageLink → Update all packages |
| Seamless surfaces | Union + `CollisionFidelity = PreciseConvexDecomposition` |

## API check (Creator Docs, 2026-10-24)

- `MaterialService` / `MaterialVariant`, `Lighting.Ambient`, `OutdoorAmbient`, `ColorShift_Top` and `ColorShift_Bottom`, `PackageLink`, and `CollisionFidelity` on unions and MeshParts are all current.
- "Precise collisions" in Studio maps to `Enum.CollisionFidelity.PreciseConvexDecomposition`.

## Chapters

- [0:00](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=0s) Intro
- [0:12](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=12s) Detailing Environment
- [0:17](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=17s) Replacing materials
- [0:51](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=51s) Color coding the map
- [1:48](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=108s) Adding wall trim
- [2:51](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=171s) Adding windows & doors
- [5:23](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=323s) Adjusting Lighting
- [5:55](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=355s) Adding light sources
- [6:33](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=393s) Detailing Props
- [6:41](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=401s) Updating packages
- [8:07](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=487s) Adding new props
- [9:43](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=583s) Adding Storytelling
- [9:51](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=591s) In-bounds detailing
- [10:39](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=639s) Out of bounds detailing
- [11:11](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=671s) Outro

## Keyframes

![[robloxcreators--Q9mg1hyqMY-03_00059s_color-coding-the-map.jpg|360]]
[0:59](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=59s)

![[robloxcreators--Q9mg1hyqMY-04_00116s_adding-wall-trim.jpg|360]]
[1:56](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=116s)

![[robloxcreators--Q9mg1hyqMY-05_00179s_adding-windows-doors.jpg|360]]
[2:59](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=179s)

![[robloxcreators--Q9mg1hyqMY-06_00331s_adjusting-lighting.jpg|360]]
[5:31](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=331s)

![[robloxcreators--Q9mg1hyqMY-08_00409s_updating-packages.jpg|360]]
[6:49](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=409s)

![[robloxcreators--Q9mg1hyqMY-11_00647s_out-of-bounds-detailing.jpg|360]]
[10:47](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=647s)

## Related

- Channel: [[@RobloxCreators Profile]]
- [[YouTube - RobloxCreators - How to design a 3-lane FPS map on Roblox]]
- Skill - Map Building
- Art - Map Environment and Interior Design
- Art - Lighting and Post-Processing
- Extras - Map Building
- Art - Color Theory for Games

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=0s) Intro**
>
> Hey there, I'm Jalapeno and we're going to learn how to polish our three-lane map for a first-person shooter. I'm going to walk you through the process using these steps. So, let's
>
> **[0:12](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=12s) Detailing Environment**
>
> jump right in with detailing the environment.
>
> **[0:17](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=17s) Replacing materials**
>
> When beginning to polish your map, the best first step is adding materials to the floors and walls. I'm going to use several custom materials for this, including a ribbed concrete and metal floor tiles. If you remember from our world building series, custom materials are stored in the material service. I've already gathered these ones from multiple Roblox Studio templates for us to use here. Starting with the floors, we'll select each part and in the properties window, swap the material to the metal tile texture.
>
> **[0:51](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=51s) Color coding the map**
>
> Next, I want to color code the map to help players easily identify where they are based on which team primarily occupies that side of the map. Once I find the exact shades I like, I'll go through and apply them consistently across the hallways. While doing this, I also begin aligning wall corners and correcting overlapping pieces that are causing Z fighting or not touching. This already looks great, but the walls could use more definition. To fix that,
>
> **[1:48](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=108s) Adding wall trim**
>
> I'm using trim pieces from the laser tag Roblox template to add clean top and bottom edges. For corners that don't align perfectly, I'll position them as closely as possible and then use covering pieces like this support. When I reach 90° corners, I'm going to use these two rounded pieces to make their transition seamless. In some areas, I'll also introduce alternate textures like ribbed wall panels to add visual variety across the map. When players just see one texture repeatedly, they tend to get bored, even if they don't realize it. Color changes and props help with this, but having an alternative larger piece of wall texture just gives us more options to keep the player's mind active. Once all the walls are detailed where I
>
> **[2:51](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=171s) Adding windows & doors**
>
> feel it's needed, I can start adding elements like door frames and windows, which I already made out of modular pieces. However, I will need to resize them to fit in each frame type. To ensure the glass isn't repetitive, I rotate it and resize it occasionally to create different shapes. During the process of detailing your map, you may realize certain elements are unnecessary. For example, I decided the exterior scaffolding was too distracting for players when giving them so many options to run through. While working on the windows, I also begin creating an outer facade using a mix of parts and modular window pieces. This helps sell the idea that the map exists inside a larger building, adding to the immersion that players experience when they're running through this corridor. I also decided to simplify the spawn rooms for the same reason I removed the scaffolding. For younger audiences, too much visual noise may distract them from their primary objective.
>
> Hey, hey, hey.
>
> **[5:23](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=323s) Adjusting Lighting**
>
> Now, let's move on to lighting. First, we'll adjust the skybox and global lighting settings. Following what we learned in our previous worldbuing series, I'm using the skybox in the studio city template and modifying it to create a golden hour look outside paired with a cool blue sci-fi tone inside by editing the ambience, outdoor ambience, color shift, and other properties of the lighting service.
>
> **[5:55](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=355s) Adding light sources**
>
> Next, I'll begin placing lighting objects throughout the map. I'm modifying the small lights from the laser tag template into large wall support lights. simply by scaling them up and spacing them evenly and alternating sides to maintain balanced illumination. In certain areas, I'll swap in smaller blue accent lights to create variation and break up the repetition of a single light source.
>
> **[6:33](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=393s) Detailing Props**
>
> With lighting complete, we can begin adding our finalized props.
>
> **[6:41](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=401s) Updating packages**
>
> You might think replacing all the chairs, couches, and environmental pieces will take forever, but remember, we converted them into packages in the last video. So, over in our asset repository, I've already prepared my finished props, but we still need to add them to the packages. To do this, we'll align the new geometry with the originals and parent them in Explorer to the correct models. After that, we delete the old geometry and publish the package. Once this is done for all packages, we return to the map. Find each package model in the explorer window, rightclick, select package options, and update all packages. When we do this, the placeholder models for that package seamlessly transform into finished props. Continue to do this for all remaining package links. Some objects may still need some manual adjustment, but most will already be placed exactly where we need them. You can adjust a package's position and scale without triggering a package update.
>
> So, let's fix all the objects that need a little bit of adjustment. Now, now that the replacements are finished,
>
> **[8:07](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=487s) Adding new props**
>
> let's add details we didn't consider during the gray boxing phase. I have these greenery planters that add a great splash of color. So, I'll place them between light sources and pair them with a sci-fi backdrop to break up long wall sections. As I place them in new areas, I will occasionally rotate the backdrop or slightly adjust its color to break up players pattern recognition. The human brain is excellent at recognizing patterns. So, when we reuse assets, we need to be mindful of that to avoid a repetitive map. Next, we can add non-functional doors to help the space feel more natural and believable. I'll do this by placing it up against the wall, then duplicating the trim piece and resizing both the duplicated piece and the original trim to make room for the door. We can also improve overlooked areas by doing things like adding these ribbed wall accents to elevator shafts to give them a bit of depth and variation.
>
> We could also add in new support pillars that add cover and concealment for players while adding depth to the open spaces to give some creative visuals to the room and even change the texture of these walls around the cafe so that it has a unique appearance compared to the rest of the map.
>
> **[9:43](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=583s) Adding Storytelling**
>
> Now, this map is almost complete, but let's add storytelling elements to eliminate the last bits of visual monotony.
>
> **[9:51](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=591s) In-bounds detailing**
>
> We have this area where there are repairs happening. I'm adding a fallen ceiling tile and exposed wiring. This helps the ladder feel like it's part of the world rather than a random object in a hallway. By grounding these props in the world, players won't question why they're there, even if they stand out from the environment around them. It may be subtle, but merely placing them on their own can make players subconsciously focus on them when they should be focusing on the fight. Over in the cafe, I'll place some food and drink props around, including some knocked onto the floor to suggest that this was once a busy office space where things went bad in a hurry. Next, I'll add a ceiling and union any parts that require seamless materials, mainly the ceiling itself and the floor. And set them to precise collisions.
>
> **[10:39](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=639s) Out of bounds detailing**
>
> Finally, I'll place buildings outside the windows and add parts that mimic fog below them. This helps sell the illusion that the structure exists in a larger city rather than floating in an empty void. For this version, I'm using buildings in the city template. I'm also going to place some buildings on top of the walls in the structure of the map itself to make it seem like the main map building is taller as well. This immersion and realism makes the world feel larger and impacts the player's perception of detail, even if they can't explore it all. We've taken
>
> **[11:11](https://www.youtube.com/watch?v=-Q9mg1hyqMY&t=671s) Outro**
>
> this map from a mere blockout to a polished threelane map for a firstperson shooter. Make sure to continue to test and iterate on your maps as things are almost never perfect on the first try. And be sure to check out our other videos to learn more about creating on Roblox.
