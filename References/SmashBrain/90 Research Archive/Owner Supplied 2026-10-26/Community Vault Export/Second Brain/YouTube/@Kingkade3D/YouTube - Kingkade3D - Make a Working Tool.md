> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Make a Working Tool"
tags: [source/youtube, lesson/video, type/technique, guide, topic-building-parts, topic-studio-workflow]
creator: "@Kingkade3D"
platform: youtube
url: https://www.youtube.com/watch?v=h57R7O1QvU0
video_id: "h57R7O1QvU0"
original_title: "How To Make Tools In Roblox Studio"
date: 2026-06-04
duration: "5:24"
views: 11760
likes: 317
comments: 21
chapters: 5
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Make a Working Tool

From [[@Kingkade3D Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=h57R7O1QvU0) · 2026-06-04 · 5:24 · 11,760 views · 317 likes

> Reviewed 2026-10-24: recent (under 12 months old) and still accurate for current Studio, apart from the caveats below.

## Summary

Builds a pickaxe Tool from parts: a transparent Handle part, WeldConstraints from the Handle to every other part, everything unanchored, CanCollide off, grip fixed with the Tool Grip Editor plugin, and the tool placed in StarterPack so players spawn with it. Scripting the swing and damage is left for later.

## Key steps and settings

1. Workspace → + **Tool** (name it, e.g. Pickaxe). Build the model from parts.
2. Add a part named exactly **Handle** where the hand grips it; make it Transparency 1. A Tool with RequiresHandle needs it.
3. Put all parts inside the Tool. On the Handle, add one **WeldConstraint** per other part: Part0 = Handle, Part1 = that part. Tip: set Part0 once, then Ctrl+D the weld and only change Part1.
4. **Unanchor every part**; anchored parts freeze the tool in place.
5. **Grip:** use the Tool Grip Editor plugin → Edit Grip, rotate ~90° and nudge until the hand holds it correctly (this edits Tool.Grip).
6. Select all parts → **CanCollide off**, so the tool doesn't push the character up or block movement.
7. Move the Tool into **StarterPack** to spawn with it (or leave it in Workspace to be picked up).

## Caveats and checks

- Consider Massless on big tool parts so they don't drag the character's physics.
- The swing animation and damage/mining logic need scripts; see the tools/hitboxes guide.

## Keyframes

![[kingkade3d-h57R7O1QvU0-02_00071s_welding-tool-components.jpg|360]]
[1:11](https://www.youtube.com/watch?v=h57R7O1QvU0&t=71s)

![[kingkade3d-h57R7O1QvU0-03_00112s_adjusting-the-grip.jpg|360]]
[1:52](https://www.youtube.com/watch?v=h57R7O1QvU0&t=112s)

![[kingkade3d-h57R7O1QvU0-04_00161s_refining-the-pickaxe-model.jpg|360]]
[2:41](https://www.youtube.com/watch?v=h57R7O1QvU0&t=161s)

![[kingkade3d-h57R7O1QvU0-05_00252s_scripting-and-finalizing.jpg|360]]
[4:12](https://www.youtube.com/watch?v=h57R7O1QvU0&t=252s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=h57R7O1QvU0&t=0s) Creating the tool parts
- [1:03](https://www.youtube.com/watch?v=h57R7O1QvU0&t=63s) Welding tool components
- [1:44](https://www.youtube.com/watch?v=h57R7O1QvU0&t=104s) Adjusting the grip
- [2:33](https://www.youtube.com/watch?v=h57R7O1QvU0&t=153s) Refining the pickaxe model
- [4:04](https://www.youtube.com/watch?v=h57R7O1QvU0&t=244s) Scripting and finalizing

## Related

- Channel: [[@Kingkade3D Profile]]
- [[YouTube - Kingkade3D - Stud Textures with MaterialVariants]]
- [[YouTube - Kingkade3D - Top 10 Building Plugins]]
- [[YouTube - Kingkade3D - Scale UI Across Devices with UI Plus]]

**In the vault:**

- TikTok - flayodev - Make a Tool and Edit Its Grip
- Guide - Tools and Combat Hitboxes
- TikTok - whyitsjohnny - Build Better - Collisions, Align Tool and Welds
- TikTok - dminer_rbx - Give a Tool from a ProximityPrompt

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "screen UI" = ScreenGui, "start UI" = StarterGui, "Fedorka" = Fredoka). Third-party names and links are removed; sales and membership plugs are kept only as spoken._
>
> **[0:00](https://www.youtube.com/watch?v=h57R7O1QvU0&t=0s) Creating the tool parts**
>
> This is how to make a working tool inside Roblox Studio. So, first off, we need to go over to our workspace and click the plus icon and then search for a tool. So, we want to add in a tool just like this and rename it whatever you want. I'll just name it pickaxe for now. And now once you have that, you just want to add in a part. And before we actually make the tool, let's just quickly make a simple pickaxe. So, it's not going to be anything too crazy. Like, boom, that will be our pickaxe right there. So, we have those two parts, but we actually need to make another part. So, we're going to take this, duplicate it, move it down, and this is where the player is going to grab it. So, we're actually going to go in and we're going to rename this handle just like that. And this is the most important part of the tool. You need a handle, otherwise it's just not going to work. Anyway, for this handle, we're actually going to make it transparent because I don't really want the players to see this part. And now once we have all of these, we're going to move them inside the pickaxe, but we're not done just yet. Because if you click test and if you look at it, as we can see, it just all falls apart. If you go up to it, we can actually pick it up and we have it in our hand. And it appears when we pull it out, disappears when we put it away. But to fix this, we're going to
>
> **[1:03](https://www.youtube.com/watch?v=h57R7O1QvU0&t=63s) Welding tool components**
>
> add welds. So, go over to the handle, click the plus icon, and search weld constraints. And now we're going to add two of these just as there's two other parts. So, for this, click on the first one, click part zero, click on the handle, and then for part one, click on one of the parts. And then same for the other one, part zero, handle, part one, one of the other parts. And now if you click test here, it should all stick together. So, let's go over it, let's pick it up, and boom. Now, here's our pickaxe and it kind of just looks like a T right now, but also the orientation is kind of messed up because we don't want to carry it like that. Which there's different ways you can actually change this, such as by changing the grip orientation right here, but that's a bit complicated. So, I recommend getting the
>
> **[1:44](https://www.youtube.com/watch?v=h57R7O1QvU0&t=104s) Adjusting the grip**
>
> tool grip editor plugin. This is just a tool plugin that I use and I usually always have it open on the side in my videos. But basically, we just click on our tool, click edit grip, and it will show us what the grip looks like over here, which I don't know why it's so zoomed in right now. But basically, this is what the grip will look like whenever the player is holding it. So currently, it looks like a T. And with this open, it will allow us to adjust the grip over here. So as you can see, we move back, we move forward. But the main thing we need to do is rotate it. So let's rotate it 90° and if we look at it on the left now, as we can see, the player is holding it properly. Let's just actually move the grip back a little bit and there we go, I think that should be perfect. Now we can just click off of that. We can close our editor. And now when we click test, we can pick up our tool right here and as we can see, we're holding it properly. But there's still a few things we can do to make this even better. But before we do that, let me
>
> **[2:33](https://www.youtube.com/watch?v=h57R7O1QvU0&t=153s) Refining the pickaxe model**
>
> make an actual pickaxe. And there we go, there's our super simple pickaxe. Now we just have to do the same thing. So we're going to add in a tool, we're going to duplicate this bottom part and we're going to scale it down and we're just going to rename this handle, which if you want to, you could just rename this part right here handle and then just position the grip. I find this other way much easier. But anyway, let's grab all of this, move it inside of our pickaxe tool and now we have 1 2 3 4 5 6 other parts. So we're going to go over here, we're going to add in weld constraints. And to speed this up, we're going to click part zero, click on handle and now we're going to click on our weld constraint and we're just going to duplicate it five other times. So this makes it so we don't have to click on the handle every time and instead, we can just go down the list just like this. And there we go, that's the last one. Now let's go back over to plugins, open up the tool grip editor. Let's click on it and let's check the handle. And wait, this actually might already be perfect. Feel us edit it just a little bit and I completely forgot he actually shows the player's hand over here. We just couldn't see it last time because it was like inside of a spawn. But we basically just move this, which I think right there should be good. I don't want it like directly in the middle, but kind of close. And let's move it up just a tad bit and yeah, that should be perfect. Now let's test it out just to make sure everything is working properly. So let's pick pick up and oh, I think we actually anchored the parts. And that's another thing you don't want to do. Make sure that the parts are unanchored, otherwise that will happen. But with There we go. Let's go over, pick it up, and boom, there's our pickaxe. And now we can use this for whatever we want. But that's pretty much
>
> **[4:04](https://www.youtube.com/watch?v=h57R7O1QvU0&t=244s) Scripting and finalizing**
>
> how to make a working tool in Roblox Studio, which of course it doesn't really do what it's supposed to just yet. Like it currently doesn't swing or anything. And that's mainly because whatever it does highly depends on your game. Like there's no one singular script that does everything, such as if you're making a mining game, you have to script it so that it mines rocks. Or if you're making a fighting game, you have to script it so that it does damage to other players. Also, another important thing for tools is the animation. So this is a swinging animation for a pickaxe. But that's a bit more complicated, so I'll make a whole 'nother video on how to make different animations for your pickaxes. So stay tuned for that. Also, one last thing I forgot to mention, which I just noticed, is you want to change this so Can Collide is off. Such as whenever we run, as we can see, it kind of makes our character go upwards whenever we follow the pickaxe. So what you want to do is select all your pieces, scroll down, and just turn Can Collide off. And that'll make it so players can't like stand on top of your pickaxe. Well, I mean, if we click play now, it just goes straight through the map, but we can actually just put it in our inventory. So to spawn with it, just grab your pickaxe and put it inside Starter Pack. And now whenever we play the game, the player will just spawn with it just like that. And as we can see, our pickaxe no longer collides with anything. But yeah, that's pretty much how to make a tool inside Roblox Studio, though. If this video helped you out, please make sure to smash that subscribe button, and I'll see you all in the next video.
