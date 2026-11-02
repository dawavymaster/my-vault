> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to add rain to Roblox games"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-vfx-particles, topic-lighting-atmosphere]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=awH9TlwM6d4
video_id: "awH9TlwM6d4"
original_title: "How to add rain to Roblox games"
date: 2026-10-13
duration: "8:44"
duration_seconds: 524
views: 72693
likes: 1868
comments: 183
chapters: 9
quality: keep
quality_score: 19.2
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to add rain to Roblox games

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=awH9TlwM6d4) · 2026-10-13 · 8:44 · 72,693 views · 1,868 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-awH9TlwM6d4-03_00080s_a-2d-overlay.jpg|480]]

## Summary

Andrew from Roblox compares three ways to fake rain (you can't simulate trillions of drops), with the trade-offs of each:
1. **A 2D screen overlay**: cheap, but it looks the same at every zoom and angle and doesn't know when you're indoors.
2. **Hand-placed particle emitters**: great looking (the *Mystery of Duvall Drive* approach) but a lot of manual work in big worlds.
3. **A dynamic, code-driven weather system** that spawns emitter parts around the player, ramps clouds and wind, and shortens particle lifetime under roofs.

He closes by saying you can mix all three. The code is a Rojo project ("weather-island") in the Roblox/resources GitHub repo.

## Key steps

1. **Overlay (fixed or top-down cameras):** a ScreenGui with a transparent Frame, UIGradient streaks and a tint. Disable it indoors.
2. **Falling rain emitter:** an anchored, transparent part above the play area with a `ParticleEmitter`. Set `EmissionDirection = Bottom` and stretch the particles with `Squash` (about 3 for vertical streaks). Darken the color, let it react to light, raise `Speed`, lower `Lifetime`, and add a little rotation for wind.
3. **Splashes:** a transparent part on the ground with a `ParticleEmitter` set to `EmissionDirection = Top`. Give it a custom splash texture and a `Transparency` NumberSequence that fades from mostly to fully transparent. Mist is more forgiving than splashes because it doesn't need exact placement.
4. **Don't rain indoors:** don't place emitter parts over buildings, or shorten their lifetime so drops stop above the roof.
5. **Dynamic system:** storms start 12-168 in-game hours apart and last 4-12 hours. Clouds and wind ramp over 2 hours, then rain (50→100%) and mist (0→100%) parts spawn around an origin. Particles use drag and respect global wind, so rotation can stay at 0.
6. **Roof detection:** each rain part casts one ray along the wind-angled fall path. If it hits something, compute the fall height from speed, gravity and drag, and set the lifetime so drops die just above the roof. Smaller parts are more accurate but cost more emitters and rays.
7. **Budget particles:** each emitter caps at 400 particles per second. If distant particles flicker (most visible on mist), turn down lifetime, rate or coverage. Mobile limits are much lower, so test early and consider streaming.

## Code and settings

| Emitter | Key properties (from the video) |
|---|---|
| Rain | `EmissionDirection = Bottom`, `Squash ≈ 3`, darker `Color`, `LightInfluence` > 0, high `Speed`, short `Lifetime`, `Drag` + `WindAffectsDrag` for wind angle |
| Splash | `EmissionDirection = Top`, custom `Texture`, `Transparency` NumberSequence fading out |
| Mist | low `Rate`, large soft particles, the forgiving alternative to splashes |

Original sketch of the roof-detection idea. It assumes no wind; the video's version angles the ray:

```lua
-- Shorten a rain emitter's lifetime so drops stop just above any roof below it
local function fitLifetime(rainPart: BasePart, emitter: ParticleEmitter, maxDrop: number)
	local params = RaycastParams.new()
	params.FilterDescendantsInstances = { rainPart }
	local hit = workspace:Raycast(rainPart.Position, Vector3.new(0, -maxDrop, 0), params)
	local drop = if hit then rainPart.Position.Y - hit.Position.Y else maxDrop
	local speed = emitter.Speed.Max
	local t = drop / speed -- ignores drag/acceleration; good enough at high speed
	emitter.Lifetime = NumberRange.new(t * 0.9, t)
end
```

## API check (Creator Docs, 2026-10-24)

- `ParticleEmitter.Squash` (NumberSequence; positive values stretch vertically), `EmissionDirection` (`Enum.NormalId`), `LightInfluence`, `Speed` (NumberRange), `Lifetime` (NumberRange), `Rate`, `Drag`, `WindAffectsDrag`, `Transparency` (NumberSequence) and `Texture` are all current names.
- Wind comes from `Workspace.GlobalWind` (a Vector3), which affects particles when `WindAffectsDrag` is on and `Drag` is above 0.
- `WorldRoot:Raycast()` with `RaycastParams` is the current raycast API. The old `FindPartOnRay` is deprecated.

## Chapters

- [0:00](https://www.youtube.com/watch?v=awH9TlwM6d4&t=0s) Intro
- [0:27](https://www.youtube.com/watch?v=awH9TlwM6d4&t=27s) Rain is complicated
- [1:12](https://www.youtube.com/watch?v=awH9TlwM6d4&t=72s) A 2D overlay
- [2:01](https://www.youtube.com/watch?v=awH9TlwM6d4&t=121s) Handcrafted 3D art
- [4:30](https://www.youtube.com/watch?v=awH9TlwM6d4&t=270s) A dynamic weather system
- [5:29](https://www.youtube.com/watch?v=awH9TlwM6d4&t=329s) Emitter limits
- [6:16](https://www.youtube.com/watch?v=awH9TlwM6d4&t=376s) Roof detection and some light trigonometry
- [7:42](https://www.youtube.com/watch?v=awH9TlwM6d4&t=462s) You can have it all!
- [8:23](https://www.youtube.com/watch?v=awH9TlwM6d4&t=503s) Get the code and conclusion

## Keyframes

![[robloxcreators-awH9TlwM6d4-03_00080s_a-2d-overlay.jpg|360]]
[1:20](https://www.youtube.com/watch?v=awH9TlwM6d4&t=80s)

![[robloxcreators-awH9TlwM6d4-04_00129s_handcrafted-3d-art.jpg|360]]
[2:09](https://www.youtube.com/watch?v=awH9TlwM6d4&t=129s)

![[robloxcreators-awH9TlwM6d4-05_00278s_a-dynamic-weather-system.jpg|360]]
[4:38](https://www.youtube.com/watch?v=awH9TlwM6d4&t=278s)

![[robloxcreators-awH9TlwM6d4-07_00384s_roof-detection-and-some-light-trigonomet.jpg|360]]
[6:24](https://www.youtube.com/watch?v=awH9TlwM6d4&t=384s)

![[robloxcreators-awH9TlwM6d4-08_00470s_you-can-have-it-all.jpg|360]]
[7:50](https://www.youtube.com/watch?v=awH9TlwM6d4&t=470s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - VFX and Particles
- Art - VFX and Particle Recipes
- Guide - Raycasting and Projectiles
- Reference - Performance Checklist
- TikTok - whyitsjohnny - Instances and a Simple Rain System
- Art - Lighting and Post-Processing

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=awH9TlwM6d4&t=0s) Intro**
>
> We've all been there. You bump into an acquaintance in line at the grocery store, or maybe you're on your second cup of tea with a grandparent. There's a lull in the conversation. Do you do it? Are you that desperate? Do you reach for the safest possible topic of discussion? That's right, this video is about the weather. Specifically, it's about rain. How to think about rain in Roblox games, several approaches to implementing rain, and the pros and cons of each. Let's get into it. Hey everyone, it's Andrew from
>
> **[0:27](https://www.youtube.com/watch?v=awH9TlwM6d4&t=27s) Rain is complicated**
>
> Roblox. We experience it all the time, but rain is complicated. Tons of environmental factors affect whether it's raining at all, as well as the duration and severity of that rain. What should cloud cover look like before, during, and after a storm? Then there's the idea of trying to simulate all those droplets as they fall, the path they take in the wind, what happens when they land, how they pool, surfaces becoming slick, and on and on and on. The Weather Channel says a typical citywide rain event involves trillions upon trillions of raindrops. We can't simulate that. So, if we can't simulate it, we have to fake it. This video covers three approaches: a 2D overlay, hand-crafted environmental art, and a dynamic code-driven system.
>
> **[1:12](https://www.youtube.com/watch?v=awH9TlwM6d4&t=72s) A 2D overlay**
>
> This first approach is the simplest, which is an overlay. Here we have a screen GUI with a transparent mainframe, a few types of UI gradients for the raindrops, and an overall tint. At first glance, it looks okay. But, this approach has some major downsides. Since it's a screen overlay, the rain effect is identical, whether you're zoomed way in, zoomed way out, and whichever way you're looking. It might look fine at one zoom level or orientation, and really break immersion in another. You have to add logic to detect when you're indoors or in a cave, and turn the overlay off. Also, there's no concept of splashing. If you're using a fixed camera in a 2D game that takes place mostly outdoors, though, this might be a fine implementation. You can add some splash effects to the overlay and call it a
>
> **[2:01](https://www.youtube.com/watch?v=awH9TlwM6d4&t=121s) Handcrafted 3D art**
>
> day. The next approach is to art the heck out of a scene with the extensive use of particle emitters. Rain, of course, falls from the sky, so we need some particles to do the same. Add a part, make it transparent, anchor it, and stick it above our heads. Attach a particle emitter, let's do emission direction bottom, and yep, those are some sparkles. Not exactly convincing, though. You could use a custom texture, but squashing makes the texture much less relevant. Positive squash values give us vertical growth, which is exactly what we're looking for with rain. Three looks about right to my eyes. We can darken the color a bit, make sure the particles react to light, increase speed, decrease lifetime, and give them a slight rotation to simulate a bit of wind, and then voila. We're getting pretty close to something your brain might recognize as rain. Because it's attached to a transparent part that we placed and anchored by hand, you don't have to code around it.
>
> Just don't stick those parts above buildings, or or if you do, shorten the lifetime, and it won't appear to rain on players while they're indoors. You can use particle emitters in the opposite direction for splash effects. Place a transparent part on the ground with a particle emitter emission direction of top. These emitters probably do need a custom texture since we're not squashing the particles beyond recognition. We also need a simple number sequence to ease the transition from mostly transparent to just about completely transparent, which creates the illusion of the splash dissipating. Duval Drive uses this approach to great effect along with a third emitter for mist and a fourth for rain dripping from awnings. I especially love this last effect. It's It's so cool. It's so clever. Check it out. Back to our emitters, we also need some clouds, but of course they shouldn't be bright happy clouds, and the sun looks a little large.
>
> Let's shrink that down. And the splash effect doesn't look super great on this surface here. Maybe we shouldn't use it. And emitters have a limit of 400 particles per second. So, if we want a downpour, we have to break By this point though, you might have already figured out the downsides of this approach. You've got to build it all. As the world expands, you're adding part after part after part, carefully positioning and adjusting to achieve the desired effect. Over and over and over. It's possible in a more constrained experience like Dival Drive, but might be more work than you're looking to take on in a larger world.
>
> **[4:30](https://www.youtube.com/watch?v=awH9TlwM6d4&t=270s) A dynamic weather system**
>
> For the final approach then, let's examine what a system might look like. Here's the rundown of how I designed this one. A rainstorm will occur eventually, anywhere from 12 to 168 in-game hours after stopping. At the start of a storm, we transition clouds from puffy and nice to dense and dark over the course of 2 hours. And the wind picks up right alongside them. Halfway through the cloud transition, we start spawning rain parts and mist parts around a point of origin. We ramp rain up from 50 to 100% and mist from 0 to 100%. The particles have drag and respect global wind, so you get a slight angle as the rain falls and can keep rotation at zero. Rain stops after anywhere from 4 to 12 in-game hours with the same transition of clouds and wind in reverse. The reason I went with mist, for the record, is that splashes need exact careful placement in order to look good. As a 3D artist here at Roblox told me, mist is really forgiving.
>
> **[5:29](https://www.youtube.com/watch?v=awH9TlwM6d4&t=329s) Emitter limits**
>
> All key values are configurable in a central file, and they need to be because it's very, very easy to bump into particle limits when you're working with emitters programmatically. If you experience flickering at a distance, this is easiest to notice with the mist, you probably need to start turning the rain knobs down. That's lifetime, rate, and coverage percentage. For example, if you lower the height of the rain parts, you can shorten the lifetime of the particle, which means fewer on screen at any given moment. Lowering the rate turns a downpour into a shower, and lowering the coverage percentage just means a smaller storm. Mobile devices have much lower particle limits than desktops, so if you implement a dynamic system like this one, test early, test often, and consider enabling streaming.
>
> **[6:16](https://www.youtube.com/watch?v=awH9TlwM6d4&t=376s) Roof detection and some light trigonometry**
>
> The other major hurdle is roof detection. Particles don't collide, so if you don't perform roof detection, they flow right through houses and bridges and whatever else and can break immersion. My crude version of roof detection involves checking whether there's a part along the path of the rain and shortening the lifetime of the rain particles so that they stop right before reaching that part. This is maybe not easy when there's no wind, but a bit easier. With wind, we have to angle the ray in such a way that it approximates the path of the rain. Think of it like a right triangle, where the ray travels along the hypotenuse, but you measure the leg, which is how far the rain falls before it hits the part. From that height and the rain speed, gravity, and drag, you can determine how long the particle lifetime should be so that it stops right before the part. This approach has some important limitations.
>
> The rain part only casts one ray, so the smaller your rain parts are, the more accurate the roof detection is. But, more parts means more emitters and rays means a bigger performance hit to your game, so you have to strike a balance. Also, the rain doesn't actually fall in this neat triangle pattern. Instead, it starts off following a curve, accelerating until it hits terminal velocity, at which point the influence from the wind becomes constant. So, my fixed angle method isn't perfect. If you want to disable roof detection or rip the system out altogether, I've tried to make that as easy as possible.
>
> **[7:42](https://www.youtube.com/watch?v=awH9TlwM6d4&t=462s) You can have it all!**
>
> To close things out, I should mention these systems are not mutually exclusive. You can do it all. You can have a system that dynamically enables a 2D overlay and fires up the splash emitters that you've manually positioned all around the world. I obviously haven't seen the underlying implementation, but that appears to be what Acquire and Square Enix are doing here in Octopath Traveler II. To my eyes, the rain is a 2D overlay and you can see two types of particle emitters, one for rain on impact, the other for rain splashing upward. The fixed camera makes the overlay a great fit and I suspect the splash emitters were placed by hand since you can spot the occasional inconsistency.
>
> **[8:23](https://www.youtube.com/watch?v=awH9TlwM6d4&t=503s) Get the code and conclusion**
>
> You can find all the code from this video as a Rojo project in our new Roblox Resources repository. Link right there in the description. If you have strong thoughts about handling weather in Roblox games or just think it's more interesting topic of conversation than I do, be sure to let me know in the comments. Thank you so much for watching and I'll see you in the next one.
