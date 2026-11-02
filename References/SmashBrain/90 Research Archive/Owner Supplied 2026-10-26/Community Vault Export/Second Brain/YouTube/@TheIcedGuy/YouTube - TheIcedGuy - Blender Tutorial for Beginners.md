> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Blender Tutorial for Beginners"
tags: [source/youtube, type/tutorial, lesson/video, guide, art-assets, topic-modeling-blender, topic-education-tutorials]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=E3isXzxBhEQ
video_id: "E3isXzxBhEQ"
original_title: "Blender Tutorial for Beginners"
date: 2026-10-17
duration: "20:59"
duration_seconds: 1259
views: 1728
likes: 65
comments: 16
chapters: 8
quality: keep
quality_score: 23.2
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# Blender Tutorial for Beginners

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=E3isXzxBhEQ) · 2026-10-17 · 20:59 · 1,728 views · 65 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-E3isXzxBhEQ-03_00103s_movement-controls.jpg|480]]

## Summary

A 21-minute **Blender-from-zero** course aimed at Roblox devs. It covers navigation, the core object shortcuts and Edit Mode tools, Shade Smooth and the Mirror modifier. Then it builds three low-poly props (a crate, a barrel and a tree) from reference images. It ends with advice on learning by doing ("active" vs "passive" watching).

## Key steps

1. **Install:** get Blender from blender.org (or Steam). New file → General.
2. **Navigate:** middle-mouse drag orbits, **Shift + MMB** pans, scroll zooms. No middle button? Turn on **Edit → Preferences → Input → Emulate 3 Button Mouse** (then Alt + LMB orbits). **Alt + MMB drag** snaps to front/side/top views. **Numpad .** (View Selected) frames the selection.
3. **Object controls:** **X / Delete** removes an object. **Shift + A** adds a mesh; the "last operation" panel (bottom-left) lets you change vertices, radius etc., but it disappears once you click elsewhere. **G / S / R** move, scale and rotate; add **X/Y/Z** to lock an axis and type a number (e.g. `R Z 45`). Ctrl+Z undoes, Ctrl+Shift+Z redoes, Shift+D duplicates, A selects all.
4. **Edit Mode (Tab):** **1 / 2 / 3** switch vertex, edge and face select. Useful tools:
   - **E** extrude;
   - **Ctrl + R** loop cut (scroll to add cuts, right-click to keep it centred);
   - **Shift**-click adds to the selection, **Ctrl**-click picks a shortest path, **Alt**-click selects a loop;
   - **Ctrl + B** bevel (scroll for segments, **P** for profile);
   - **I** inset.
5. **Shading:** right-click → **Shade Smooth**, or **Shade Auto Smooth**, which adds a **Smooth by Angle** modifier so sharp edges stay sharp.
6. **Mirror modifier:** model one half and it mirrors around the **object origin**, so keep the origin centred.
7. **Modeling setup:** Viewport Shading → **Cavity: Both**, with ridge and valley turned up so edges read clearly. **Shift + A → Image → Reference** loads a reference picture; **Alt + G** resets its location.
8. **Crate:**
   - scale a cube to match the reference;
   - select the side faces, **I** twice for **Individual** inset;
   - **Alt + E → Extrude Faces Along Normals** inward to make planks;
   - add loop cuts for the cross-planks.
9. **Barrel:** an **8-vertex cylinder**. Loop cuts, then scale the middle ring out for the bulge. Inset and extrude the top for the rim.
10. **Tree:**
    - **6-sided cylinder** trunk; extrude the top up and scale or rotate it for branches;
    - to close a tip, scale it by 0 (`S 0`), then **M → By Distance** to merge;
    - leaves are icospheres or cubes, deformed with proportional editing;
    - **H** hides and **Alt + H** unhides parts while working.
11. **Learn:** don't just watch; pause and copy each step, then remake a prop from your own reference without the video.

## Settings and values

| Thing | Value or name (as shown in Blender) |
|---|---|
| Emulate middle mouse | Preferences → Input → **Emulate 3 Button Mouse** |
| Snap view | Alt + MMB drag |
| Frame selection | Numpad **.** (View → **Frame Selected**) |
| Smooth shading | Object → **Shade Auto Smooth**, which adds a **Smooth by Angle** modifier (Blender 4.1+) |
| Crate planks | Inset **Individual** (press I twice), then **Alt + E → Extrude Faces Along Normals** |
| Barrel | Cylinder, **Vertices 8** |
| Tree trunk | Cylinder, **Vertices 6** |
| Close a tip | `S 0`, then **M → By Distance** |

## API check

No Roblox APIs. The Blender names above are as shown in the video (Blender 4.x/5.x UI). The video calls Frame Selected "View Selected"; current Blender labels it **View → Frame Selected** (numpad period), and the shortcut is the same.

## Chapters

- [0:00](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=0s) Intro
- [0:33](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=33s) Downloading Blender
- [1:35](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=95s) Movement Controls
- [3:06](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=186s) Object Controls
- [5:31](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=331s) Edit Mode
- [9:33](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=573s) Modifiers
- [11:55](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=715s) Modeling
- [19:02](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=1142s) Learn & Grow

## Keyframes

![[theicedguy-E3isXzxBhEQ-03_00103s_movement-controls.jpg|360]]
[1:43](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=103s)

![[theicedguy-E3isXzxBhEQ-04_00194s_object-controls.jpg|360]]
[3:14](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=194s)

![[theicedguy-E3isXzxBhEQ-05_00339s_edit-mode.jpg|360]]
[5:39](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=339s)

![[theicedguy-E3isXzxBhEQ-06_00581s_modifiers.jpg|360]]
[9:41](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=581s)

![[theicedguy-E3isXzxBhEQ-07_00723s_modeling.jpg|360]]
[12:03](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=723s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Skill - Blender and Model Making
- Art - Blender to Roblox Export Workflow
- Video - Blender Guru Beginner Blender Tutorial 2026 (Donut)
- Video - RoBuilder Blender Is Easier Than You Think
- Video - SmartyRBX Ultimate Blender Modeling Guide
- [[YouTube - Kingkade3D - Model a Low-Poly Gun in Blender]]
- [[YouTube - TheIcedGuy - How to UV Unwrap Anything in Blender]]
- [[YouTube - TheIcedGuy - How to Easily Create Professional Roblox Models]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=0s) Intro**
>
> Blender is a free program that can be used to create anything you can think of. Whether you aspire to be a digital artist or a game developer, you've probably been mesmerized by some Blender creations, but you you don't know how to do that. Or at least you don't know how to do that yet. Well, today you'll learn the basics of Blender and the bare basics of 3D modeling. This video has been split up into three parts. learning the controls, the simple modeling, and how to continue to learn and grow in Blender after this video. Let's get started.
>
> **[0:33](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=33s) Downloading Blender**
>
> Okay, in order to download Blender, just type in blender.org into Google, go over to this download button right here. Then, if you use Windows, you can click right here. If you use something else, you can click on this dropdown and select Mac, Linux, or anything else. But since I'm using Windows, I'll just click download Blender. And you'll download it how you would any other app. You can also get Blender on Steam if you want to track how many hours you've done. Once you boot up Blender, you'll probably be met with this screen. And if you've used it before, you'll see all of your recent files, but you probably won't have that. So, you can click on a new file if you want to, but what I recommend doing is just clicking off that screen to the default workspace. Now, you're probably overwhelmed by all of the options you see at the moment, but just know that I've been using Blender for multiple years, and I've only used like 10% of the options here.
>
> Out of all of these workspaces, I've used like maybe three of them. So, don't worry, you don't have to learn everything. Just take your time, and just learn the tools that best fit you. Let's begin with some of these
>
> **[1:35](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=95s) Movement Controls**
>
> movement controls. Now, if you have a mouse, what you're going to do is click on that little scroll wheel, and that will allow you to rotate around the scene like this. What you can do next is you can hold shift in that middle mouse button and you can pan around like this. Now, if you don't have a mouse, what you can do is click right here and this will rotate around. Or you can hold right here and you can pan around. And another option you can do if you don't have a mouse is you can go up to references, go into this input right here and click on emulate threebutton mouse. Then what you can do is just hold alt and click and that will emulate as holding down that middle mouse button. And then you can also do shift altclick to pan. But since I have a mouse, I'm going to disable that. Then for zooming, you can just use your scroll wheel, or you can use this little icon right here to zoom in and out.
>
> Now, let's do some little snapping tricks to help you lock onto different axes. So, what you can do, you can go up to this gizmo and click on any of these and it'll snap you there. Or if you have a mouse pad on your keyboard, you can click on any of these numbers and it'll snap you to different axes. But what I prefer doing is simply rotating around with the middle mouse button and holding alt. and that will snap you to different points of view. That's just a very fast way of doing it. Then let's say you get lost in a scene and you have no idea where you are. You know, you're just completely flipped around. You have no idea where your original object is. What you can do is you can click on right here. Then you can click on the number pad decimal and it will snap to your object. If you don't have a number pad, what you can do is simply hit the tilda key and view selected and it will snap
>
> **[3:06](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=186s) Object Controls**
>
> you back. Now, let's go over some of the basic object controls. Select everything. Then you can press delete to remove everything or you can press X to delete everything. Then if you want to add in an object, you can do shift A, which pulls up this entire menu right here. And you can add a whole lot of different things. But for now, we're just going to stay in this mesh tab. And I'm going to add in a cube. And that's just how you add in more objects to the scene. But let's say for instance, you want to add in a cylinder. Once you add it in, you'll get this little popup right here. You want to click on this arrow. And then you can adjust all these different properties of the cylinder. For instance, if you want it to be like a wide short cylinder, you can. You can adjust as many vertices as you want as well. But once you click off, that menu disappears and you can't pull it back up. So, let's add back in a cube.
>
> Then, if you want to move this cube around, what you want to do is press G and that'll grab the object and allow you to move anywhere within the scene. And then, one thing you'll probably do a lot is wanting to snap it to an axis. So, what you can do is press G and hold it. Then hold one of the axis keys, which is Z, X, and Y. And that will simply snap it to all the different axes, so you can make sure it's aligned. Next is scaling the objects. And that simply is using the S key. So you can scale it any way you want. And similar to the movement key, if you hold S, you can snap it to an axis. That'll only scale it in one direction. Next, in order to rotate, all you need to do is press R. And again, similar to the scale and movement key, you can press from the axis keys, and it will snap it to that axis. So you can only rotate in one direction, which is something you'll do quite a lot when modeling.
>
> Now, another thing you can do when rotating is hold R and type in a number, for instance, 45, and that will rotate at 45° in the desired angle, which is great for creating precise rotations. Next, let's go over how to undo and redo. It's similar to most programs where just Z will undo everything and shift control- Z will redo it. Then if you want to get an exact replica of this object, you can do shift D to duplicate it. You can do this as many times as you want. It'll always be a perfect replica of the object you duplicated. Then let's say you want to select everything in your scene. If you simply press A, it'll select all the objects in your scene. And you can move these and rotate these as you wish. Now there's a lot of different modes and views you can use in Blender, but the ones you'll be using most in modeling is the object mode and the edit mode. The difference between this is the object mode is this entire object.
>
> And the edit
>
> **[5:31](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=331s) Edit Mode**
>
> mode is used to edit the different vertices within this model. In order to get to edit mode, you can go up to this tab right here and select edit mode. Or what you can do is simply press tab and it will quickly swap to edit and object mode. Now, if you're unable to get into edit mode, make sure you select an object. And whichever object you select, you'll go into edit mode for that specific object. Now, once you're in edit mode, a lot of the controls are similar to object mode. You can use this simple G to move, S to scale, R to rotate. All of those work in edit mode. Now, as I mentioned before, the difference between edit and object mode is that you can highlight the vertices, the edges, and the faces in a specific object in which you can more finely tweak a model. Now, you can swap between these different selections by going up to here. This is the vertex mode, which is these individual little points right here.
>
> This is the edge mode, which is the distance between two vertices that you can quickly select. And this right here is the face mode in which you can select any face you want. You can swap quickly between these modes by pressing one, two, or three. Then let's say you want to extrude one of these faces out. You can simply do that by selecting one of these faces and pressing E. And that will extrude a portion of this model out based on the face. You can also do this for vertices and edges, but usually you want to stick to faces. Next, let's say you want to have more points to edit within a model. What you can do is press CtrlR and add in a loop cut to the model. You can click and then drag where you want this loop cut to happen. And once you let go, it creates a loop cut, which adds more faces and separates the model and gives you more planes to play with. And when you're adding loop cuts, you can use the scroll wheel to add as many as you want at a time.
>
> You can add a whole lot or you could just add a couple. And then you can drag it where you want them, or you can press rightclick, and that perfectly centers it between the face. Now, let's say you want to select multiple faces at once. What you should do is click on a face, then hold shift and click on another one, then another one, and another one, as many as you want, and then you can edit all of these faces at once. Another thing you can do is click on one face, then hold control and click on another face that's further away from the model, and select everything between the two. You can use this for edges and vertices as well. And another quick way to select multiple points is using altclick, and this will select every single point within the edge loop. Now, you might not know what edge loops are, and that's fine at the moment because it's used for more complicated topology, but for now, you should just use it as a quick way to grab certain areas and certain points.
>
> And also, you can see many tools right here. So, if you don't know the shortcuts and you want to experiment, you can simply click on one of these panels and add in anything you want. Next, let's talk about beveling. Now, in order to bevel, you simply press CtrlB, and that adds a little bevel between two points. And through this bevel, you can use the scroll wheel to add multiple areas to soften out that edge a little bit more. Then what you can also do is click P and then you can tweak the angle of this bevel. So if you want to insert it, you can. Now for a lot of these different tools, you can look down at the bottom of the screen and see all the different keybinds you can use to tweak it slightly. But a lot of these you'll probably never use, but I would recommend experimenting with them and see the different results. Then let's talk about insetting. If you select the face, you can press I and that will insert it like so.
>
> Then with this inserted face, you can do anything you want. You can press E to extrude it. And extrusions don't always have to go outwards. They can also go inwards. So you can have a little inlet like this. Now, since all of this was done in edit mode, if you tab back out to object mode, everything was saved within this object. So if you duplicate it, everything will be the same. Now you can easily move this entire mesh across and rotate it and size it however you want. Next, let's talk about smooth shading. If you right click on this object, you'll see shade smooth, shade auto smooth, and shade flat. Currently, by default, it's shaded flat. If you click on shade smooth, all of the edges will disappear and everything will have this weird smooth shading. But since this
>
> **[9:33](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=573s) Modifiers**
>
> model wasn't built for smooth shading, it looks pretty bad as is. So, go back to shade flat. For an example, what I'm going to do is go back into edit mode, then add in a little bevel right here, like so. Now, as you can see here, these things aren't smooth. You can see the different edges, but what I like doing is clicking on shade auto smooth. And this will add in a modifier. Now, to see all the modifiers on an object, click on this little wrench icon right here. Then you can see smooth by angle. This was caused by clicking shade auto smooth. If you click shade flat, that'll go away. And then, as you can probably tell, they smooth out this edge based on this angle. If you set this angle very low, then nothing will be shaded smooth. But if you set this very high, every edge will be shaded smooth based on this angle. So if you have a 90° angle like these, it will be shaded over. But if you like an 89° angle, since these are perfect right angles, it won't be shaded smooth.
>
> So if you want to add in a cylinder and you don't want all this sharp shading, simply just add in a shade auto smooth modifier, and that will smooth it out. Now, I don't want to overwhelm you with all the possible modifiers because trust me, there are a lot. But I'll explain one of the other most used modifiers, the mirror modifier. Now, if you add in a mirror modifier to an object, you probably won't see any difference. This is because it's based on this origin point, which is shown by this orange dot right here. Now, this origin point is by default the center of the added in object. So, if I delete this cylinder and add in a cube, it'll be at the center of the cube. Now you can adjust where this origin is by going into edit mode and sliding this across. This will move all the geometry but won't move the origin. But if you move in object mode, it'll move the geometry and will move the origin.
>
> So this correlates to the mirror modifier because if I add in one now and select the yaxis, as you can see, it reflects across based on this origin point. So if I go back into edit mode and move this across, you can see it perfectly reflects across this origin point. So keep in mind whenever you're editing a model, if you want to reflect something, make sure that it's across this origin point. Now, as you probably have noticed, there's a lot of key binds to learn. So I recommend just learning the simple ones and slowly progressing. You can always just search up on Google and it'll show a lot of different ways to do it. So if you ever forget something, just quickly search it up, and it'll probably instruct you on how to do it.
>
> **[11:55](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=715s) Modeling**
>
> Okay, let's now do some basic modeling. What we're going to first do is get some references. Now, references are very good because as a beginner, you really don't know which direction you want to go. So, I'm just going to pull up some references off of Google and just bring them into Blender. Now, the way you should bring them into Blender is by locking yourself on an axis and then doing shift a image reference, then select the image you just saved. Now, I'm going to be showing you how to make three different models. Each of these models uses different techniques, so hopefully you'll be able to learn. Let's first start with this crate right here. You can also do altg and that'll snap the origin to the center of the viewport. So, I'll just bring that back. Now, we're starting with low poly models because you shouldn't be attempting anything realistic at this point. If you try making something realistic, you'll probably run into a whole lot of issues and try to make a whole lot of details that you're not prepared or know enough about to make.
>
> So, we're going to keep it simple, keep it low poly, that way it'll be optimized if you want to import it into a game. So, I'm going to start with adding in a cube. Then, before we do anything, I like setting up my viewport a little differently. So, I'm going to go up to here, click on this arrow right here, click on cavity, change the type to both, and increase this ridge and valley. That way, you have nice edge highlights. Makes the model a little nicer to look at and easier to work with. Then, before we begin, there's a whole lot of different viewport shadings you can look at. For this tutorial, we're going to be looking at the normal model view and the wireframe view. Now, you can change between these different viewports up here, or you can hold Z and then quickly change right here. For this tutorial, you won't be using rendered or material preview at all. Just wireframe and solid. Now, use solid for most of the time and use wireframe if you want to see something that's being hidden by the model or if you want to select a side like that.
>
> Now, let's begin with modeling. I'm going to bring this reference up a little bit so it's not completely covered by my object. So to begin, what I'm going to do is press A to select everything and I to insert it. Now, if your inset doesn't work, press it again. That way, it's individual faces. Then I'm going to bring it in a little bit. I'd say like right about there. Then I want to extrude these inward. And to do that, I'm going to do alt E, extrude faces along normals. And this way all of them extrude at the same angle. Because if you did the normal extrude here, all of it would follow the same direction. But by extruding along normals, each face will be inseted. So I'll set it like right there. Then that's the basic shape already. Next, what I want to do is add in these little panels right here. Now, one thing a lot of beginners like to do is having everything stem out of one object, which can work.
>
> But what I would recommend doing is being comfortable adding in multiple objects to a single model. So I'm going to hop out of edit mode into object mode and add in a cube. Then I'm going to bring this cube out a little bit and I'm going to make it fit the dimensions of this panel right here. So I'm going to scale it inwards like this so it's thin. Then I want to rotate it 45° like so. It rotated evenly along this axis because I've snapped into it. If I were to have rotated 45° from this angle, it would have looked weird. But since I've snapped, it'll rotate perfectly along this axis. Now, another thing you can do is when you're scaling, you can press one of the axis keys to scale along axis. But you can press the axis key again to fit the rotation. And it scales more uniformly. So I want it to be about that thick. Then I can bring it in like right there. Then I'll scale it up a little bit more to fit the crate size like so.
>
> Then just copy this around. I'll duplicate it with shift D and bring it over right there. Then I'll select both of these. Shift D to duplicate. Then rotate it 90°. That way all the panels fit inside the crate like so. That's one model done. Then if you don't want to see this model anymore, you can select everything and press H to hide it and alt H to reveal everything. So I'll undo that and keep it hidden. Next, let's make this barrel. So I'm going to do alt G to snap it to the middle. I'll bring it back and up a little bit. And since barrels are cylindrical, I'm going to do shift A and add in a cylinder. This already has too many faces. You can count how many faces there are here. There appears to be eight. So I'll set this verticy count to eight. Next, what I'm going to do is simply scale this to fit about the general proportions of the reference. So, I think about think about that works.
>
> Then, I'm going to hop into edit mode. Then, I'm going to do CtrlR to add in a loop cut. And I'll add in three like so. Then, with these loop cuts, I'm going to scale them out a little bit to create a more stylized proportion. So, I'll scale this middle one out a little bit. I'll scale these outer ones out a little bit. That way, it looks a little bit rounded. Like so. Then, you can see these little metal rings that go around it. The way I'm going to do that is by adding in another loop cut right here and a loop cut right here. Then with these loop cuts, I'm going to bevel them with only one edge. That way it splits the edge and gives me some faces I can work with. I want it to be about that size. Then I'm going to altclick this to select the edge loop. I'll altclick the other one to select this edge loop. Then I'll do alt e extrude along normals. And this is a quick way to add some little edge rings.
>
> Then to get this little inseted bit, what I'm going to do is select this top face, press I to insert it a little bit, set it like right there, then E to extrude it downwards. That's just a simple little low poly barrel. Next, let's move on to the tree model. So I'll press H to hide these. Also, you can unhide things by pressing this little I icon right here. Let's work on this tree model. Now let's start with the trunk. This looks like a six face cylinder as a trunk. So what I'm going to do is add in a cylinder. Set this to six faces and bring it down. I'm going to go into wireframe view and size it about accordingly to the reference. Like so. Something like this will work. Then I'm going to scale this bar inward a little bit. Then E to extrude it. Then scale it inward a little bit and just fit the basic shape of the tree from what I can tell. So since the rest of this will be covered by these leaves, I'll just extrude it up and scale it like this.
>
> Okay, that's the simple trunk done. Next is these leaves. So, I'm going to bring in another cylinder. Then, I'm going to go into edit mode, select these vertices, bring it down, and scale it inward like this. I'll scale these ones outward a little bit more. And that's just a basic shape. Then, I'll go into object mode and duplicate this and bring it up and scale it in object mode like this to add some variation. Then, I'll duplicate it in object mode again, scale it down, scale it up a little bit, and just repeat this process, copying the reference. Then once we're at the top here, what you can do is select all of these vertices, scale it inward, click on zero when you're scaling so they're all at the same point, then do m merge by distance so there's no stray vertices so it becomes one conjoined point. Then just bring this upward and scale this as so. Then you can just refine all these different tree points.
>
> And that's just a simple little tree. To make it a little more stylized, you can rotate these points slightly just to add some variation to them like so. That's how you make a simple little low poly stylized tree. All right, now let's talk
>
> **[19:02](https://www.youtube.com/watch?v=E3isXzxBhEQ&t=1142s) Learn & Grow**
>
> about how you can continue to learn Blender after this tutorial. And before you click off, I would argue that learning how to learn is arguably more important than anything shown so far. Let's start with easily the most common way people learn programs through YouTube tutorials. Now, tutorials are great, and don't let anyone tell you otherwise. For Blender especially, there are hundreds of tutorials for basically every facet of the program, as well as dozens of tutorials for specific item models if you need a more direct instruction. Now, there are two ways of watching a tutorial. Active watching and passive watching. If you were to actively watch something, then you would be following step by step with the tutorial, and in the end, you would have a similar, if not the same result as shown in the video. For passive watching, you're simply watching the video without applying what you're seeing.
>
> I personally have had great results with both methods. Active watching is great for learning how to make specific things and retaining the knowledge of hotkeys and techniques. While passive watching is great for learning more complicated things and finding out unique concepts. Eventually, you'll learn the basics, and when you do, you shouldn't be afraid to tackle something without a guide or tutorial. You should start relying less and less on tutorials and build up your own strength and independence as you move on. Of course, you should still watch things that interest you or if you get completely stuck. But remember, solving problems on your own is where true learning occurs. And pretty soon, you'll no longer be a beginner and might be interested in purchasing a paid course. Now, I want to be transparent and say I've never personally bought a course. So, you don't need it to learn Blender, but don't be afraid of purchasing one.
>
> There's a lot of great courses, and they tend to be more structured and consistent, which creates a greater learning experience. They're also often created by genuine professionals that have years of experience. Ultimately, how you decide to learn is up to you. There's no single best option for anyone. But always remember that learning something will take time. As long as you strive to get a little better each day, you'll become a professional in no time. You got this.
