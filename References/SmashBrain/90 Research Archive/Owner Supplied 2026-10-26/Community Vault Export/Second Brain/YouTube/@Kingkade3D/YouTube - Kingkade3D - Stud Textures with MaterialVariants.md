> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Stud Textures with MaterialVariants"
tags: [source/youtube, lesson/video, type/technique, guide, topic-building-parts, art-assets]
creator: "@Kingkade3D"
platform: youtube
url: https://www.youtube.com/watch?v=Ak9Xd8DALqM
video_id: "Ak9Xd8DALqM"
original_title: "How To Get Stud Textures In Roblox Studio"
date: 2026-10-07
duration: "3:40"
views: 9952
likes: 186
comments: 7
chapters: 0
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Stud Textures with MaterialVariants

From [[@Kingkade3D Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Ak9Xd8DALqM) · 2026-10-07 · 3:40 · 9,952 views · 186 likes

> Reviewed 2026-10-24: recent (under 12 months old) and still accurate for current Studio, apart from the caveats below.

## Summary

A short trick for stud-style games: rather than rebuilding models out of a Toolbox stud part, put stud MaterialVariants in MaterialService and switch existing parts with `Part.MaterialVariant`. That retrofits finished buildings in seconds and lets you mix studs, inlets and welds per surface. The creator's variant folder and building packs are sold or linked in the description; that link is left out here, and the note says how to make your own.

## Key steps and settings

1. Put MaterialVariant objects in **MaterialService** (the video drags in a ready-made folder with five: Inlet, Studs, Small Studs, Universal, Weld).
2. Select parts (Alt-click to grab individual parts inside models), then **Properties → MaterialVariant** and pick a variant. It applies on top of the part's base Material, so it works on builds you've already made.
3. Mix variants for contrast: Studs on panels and roofs, Weld on walls, floors and windows, Small Studs for tiny parts, Inlet for recessed studs, Universal for studs on both faces.
4. **Make your own instead of downloading:** MaterialService → + MaterialVariant, set BaseMaterial (e.g. Plastic), assign a ColorMap and NormalMap from a stud texture you have rights to, set StudsPerTile so one tile = one stud, and name it. Parts using that BaseMaterial can then select it.

## Caveats and checks

- The creator's MaterialVariant folder comes from an outside download link. Prefer building your own variants, and inspect any downloaded model for scripts before putting it in a place.
- Half the video demos paid building packs. Only the MaterialVariant technique is kept here.

## Keyframes

![[kingkade3d-Ak9Xd8DALqM-01_00027s.jpg|360]]
[0:27](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=27s)

![[kingkade3d-Ak9Xd8DALqM-02_00082s.jpg|360]]
[1:22](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=82s)

![[kingkade3d-Ak9Xd8DALqM-03_00137s.jpg|360]]
[2:17](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=137s)

![[kingkade3d-Ak9Xd8DALqM-04_00192s.jpg|360]]
[3:12](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=192s)

## Timestamps

_No creator chapters; the transcript below is split into ~1-minute blocks:_ [0:00](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=0s) · [1:01](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=61s) · [2:01](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=121s) · [3:02](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=182s)

## Related

- Channel: [[@Kingkade3D Profile]]
- [[YouTube - Kingkade3D - Top 10 Building Plugins]]
- [[YouTube - Kingkade3D - Make a Working Tool]]

**In the vault:**

- Texture Studs
- TikTok - whyitsjohnny - 3 Tips for Better Studded Maps
- TikTok - uglyydev - Stud Textures on UI Frames (Tiled ImageLabel)
- e_material_variants_physical_props
- Skill - Map Building

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "screen UI" = ScreenGui, "start UI" = StarterGui, "Fedorka" = Fredoka). Third-party names and links are removed; sales and membership plugs are kept only as spoken._
>
> **[0:00](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=0s)**
>
> I'm going to be showing you all how to get these stud texture in Roblox Studio. What is so important is this. So, the first thing many people do whenever they need a stud texture is they go over to the toolbox, they look up stud, and they grab this thing right here, which I mean it does give you the stud texture, but there is one major problem with this. The being that you'll have to recreate any model you already made. So, let's say I already made all of these buildings over here. If I have this thing right here, I'll have to remodel all of them, and we just don't want to do that. So, what we're going to do is we're going to take this folder right here, and we're going to put it in material service. I'll leave the link to this folder down in the description below, so you all can easily get it. And once you have it, just drag it into Roblox Studio, toss it in material service, and it will give you these five textures: an inlet, studs, small studs, universal, and weld. And now if we go over to one of our parts, such as this one right here, we can go over to properties, go to material variant, and we can click this button right here, and we can choose any of these. So, we can change it to studs, a small stud. We can change it to inlet, which is basically
>
> **[1:01](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=61s)**
>
> just studs, but going inwards. We can change it to universal, so it has studs back and forth. And then of course we have the weld right here, which is used all the time. And also we can apply these to anything that's already made. So, let's take these buildings for example. Also, if you want any of these buildings, I did make all of them myself, and each of them is included in a building pack. So, I'll leave the link to that down in the description below. So, if you want to buy any of these buildings, you can easily do that. But here, let me grab my favorite buildings. Let's grab like this one right here. Let's grab this triple building right here, and let's also grab this building. So, we'll do one building from each pack. Also, by the way, each pack does have a total of 10 buildings. So, there's a large variety. But anyway, let's get rid of all of those, because we're only going to be using these three buildings right here. So, let's start off with this first one. Let me hold down all, and let me just select the panels that I want to, which actually a faster way to do this is let me hold down all, and then just select each individual one. And now let's Let's to material variant, and let's change it over to studs. And just like that, this is a stud building. We should make it
>
> **[2:01](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=121s)**
>
> look even better. We do want to add a variety of studs, such as these walls for an example. Instead of those being studs as well, I think I want to change those over to welds just to add a variety. And let me also do the same for the windows. And we can always test what looks best. So, here's inlet. Here's these small studs. And yeah, I think weld might be best for that as well. But, these small studs do come in very handy though. So, if you're making something like super tiny, and these studs are just way too big for it, you can select it, change it over to small studs, and then you can have the small stud texture. I haven't used that too much, but it is definitely good for smaller things. But, anyway, what else can I change? And you know what? I think I'm going to change the floors over to weld as well. And there we go. That's pretty much everything for this house. I could go in and add a few more details, but I think that's good for now. Anyway, let's go over to the jungle theme. This is one of my favorite buildings, but let's make sure we go back and we hold down all, select everything. Let's change the material variant over to studs. And look at that. That already looks a lot better. And there we go.
>
> **[3:02](https://www.youtube.com/watch?v=Ak9Xd8DALqM&t=182s)**
>
> That's that building done as well. Now, let's go over to this last building over here. Let's hold down all, select everything. Let's change the material variant over to studs. And now, let's select the floors and the walls. And now, let's change this over to weld. And boom, that's another building finished. But yeah, that's how you get these stud texture while being able to modify any of your previous buildings. And this is actually so much better than just using that stud thing to remodel everything. Once again, if you want any of these buildings, the links to them will be down in the description below. And so will the stud textures. But anyway, if this video helped you out, please make sure to smash that subscribe button, and I will see you all in the next video.
