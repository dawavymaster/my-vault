> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Designing a Scalable Skill Tree System"
tags: [source/youtube, lesson/video]
original_title: "How I Designed a Scalable Skill Tree System | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=OqVe_p_0N9Y
date: 2026-01-04
duration: "18:01"
duration_seconds: 1081
video_id: "OqVe_p_0N9Y"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "a system-design breakdown of a 3D skill tree (custom drag camera, custom click detection with a mobile fix, server-validated purchase pipeline, ProfileStore saving)"
---

# Designing a Scalable Skill Tree System

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=OqVe_p_0N9Y) · 2026-01-04 · 18:01

![[stewiepfing-OqVe_p_0N9Y-01.jpg|320]]

## Summary

A design walkthrough of his Empire-inspired skill tree built from physical parts instead of UI. A custom camera-drag module (about 200 lines) pans and limits the camera in skill-tree mode. Buttons use a custom click-detector module with hover and other extra events, plus a fallback for mobile taps that weren't registering. On a click the client sends the node name in a packet to the server, which checks ownership, prerequisites and skill points before unlocking. Data is saved with ProfileStore (skill points and unlocked nodes). He also debugs a shine bug on the last node of each branch live.

## Key steps

1. Model each node as a part with attributes: name, cost, and prerequisite node names.
2. Enter skill-tree mode by switching `Camera.CameraType` to Scriptable and drive it with a drag module (mouse delta or touch pan, clamped to bounds).
3. Detect clicks with raycasts from `Camera:ViewportPointToRay` on input, which works for both mouse and touch, instead of relying only on ClickDetector.
4. Client sends only the node name. The server re-checks owned, prerequisites met and enough points, then deducts and saves.
5. Store unlocked nodes as a set in the ProfileStore profile, and replicate to the client to colour owned, available and locked nodes.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Camera.CameraType (Scriptable)`
- `Camera:ViewportPointToRay`
- `UserInputService.InputBegan / InputChanged`
- `WorldRoot:Raycast`
- `RemoteEvent:FireServer`
- `Instance:GetAttribute`
- `ProfileStore (community module)`

## Gotchas

- Never trust the client's claim that a node is affordable or unlocked. Recompute everything on the server.
- Touch input gives different positions and events from mouse. Test taps on a real phone or the device emulator.
- Edge cases like the last node in a branch break effects easily, so loop over the data rather than special-casing parts.
- Restore the player's camera type and subject when leaving tree mode.

## Example (original Luau, not the creator's code)

```lua
-- Server: validate and unlock a skill node (client only sends the node name)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local unlockRemote = ReplicatedStorage:WaitForChild("UnlockSkill") :: RemoteEvent
local Nodes = require(ReplicatedStorage:WaitForChild("SkillNodes")) -- { [name]: { cost: number, requires: {string} } }
local Data = require(script.Parent:WaitForChild("PlayerData"))      -- wraps ProfileStore

unlockRemote.OnServerEvent:Connect(function(player, nodeName)
	if typeof(nodeName) ~= "string" then return end
	local node = Nodes[nodeName]
	local profile = Data.get(player)
	if not node or not profile then return end

	local owned = profile.Data.Skills
	if owned[nodeName] then return end
	for _, req in node.requires do
		if not owned[req] then return end
	end
	if profile.Data.SkillPoints < node.cost then return end

	profile.Data.SkillPoints -= node.cost
	owned[nodeName] = true
	unlockRemote:FireClient(player, nodeName)
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=0s) Intro
- [0:21](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=21s) How It Works
- [2:00](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=120s) Custom Camera System
- [5:35](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=335s) Clicking The Buttons
- [6:51](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=411s) Clicking Buttons On Mobile
- [8:38](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=518s) System Pipeline
- [12:10](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=730s) Data Saving
- [16:33](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=993s) Oops
- [17:45](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=1065s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:29](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=29s)**

![[stewiepfing-OqVe_p_0N9Y-01.jpg]]

**[5:43](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=343s)**

![[stewiepfing-OqVe_p_0N9Y-02.jpg]]

**[6:59](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=419s)**

![[stewiepfing-OqVe_p_0N9Y-03.jpg]]

**[8:46](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=526s)**

![[stewiepfing-OqVe_p_0N9Y-04.jpg]]

**[16:41](https://www.youtube.com/watch?v=OqVe_p_0N9Y&t=1001s)**

![[stewiepfing-OqVe_p_0N9Y-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Scalable Pet Display System]]
- [[YouTube - stewiepfing - Network Bandwidth and Lag]]
- [[YouTube - stewiepfing - Underrated Modules Every Game Should Use]]

**Skill hubs:**

- Skill - Game Design
- Skill - Cameras
- Skill - Data Saving
- Skill - Networking and Client-Server

**In the vault:**

- Guide - ProfileStore Save System
- Repo - ProfileStore
- Guide - RemoteEvent Security and Server Validation
- Guide - Mobile and Console Input
- k_custom_camera_rig

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Over the last few days, I have been working on a little system that I think you guys will really enjoy learning about and that is my skill tree system that is heavily inspired by the one in Empire. But before I get into today's video, if you guys do go on to enjoy or learn something from this video, please leave a like and subscribe. But let's get into the skill tree.
>
> **[0:21] How It Works**
>
> `[0:21]` So, the first thing you will see is the skill tree area, which is made out of physical parts and there is nothing with UI in this system. So, the first question you guys might have is why would I do that? Well, one reason it just looks better because having everything 2D might look a little flat. For example, we have these glowing rings around the buttons and overall, I think using physical parts just makes it look a lot better and adds more. But this does come with a little cost and that is setting up everything. So, as you can see, we have these four buttons here, but also we have some invisible ones in their respective colors. So, we have all of these buttons and connector beams already in their folder, but you can't see all of them and the reason why I did this is I wanted to keep things as simple and easy to configure as possible without making everything complicated and having to store a lot of information about positions and how to handle the buttons.
>
> `[1:21]` So, that is why everything is already laid out here and just the buttons that you haven't unlocked yet aren't visible and the information we do have though in these buttons is we have a connector attribute and the next node attribute. So, each node points has an attribute that points to the next node and also has a connector attribute that points to the connector that connects the next button, if that makes any sense. But if it is the last node in the tree of for the color, then the connector and next node attributes are just empty.
>
> **[2:00] Custom Camera System**
>
> `[2:00]` So, going back to that cost that comes with using physical parts, a part of that is making custom systems like this custom camera drag module that controls the movement of the camera when we are in skill tree mode. And so, this is kind of lengthy, 200 lines long, roughly, but it's for good reason because this module handles the camera movement on all devices. So, it's very basic. We have a start and stop function. And so, when we start the camera drag, we are just checking if there is touch enabled, like if they are on mobile, then we just hide the touch GUI to make it easier for mobile players, set the camera type and CFrame to set up the camera. And then, I am not using any connection managers, so I'm putting everything into a table and then disconnecting them later. I know I'm going to get ridiculed in the comments for that, but anyways, when we scroll with our mouse, then it
>
> `[3:01]` controls a zoom target variable, which we will handle later on in the script. I will show you guys that. And also, mouse button one down, we are just detecting the drag and while we are dragging, then it sets this pan target variable using this delta variable and new speed. And then coming down here, once again, we are detecting if the user is on mobile. So, if user input service.gamepadenabled and if they are, then we're going to add two more connections, which is touch pan and touch pinch, which allows us to move the camera on mobile. And also, if the mobile player wants to, then they can pinch their screen and they can zoom in and out just like you would on PC with your mouse wheel. And then coming down here is where basically all the magic happens. So, in run service.prerender, remember up here we were setting zoom target and pan target. And the zoom target, well, down here is where we actually make everything smooth
>
> `[4:03]` and resolve everything. But before we actually get to that, which is down here, we first handle console movement. So, as you can see here, if user input service.gamepadenabled, then we will set up the gamepad functionality, which I will hop in and show you guys how that works as well. But down here is where all the magic happens. So, we are basically just smoothly moving the current pan position toward the target position using lerp. So, this allows us to smoothly move our camera around and also zoom current allows us to zoom in and out smoothly. And then finally, setting the camera CFrame to all of these new values and also multiply it by the camera orientation to keep that same orientation. And then we have stop, which just disconnects everything, cleans everything up and resets everything to old values. So, there is our camera drag module. So, I was going to show you guys what the controls looked like on Xbox or a
>
> `[5:05]` gamepad. So, here we are. Here you guys see a little preview of what everything looks like, but basically, we can use the D-pad to zoom in and out and also we can move our camera with the left joystick. And then if we wanted to actually select something, then we'd use the virtual cursor and also the camera moves with that as well. And then we would hold down the right trigger to activate the buttons and buy new ones if we wanted to.
>
> **[5:35] Clicking The Buttons**
>
> `[5:35]` [Music] So, now let's get into the actual buttons we have here. So, how are these being handled? Well, for this system, I use a custom click detector module instead of regular click detectors and why I do this is because this module has more events that the regular click detector does not. For example, mouse down and mouse up. So, if I were to hold down my mouse over the button, then it works and if I release it, then that works as well. And it's very easy to use, too. So, if I open up my skill tree client script and go down to here where we handle it, we just loop through all the nodes and then find the base and then make a new detector and then just make it so when we have our mouse entering the base, then it works. Mouse leave, mouse down and then mouse up and then we tween the button. And yes, these buttons are models. So, how we are doing that, I know there's modules for this, but we're doing it the
>
> `[6:36]` hard way. We have this tween scale function where it takes in the model and the target scale and uses run service along with tween service to smoothly scale the button. So, there's that function here.
>
> **[6:51] Clicking Buttons On Mobile**
>
> `[6:51]` But while I was testing this on mobile, it was kind of hard to actually click the buttons because a lot of times it wasn't registering, so I didn't know if it was with the module or something like that. So, to fix that, that is where this part of the code comes into play. So, basically, what this get part from touch function is doing is given a screen position or touch position, it tells us what 3D object the player is actually touching. So, touch position is 2D, so we send it here into screen point to ray, so we convert that screen point into a ray that shoots out of the camera. So, then we have this unit ray variable. And then we use ray casting to actually get the part. So, here we shoot a ray from the unit ray's origin and then send it in the direction and then we multiply it times 1,000, so we actually hit it, which 1,000's probably overkill, but it works and then we send in our parameters, which
>
> `[7:51]` don't think I need respect can collide because I was just testing with that. But basically, here we have it set to ray cast filter type include, so it includes all of these nodes and so we get that ray cast and return the result. And then down here, when there is movement or touch on the screen, then we get the result from get part from touch and check if there actually is result and there's an instance to it, then we find that node and make sure the node exists and if it does, then reset active node to our touch node to that node, tween the node and then send a packet, which I'll go over here in just a second. And then touch ended just handles that with tween scale and then set active touch node back to nil.
>
> **[8:38] System Pipeline**
>
> `[8:38]` So, now let's follow this little pipeline we have here. In both of these parts of the code, we are sending the skill tree info packet to the server and we are sending the node name. So, on the server, we pick that up and here's the skill name. So, we are just checking if the player already owns that skill, then we just warn already owned and return. And if they don't already have it owned, then we check if they have the prerequisites. And so, that means it checks to see if we have the other buttons before that unlocked. And how we do that is we have a module called skill tree data and this is probably isn't set up in the best way, but it gets the job done. Basically, these are all of the buttons and they are titled with their names and they each have an ID, what branch they're part of, which is the color, and the prerequisites, which is a table that points to the ID of what you need to have already owned. And then we have the cost. So, if I wanted to have defense or
>
> `[9:40]` try and buy defense, then I would have to have jump height and walk speed already unlocked. So, that's pretty self-explanatory. So, it just checks that and so, if we don't have those already owned, then once again, we warn and return, so everything down here doesn't run. But then, we check in the data manager, which has more to do with data stores, which I will also get into. So, sit tight for that. So, we're just checking if we have enough skill points for that for the cost. And if we do, then we manage the skills, which is basically add or subtract. Or no, sorry, sorry. That's this. Okay, so manage skills, we send in the player and the skill name. So, now we just make it so the player owns the skill and manage skill points is where we actually take away the cost or the number of skill points away from the player. And then, we fire another packet back to the client. And so then, what happens when we return back to the client is down here, we get the actual node model
>
> `[10:44]` using the skill name that we sent. We get the base, and then we set the color of the base. We then get a little sparkle particle that plays for a nice little effect. And then, remember the next node attribute, we get the next node attribute inside of the node and then find the next node physical model, and we set that so that it's visible and we can see it. Now, down here, this is just another little effect to show that we own the button. It's a little shine effect, which I should probably put back up here the sparkles, but you know, it's right there. And then, we set the surface GUI GUI. All right. Surface GUI of that next node equal to true so we can also see that. And then, get the connector attribute, get that actual connector, and set the beams enabled property of that connector equal to true. And so, if you guys want a little bit more information on the connector parts, well, here we have connector one and
>
> `[11:44]` two, and basically, it's just a part and these two attachments are in it is what basically controls the beam. So, the first one or well, this should be number one, but basically, the one attachment is in the middle of the one point or one base, and then the other attachment is in the center of the other one. And here's our beam that just connects them. So, pretty simple.
>
> **[12:10] Data Saving**
>
> `[12:10]` So, now let's get more into data saving and stuff like that. So, for this, I am obviously obviously using profile store because it's just easy and literally has everything for you already built into it. So, let's take a look at stats. Here, the stats are just setting up the skill points, the skill tree folder in the player, and then also a folder for each of the colors. And then, we are sending a packet, which I will also explain. But first, we're waiting 1 second to make sure everything is loaded because if I didn't have this here, it was breaking. So, then the simple task that await worked. And so after we send that packet, we are looping through all of the owned skills in the player skill tree and making strings and setting the parent of that string to the color, the correct color folder. So, going ahead and looking at the client, looking at skill tree joint packet, this just makes it so everything
>
> `[13:11]` is set up when the player joins the game. So, we send all of the player's own skills back over here. And then, we convert this own skills table or list into a dictionary because later on, we will loop through everything, but checking a list is can be slow, but it would be more slow if we had more skills. So, we're just setting up everything into a dictionary so everything is faster. And if you've watched my other videos, you know that direct lookup is big O of one. And so then down here, it's basically doing exactly what I explained before, where we find the node, find the base and the ring, set the base color and the transparency, add the shine particle, and make it so we can see the surface GUI. And then, when we come down here, this is where we enable connections and reveal the next skill. So, we loop again. I know loop, I know I'm contradicting myself, but just give me a minute, all right? So, we're looping through all of the skills in the owned
>
> `[14:12]` lookup. And so here, we are getting the node, and then the next node attribute and also the connector name attribute. And then, we come down here and get that next node and also get the connector and set that equal to true. And then finally, we come down here and look up the next node and get that next node base and a ring, set the transparency so we can see it, and also set the surface GUI. So, why are we doing this? Well, if we just spawned or made everything visible that we owned, then how are we supposed to keep expanding the skill tree if we don't have everything? So, that's why down here, we get the next node and the connector, so then we can see that and be able to keep growing the skill tree if we don't have it fully unlocked. And so that is also why we aren't setting the color of the base because we don't own it. So, you know, there we go. So yeah, guys, that is pretty much my
>
> `[15:13]` little skill tree project here. I'm now going to go in and basically just play around with it more so you guys can see it. So, again, there's the camera drag with the smooth movement and scrolling. And as you can see, the shine particle works just fine and is very cool. And then as you can see, like I just explained, it shows the connector and the next node so then we can keep growing the skill tree. And I believe I have enough points, so I can just check that again. All right, I have 19. So, if I wanted to buy a new node, and there we go. If I come over here, and I can buy the rest of the nodes just like that. There we go. And I'm a little unsure on why these aren't working with the particles, but you know, this system isn't completely done because these buttons don't actually do anything
>
> `[16:13]` when you buy them cuz this isn't an actual game. This was just for a little practice and fun. So, these don't actually give you anything, but if it were an actual game, it wouldn't be hard to do that. But there we go. This is the full skill tree done.
>
> **[16:33] Oops**
>
> `[16:33]` Okay, guys. So, I just took a little break to take a look at my code again, and I think I figured out why the shine wasn't working. And it's because it was only not working on the last button of the branch. So, if I were to buy the green one down here, that would start working. But if I were to buy this, then that wouldn't work. And that's because I would clone the shine after I would check for next node. And so since the last button in the tree doesn't have a next node or doesn't point to a next node, then it won't run. So, all I would have to do is [Music] copy this and put it before that. So, let's go ahead and try that again. If I were to buy that, that would work. That would work. And that would work. There we go.
>
> `[17:35]` Just like that. So, let me go ahead and fill out the entire thing now. There is the entire skill tree once again. [Music]
>
> **[17:45] Outro**
>
> `[17:45]` And so yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I will see you guys in the next video, and peace.
