> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Roblox UI Beginners Guide"
tags: [source/youtube, lesson/video, type/technique, guide, topic-ui-gui]
creator: "@Kingkade3D"
platform: youtube
url: https://www.youtube.com/watch?v=KWnrikHYi8M
video_id: "KWnrikHYi8M"
original_title: "How To Make UI In Roblox Studio | Full Beginners Guide"
date: 2026-10-10
duration: "13:08"
views: 2037
likes: 35
comments: 7
chapters: 6
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Roblox UI Beginners Guide

From [[@Kingkade3D Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=KWnrikHYi8M) · 2026-10-10 · 13:08 · 2,037 views · 35 likes

> Reviewed 2026-10-24: recent (under 12 months old) and still accurate for current Studio, apart from the caveats below.

## Summary

A 13-minute first-UI walkthrough recorded in the current Studio UI: make a ScreenGui, use a Frame as the container, learn TextButton vs ImageButton vs TextLabel/ImageLabel/TextBox, decorate with UICorner, UIGradient and UIStroke, then build a four-item coin shop (item frames, image, price button, title) and hide it with Visible. Good first stop before the stud GUI note; it deliberately skips scaling (see the UI Plus note).

## Key steps and settings

1. **Create:** StarterGui → + → ScreenGui (name it e.g. MainUI), then + → Frame as the window/container. Even when invisible, a Frame keeps buttons organised.
2. **Frame basics:** BackgroundColor3 (dark blue in the demo), BackgroundTransparency 0.15; leave the border alone.
3. **Which object:** TextButton = clickable text (prices); ImageButton = clickable image (set Image); TextLabel/ImageLabel = the same but not clickable; TextBox = player typing (search, codes).
4. **Text:** pick a Font (Fredoka One used for titles), set Text, turn on **TextScaled** so text fits the box on every screen, TextColor3 white, and set the button background to transparency 1 if you only want the text.
5. **UICorner:** CornerRadius rounds the corners (big values = pill shapes).
6. **UIGradient:** click the ⋯ next to Color to add colour stops; Rotation -90 makes it run bottom-to-top.
7. **UIStroke:** ApplyStrokeMode = Border to outline the box instead of the text; Thickness ~5.
8. **Shop item:** a square Frame named ShopItem_1 inside the shop frame, holding an ImageLabel (BackgroundTransparency 1) and a price TextButton; add UICorner/UIStroke/UIGradient (orange→yellow).
9. **ZIndex:** higher ZIndex draws on top; set it when the image or text hides behind another element.
10. **Duplicate:** Ctrl+D the finished item, move, rename (ShopItem_2…), swap images and prices. Copy a UIStroke and use right-click → *Paste Into* to reuse it on other objects.
11. **Hide:** untick Visible on the shop frame so it's not on screen all the time; scripts toggle it later. Group side buttons in a transparent Frame.

## Caveats and checks

- "Put all game UI under one ScreenGui" is a simplification. Separate ScreenGuis are normal for HUD vs menus, for DisplayOrder layering and different ResetOnSpawn settings, and they reduce re-layout cost. One ScreenGui per system is a sound default.
- Scaling isn't covered here. Use Scale (not Offset) and test in the Device Emulator before shipping.

## Keyframes

![[kingkade3d-KWnrikHYi8M-02_00072s_buttons-and-text-properties.jpg|360]]
[1:12](https://www.youtube.com/watch?v=KWnrikHYi8M&t=72s)

![[kingkade3d-KWnrikHYi8M-03_00204s_advanced-visual-elements.jpg|360]]
[3:24](https://www.youtube.com/watch?v=KWnrikHYi8M&t=204s)

![[kingkade3d-KWnrikHYi8M-04_00347s_building-a-shop-interface.jpg|360]]
[5:47](https://www.youtube.com/watch?v=KWnrikHYi8M&t=347s)

![[kingkade3d-KWnrikHYi8M-06_00664s_visibility-and-organization.jpg|360]]
[11:04](https://www.youtube.com/watch?v=KWnrikHYi8M&t=664s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=KWnrikHYi8M&t=0s) Setting up the UI
- [1:04](https://www.youtube.com/watch?v=KWnrikHYi8M&t=64s) Buttons and text properties
- [3:16](https://www.youtube.com/watch?v=KWnrikHYi8M&t=196s) Advanced visual elements
- [5:39](https://www.youtube.com/watch?v=KWnrikHYi8M&t=339s) Building a shop interface
- [8:25](https://www.youtube.com/watch?v=KWnrikHYi8M&t=505s) Duplicating and refining UI
- [10:56](https://www.youtube.com/watch?v=KWnrikHYi8M&t=656s) Visibility and organization

## Related

- Channel: [[@Kingkade3D Profile]]
- [[YouTube - Kingkade3D - Clean Stud GUI in Studio]]
- [[YouTube - Kingkade3D - Scale UI Across Devices with UI Plus]]

**In the vault:**

- Skill - UI and GUI
- Art - UI and GUI Design
- ScreenGuis
- UI Frames
- ImageLabel and ImageButton
- UIGradient
- UIStroke
- UI Menus and Windows Pattern
- [[YouTube - Kekuzav - Roblox UI Importing Masterclass]]
- TikTok - uglyydev - Stud Textures on UI Frames (Tiled ImageLabel)
- TikTok - uglyydev - Shine Light Effect on UI Frames (UIGradient)

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "screen UI" = ScreenGui, "start UI" = StarterGui, "Fedorka" = Fredoka). Third-party names and links are removed; sales and membership plugs are kept only as spoken._
>
> **[0:00](https://www.youtube.com/watch?v=KWnrikHYi8M&t=0s) Setting up the UI**
>
> I'm going to be giving y'all a complete beginners' guide on everything you need to know about UI in Roblox Studio. And this tutorial is good if it's your first time ever making UI. So, what you want to do is go over to the sport tab over here on the right, go under starter UI, click the plus, and then click on screen UI. And once you have this, just name it whatever. For this video, I'm just going to name it main UI. And now that we have this, we have to decide what we want to add. Which the first thing I would recommend adding is a frame. A frame is basically a background, and it also keeps everything organized. So, even if you aren't going to use the frame itself as the background, you still want to add it because it organizes all the buttons. Like, let's say this is the shop frame, for example. People open this up to buy game passes. We can make this itself the background, and over here we have all these properties to change it. So, the main ones you need to worry about are the background color, such as let's kind of change that to a dark blue. And then we also have border color, which I wouldn't really worry about. Like, I wouldn't really recommend using that at all. And then we also have background transparency, which just makes it more see-through. So, we'll put that at 0.15
>
> **[1:04](https://www.youtube.com/watch?v=KWnrikHYi8M&t=64s) Buttons and text properties**
>
> for now. And let's say we want to add buttons into this frame. We would go over here, click the plus on the frame, and we can add a text button or an image button. A text button is basically a button that you can click that just displays text. So, this would be good if you just want to display the price. Like, let's say 500. 500 is the price. That's good for displaying that. But an image button is a button that you want to display an image on. It's pretty self-explanatory. But basically, whenever you add it, you just scroll down to where it says image, and you could just add whatever image you want. I don't really have many good pictures on this, but let's say this is our image. Like, image buttons are super good for some things. But for this video, we'll just focus on text buttons. So, text buttons are pretty much the same as text labels. The only difference is you can click the button, but the player can't click the text label. But for both of these options, they pretty much have the same properties. We can change the background color. We can change the background transparency. If we scroll down here to the text properties, we can change the fonts, which for most things I just recommend historical one, but you can change it to any font in this list. Over here we have style, we can make it bold, all that. Over here we have the text itself. So right here we can rename it to like shop and it will display shop right there. And then down here, this is another important one. I would recommend always selecting this, text scale, and it basically scales the text to the size of the box. So no matter what size the box is, it will always scale up the text. But if you want the text a specific size, you can change that right here. So we can change that to like five. I wouldn't really recommend ever doing that and I would just stay with text scale. And then of course we also have the text color. So we'll change that to white for now and we'll go all the way up to the top. Let's change the background transparency all the way to one, so it's completely see-through, so we just have the text. Which I forgot to mention, an image label is pretty much the same thing as a text label, where you add an image instead of text. And then another important thing is the text box right here. You often don't really need to use this. This is mainly just whenever the player inputs something. So the player can type in this box and people basically use this for like searching systems. Like if you open up a backpack and need to search for a specific pet or if you're trying to redeem a code and type it in, you can type in whatever, but you often don't really use those that much. But anyway,
>
> **[3:16](https://www.youtube.com/watch?v=KWnrikHYi8M&t=196s) Advanced visual elements**
>
> let's look at some of the other things. So if you go over here and we type in UI, we have all of these UI things right here. We aren't going to be looking at scaling UI in this video. If you want to learn how to scale your UI, I would recommend checking out one of my previous videos cuz I made a whole thing on that. But anyway, the first option we have is a UI corner and this will basically just bevel the side. Also for all these things, we could add them to whatever. We could add it to the text button, the text label, but I'm just showing it on the frame for now. So with this UI corner, we could go over here and we could change the corner radius to like 80 and as you can see it's more curved. Or let's say we don't want a corner. Let's Let's delete that. Let's click the plus again and actually this time let's go over to the button. So, let's click the plus on the button. And let's say we want a UI gradient. A gradient is basically just the name of it, a gradient. So, if you have the button over here, we can of course change the color, but it's just going to be a flat color. And if you want it to be a gradient, that is where we would add this. So, don't just click on the color, just click on it and click on the three dots right here. And now you'll have this little bar where you can change the colors. So, right here, let's make it a dark green. And at first, it will go from left to right, but we can change that later on. So, right here, let's select this other one, and let's kind of make it a lime color. And actually, let's go over here. Let's bring this up a little bit. Let's change it to kind of a darker blue. And then if you want, we can click anywhere in here to add even more colors. But let's say we like that. Let's click close, and there's our gradient. And we can go over here to rotation, and we could do something like -90, and it will make the gradient go from down to up. But we can do more to make this look even better. Let's click the plus on our text button, and let's search up a UI stroke, which is this one right here. And since this is a text button, the UI stroke automatically goes on top of the text. But over here under apply stroke mode, we're going to change this over to border. So, now it is around this itself. So, as you can see, it has a small black border. Let's click on it again. Let's click on the UI stroke, and we can change the thickness. So, let's change it to something like five. So, as you can see, now it has a black outline. And we can change the stroke to whatever color we want. Like if you want, we can change it to red, which doesn't really look that good, but it's always there. And that's basically the basics of all of that. And you can kind of experiment with it to make it even better. Which if you want to make it even better, I recommend checking out my previous videos on like how to make steady UI. Even if you don't want to make steady UI, I would recommend still checking it out, cuz you can learn a lot of stuff
>
> **[5:39](https://www.youtube.com/watch?v=KWnrikHYi8M&t=339s) Building a shop interface**
>
> from it. But let's get a little bit more into the optimization. So, let's move this to the side. So, we have our shop frame right here, which let's also rename that shop frame. But now we need little areas that we can click to actually buy these stuff. So inside the shop frame, we would actually want to add in another frame, move it down, and let's make it like a square. Which let's duplicate it just to make sure it fits. And yeah, you know what? That'll fit just fine. So for this frame, I'm going to rename it shop item one, which actually let's do shop item underscore one. And this will be the very first item. And now inside this frame is where we would want to add everything. So let's take this text button. Let's move it inside the frame, and let's kind of scale it down to like right there. Which also let's go over to this, and let's make sure the text is scaled. Just so it scales the whole thing. And let's say that's our button right there. Now we would want to add an image to this. Which actually we're kind of jumping the gun a little bit. Before we add an image, let's decorate this just a little bit. So let's say we want this to be currency, like some sort of coins that we would buy. Let's click on the plus. Let's add in a UI corner just to make the corners a little bit beveled. Let's click the plus again. Let's add in a UI stroke. Change the thickness over to five, and let's also click on the frame again, and let's add in a UI gradient. So we're kind of applying everything that we just learned to this one frame. So let's make it go from orange over to yellow. Also this UI is not very good looking. It's just mainly for this video. But wait, let's go over to rotation, and let's drag this up, and actually let's drag it down. I kind of want to make it go from the corner over to the top right corner, which is what we have right now. And now that we have this, let's click the plus again. And let's add in an image label. Put that right there. And now let's select an image. And boom, there we go. I selected my image, and there it is right there. Now what we need to do is I need to go up. I need to change the background transparency all the way to one, and here it is. Also I would add an outline to this image while I'm making it. Like for this, we can't add an outline over here, cuz if you just add a UI stroke, it adds it to the whole thing. So we would need to add it to the image itself before we import it. But here, we have our image right here. And another important thing to know is ZIndex. I didn't learn this until I was like a year into making UI, but it is super important. So, right here, right above where it says behavior, you have this ZIndex. And this is basically what layer it's on. So, if you change this over to two, as we can see, it will go in front of this one right here. Because the text button is on ZIndex one, which is basically layer one. So, the layer is behind this one. So, let's change this ZIndex back over to one, and let's make sure this one over here is on two, just to guarantee that this text button is in front of this image. But anyway, there we go. That's our shop frame. It all looks pretty bad, but I mean, we're just starting off right now. So, the looks of it doesn't really matter. But anyway,
>
> **[8:25](https://www.youtube.com/watch?v=KWnrikHYi8M&t=505s) Duplicating and refining UI**
>
> for the other shop frames, instead of making them individually, we would actually just want to copy this one. So, click on the shop frame, click Ctrl D, and then that will duplicate it, so then you can just drag it over. Well, let's make sure we select the frame itself, and there we go. So, let's drag that over to the right, and now we can rename this shop frame two. And now let's select both of these, click Ctrl D, and then we'll drag them down again. And there we go. Now we have four shop frame buttons. Now, let's just make sure we rename all of them. So, this one is shop frame three, and this one is shop frame four. And now we can just change the images. And there we go. So, we have some images right there. And now we can also rename these. So, we can click on the text button, and we can scroll down to rename them, or we can just double click on it. And we can rename this one like 49. Let's rename this one 79. For this one, we'll do 129. And for the last one, we'll do 159. And there we go. Now we have four buttons right there. Once again, they're not really the best looking, but it's just getting us to use everything that we learned. The UI corner, the UI gradient, the UI stroke, the text buttons, and also the text label. Basically, everything that we learned so far in this video, we applied. And what we could also do is we could add another text label on top. We could change the background transparency over to zero. If you scroll down, we could choose text scaled. Let's change the text color over to white. Let's change the font over to Fedorka One. And now let's click the plus icon on this. Let's add a UI stroke over to our text. Change the thickness over to five. And now we could name this like 1,000 coins. And then we could do the same for every one of those. Which let's also quickly add some details to the background. Let's click on the plus. Let's add in a UI corner. Let's click on the plus again and let's also add in a UI stroke. Change the thickness over to five. Also, what we could do is we could go over to the text, go over to the UI stroke, click control C to copy it, and then we could click on our previous text, right click, click paste into, and it will paste the same UI stroke layer. And just like that, we created our first ever UI. Which if you made it look exactly like this yourself, that's already extremely good, especially for your first time. And also, everything that we already learned in this video, just take it, try out for yourself, and kind of experiment with it, and you can make it look so much better. Like if you know these basics right here that we just made, you can make pretty much any UI pretty easily. So just if you now go over to my video on how to make stud UI, you'll be able to make that no problem, because you now know all the basics. Also,
>
> **[10:56](https://www.youtube.com/watch?v=KWnrikHYi8M&t=656s) Visibility and organization**
>
> another thing to mention is once we have this, we now want to hide it. Because we don't want it to be on our screen 24/7. So we want to click on this, scroll down, and then click this button that says visible. And it will just hide it on your screen. So now you won't see it. And if you want to pull it up, just check the box again, and then you can modify it. And also, this system goes the same with any buttons on your screen. So if we're going to add like four buttons over here on the left, we would want to add another frame. We want to scale it up, and now we could add four buttons over here on the left. So let's just do that real quick. We aren't going to detail these like the other ones. We're just going to add four simple buttons. So, let's say you want that right there. We want to place them all inside the frame, which let's actually just make this frame neat. So, there we go. We can place one in like each corner. And now we can select the frame and then just change the background transparency all the way to one, so you can't even see it. So, now everything is still organized within the frame, but you won't have the background of the frame affecting it. Also, one last thing to mention is we would want to put all the game UI under this one ScreenGui. It's very rare that you would want two ScreenGuis, and I don't really know any case scenario where you would want that. So, for all your game UI, place it under this one and just keep on adding new frames. So, if you want to make a new shop, we would make a new shop frame. Or actually, let's say this is settings. We would name this settings frame, make it all here, and then we would just hide it. But anyway, that's pretty much everything you need to know for the beginners guide. Of course, there is a lot more stuff that we can go over, but that's pretty much the basics of it. And if you know everything that I showed in this video, then you're pretty much good to make whatever UI you want. I will be posting more videos later on on how to make things such as scrolling frames, because scrolling frames are a bit more confusing. And so are like UI grid layouts and all that other stuff. So, I'll be making more videos on that. But in the meantime, if you want more UI tutorials, I already uploaded a whole bunch of them on my channel that you can watch and learn how to make super good UI. Also, if you have any questions about this video or any suggestions on videos you want me to make, let me know down in the comment section below. And if this video helped you out, please make sure to smash that subscribe button, and I will see y'all in the next video.
