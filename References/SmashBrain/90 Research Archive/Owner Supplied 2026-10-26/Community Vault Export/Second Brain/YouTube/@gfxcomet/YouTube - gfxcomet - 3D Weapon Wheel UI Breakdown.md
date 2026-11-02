> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "3D Weapon Wheel UI Breakdown"
tags: [source/youtube, lesson/video, type/technique, guide, topic-ui-gui, topic-hud-design, art-assets]
creator: "@gfxcomet"
platform: youtube
url: https://www.youtube.com/watch?v=7sTcXqJLAzw
video_id: "7sTcXqJLAzw"
original_title: "how i built a 3d weapon wheel ui on roblox"
date: 2026-08-17
duration: "9:51"
views: 11599
likes: 605
comments: 21
chapters: 4
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# 3D Weapon Wheel UI Breakdown

From [[@gfxcomet Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=7sTcXqJLAzw) · 2026-08-17 · 9:51 · 11,599 views · 605 likes

> Reviewed 2026-10-24: recent (about 2 months old). This is a breakdown of how a finished UI is built, not a click-by-click tutorial; the techniques are current.

## Summary

A breakdown of the creator's animated four-slot weapon wheel (hold E, a yellow selector follows the mouse, particles and sounds on select). It shows the hierarchy (one Frame per quadrant with icon, inactive slice and active slice), the rule of importing every image asset in **white** and colouring it with UIGradient, a noise texture overlay for atmosphere, and why it uses a **SurfaceGui** (3D tilt/parallax) alongside a ScreenGui. The design half shows the Photoshop process: ellipse with a stroke, cut into quadrants, then texture brushed in through a layer mask. The finished wheel is sold on the creator's store; only the techniques are kept here.

## Key steps and settings

1. **Hierarchy:** a parent `Wheel` Frame holding `Top`, `Right`, `Bottom`, `Left` Frames. Each quadrant has an `Icon` ImageLabel plus two slice images, `Slice-Right` (inactive) and `Slice-Right-Active`, toggled by Visible on hover. Add a central selection indicator.
2. **White assets + UIGradient:** export every slice and icon in white and set colour with a UIGradient. Any colour baked into the PNG tints the gradient, and white assets can be recoloured or animated per state.
3. **Atmosphere:** a semi-transparent noise texture ImageLabel layered on top of the wheel, plus optional 2D particles (see the 2D VFX note).
4. **3D tilt:** put the wheel on a SurfaceGui (a GUI drawn on a part's face) so it can tilt and parallax with the mouse. A ScreenGui alone is flat 2D. The ScreenGui keeps the flat elements such as prompts.
5. **Design the slices (Photoshop):** draw an ellipse with a thick stroke, cut it into four quadrant slices, then make the active slice version.
6. **Texture through a layer mask:** add a layer mask to the slice and paint it with textured or grunge brushes (lower the brush opacity) to break up the edges. Invert the mask colour (black/white) to bring areas back. Tint and darken the wheel for contrast, since a too-transparent wheel looks soft.
7. **Scripts:** split into an input script (open on E, read mouse angle), an animation controller, a sound handler and a weapon-data module. Your own inventory populates the slots.

## Caveats and checks

- The full wheel and its scripts are a paid store asset. This note keeps only the structure and techniques; nothing from the store was imported.
- A SurfaceGui that tilts towards the camera needs the part repositioned in front of the camera every frame (RenderStepped) or an Adornee setup. Test on mobile, where SurfaceGui text can look soft.
- On touch and gamepad there is no mouse angle: map the thumbstick direction to a quadrant, and give touch players buttons.

## Keyframes

![[gfxcomet-7sTcXqJLAzw-01_00008s_weapon-wheel-introduction.jpg|360]]
[0:08](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=8s)

![[gfxcomet-7sTcXqJLAzw-02_00109s_technical-ui-structure.jpg|360]]
[1:49](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=109s)

![[gfxcomet-7sTcXqJLAzw-03_00333s_design-and-assets-process.jpg|360]]
[5:33](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=333s)

![[gfxcomet-7sTcXqJLAzw-04_00515s_project-integration-and-store.jpg|360]]
[8:35](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=515s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=0s) Weapon wheel introduction
- [1:41](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=101s) Technical UI structure
- [5:25](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=325s) Design and assets process
- [8:27](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=507s) Project integration and store

## Related

- Channel: [[@gfxcomet Profile]]
- [[YouTube - gfxcomet - Radial UIGradient Vignette]]
- [[YouTube - gfxcomet - Tiled Textures on UI with UIGradient]]
- [[YouTube - gfxcomet - Anime Header UI in Photoshop]]

**In the vault:**

- Skill - UI and GUI
- Art - UI and GUI Design
- UIGradient
- ImageLabel and ImageButton
- f_hud_meter_build
- Guide - Mobile and Console Input
- [[YouTube - Kekuzav - Roblox UI Importing Masterclass]]

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "radio" = Radial, "screen GUI" = ScreenGui, "surface GUI" = SurfaceGui). Links are removed; store plugs are kept only as spoken, with the store name replaced._
>
> **[0:00](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=0s) Weapon wheel introduction**
>
> All right, guys. So, it has been a while since uh my last long form video. It's been like months, actually. But uh as you can see right here, if I press on my E key, I can activate my weapon wheel. So, as you can see, we have uh a selection of four weapons. We have an axe, a uh a dagger, a you know, like a cleaver kind of kind of thing. We have a bow and arrow. Of course, you can see the yellow selector that moves across. We have some nice sounds. And if you look closely, uh you could also see some particles, right? So, let's make our selection. And let go. You can see will also animate uh like so. And uh basically I want to show you guys I guess the process of the design from the starts and basically how I built this thing because it's one of those UIs where you can basically drag and drop into your game. you know, obviously you are going to be connecting the, you know, your own projects back in, you know, weapons and database to basically populate the actual UI. But, uh, the animations will work, you know, uh, precisely as you see here. Let's take a look at the actual UI right
>
> **[1:41](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=101s) Technical UI structure**
>
> here. So we have the surface [music] uh GUI and we also have the screen GUI. So let's take a look at the actual build. So inside we have as you can see a wheel frame parent frame which houses the bottom, left, right and top or top uh right left or top right bottom left. Um let's take a look at each uh quadrant. So let's go with the right side since we have the active selection right here. So if we take a look right we have inside of the right frame we have the icon and simply named the icon very easy. We have the slice dash right and slice-right dash active. So if I turn off active and I turn and I turn on the uh default or inactive, you can see this right here is the inactive frame. Correct? And basically we obviously have this same structure for all of the remaining quadrants as you can see. So for the left side of course if I go through you know the top and bottom are exactly the same we have the indicator which is very simple. Now one rule for me is uh you can see I'm using a UI gradient to control the color [music] and the reason for that is because I am always importing my image assets with the color of white because uh if you don't like if you have color baked into your asset you like even very slightly you know the gradient is not going to work, right? It's going to tint your color. Um, so yeah, if you can try to import your image assets with the color white. Uh, because right here, uh, if you're animating your UI, ideally, you know, you want control over your colors because here I can easily add a gradient if I want. If the color was baked into into my asset, I couldn't. So, uh, yeah, that helps. We have a noise texture on top which really helps with the, you know, atmosphere, right? It adds uh more texture to the design. We also have some particles which I have turned off right here. We could uh turn it back on. [snorts] But uh yeah, take a look at the screen GUI. And now we have the surface. The purpose of this is this right here is what enables us uh to create that 3D tilting parallax perspective effect. Without the surface GUI, we couldn't, right? Because we need to be able uh to have 3D space. So with the regular, we couldn't because we would be uh confined to 2D. So right here uh just a very basic surface GUI. Nothing really, you know, spectacular. Okay. Now we can uh take a
>
> **[5:25](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=325s) Design and assets process**
>
> look at the actual design because if we don't uh you know you will most likely wonder how do we even make this in the uh first place, right? So we start off with a basic ellipse like this. I uh with a stroke, you know, and then you want to slice the angles up. Uh here you see I have cut away a quadrants, right? We have the wheel, the four quadrants like so. And here is the construction. Okay, here is the first basic active frame idea. You can see we felt like the textures. It looks pretty pretty boring, right? But uh if we take a look here at the textured version wheel here is the base. You can see. Okay. So here once again you can see very basic, right? Just got some simple effects like that. Now for us the fun comes from the layer mask because if I take off the layer mask you can see all of my brush effects. [music] disappear. So basically I created a layer mask like so and I took my brush right and here you can see I have a selection of uh brushes. [music] Basically this is what you use to add texture. So you can see I can brush away parts of the uh layer like like this. And obviously you can adjust the opacity and all these brush settings. And it's probably like too much like this as you can see. And whether the uh you know add texture to the design and if you invert the color you know you can uh bring some parts back that you want. So that is the base. Here's the wheel. All I did was I basically just tinted [music] and darkened all these, right? Because this right here for me was way too transparent looking, right? Was too soft [music] visually. It was not, you know, there was not enough contrast. So, we have the wheel. Get the icons and particles are very simple. You could quite literally grab a texture or just use the brush again, right? We have the noise. Same thing. And yeah, that is the basic design. It's actually very simple. Um, pretty sure most people can design something like this quite easily. But aside from that, it's basically the process of how I of how I built this UI that you see right here. Actually, the
>
> **[8:27](https://www.youtube.com/watch?v=7sTcXqJLAzw&t=507s) Project integration and store**
>
> coolest part is you can grab this for your own game project. The scripts are very simple. We have a weapon wheel input for the actual inputs. We have the controller for the animations. [snorts] We have the wheel sound. And we have the weapon data. So, how do you get this? Head over to [creator's store] right here. And you could browse all of our other assets. But right here is the radio weapon wheel. As you can see, take a look right here. A fully animated and modular weapon selection system built for [music] Roblox games. And obviously, I urge you guys to take a look at ghetto access because right here we have our unlimited access, which is basically [music] a one-time payment where you basically unlock every single asset on our store. future assets included. So, uh we have like what over 425 members at this point. So, yeah, pretty cool. And yeah, with that said, um stay tuned for the next video. Hopefully, I am once again consistent and uh not, you know, disappearing for some time. But uh yeah, I will catch you guys next
