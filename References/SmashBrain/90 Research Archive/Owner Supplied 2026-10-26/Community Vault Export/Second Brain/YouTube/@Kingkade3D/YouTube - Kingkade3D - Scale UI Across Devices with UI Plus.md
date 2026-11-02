> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Scale UI Across Devices with UI Plus"
tags: [source/youtube, lesson/video, type/technique, guide, topic-ui-gui, topic-studio-workflow]
creator: "@Kingkade3D"
platform: youtube
url: https://www.youtube.com/watch?v=1B46XsUvi2E
video_id: "1B46XsUvi2E"
original_title: "How To Scale UI Across Devices In Roblox Studio"
date: 2026-06-20
duration: "4:36"
views: 32698
likes: 1006
comments: 114
chapters: 0
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Scale UI Across Devices with UI Plus

From [[@Kingkade3D Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=1B46XsUvi2E) · 2026-06-20 · 4:36 · 32,698 views · 1,006 likes

> Reviewed 2026-10-24: recent (under 12 months old) and still accurate for current Studio, apart from the caveats below.

## Summary

A 4-minute fix for UI that breaks on phones. Check it in the Device Emulator, then use the free **UI Plus** plugin to add aspect-ratio constraints and convert Offset → Scale for a whole window and its children in two clicks, instead of doing it object by object. Pair it with the Kekuzav masterclass's rules on when constraints help and when they hurt.

## Key steps and settings

1. **See the problem:** Test → **Device Emulator** → pick a phone (e.g. iPhone 14). Offset-sized UI overflows or shrinks.
2. **Install:** Toolbox → Plugins → search "UI Plus" (free; a paid look-alike sits next to it).
3. **Convert:** select the window (the container frame), Mode = **With children** (or *Selected only* for one object) → **Toggle aspect ratio constraint** → **Offset to scale**.
4. **Recheck** a few devices in the emulator (one phone plus PC is usually enough) and Play-test with the touch joystick.
5. **If it already has constraints**, use *Remove all constraints* first, then re-run the two steps.
6. UI Plus also has alignment, padding, grid and list helpers.

## Caveats and checks

- Adding UIAspectRatioConstraint to every child is exactly what the Kekuzav masterclass warns against: use constraints on windows and elements that must keep their shape, and never on a full-screen holder.
- UI Plus is a third-party plugin; check its permissions before installing.

## Keyframes

![[kingkade3d-1B46XsUvi2E-01_00034s.jpg|360]]
[0:34](https://www.youtube.com/watch?v=1B46XsUvi2E&t=34s)

![[kingkade3d-1B46XsUvi2E-02_00103s.jpg|360]]
[1:43](https://www.youtube.com/watch?v=1B46XsUvi2E&t=103s)

![[kingkade3d-1B46XsUvi2E-03_00172s.jpg|360]]
[2:52](https://www.youtube.com/watch?v=1B46XsUvi2E&t=172s)

![[kingkade3d-1B46XsUvi2E-04_00241s.jpg|360]]
[4:01](https://www.youtube.com/watch?v=1B46XsUvi2E&t=241s)

## Timestamps

_No creator chapters; the transcript below is split into ~1-minute blocks:_ [0:00](https://www.youtube.com/watch?v=1B46XsUvi2E&t=0s) · [1:00](https://www.youtube.com/watch?v=1B46XsUvi2E&t=60s) · [2:02](https://www.youtube.com/watch?v=1B46XsUvi2E&t=122s) · [3:03](https://www.youtube.com/watch?v=1B46XsUvi2E&t=183s) · [4:04](https://www.youtube.com/watch?v=1B46XsUvi2E&t=244s)

## Related

- Channel: [[@Kingkade3D Profile]]
- [[YouTube - Kingkade3D - Roblox UI Beginners Guide]]
- [[YouTube - Kingkade3D - Clean Stud GUI in Studio]]
- [[YouTube - Kingkade3D - Top 10 Building Plugins]]
- [[YouTube - Kingkade3D - Make a Working Tool]]

**In the vault:**

- Device Emulator
- UDim2 Scale vs Offset
- UIAspectRatioConstraint
- GuiInset and Safe Areas
- TikTok - dminer_rbx - Fix Mobile UI with AutoScale Lite
- [[YouTube - Kekuzav - Roblox UI Importing Masterclass]]
- Skill - UI and GUI

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "screen UI" = ScreenGui, "start UI" = StarterGui, "Fedorka" = Fredoka). Third-party names and links are removed; sales and membership plugs are kept only as spoken._
>
> **[0:00](https://www.youtube.com/watch?v=1B46XsUvi2E&t=0s)**
>
> I'm going to be showing you all how to scale your UI across devices in Roblox Studio. Let's jump right into this. So, in one of my previous videos, I showed you all how to make this UI right here, which is just a super simple shop UI, which you can use to make all these different UIs right here. But, there's one main problem, which is if we switch over to a different device, it just doesn't scale. So, for an example, this is what it would look like on an iPhone 14, and as we see, it's completely unusable. Also, if you want to test it for yourself, go up here to test, click on device emulator, and then if you click on this button right here, it has all these different devices that you can choose from. I would just recommend clicking on any phone, like an iPhone 14, and then you can see if it scales or not, and obviously, it does not. And how we're going to fix this is we're going to go back over to our PC view, and you want to get this plugin right here. So, open up your toolbox, click on the three bars, scroll all the way down to plugins, and then search up UI plus. So, just like this, click enter, and then it's the first one to pop up, and also, it's completely free. I have this other
>
> **[1:00](https://www.youtube.com/watch?v=1B46XsUvi2E&t=60s)**
>
> one next to it. I think it works similar, but it's $5, while this one is free. So, go ahead and install it, or if you want to, you can get on the Roblox store, but it's pretty much just UI plus by [plugin author], and it should be the first one to pop up. Then, we're back over here. Once we have installed, it should pop up in your plugins up here, and now we just got to open it. So, this is what it will look like. You can dock it into one of the panels if you want to, but I'm just going to leave it like this. And now, once we have it open, click on your UI, so we'll just click on this one right here, and you don't have to click on your individual UI. Previously, we would have to use these two right here, where we would have to add a constraint, and then open up the conversion, and then click on these, and we would have to do that for each individual button and everything in our UI. But, the good thing about this is that I can scale it all at once. So, just click on the group, like this one right here, and then make sure the mode is set with children, and this will scale it all. If you only want to scale one thing, you can do selected only. So, then if I click this frame right here, it will only scale the frame, and it won't scale any of these buttons within it. But, of course, we want to do with children, and
>
> **[2:02](https://www.youtube.com/watch?v=1B46XsUvi2E&t=122s)**
>
> then click toggle aspect ratio constraint, and then click offset to scale. So, let's click that, and now if you go up here, and we click on the device emulator, as we can see, it scales it perfectly, and there's pretty much nothing else we need to do. Now, if you want to, we can click on many different devices. So, we can click on like an iPhone 16 or whatever. We don't really need to click on each individual one. It doesn't really matter that much because if it works on one, it's most likely going to work on the others. So, let's go back over to our iPhone 16, and as we can see, this is what it looks like. The resolution is a little bit worse, but that's just because it's mobile. And if you really wanted to, you could click test, and it will actually jump you into the game, and you can actually move around using this joystick, which is pretty fun. And then, of course, we can jump, and this is what it would look like. I'm pretty sure on an actual phone, the resolution would be much better, and I'm not sure why the resolution of the text looks like that, but it should look better. But, as we can see, it scales perfectly. So, let's hop out of the device emulator, and that's all we need to do for that. And now we can close it. I think all these ones right here that I made previously,
>
> **[3:03](https://www.youtube.com/watch?v=1B46XsUvi2E&t=183s)**
>
> I believe they do already scale. So, let me hop over to the device emulator, and they do scale, but they don't scale as good. And that's because whenever I scaled all of these, I didn't know about this UI plus, and instead, I had to add a constraint and then a unit conversion, and I had to do that for every single thing. So, I would have to open up a frame, scale the frame, scale the image, and then do that for all the text and every single button, and it was terrible. But, now we can do it all in one click. So, let me actually test on these. I'm not sure if it's going to work because I already have a constraint, but let's click remove all contributes. Let's click toggle aspect ratio constraint, click offset scale, and now let's click test device emulator, and look at that, it scales it all perfectly. And if it doesn't scale properly, you could always change your UI, or you could open up UI plus, and there's all these other things you can do. Like there's alignments, stickers, padding tools, UI grid tools. And you can also switch over to UI list. So this will basically make it easier to make scrolling frames. And there's basically a whole bunch of stuff that you can use
>
> **[4:04](https://www.youtube.com/watch?v=1B46XsUvi2E&t=244s)**
>
> to improve your UI. Which if you all want me to, I'll make a whole video on how to use all the things in here because this basically makes it so much easier to use your UI. But of course the main benefit is the UI scaling because not even joking for this UI right here, I literally spent like over an hour scaling each individual thing when this existed and I could just scale it all in literally like two clicks. But anyway, that's how you scale your UI across devices in Roblox Studio. If this video helped you out, please make sure to smash that subscribe button and I'll see you all in the next video.
