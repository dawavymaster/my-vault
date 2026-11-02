> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make Realistic Lighting in Roblox Studio"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-lighting-atmosphere]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=adgCWET34rU
video_id: "adgCWET34rU"
original_title: "How to Make Realistic Lighting in Roblox Studio"
date: 2026-06-27
duration: "5:18"
duration_seconds: 318
views: 64767
likes: 2593
comments: 77
chapters: 6
quality: keep
quality_score: 16.8
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make Realistic Lighting in Roblox Studio

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=adgCWET34rU) · 2026-06-27 · 5:18 · 64,767 views · 2,593 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-adgCWET34rU-02_00050s_skybox-and-hdri-setup.jpg|480]]

## Summary

A 5-minute **outdoor realistic lighting** pass on a free-model city. It walks through the HDRI skybox, Atmosphere, the Lighting service properties, ColorCorrection, Bloom and DepthOfField. He insists you learn what each property does instead of copying his values. The longer, fuller version is the lighting masterclass.

## Key steps

1. **Sky:** insert an HDRI with an **HDRI insert** plugin, then rotate it to line up the sun (`Sky.SkyboxOrientation`, about -45 in his scene).
2. **Atmosphere:** low **Density**.
3. **Lighting:**
   - **Ambient** with a slight blue tint;
   - **Brightness** ≈ 4.5;
   - **ColorShift_Top** warm;
   - **EnvironmentDiffuseScale** down and **EnvironmentSpecularScale** slightly down;
   - **LightingStyle Realistic**;
   - **OutdoorAmbient** bluer.
4. **ColorCorrection:** Brightness 0, Contrast up, Saturation down, a subtle warm **TintColor**.
5. **Bloom:** very low **Threshold**, small **Size**, low **Intensity**. Too much bloom looks fake.
6. **DepthOfField:** lower **NearIntensity** and raise **FocusDistance** so only the far distance blurs.

## Settings and values

| Object | Property | Direction or value (as shown) |
|---|---|---|
| Sky | `SkyboxOrientation` | rotate to suit (≈ -45 here) |
| Atmosphere | `Density` | low |
| Lighting | `Brightness` | ≈ 4.5 |
| Lighting | `Ambient` / `OutdoorAmbient` | blue-tinted |
| Lighting | `ColorShift_Top` | warm |
| Lighting | `EnvironmentDiffuseScale` / `EnvironmentSpecularScale` | lowered / slightly lowered |
| Lighting | `LightingStyle` | Realistic |
| ColorCorrection | Brightness / Contrast / Saturation | 0 / + / − |
| Bloom | Threshold / Size / Intensity | very low / small / low |
| DepthOfField | NearIntensity / FocusDistance | − / + |

## API check

Every property named is current in the Creator Docs: `Lighting.LightingStyle` (Realistic / Soft), `Sky.SkyboxOrientation`, and the Atmosphere, ColorCorrectionEffect, BloomEffect and DepthOfFieldEffect properties. `Lighting.Technology` is deprecated, and LightingStyle replaces it.

## Chapters

- [0:00](https://www.youtube.com/watch?v=adgCWET34rU&t=0s) Introduction and setup
- [0:42](https://www.youtube.com/watch?v=adgCWET34rU&t=42s) Skybox and HDRI setup
- [1:28](https://www.youtube.com/watch?v=adgCWET34rU&t=88s) Atmosphere and light tuning
- [2:58](https://www.youtube.com/watch?v=adgCWET34rU&t=178s) Color correction techniques
- [3:44](https://www.youtube.com/watch?v=adgCWET34rU&t=224s) Applying bloom effects
- [4:09](https://www.youtube.com/watch?v=adgCWET34rU&t=249s) Depth of field and conclusion

## Keyframes

![[theicedguy-adgCWET34rU-02_00050s_skybox-and-hdri-setup.jpg|360]]
[0:50](https://www.youtube.com/watch?v=adgCWET34rU&t=50s)

![[theicedguy-adgCWET34rU-03_00096s_atmosphere-and-light-tuning.jpg|360]]
[1:36](https://www.youtube.com/watch?v=adgCWET34rU&t=96s)

![[theicedguy-adgCWET34rU-04_00186s_color-correction-techniques.jpg|360]]
[3:06](https://www.youtube.com/watch?v=adgCWET34rU&t=186s)

![[theicedguy-adgCWET34rU-05_00231s_applying-bloom-effects.jpg|360]]
[3:51](https://www.youtube.com/watch?v=adgCWET34rU&t=231s)

![[theicedguy-adgCWET34rU-06_00257s_depth-of-field-and-conclusion.jpg|360]]
[4:17](https://www.youtube.com/watch?v=adgCWET34rU&t=257s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - Lighting and Post-Processing
- [[YouTube - TheIcedGuy - MASTER Roblox Lighting With This Video]]
- [[YouTube - TheIcedGuy - How to Make Realistic INTERIOR Lighting in Roblox Studio]]
- TikTok - flayodev - Bright Simulator Lighting Settings
- TikTok - whyitsjohnny - 3 Plugins - Resurface, Easy Textures and a Lighting Preset Plugin

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=adgCWET34rU&t=0s) Introduction and setup**
>
> My name's Blackeyes, and I believe you can become a better developer. In this video, you'll be learning about realistic lighting. We'll be going over the different properties and effects available, so you can turn your creations from this to this in only a few minutes. So, right here I just have the regular default baseplate. So, what I'm going to do is open the toolbox and just look for a free model city that I can use, because I can't be bothered to model my own right now. Let me see what this looks like. I'd say I can make this work. I would already say this scene looks pretty decent as it is, but it can definitely be elevated. So, I'm just going to go and delete all of these so I can start at a blank slate. Now, what I
>
> **[0:42](https://www.youtube.com/watch?v=adgCWET34rU&t=42s) Skybox and HDRI setup**
>
> typically start with is with the sky texture. So, I go to this plugin called HDRI Insert, and I just insert an HDRI. Boom, it already set up the lighting a little bit, which is nice. Don't need that old sky anymore. Now, I want to orientate the sky for the sun to be like right there. I think that'd look pretty nice. So, we can do that by going to the skybox orientation. Let me just see where the sun is. The sun would be right there, so we can just go into the sky. Set this to like -45. I don't know about this one. How was it before? It was like that before. That would be pretty dramatic lighting if I do say so myself. Honestly, I do like that.
>
> **[1:28](https://www.youtube.com/watch?v=adgCWET34rU&t=88s) Atmosphere and light tuning**
>
> Next, let's add in atmosphere. Decrease the density by quite a bit. Say something like that. That's pretty good. Now, let's tweak these settings. Now, the ambient affects the shadows and how dark they will be. And if we want to add a little color tint, it will show up. So, we're going to add a little blue tint to our shadows. Let's increase its brightness so it can create some better contrast between that and the shadows. So, I like turning that up a little bit. Set to 4.5. Now, I'm going to ignore the color shift at the bottom. The color shift top is the parts where the sun hits. So, I'm going to increase it like that. Make it nice and bright, nice and warm. So, that looks pretty good. Now, if you go like this, it increases the shadows and increases the saturation of where the sun hits. And then, environmental diffuse. I'm sure there's something technical that it does, but that's just what I care about.
>
> It's about how it affects the shadows and such. I like decreasing it quite a bit. The sun's too saturated now, so I'm going to decrease it like that. So, something like that works. Go back to the ambient. You can put it like right there. Next is the specular, which I tend to decrease very slightly. Like right there. Set the lighting style to realistic and keep the shadow softness the same. The outdoor environment, just make it a little more blue, like that. Next, let's
>
> **[2:58](https://www.youtube.com/watch?v=adgCWET34rU&t=178s) Color correction techniques**
>
> do do color correction. Now, brightness in this one just makes everything bright instead of just making the lighter areas brighter. I typically just leave brightness to how it was, but that's zero. Now, for contrast, I typically like making it a little more punchy by increasing it a little. Make sure you don't go over the top with it. Saturation, realistically, it's a little more desaturated. That looks better. But, you know, that's just personal preference. Now, for the tint, this makes the tint of everything. So, if you do anything here, you want it to be very subtle. I think I want it to be just slightly warm. So, I'll bring it up a little bit in the yellow.
>
> **[3:44](https://www.youtube.com/watch?v=adgCWET34rU&t=224s) Applying bloom effects**
>
> Next, let's go into the bloom effect. Now, there's nothing really in the scene that requires bloom. I'm just going to do a little trick that I do is turn the threshold really far down. Then decrease the size a lot and decrease the intensity a lot. So, it just adds a little bit. A little bit of subtle glowing, I think it looks pretty good.
>
> **[4:09](https://www.youtube.com/watch?v=adgCWET34rU&t=249s) Depth of field and conclusion**
>
> Next is the depth of field effect. Now, the difference between depth of field and blur is that blur blurs everything equally. So, it just makes it look pretty gross in my opinion. But, the depth of field only blurs things that are farther away from the camera. So, if we just decrease the near intensity, increase the focus distance, you can see the things in the background become more blurry. You don't want to go over the top with this effect cuz it can make things look pretty smudgy and bad. I'd say that looks good enough. Now, I would say this looks pretty good. Pretty good. Pretty good. And that only took like 10 minutes, so. I forgot to mention in the recording, but every environment is different, so don't copy exactly what I did. Make sure you tweak the different settings to fit what you have. Also, the building and textures can significantly amplify how your lighting looks. Anyways, make sure to leave any video suggestions you have in the comments and subscribe or like if this video helped you.
>
> Goodbye now.
