> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Clean Stud GUI in Studio"
tags: [source/youtube, lesson/video, type/technique, guide, topic-ui-gui, art-assets]
creator: "@Kingkade3D"
platform: youtube
url: https://www.youtube.com/watch?v=vitiAMlaupQ
video_id: "vitiAMlaupQ"
original_title: "How To Make Stud GUI In Roblox Studio"
date: 2026-10-03
duration: "11:23"
views: 21844
likes: 435
comments: 15
chapters: 6
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Clean Stud GUI in Studio

From [[@Kingkade3D Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=vitiAMlaupQ) · 2026-10-03 · 11:23 · 21,844 views · 435 likes

> Reviewed 2026-10-24: recent (under 12 months old) and still accurate for current Studio, apart from the caveats below.

## Summary

The creator's updated stud-style GUI recipe, built entirely in Studio with no image editor. It uses a tiled stud ImageLabel only on the header, a darker shadow copy behind it, gradients and a two-tone stroke system, so the window reads as studded without being overwhelmed by studs. It replaces his January version, which is not imported. The result is an "Upgrade" panel with a price button and duplicated rows.

## Key steps and settings

1. **Window:** ScreenGui → Frame (e.g. UpgradeFrame), dark navy, BackgroundTransparency ~0.15.
2. **Header with studs:** add a Frame for the header, then an ImageLabel inside it using a stud image from Toolbox → Images (2D). Set **ScaleType = Tile** and **TileSize = {0,100},{0,100}** (smaller tiles = smaller studs) and BackgroundTransparency 1, so the studs sit only on the header.
3. **Colour:** add a UIGradient to the header (green → greenish-yellow) at Rotation 90.
4. **Shadow:** duplicate the header, remove its stud image, make it darker, offset it slightly down and put it behind (header **ZIndex 2**).
5. **Strokes:** UIStroke thickness 5. The header uses an inner, brighter stroke (ApplyStrokeMode Border, positioned inside); the background and shadow use an outer black stroke.
6. **Text:** TextLabels in Fredoka One with TextScaled and their own UIStroke (LineJoinMode = Bevel to avoid spiky corners); titles go on the header.
7. **Buttons and rows:** price button (e.g. "500") in the bottom corner with the same header/shadow treatment; build one upgrade row ("+1 Speed"), then Ctrl+D rows and edit the text and colours. Values that change in play are set by scripts, not by hand.
8. **Workflow:** wrap related pieces in a Frame so scripters can grab them, and reuse a styled stroke via copy → *Paste Into*.

## Caveats and checks

- Stud tiles are Offset-sized ({0,100}), so the stud size stays fixed in pixels. Check it on a phone in the Device Emulator and tune TileSize.
- Toolbox images are free to use in your game, but check the uploader before relying on one long-term.

## Keyframes

![[kingkade3d-vitiAMlaupQ-01_00008s_introduction-and-setup.jpg|360]]
[0:08](https://www.youtube.com/watch?v=vitiAMlaupQ&t=8s)

![[kingkade3d-vitiAMlaupQ-03_00145s_adding-shading-and-effects.jpg|360]]
[2:25](https://www.youtube.com/watch?v=vitiAMlaupQ&t=145s)

![[kingkade3d-vitiAMlaupQ-04_00280s_refining-ui-with-strokes.jpg|360]]
[4:40](https://www.youtube.com/watch?v=vitiAMlaupQ&t=280s)

![[kingkade3d-vitiAMlaupQ-06_00564s_duplication-and-workflow-tips.jpg|360]]
[9:24](https://www.youtube.com/watch?v=vitiAMlaupQ&t=564s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=vitiAMlaupQ&t=0s) Introduction and setup
- [0:39](https://www.youtube.com/watch?v=vitiAMlaupQ&t=39s) Creating the stud texture
- [2:17](https://www.youtube.com/watch?v=vitiAMlaupQ&t=137s) Adding shading and effects
- [4:32](https://www.youtube.com/watch?v=vitiAMlaupQ&t=272s) Refining UI with strokes
- [6:36](https://www.youtube.com/watch?v=vitiAMlaupQ&t=396s) Adding labels and buttons
- [9:16](https://www.youtube.com/watch?v=vitiAMlaupQ&t=556s) Duplication and workflow tips

## Related

- Channel: [[@Kingkade3D Profile]]
- [[YouTube - Kingkade3D - Roblox UI Beginners Guide]]
- [[YouTube - Kingkade3D - Scale UI Across Devices with UI Plus]]

**In the vault:**

- Skill - UI and GUI
- Art - UI and GUI Design
- Texture Studs
- Image ScaleType and 9-Slice
- UIGradient
- UIStroke
- a_stud_ui_kit_themes
- [[YouTube - Kekuzav - Stud UI Shop in Figma]]
- TikTok - uglyydev - Stud Textures on UI Frames (Tiled ImageLabel)
- TikTok - uglyydev - Shine Light Effect on UI Frames (UIGradient)

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "screen UI" = ScreenGui, "start UI" = StarterGui, "Fedorka" = Fredoka). Third-party names and links are removed; sales and membership plugs are kept only as spoken._
>
> **[0:00](https://www.youtube.com/watch?v=vitiAMlaupQ&t=0s) Introduction and setup**
>
> I'm going to be showing youall how to make stud UI in Roblox Studio. So, I already made a previous video on how to make stud UI, but the thing is is it turned out like this, which is pretty decent, but I think there's too many studs. So, I'm going to be showing youall how to make stud UI that looks a lot cleaner while still being stud themed. So, first off, what we want to do is go over to start UI, click the plus, add in a screen UI, and name it whatever. For this video, I'm just going to name it stud UI just to make it simple. And now we want to click the plus and add in an image label. Well, actually before we even add this, let's click on the plus and we're going to add in a frame because we're going to start on the background of our UI. So for now,
>
> **[0:39](https://www.youtube.com/watch?v=vitiAMlaupQ&t=39s) Creating the stud texture**
>
> let's just make a simple like upgrade UI. So let's scale it up. And okay, I think like right there is good. And now with this on our frame, we're going to go over here and we're going to change this to kind of a dark blue. We don't want to do completely black because that makes it look colorless. So instead, we're going to do a very dark blue. And something like that is perfect. Here's the little color code if you want to copy this exact color. And let's also just quickly name our frame. So I'm just going to name it upgrade frame. But name it to whatever UI you're making. So if you're making a settings frame, name it that. Or if you're making like a regular shop, name it like shop frame. But now that we have this, we're going to click on the plus and we're going to add in an image label. And now for our image label, we need the stud texture. So, open up your toolbox, click on 2D assets, type in studs, and we're going to select this first one. So, go ahead and rightclick it, click copy asset ID, and now inside your image label, go down to where it says image, paste in the asset ID, click enter, and now you'll have the stud texture. But there is still a problem, and that is if you scale it up, it stretches instead of tiling. So down here in scale type, we're going to change this to tile. But that still doesn't completely fix it cuz if you stretch it, it will still just stretch instead of tiling. But in order to fix this, we're going to go down to where it says tile size. And we're going to type in 0 comma 100, 0 comma 100. So just like this, click enter. And nothing will change. But now if you scale it, it will tile instead of just stretching. And it will do this no matter what way you scale it. But anyway, now that we have this, I'm just going to scale this down to about three studs. And now I'm going to stretch it all the way across. Anyway, now that we have this, we want
>
> **[2:17](https://www.youtube.com/watch?v=vitiAMlaupQ&t=137s) Adding shading and effects**
>
> to select the frame again. And we actually want to scroll up over to the background transparency. And we're going to move this up a little bit. So you can do whatever you want, but I think about 0.15 is pretty good, which we don't need to worry about this too much because we can always change this later. But what it does is it allows us to partially see through it and it overall just makes the UI better. But anyway, now we're going to go back over to the image label, click on the plus and type in UI gradient and select this option right here. And now go over to color and click on the very end and then click on the three dots. And now it will allow us to add in a gradient. So right now the gradient is from left to right. But in order to fix that, just close it. Go over to rotation and type in 90 and click enter. Now if we go over to the gradient, as we can see, it's from bottom to top and it just makes the UI look better. So, for the bottom, I'm going to choose green. And over here, I'm going to choose kind of a greenish yellow. And yeah, I'm liking that quite a bit. Also, if you want, you can click anywhere in here to add in another color. So, we can click on this one right here. And if we wanted to, we could add in like a red gradient, but we're just going to do from the green over to the greenish yellow. And now, we're going to click close. And now, before we do anything else, we're actually going to add a shadow. So, duplicate your image label and move it down just a little bit, but don't change the top. such as we don't want it to be like that. We want it to stretch from the top to the bottom. And I'll show you all why later in the video. And when now that we have this, we're going to go down to image, click it, and delete the asset ID, click enter. And that will just make it plain. And now we're going to go up to our previous image label, go over to Zindex, and change it to two. And this will just move it up a layer so it's in front of what we just made. All right. Now, we're going to go back to our other image label. So this is the one that we stretched down a bit. And this is going to be the shadow. So, we're going to open it up. And I don't really care about the UI grin anymore. So, we're just going to delete that. And let's actually move that up just a little bit more. But anyway, for this, we're going to go down to background color. And we want to make it a tad bit darker than the colors above it. So, we're going to click pick screen color. We're going to select the color right above it. And now, we're pretty much just going to make it darker, which if you know color theory, you can make it like a little bit blue as well. And there we go. I think that's good. So, as we see, we have the top with a little bit of shadow. And then we have the background. But now it's time to
>
> **[4:32](https://www.youtube.com/watch?v=vitiAMlaupQ&t=272s) Refining UI with strokes**
>
> actually make all of these look good. So we're going to select the background, click on the plus, and we're going to add in a UI stroke. And this will just add a outline to the whole thing. And for thickness, I'm going to go with five, but you can always move this up or down depending on your liking. And we're going to stick with the black color for now. Now, let's go over to our shadow, which let's actually rename this to make it easier. Let's rename this shadow. And let's rename our main one header. You can name them whatever, but I'm just renaming them to make it easier for the video. And let's go over to our header. Let's click the plus. And we're also going to add a UI stroke, but this one is going to be a little bit different. And that's because under border stroke position, we're going to change it from outer into inner. And this will just make the UI stroke go inside instead of outside. And for this, what we're going to do is we're just going to make it a brighter green. So, we already added a shadow that made it a darker green. But now we're going to go over to the top, select the top green, and we're just going to make it even brighter by kind of scrolling down to the bottom. So about right there is good. You can make it super bright if you want, but I think like right there should be fine. And once again, we can always change it later. It doesn't have to be final. Now, let's click okay. And for the thickness, let's try five. And yeah, a thickness of five is pretty good. Now, let's go over to our shadow. Click the plus. And we're also going to add a UI stroke. This one we're going to leave black and we're going to leave it outer and we're going to change the thickness to five. And there we go. I'm liking that quite a bit. Let's actually grab this and let's move it up a tad bit. And yeah, that definitely looks much better. Also, I'm actually going to select the shadow and I'm going to make the green just a little bit darker. And there we go. There is our simple background. And also, this is like actually super neat because everything is perfectly inside of the frame. And also, we're not like overwhelmed by studs. If you look at this one again, as we can see, absolutely everything has the stud texture, but this one we're keeping it a lot simpler. Only the top has the stud texture. The background doesn't. And then all the icons we add are going to have the stud texture. But anyway, now
>
> **[6:36](https://www.youtube.com/watch?v=vitiAMlaupQ&t=396s) Adding labels and buttons**
>
> in our upgrade frame, let's click the plus. Let's add in a text label, and we're going to make it say upgrade, which also, let's make sure we go over to these index, and let's change it to three, just so we'll come all the way in the foreground. And now, let's scroll down. We're going to change the font over to Fedora 1. We're going to scroll down to text scaled and check the box. Let's scroll all the way up. Let's change background transparency all the way to one. Let's also change the text color over to white. And now let's click on the plus. Type in UI stroke. And we're going to add a thickness of five to that. And also to fill in the little dots between the A and the B right there. We're going to change the line joint mode from round over to either bevel or midler. Both of them are pretty good. I'm just going to choose bevel though. And now let's scale it up a bit. So let's center it right in the middle right there. Which I forgot to change the text. So let's change the text over to say upgrade. And boom. There we go. There's our upgrade text. Let's toss it right in the middle. And now with the background done, we need to add the actual buttons. So we're going to make it pretty similar to that tsunami game. So let's add in another image label, which actually instead of making a new image label, let's just copy the header and let's move it down. And you know what? Let's copy the header and the shadow. So, let's copy both of them. Move that down. And let's just scale it down just a little bit. And now, let's just change the color. And there we go. We changed it up a bit. Now, let's add in an image button. And we're going to place this right down here. And let's change the zindex to something like three just so it moves it in front of that frame. And now, let's copy the asset ID of the image again. Paste it into image. And now, let's change it over to tile. do 0 comma 100 comma 0 comma 100. Click enter and that will make it scale. We're going to toss this in the bottom corner. And I'm going to rename this purchase button. And now we're going to do pretty much everything we did for this. So just adding a UI gradient and a stroke. And now we're going to go over here, copy the text label, and we're going to paste it into the purchase button. And we'll just name this like 500 for now. This will just display the price of the upgrade, which I don't know how much it would cost. So we'll just do 500 for now. And now let's copy this text again. And let's name it to say plus one speed. And also for these I'm changing the thickness of the stroke to about four or three just because I feel like it makes it look a bit better. And also if you're doing this I would recommend adding a picture of like shoes or something or whatever the speed icon is cuz that would also make it look better. But for this video I'm not going to do that. And now down here for the speed we're just going to put something like that like 10 to 11. Scale it down a bit. And there we go. That's pretty much that whole thing right there. Which also, if you want to, which I actually would recommend, is tossing all of this into another frame.
>
> **[9:16](https://www.youtube.com/watch?v=vitiAMlaupQ&t=556s) Duplication and workflow tips**
>
> So, add a frame inside of the upgrade frame. Make it the size of it, and just toss everything in there. And there we go. Now we have everything in one frame. And now we could just select the frame, click Ctrl D, and now we could just move that whole frame downwards, change the name of it to like plus 10 speed, change this over to 20, change this to like 5,000. And there we go. Now we have a second frame. And also, by the way, some of these things would be like scripting related, like the price right here. We wouldn't really change that manually because that would just automatically change by scripting it. And same with these speed right here. But here, let's duplicate this again. And let's move it down to make one more. And there we go. That's our UI done. If you want, you could also add a close button. Or this could be something where the player just walks into the thing and whenever they walk out, it automatically disappears. But you could use this for pretty much everything. like after you know how to make this right here, you could pretty much make whatever stud UI you want. And also this right here looks much better than this because this is just an overwhelming amount of studs. And although it still looks kind of decent, it's just kind of hard to look at because it looks messy. But this one right here, everything is neat and also it has studs. And on top that all the shading and stuff in this just makes it look super good. But before we end the video, I want to show youall one more tip. So, we have this frame right here. We can actually just duplicate the whole frame. Move it over. And you could just scale it however. Like, of course, it won't be perfect, but let's scale it over like this. And I'm just going to delete all these ones right here. And we could just grab our header, move it over, grab our shadow, move that over as well. Also, move over the text and just rename it. And now, just change the color. And just like that, you already have the frame for your next thing. All you have to do is remake the buttons. But just making this frame right here took only like 30 seconds because we already had everything we needed from this other frame. So that's just a quick tip to make it even faster. But anyway, that is how you make goodlooking stud UI in Roblox Studio though. If this video helped you out, please make sure to smash that subscribe button and I will see you all in the next video. Bye.
