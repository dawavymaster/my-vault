> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Shop GUI Tutorial with AI Polish"
tags: [source/tiktok]
creator: "@lihfolk"
platform: tiktok
url: https://www.tiktok.com/@lihfolk/video/7690631802628705550
date: 2026-09-28
upload_time_utc: 2026-09-28T17:01:44Z
duration_seconds: 897
views: 213000
likes: 16000
comments: 121
shares: 2268
saves: 12170
music: "original sound - lihfolk - lihfolk"
hashtags: ["ai", "roblox", "robloxai", "robloxdev", "robloxgame", "robloxgames"]
video_id: "7690631802628705550"
transcript_language: "en"
---

# Shop GUI Tutorial with AI Polish

From [[@lihfolk Profile]] · [Watch on TikTok](https://www.tiktok.com/@lihfolk/video/7690631802628705550) · 2026-09-28 · 14:57

**Stats (as reported by TikTok):** 213,000 views · 16,000 likes · 121 comments · 2,268 shares · 12,170 saves

![[lihfolk-7690631802628705550-cover.jpg|240]]

## Summary

15-minute GUI tutorial: build a shop frame by hand in Studio (header, strokes, inner glow, rainbow gradient, bundle tile with spinning light rays and a 350 Robux price button), then screenshot it and have Astra/ChatGPT turn it into a scrollable, animated shop. The AI messed up positions and strokes, so you still need to know how to fix UI yourself.

## Key points

- Inner glow trick: add a second UIStroke in white at about half the black stroke's thickness, then raise its transparency.
- Corners: rounder on the outer frame, less round on inner elements (he used 10, then 7). Outer UIStroke about 3-3.5 thick, black, on the frame (not the corner).
- Add a UI shadow so elements pop.
- Toolbox "stud" texture + rainbow UIGradient, animated by rotating/offsetting the gradient (90° to go left).
- Bundle tile: ImageButton → ImageLabel for the Robux icon → TextLabel price, plus a "light rays" image (copy its asset ID) spinning behind the items.
- Transparent PNGs still import as full rectangles, so a shadow/stroke wraps the whole box. Bake black strokes into PNGs **before** importing.
- Use ImageLabel ScaleType Fit (not Crop) for items inside tiles.
- AI pass prompt: "I made the shop GUI but it is unfinished. Turn this into a scrollable shop, fix up what is left undone, make engaging animations... don't move any elements... add UI constraints." It took about 2 minutes.

## Steps for a Roblox dev

1. Lay out the shop by hand: frame → header → large bundle tile → small tiles.
2. Style it: UICorner, black UIStroke, white inner-glow UIStroke, UIGradient, UIShadow.
3. Bake strokes into icon PNGs before upload.
4. Screenshot it and ask the AI to add scrolling, animations and UI constraints *without moving positioned elements*.
5. Check the AI's changes in the Explorer, and fix cropping, strokes and positions yourself.
6. Use screenshots of a game you like as a *style* reference only.

## Caption

DISCORD IN BIO / AI 3D GENERATION TUTORIAL NEXT!  #roblox#ai #robloxai #robloxdev #robloxgame #robloxgames

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` Alright fellas, welcome bad day.
- `[0:01]` We're gonna be doing a very quick and simple GUI video.
- `[1:34]` We're gonna be doing a very quick and simple GUI video.
- `[2:04]` We're in the middle and then I'll just show y'all what I do, I just do a little text label
- `[3:04]` and then I'll-
- `[3:08]` I'll just show y'all what I do y'all what I do
- `[3:38]` We want this to be pretty big obviously since it is our shot.
- `[3:41]` We're not big enough to the point where it's taken
- `[3:43]` up the whole screen, so let's do like that should be I'm gonna add a
- `[3:57]` And there you go and then what you can do, and then what you can do what a lot of people do is they'll put another stroke with control
- `[4:03]` Make this white, put the, put the adder and then let's actually change the color of this just so we can see
- `[4:09]` You can change the thickness down, this to be pretty low so like I would say half of what your black stroke, is and then turn the transparent
- `[4:18]` bit like that and it's gonna kind of a create like a inside glow
- `[4:22]` So that is sort of how we do our inner glow and then as far as like gradients go, if you guys know how gradients work
- `[4:27]` So that is sort of how we do our inner glow and
- `[4:57]` Actually for most of the shop, especially because I just, I don't know, I would actually use a different shop icon
- `[5:57]` We'll actually do 10 for this, we want the corner to bes a little less� less rounded on the inner elements
- `[6:04]` Actually we'll do 7 instead, because I, I don I don't want it to be too crazy
- `[6:08]` Put another U.I. stroke on there, let's go thickness, we'll do 3 to 4 so do like 3, 5.5
- `[6:13]` Outer, black make sure this is on the frame and not the corner
- `[6:17]` And then once you do that, it should be good
- `[6:19]` Again, you can also add a U.I. shadow, just helps everything pop a little bit more
- `[6:23]` So it keeps generating me this we want the right thing to be generated here so I'm just going to say rounded no icon just the simple header normal shape to fit frame.
- `[6:36]` And then I'm going to show you guys a little bit of sauce so if we go in here to the toolbox wherever that is we come in here and we type stud and then we clear
- `[7:37]` And boom, so rainbow now we can do you
- `[7:42]` To animate this we're going to flow
- `[7:45]` If you don't like that, but you know any of your keyboard
- `[7:48]` You have to have the wave of the same exact thing
- `[7:52]` Now, obviously this depends on on your
- `[7:57]` You want it to
- `[8:01]` To 90 degrees if you want to go left
- `[8:21]` But that's I mean yeah that's basically how you do it
- `[9:24]` We're going to then activate this image
- `[9:27]` Over it is here we're going tim
- `[9:29]` To put it inside of the header
- `[9:30]` So it stands on top of it
- `[9:32]` And then we're going to put this logo here in the top left corner like so
- `[9:36]` We're going to add a text label but this to
- `[9:39]` Transparency text color white
- `[9:42]` Scale it stroke it size it
- `[9:44]` Kiss it there you go so now leteremiah
- `[9:45]` So now let's work on the main
- `[9:46]` Tile we're first going to start with a image button
- `[10:07]` Let's, let's go here and then we're going to add another image label
- `[10:32]` Put that in there background transparency
- `[10:35]` And then hold shift and scale this down
- `[10:38]` And as you can see now the robux sits very beautifully inside of the button
- `[10:41]` I'm going to add a text label and we're going to put the price
- `[10:43]` We're just going to set this to say 350 robux
- `[10:46]` Same text as before for local one scaled white color background
- `[10:51]` U.S. stroke three to four size this up
- `[10:54]` And put it sort of towards the right
- `[10:56]` I'm going to move this a little bit as well
- `[10:59]` Let me fix this and the next thing we're going to look for is light rays
- `[11:02]` So go in here type in light rays copy asset ID
- `[11:05]` Then we're going to put this into the main tile now
- `[11:08]` So go to image label put that little zone in there
- `[11:12]` Size it up and boom now we have some spinning rays
- `[11:15]` Now since this is a bundle we're going to have to put a few different items in here
- `[11:18]` Right but I'm just going to show you all for now two items
- `[11:21]` We're going to add an image label put that in there
- `[11:23]` Of course y'all know the deal right now
- `[11:25]` Now we have our spinning rays behind this little logo here
- `[11:28]` Unfortunate thing is that when you import logos like this
- `[11:31]` Like these logos that seem to have a transparent background
- `[11:34]` Roblox is still going to import it just as the overall image dimensions
- `[11:38]` Right so it's going to if you try to put a shadow on it
- `[11:42]` It's just going to put a shadow around the entire box unfortunately
- `[11:45]` So in my recommendation like if you want to stroke
- `[11:48]` Or put a shadow behind any like PNG icon I would do it beforehand
- `[11:52]` Like so before you're actually importing the image into Roblox
- `[11:55]` So this is already black stroked on like most of the things that I need it black stroked on
- `[11:59]` So that is going to work
- `[12:01]` So I'm just going to paste this now I'm going to add in my second item
- `[12:04]` It's actually going to be the first item so we're going to put in the sword right here
- `[12:07]` Put this to crop this should not be on straight
- `[12:10]` It's actually going to have to go on fit because we can't do crop here
- `[12:13]` And then we're just going to size it around the rays
- `[12:16]` But okay this is our shop it looks pretty good you know what I mean
- `[12:18]` We have all the basic elements down that we actually want
- `[12:21]` So funnily enough our work is actually almost done
- `[12:23]` All we really have to do is go into chat to VT
- `[12:26]` We can go into codecs here select your game and then just say
- `[12:29]` I made the shop GUI
- `[12:31]` I'm going to take a screenshot of the shop GUI and then paste it in
- `[12:34]` But it is unfinished
- `[12:36]` So this is what I said I made the shop GUI but it is unfinished
- `[12:39]` Turn this into a scrollable shop fix up what is left undone
- `[12:42]` And make engaging animations for every icon slash element that could use it
- `[12:45]` All position work is done so don't move any elements from where they are now
- `[12:48]` Except inside the existing bundle tile
- `[12:50]` Build this out and make this 10 times cooler or 1000 times cooler
- `[12:53]` I actually forgot to say add UI constraints
- `[12:56]` There you go this is Astra Medium so this is like very basic though
- `[12:59]` You can do this with any AI because all this is really doing is like very simple animations
- `[13:03]` This doesn't actually take that long so this process will probably only take about 2 minutes
- `[13:07]` Now it asks me do you have Roblox IDs for the names of the items in the shop
- `[13:11]` I'm just going to say no use placeholders for now
- `[13:14]` Alright so it is done so we'll notice that it did make it a rolling GUI
- `[13:17]` So now we can scroll and added some different elements for us
- `[13:20]` Some different viable buttons that we can click from
- `[13:23]` But you'll notice how it did change a lot right
- `[13:25]` It kind of made this fit very weird into the frame
- `[13:29]` So now the stroke isn't fully visible changed the positioning of the images
- `[13:33]` Changed the text added some text removed the strokes off of these buttons
- `[13:37]` So that's why I kind of say that AI will struggle a little bit with UI
- `[13:40]` And that's why it's kind of on you to really figure this out
- `[13:44]` And make everything perfect
- `[13:46]` Alright boys I'm a little bit of a tired I ended up talking through my headset mic
- `[13:51]` For the rest of the fucking video not knowing that my main mic was on
- `[13:54]` And not my headset mic so you can barely hear me
- `[13:56]` I'm just going to narrate this process for you all
- `[13:58]` But basically I just went into the AI and added a few more changes
- `[14:01]` Added like two or three more prompts to sort of fix it up a little bit
- `[14:04]` I understood that this is not really a game I'm making
- `[14:06]` So I wasn't going to put a crazy amount of effort into the GUI
- `[14:09]` But I wanted to fix it up a little bit for you guys just to show you that AI
- `[14:11]` Can kind of do most of the work for you
- `[14:13]` I just want to emphasize how much you know yes AI can do it
- `[14:16]` But it is on you to sort of learn how to edit it
- `[14:19]` You know what I mean because there are going to be times where
- `[14:21]` AI is not going to be able to do things the precise way you're going to want to do it
- `[14:25]` For say for example positioning
- `[14:27]` You saw with the header that I had to really like just the cropping of the header
- `[14:30]` AI does not do that flawlessly
- `[14:32]` So it's important that you are able to manipulate these elements by yourself
- `[14:35]` And you are able to at least understand what is happening when AI makes changes
- `[14:39]` And how the explorer works
- `[14:41]` I just wanted to break down that process for you guys a little bit
- `[14:44]` For future reference always use image references
- `[14:47]` If you want literally just go to a game take a screenshot of their GUI
- `[14:50]` And you can tell it to replicate it similar to that
- `[14:52]` I appreciate you guys watching I apologize for the length of the video
- `[14:55]` Love y'all take care

## Keyframes

**0:56**

![[lihfolk-7690631802628705550-frame_01_056s.jpg]]

**2:48**

![[lihfolk-7690631802628705550-frame_02_168s.jpg]]

**4:40**

![[lihfolk-7690631802628705550-frame_03_280s.jpg]]

**6:32**

![[lihfolk-7690631802628705550-frame_04_392s.jpg]]

**8:24**

![[lihfolk-7690631802628705550-frame_05_504s.jpg]]

**10:16**

![[lihfolk-7690631802628705550-frame_06_616s.jpg]]

**12:08**

![[lihfolk-7690631802628705550-frame_07_728s.jpg]]

**14:00**

![[lihfolk-7690631802628705550-frame_08_840s.jpg]]

## Related

- Profile: [[@lihfolk Profile]]
- [[TikTok - lihfolk - Claude Opus Roblox Studio Cheat Sheet]]
- [[TikTok - lihfolk - Roll A Blade Postmortem (Funnels and Tutorial)]]

**In the vault:**

- Skill - UI and GUI
- Art - UI and GUI Design
- d_ui_modifiers_corner_stroke_gradient
- d_uishadow_properties
- a_stud_ui_kit_themes
- a_glossy_outline_icons
- Guide - Tweening UI
- Guide - Game Passes and Developer Products Shop
