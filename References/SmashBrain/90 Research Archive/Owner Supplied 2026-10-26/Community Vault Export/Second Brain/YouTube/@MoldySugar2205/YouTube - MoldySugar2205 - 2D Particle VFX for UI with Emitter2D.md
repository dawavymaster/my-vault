> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "2D Particle VFX for UI with Emitter2D"
tags: [source/youtube, lesson/video, type/technique, guide, topic-vfx-particles, topic-ui-gui, art-assets]
creator: "@MoldySugar2205"
platform: youtube
url: https://www.youtube.com/watch?v=qnqUiSYm4rk
video_id: "qnqUiSYm4rk"
original_title: "How to Make 2D VFX for your UI - Roblox Tutorial"
date: 2026-08-01
duration: "9:39"
views: 15710
likes: 732
comments: 29
chapters: 10
transcript_source: youtube manual subtitles (en)
reviewed: 2026-10-24
---

# 2D Particle VFX for UI with Emitter2D

From [[@MoldySugar2205 Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=qnqUiSYm4rk) · 2026-08-01 · 9:39 · 15,710 views · 732 likes

> Reviewed 2026-10-24: recent (under 3 months old) and accurate for current Studio. Native 2D UI particles are on Roblox's roadmap for late 2026 but not released yet, so a plugin is still needed.

## Summary

A clear, chaptered tutorial on getting particle effects into ScreenGuis with the **Emitter2D** plugin: author a normal 3D ParticleEmitter, convert it, drop the 2D version into a Frame, then tune it with the converted properties (MasterScale, emission shapes, Z offset). It covers a looping shine on a button, a burst on click (via a small LocalScript + ModuleScript), Rectangle/Oval/Point emission shapes with Volume vs Surface, and two button-aura tricks. It ends with the scaling limitation and a fix.

## Key steps and settings

1. **Install:** get *Emitter2D – Gui Particles* from the Creator Store, enable it in Plugins → Manage Plugins, then click **Install Client** (it adds the runtime to StarterPlayerScripts so 2D particles actually play).
2. **Author in 3D:** a transparent anchored Part (Transparency 1) → Attachment → ParticleEmitter. For a button shine: star texture, Speed **0.001** (frozen in place), Lifetime 1, Rate 1, bigger Size, LightEmission up, RotSpeed 90. Flipbook textures work too.
3. **Convert:** select the emitter and press **Convert particles**; a 2D particle appears under it. Copy it into StarterGui.
4. **Position:** ScreenGui → TextButton plus a transparent Frame (e.g. `ShinePos`) at the spot you want, e.g. the button's top-right corner. Put the 2D particle inside that Frame. Don't rename or edit its inner folder.
5. **Tune:** the 2D particle exposes the emitter's properties. Use **MasterScale** for size and change Color/gradient. If it renders behind the button, set the button ZIndex 0 and the particle 1.
6. **Burst on click:** a debris flipbook emitter (Lifetime 3, Rate 0, Speed 10, SpreadAngle 360/-360, fade-out Transparency curve), converted and placed in the button. A LocalScript in StarterPlayerScripts calls the helper module's emit function with the particle's name and a count when the button is activated. The emit count does **not** carry over from conversion, so type it into the script.
7. **Emission shapes:** Point (centre of the parent), Oval or Rectangle (spread over the parent's size). **EmissionShapeStyle** Volume = spawn inside the frame; Surface = spawn on its edge. Style has no effect with Point.
8. **Button aura:** duplicate the 2D particle, Rate ~30, Speed 0, shape Rectangle + style Surface, **Z offset -1** so it sits behind the button. Or use a square flipbook stretched to the button.
9. **Scaling:** anchor and scale the button (AutoScale Lite in the video). A looping shine follows the button, but particle size doesn't scale with it. Fix it by scripting MasterScale in proportion to the button's AbsoluteSize.

## Caveats and checks

- Roblox announced native screen-space 2D particles at RDC 2026 for late 2026 (Creator Roadmap). Once that ships, prefer the built-in version over a plugin runtime.
- Any Creator Store model or plugin that ships scripts (tutorial packs, the Emitter2D client, exported tracks) should be opened and read before you publish; check for `require()` of unknown asset IDs and hidden scripts.
- Particles inside UI are many moving ImageLabels. Keep rates low on HUD elements and disable emitters when the menu is closed, especially on mobile.

## Keyframes

![[moldysugar2205-qnqUiSYm4rk-03_00054s_convert-3d-particles.jpg|360]]
[0:54](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=54s)

![[moldysugar2205-qnqUiSYm4rk-05_00135s_2d-particles.jpg|360]]
[2:15](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=135s)

![[moldysugar2205-qnqUiSYm4rk-06_00198s_emitting-2d-particles.jpg|360]]
[3:18](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=198s)

![[moldysugar2205-qnqUiSYm4rk-07_00338s_2d-emission-shapes.jpg|360]]
[5:38](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=338s)

![[moldysugar2205-qnqUiSYm4rk-08_00428s_2d-button-effects.jpg|360]]
[7:08](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=428s)

![[moldysugar2205-qnqUiSYm4rk-09_00515s_scaling.jpg|360]]
[8:35](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=515s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=0s) Intro
- [0:06](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=6s) Quick Setup
- [0:46](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=46s) Convert 3D Particles
- [1:30](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=90s) Quick UI Setup
- [2:07](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=127s) 2D Particles
- [3:10](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=190s) Emitting 2D Particles
- [5:30](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=330s) 2D Emission Shapes
- [7:00](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=420s) 2D Button Effects
- [8:27](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=507s) Scaling
- [9:10](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=550s) Outro

## Related

- Channel: [[@MoldySugar2205 Profile]]
- [[YouTube - MoldySugar2205 - Sync VFX to Animations with Animation Events]]
- [[YouTube - MoldySugar2205 - Simple Explosion VFX with ParticleEmitters]]
- [[YouTube - MoldySugar2205 - Tween Mesh VFX with JV Mesh Player]]

**In the vault:**

- Skill - VFX and Particles
- Art - VFX and Particle Recipes
- k_ui_particles_2d
- Repo - Particle-UI-Module
- TikTok - dminer_rbx - Plugin Tier List - Emitter2D and Model Photobooth
- TikTok - dminer_rbx - Fix Mobile UI with AutoScale Lite
- [[YouTube - Kekuzav - Sprite Sheets and Flipbook Animation in UI]]
- [[YouTube - gfxcomet - 3D Weapon Wheel UI Breakdown]]

> [!note]- Transcript
> _Three of the four videos have creator-written subtitles (so spelling is the creator's own); the mesh-tween video uses YouTube auto-captions ("tweeting" = tweening, "spyro"/"viral" = Spiral, "BFX" = VFX, "slay mesh" = PlayMesh). Links are removed and other creators' names are replaced._
>
> **[0:00](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=0s) Intro**
>
> Intro: Hey Everyone Ill be showing the simplest way to use and make 2D Particles.
>
> **[0:06](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=6s) Quick Setup**
>
> Setup: First get the plugin from the description or search up Emitter 2d Gui Particles. Once you own it head to roblox studio and head into your place. From here click on plugins, manage plugins, and enable Emitter2D. Close it and click the plus sign to the right of plugins and ill name mine 2DParticles and ill add all of Emitter 2d, VFX Studio, and the show ui tool just so its easy to follow. Now click on Install Client so the 2d vfx actually works, and now you can make some 3d particles because we'll convert them to 2d with the convert particles button and if you can subscribe that'd be appreciated.
>
> **[0:46](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=46s) Convert 3D Particles**
>
> Convert 3D Particles: So with all that done, Ill make a new part called 3D with transparency at 1, add an attachment, and add a particle emitter. Now I'll just use this star texture for the properties use speed 0.001 so it stays in place, set the lifetime to 1, the rate to 1, bump up the size, emission, and set the rotation speed to 90 and this is the shine ill use for the button. So when your done with your particle click the convert button at the top with your particle selected and itll make a 2d Particle under it, Thats how you convert 3d particles to 2d, it works with flipbooks too which ill show. With this you can copy it and paste it into your startergui Folder.
>
> **[1:30](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=90s) Quick UI Setup**
>
> Quick UI Setup: Now click the plus and add a screen gui and inside make a frame and a test button. The frame will function as a position for your 2d particle unless you just want to position it a different way. Now ill move the button in the middle of the screen, bring up the size and touch it up with the fredoka font, ui stroke, and the ui corner. Now ill bring over the frame and I want the shine at the top right of the button so select the frame, rename it too shinepos, and put it in the top right then make the background transparency to 1. 2D Particles: Now with that setup move your particle that you put in starter gui into the
>
> **[2:07](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=127s) 2D Particles**
>
> frame. You should be seeing the particle at the top right of the button or wherever you put it. Ill make it night so its easier to see. Now you should rename your 2d particle and don't touch the folder of it or some things might break. Ill name mine to Shine and you'll notice with the 2d particle selected it has all the properties of the 3d particles basically so alot to mess around with. The only thing that doesn't carry over is emit count attributes when you convert your 3d particle(click on the 3d one and scroll down so they can see). So Now I want to make the shine bigger and a different color so either scroll or search up for master scale and bump it u and ill change the color right here to green, gradients work with this too. Now youll notice its behind the button to fix that select your text button and put that z index to 0 and your 2d particle to 1 to fix it. Thats the simplest way to get 2d particles in but what if you want to emit them like for 3d particles or have a cool effect when you click the button.
>
> **[3:10](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=190s) Emitting 2D Particles**
>
> Emitting 2D Particles: So to do this Ill disable the ui and go back to the 3d part then disable the shine vfx. Now ill add a new particle emitter this ones going to be the emit particles. So for this ill change the texture to this debri flipbook, for this one ill change the lifetime to 3, rate to 0, speed to 10, spread to 360, -360, and ill emit 50 for a simple explosion, Then change the transparency graph to this fade out. With that done you will need to first convert it to a 2d particle with the button at the top, copy it, and throw it into your button also show ui again if you didn't. Rename it, ill use Cubes. So now to emit it youll have to use 2 super simple scripts that i put in the comments and as a model from the description of you need it. Make 2 new scripts one local and one a module. name the local one smth like 2DVFXEmitter and the module VFXHelp2D. and put the local one in starter player, starter player scripts next to emitter 2d which is what got imported when you clicked install client at the start. Now open both scripts to copy and paste the code. you can close the module script, now in local script first, make sure everything is referenced properly, then in the Emit2D line change the String being the green text to whatever you named your emit 2d particle so i named mine Cubes, Now the number is the emit count which i stated doesn't save through conversion so look at what you put for the 3d particles and just put that number in the script. Now you can click play and youll see the effect emit when you click the button. A few fixes you can do here, one, select your 2d particle and change the master scale, change the gradient, and drag. Youll see its a little better but its a perfect circle if you want to change this hit stop and change the min and max speed to something different so it spreads differently. You can also just change the emission shape of the particles that Ill show here.
>
> **[5:30](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=330s) 2D Emission Shapes**
>
> 2D Emission Shapes: There are 3 different shapes you can use being Rectangle, Oval, and Point. so click your 2d particle and search for emission shape, Point is the default shape which is just spawning all the particles at the center of the frame or whatever the particle is parented on, itll look for the center of that, so ill click play and show you real quick. Next is Oval which spawns them all along the frames size as you can see and when i bring up the text buttons size and click play youll see it spawn all along the button or frame in a bit of an oval shape. Now we got Rectangle which is basically the same thing but more of a square shape, its pretty hard to see so just choose whichever fits best. Now we got an important one being the emission shape style, this only has 2 option being Volume and Surface. Volume is what weve been using already when its up, particles can spawn ONLY in the frame or button never outside. when you change it to Surface Particles can only spawn outside the frame or button so only outside the button So ill change the shape to Rectangle and the style to surface and reduce the speed alot to 10 then click play and youll see them spawn at the edge of the frame compared to changing it back to Volume youll see them spawn all of the middle of it. Small thing if you have the shape as Point the style won't be effected at all since they both just can't work together.
>
> **[7:00](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=420s) 2D Button Effects**
>
> 2D Button Effects: Finally coming to the end if you've been following please consider subscribing would be very appreciated. Now lets say you want an aura or effect around the button an easy way without any crazy complicated flipbooks is just duplicating your 2d particle and shine frame you've been using to emit, rename it, enable it and set the rate to like 30, now set the speed to 0 and change the emission shape to rectangle and volume to Surface, then change the Z offset to -1 so its under the button and there very simple easy effect you can easily make it look better with different textures and flipbooks. Another way is to find a square flipbook or texture so ill head back to the 3d vfx and dupe shine and change it to this square flipbook and remove the rotation speed. now ill convert it, copy and paste it into the text button. Ill size it up, change the rate, and squash it so it fits the button and thats another method. so youll need to either make or find the proper textures or flipbooks that would fit your game to really make stuff look good.
>
> **[8:27](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=507s) Scaling**
>
> Scaling: For scaling ill be using AutoScale Lite to anchor my UI way easier and scale it just in the middle of the screen being 0.5 and 0.5 then ill just add a constraint and unit conversion and ill show some tests with the devices so you can see but overall the particle doesn't scale exactly with the button unless your emitting or you have the simple shine for example. To fix this you would have to make script to just change the master scale proportionate to the text button or whatever your 2d particles are on but either way it should just stick on there on most devices so it should be fine.
>
> **[9:10](https://www.youtube.com/watch?v=qnqUiSYm4rk&t=550s) Outro**
>
> Outro: That's everything I could give for how to make and use 2D Particles so If you enjoyed the video or found it helpful please like and subscribe for more tutorials and Ill see you all next time.
