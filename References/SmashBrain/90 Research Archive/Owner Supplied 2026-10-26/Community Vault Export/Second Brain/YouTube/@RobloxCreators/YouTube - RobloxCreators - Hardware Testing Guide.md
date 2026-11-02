> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Hardware Testing Guide"
tags: [source/youtube, type/qa, lesson/video, guide, topic-optimization, topic-ui-gui, topic-bug-fixing]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=m6zSJpk6neU
video_id: "m6zSJpk6neU"
original_title: "Hardware Testing Guide"
date: 2026-06-16
duration: "13:19"
duration_seconds: 799
views: 23473
likes: 413
comments: 41
chapters: 11
quality: keep
quality_score: 18.4
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# Hardware Testing Guide

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=m6zSJpk6neU) · 2026-06-16 · 13:19 · 23,473 views · 413 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-m6zSJpk6neU-03_00107s_popular-devices-and-real-world-examples.jpg|480]]

## Summary

Andrew and Han from Roblox explain why and how to **test on real devices**. Studio's Device Emulator checks layout and controls, but it doesn't simulate performance and inflates memory.

Roughly 65% of a typical game's players are on Android, and about 60% of those have **2-4 GB RAM**. Then come iOS, Windows and the rest. The low-end Android phone is the device to own.

They play the heavy game *Beyond the Dark* on:
- a Galaxy S8 (10-20 FPS);
- an iPhone 13 mini, rendering at about a quarter of its resolution;
- an iPad;
- a ROG Ally;
- a MacBook (locked at 60 FPS).

Along the way they show the stats overlay, MicroProfiler dumps and comparisons, display vs draw size, auto-quality swings, thermal throttling, UX checks and device quirks. The main message: test continuously, not at the end.

## Key steps

1. Get a **low-end (2-4 GB) Android** test device first, then test on it throughout development (build, test, repeat).
2. Watch the performance overlay. On desktop, **Ctrl+Shift+F2** adds draw calls. Persistent dips in one place, action or view direction mean something to investigate.
3. Think in **frame time** (ms), not just FPS: 1000 / frame time = FPS, and 16.67 ms is 60 FPS. In the MicroProfiler, look for tall bars (spikes).
4. Capture **MicroProfiler dumps** (desktop: Ctrl/⌘+F6, then the Dump menu). Keep them in folders named by scene, and drag an old dump onto a new one to get a diff flame graph after a change.
5. In the dump's Info menu, compare **display size** vs **draw size**. Roblox lowers internal resolution when struggling.
6. For apples-to-apples comparisons, set a **manual graphics quality**. Automatic quality swings lighting, shadows, draw distance, textures and particles.
7. Play at least 5-10 minutes for **thermals**. Fanless devices can throttle up to ~40% (the S8 went from 16 to 14 FPS in 5 minutes).
8. UX on mobile:
   - Sessions average 10-15 minutes, so check the game is comfortable that long.
   - Check reach, button placement and readability.
   - Test on slow Wi-Fi or cellular, and make server or DataStore failures graceful with painless rejoin.
9. Watch for device quirks:
   - notches, Dynamic Island and rounded corners;
   - edge-swipe system menus;
   - curved screen edges (keep a safe margin);
   - the handheld right stick acting as a mouse;
   - the 60 FPS cap on 120 Hz screens;
   - windowed mode flattering performance.

## Code and settings

| Tool | Shortcut / where |
|---|---|
| Stats overlay with draw calls | Ctrl+Shift+F2 (desktop) |
| MicroProfiler | Ctrl+F6 / ⌘+F6 (Studio, desktop client); Ctrl+Alt+F6 to capture on device per the hardware-testing doc |
| Dumps | MicroProfiler **Dump** menu → HTML in the Roblox logs folder |
| Server dump | Developer Console (Ctrl+F9) → MicroProfiler |

## API check (Creator Docs, 2026-10-24)

- The MicroProfiler docs confirm Ctrl/⌘+F6, the Dump menu (HTML in the logs folder) and server dumps from the Developer Console.
- "Test on hardware" (performance-optimization/test-on-hardware) is a matching docs page.

## Chapters

- [0:00](https://www.youtube.com/watch?v=m6zSJpk6neU&t=0s) Introduction
- [0:42](https://www.youtube.com/watch?v=m6zSJpk6neU&t=42s) Why test on hardware?
- [1:39](https://www.youtube.com/watch?v=m6zSJpk6neU&t=99s) Popular devices and real world examples
- [2:40](https://www.youtube.com/watch?v=m6zSJpk6neU&t=160s) Performance testing
- [3:38](https://www.youtube.com/watch?v=m6zSJpk6neU&t=218s) The MicroProfiler!
- [5:25](https://www.youtube.com/watch?v=m6zSJpk6neU&t=325s) Compare MP logs
- [5:54](https://www.youtube.com/watch?v=m6zSJpk6neU&t=354s) Display size vs Draw size
- [6:58](https://www.youtube.com/watch?v=m6zSJpk6neU&t=418s) Thermals
- [8:38](https://www.youtube.com/watch?v=m6zSJpk6neU&t=518s) User experience testing
- [10:35](https://www.youtube.com/watch?v=m6zSJpk6neU&t=635s) Device specific callouts
- [12:04](https://www.youtube.com/watch?v=m6zSJpk6neU&t=724s) Key takeaways

## Keyframes

![[robloxcreators-m6zSJpk6neU-03_00107s_popular-devices-and-real-world-examples.jpg|360]]
[1:47](https://www.youtube.com/watch?v=m6zSJpk6neU&t=107s)

![[robloxcreators-m6zSJpk6neU-04_00168s_performance-testing.jpg|360]]
[2:48](https://www.youtube.com/watch?v=m6zSJpk6neU&t=168s)

![[robloxcreators-m6zSJpk6neU-05_00226s_the-microprofiler.jpg|360]]
[3:46](https://www.youtube.com/watch?v=m6zSJpk6neU&t=226s)

![[robloxcreators-m6zSJpk6neU-07_00362s_display-size-vs-draw-size.jpg|360]]
[6:02](https://www.youtube.com/watch?v=m6zSJpk6neU&t=362s)

![[robloxcreators-m6zSJpk6neU-08_00426s_thermals.jpg|360]]
[7:06](https://www.youtube.com/watch?v=m6zSJpk6neU&t=426s)

![[robloxcreators-m6zSJpk6neU-10_00643s_device-specific-callouts.jpg|360]]
[10:43](https://www.youtube.com/watch?v=m6zSJpk6neU&t=643s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Performance
- Reference - Performance Checklist
- Bug Fixing and QA Playbook
- Guide - Mobile and Console Input
- Extras - Optimization
- TikTok - dminer_rbx - Fix Mobile UI with AutoScale Lite

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=m6zSJpk6neU&t=0s) Introduction**
>
> Hello. Hello. Hey, everyone. Hello. Wait, you're doing the intro? No, no, I'm sorry. You go for it. Hello. This video is about how and why to test Roblox games on a variety of devices, what to expect, and what to look for. Roblox runs on everything from phones to desktop computers, which means different screen sizes, resolutions, primary and secondary control schemes, thermal characteristics, power usage, performance levels, and more. Let's get into it. Hey, everyone. It's Andrew from Roblox. You just heard from my friend and colleague, Han. The two of us dug up a handful of test devices, and today we're going to look at all of them. Along the way, we'll cover how to think about device testing on Roblox in general. Here's the agenda.
>
> **[0:42](https://www.youtube.com/watch?v=m6zSJpk6neU&t=42s) Why test on hardware?**
>
> Why test on hardware? While Roblox has a ton of tools to test, monitor, and analyze performance, getting your hands on the actual devices, especially devices that mirror those of your target user base, is essential to understanding how your game actually plays. We're not just talking about FPS, memory usage, crash rates, but also user experience, input and controls, visuals, and even just figuring out if your game is enjoyable in a different form factor. The device emulator in Studio is great for checking user interface and controls, but it doesn't simulate performance and has dramatically inflated memory numbers. It is no substitute for testing on a real device. Absolutely. Device testing must be an ongoing process throughout development. If you wait to test on a real device until your game is feature complete, you'll almost assuredly have to redo work that you were happy with. The best path is to build and test, build and test, and build and test.
>
> Most Roblox players are on mobile, and
>
> **[1:39](https://www.youtube.com/watch?v=m6zSJpk6neU&t=99s) Popular devices and real world examples**
>
> in nearly all games and experiences, low end mobile devices are a huge chunk of the ecosystem. Let me pull some numbers from various real-world games. In both popular and growing games, the most prevalent devices are Android phones and tablets with between 2 and 4 GB of RAM. Here are a handful of examples from some games with over 1,000 concurrent players. These aren't exact figures and vary by game, but roughly speaking, 65% of a game's players might be on Android with 60% of those players having between 2 and 4 GBs of RAM. Then maybe 35% have between 4 and 8 GBs of RAM and 5% have more than 8 GBs. The remaining players are typically iOS, followed by Windows, and then other platforms. There are exceptions, of course, such as highly competitive games or games built specifically for VR or console, but these are useful generalizations. For today, we have the following array of devices: a low-end Android phone, mid-range iOS phone, high-end iOS tablet, Windows gaming handheld, and a
>
> **[2:40](https://www.youtube.com/watch?v=m6zSJpk6neU&t=160s) Performance testing**
>
> high-end macOS laptop. The first stop when testing performance is the overlay. On mobile devices, you can see that the overlay is quite limited, though. On Windows and macOS, seen here, we've got some additional detail, particularly control shift F2, which shows not just FPS, but draw calls. For more information on draw calls, see our performance optimization video. As some people are incredibly sensitive to drops in frame rate, whereas other people barely notice, so even the basic overlay is useful for finding problems in your experience. If you get persistent dips below your target frame rate in one area after performing a certain action or even just when looking in a particular direction, you should probably investigate further. But, of course, a frame rate dip only tells you that there might be a problem. It doesn't tell you where the problem is or what the problem could be. To investigate further, you need more granular information.
>
> You need to know each task that ran as a part of a frame
>
> **[3:38](https://www.youtube.com/watch?v=m6zSJpk6neU&t=218s) The MicroProfiler!**
>
> and how long it took to run. That's right. You need my favorite tool, the micro profiler. But first, using the micro profiler requires an understanding of the difference between frame rate and frame time. Frame time is how long it took a frame to render on screen, generally measured in milliseconds. Frame rate is the number of frames rendered on screen, generally measured in frames per second, FPS. Lower frame time means higher frame rate. Divide 1,000 milliseconds, 1 second, by frame time to get frame rate. The micro profiler deals entirely with frame time. In general, you want the bars to be a nice even height. Tall bars indicate frame time spikes, where you'll feel a hitch when you play. We're looking at Beyond the Dark here largely because it's challenging to run. In fact, the developers explicitly recommend against running it on mobile devices, and you can probably see why. This Samsung Galaxy S8 from 2017 is well, struggling.
>
> Frame rate tends to be between 10 and 20 FPS, which means frame times of around 50 to 100 milliseconds. When we check the micro profiler from a powerful laptop, it's night and day. It's basically locked at 60 FPS, which means frame times of 16.67 milliseconds. If I can interject quick Interject away, Andrew. To be clear, we're not dunking on this phone. It was state-of-the-art at time of release, and its screen still looks terrific to this day. We're playing a demanding game at maximum settings, and the phone is using less than 10 watts of power. 9 years later, it still feels very modern and very capable. Unlike mobile devices, you can run the micro profiler directly on Windows and Mac OS with control F6 or command F6. Rather than pausing and trying to navigate it here, though, consider using the dump menu and examining the HTML files at your leisure. Within these files, you can find device information in the info menu.
>
> But, we recommend organizing your micro profiler
>
> **[5:25](https://www.youtube.com/watch?v=m6zSJpk6neU&t=325s) Compare MP logs**
>
> dumps in folders and hanging on to them for a while. Maybe rename them to indicate the scene. And after you make an optimization or change something about your game, you can drag and drop the old file into the new one to compare the two. Wait, wait. Uh say more about that. Andrew, didn't you show me this? When you compare two files, you get a flame graph that shows the difference between CPU and memory usage between two scenes. So, it's easy to see if your change helped or hurt your frame times. Yeah. You had a whole video on this. I did, yes. Just making sure you watched it.
>
> **[5:54](https://www.youtube.com/watch?v=m6zSJpk6neU&t=354s) Display size vs Draw size**
>
> Despite the name, the miscellaneous section of the info menu has some very interesting information, specifically display size and draw size. Display size indicates the output resolution, which is usually the same as the device's screen resolution, but not always. And draw size indicates the resolution that Roblox is rendering at. In addition to graphics quality, Roblox automatically lowers its internal render resolution to improve performance. See here how the iPhone 13 Mini is rendering at 1218 by 562, which is a little more than a quarter its display resolution, indicating that it, too, is struggling to stay at a consistent frame rate. Most players use the automatic graphics quality setting, which scales graphics up and down quite drastically to try to maintain device performance. Lighting, shadows, draw distance, texture quality, and particles can all take a big hit during these swings.
>
> If you're trying to get an apples-to-apples as you make changes to your game, choose a specific manual quality level. Otherwise, you might make changes, test, and think the changes didn't improve performance when the reality is that your performance gains were obscured by
>
> **[6:58](https://www.youtube.com/watch?v=m6zSJpk6neU&t=418s) Thermals**
>
> the automatic improvements to graphics. Another important point to account for when testing is device thermals. Most devices that don't have fans, such as phones, tablets, slim laptops, are able to run at their highest performance levels for anywhere from 30 seconds to 30 minutes, but eventually they struggle to dissipate all that heat and they slow down. Sometimes by as much as 40%. A good example is the Galaxy S8, where our frame rate started around 16 and drops to about 14 after 5 minutes of play. It might not seem like much, but it's a drop of about 12%. Actively cooled devices like our Windows handheld can maintain their performance levels more consistently. Here's some quick footage on how this game looks and runs on a variety of devices. Hans said it earlier, but it's the most important point in this video. Testing must be an ongoing process throughout development, where you change something, test, encounter a problem, troubleshoot using the microprofiler, and repeat.
>
> Looking at the microprofiler dump for each device, the big takeaway for this experience is that it's super heavy, especially the lighting and shadows. It's not a competitive game and has a fairly slow pace, so we can get it into a playable state on the iPhone 13 mini if we use the automatic quality setting, but a lot of the ambience is lost. See here how it's just brighter and less atmospheric as quality drops.
>
> **[8:38](https://www.youtube.com/watch?v=m6zSJpk6neU&t=518s) User experience testing**
>
> If you were testing this game on a low-end device during development, you'd have to make some choices around what devices you wanted to support and at what level of fidelity. Besides performance, it's important to test how your game feels across multiple form factors. If the screen size makes it impossible to read anything, or if your controls are stuck behind your UI, or if your game's just really uncomfortable to play on mobile, none of your performance metrics really matter. As Andrew mentioned, the Studio's device emulator is a great tool to quickly check your screen size ratios of how your game might look, but emulation can tell you something's visible, and only physical testing can tell you if it's playable. It's easy enough to optimize for a mouse and keyboard when testing in Studio, so in this section we'll focus on things to look out for with your mobile devices. Think about the following.
>
> The average session time for some of the popular games we looked at is between 10 and 15 minutes, and this holds true across different genres and different player sizes. Can you comfortably play your game for more than 10 minutes at a time on a mobile device? Consider your button placement, where your UI elements are, how often you might need to reach across the screen. The standard mobile button UI often feels very natural to players. Does your experience introduce any UI elements or menus that deviate from that standard? What Andrew is getting at is that user experience is your priority. Besides inputs and menus, check if you can easily read your UI on different devices. The in-studio device emulator can help here, but nothing helps you understand the look and feel better than the real thing. There may also be some rare cases of your UI or text elements loading in at different times on slower devices, which could be difficult to catch on your development computer.
>
> You'll also want to test in real-world environments, so try testing on slow Wi-Fi or cellular data to get a sense of how the majority of players will be interacting with your experience. Make sure to verify that elements, even basic ones like movements, input controls, interaction with the world, look and feel the way they should. Check that any calls to the server or updates to data stores or network calls work. And if they don't work or delayed, think about ways they gracefully fail that
>
> **[10:35](https://www.youtube.com/watch?v=m6zSJpk6neU&t=635s) Device specific callouts**
>
> won't impact the player's experience. Since a majority of users are on lower-end devices, you'll also want to ensure that your rejoining logic is fairly painless for that user. Any other gems of advice, Andrew? We should also call out some quirks we found during testing on these devices that felt important to flag. Keep in mind that these and other unique situations can occur when you try to test on a wide range of devices. Oh, definitely. When I was testing on the iPhone, I noticed the notches and dynamic islands could obscure parts of the screen. Both the iPads and iPhones also had rounded corners, which might affect the elements that are close to the edges. The iPhone and the iPad have a lot of system menus that are accessible by swiping from various sides and corners. You should refrain from implementing buttons or interfaces that might accidentally trigger these system menus. Those are great points, Andrew.
>
> There are similar system menus on the Samsung as well. And what was interesting to note for this device is that the display extends all the way through the phone bezel. Any buttons or text near the left and right sides of the screen might be unreadable, distorted, or cut off. So, a good rule of thumb is to ensure that you include a safety margin away from the screen edges for any important elements. For the ROG Ally, I found that the right stick was sometimes treated as a mouse cursor when I had it set to auto, and that I would have to manually move into game pad control mode. [bell] It might be useful to have a mouse option on these handheld devices from time to time, but players would typically use the game pad for any extended sessions. Roblox also has a default FPS cap of 60,
>
> **[12:04](https://www.youtube.com/watch?v=m6zSJpk6neU&t=724s) Key takeaways**
>
> despite the device's 120 Hz display, and sometimes defaulted to windowed mode rather than full screen, which can artificially improve performance due to the lower resolution. Even though you should get to know the quirks of your testing devices, it's important to understand how that device fits into the wider Roblox ecosystem. You should use that information to inform your testing strategies. Let's run through our big takeaways. Prioritize getting a low-end, that's 2 to 4 GB of RAM, test device. It's the bread and butter of the Roblox user base. Leverage the microprofiler on your devices. Check out Andrew's many great videos on performance and microprofiler to really up your game on optimization. And keep in mind how performance differs between graphics quality, and how performance can degrade over a long play session. And finally, remember that testing isn't something you do last. It's an iterative process you should be thinking about throughout development.
>
> It'll just save you time and headaches to catch these things early. We know that's a lot to keep track of. Thank you so much for staying with us until the end. For more information on performance testing, the microprofiler, and more, check out all of the links in the description, as well as the documentation at create.roblox.com. Happy testing. If you have any testing tips or tricks, feel free to drop them in the comments. Thank you all so much for watching. See you next time. Bye.
