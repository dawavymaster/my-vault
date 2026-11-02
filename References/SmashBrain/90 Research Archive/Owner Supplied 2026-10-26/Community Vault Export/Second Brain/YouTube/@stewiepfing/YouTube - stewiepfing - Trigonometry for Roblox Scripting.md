> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Trigonometry for Roblox Scripting"
tags: [source/youtube, lesson/video]
original_title: "Level Up Your Coding With.. MATH?! | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=8QT2-0LF-3A
date: 2025-11-09
duration: "23:16"
duration_seconds: 1396
video_id: "8QT2-0LF-3A"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "teaches the unit circle, radians and sin, cos and tan, then builds five systems: bobbing part, rotating bob, part circle, character facing the mouse and camera bobble"
---

# Trigonometry for Roblox Scripting

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=8QT2-0LF-3A) · 2025-11-09 · 23:16

![[stewiepfing-8QT2-0LF-3A-01.jpg|320]]

## Summary

Trig basics applied in Studio. The unit circle and radians (2π is a full turn, π/2 is 90°) and sin, cos and tan as ratios of a right triangle. Then five LocalScript builds on RunService: a part bobbing with `math.sin(t)`, the same with added rotation, parts spawned at equal angles in a circle (Beast Storm style), the character turning to face the mouse with `math.atan2` on the flattened direction, and a first-person camera bob tied to walking speed.

## Key steps

1. Convert angles with `math.rad`. Every Roblox trig function and `CFrame.Angles` takes radians.
2. Bob: `part.Position = base + Vector3.new(0, math.sin(t * speed) * amplitude, 0)`.
3. Circle of N parts: angle `i * (2π / N)`, position `center + Vector3.new(math.cos(a), 0, math.sin(a)) * radius`.
4. Face the mouse: take the direction from the root to `mouse.Hit.Position`, zero out Y, and set the root CFrame with `CFrame.lookAt` (or yaw from `math.atan2(-dir.X, -dir.Z)`).
5. Camera bob: while `humanoid.MoveDirection.Magnitude > 0`, offset `Humanoid.CameraOffset` with sin and cos of time scaled by WalkSpeed.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `math.sin / math.cos / math.tan / math.atan2`
- `math.rad / math.pi`
- `CFrame.Angles`
- `CFrame.lookAt`
- `Player:GetMouse / Mouse.Hit`
- `Humanoid.CameraOffset`
- `Humanoid.MoveDirection`
- `RunService.RenderStepped`

## Gotchas

- Setting HumanoidRootPart.CFrame every frame fights the Humanoid's own rotation. Set `Humanoid.AutoRotate = false` while facing the mouse.
- Camera bob should ease back to zero when you stop, or the camera sticks offset.
- Use elapsed time, not a per-frame counter, so motion speed doesn't depend on FPS.

## Example (original Luau, not the creator's code)

```lua
-- LocalScript: subtle walk camera bob that settles when idle
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local humanoid = (Players.LocalPlayer.Character or Players.LocalPlayer.CharacterAdded:Wait()):WaitForChild("Humanoid") :: Humanoid

local offset = Vector3.zero
RunService.RenderStepped:Connect(function(dt)
	local t = os.clock()
	local moving = humanoid.MoveDirection.Magnitude > 0.1
	local speed = humanoid.WalkSpeed / 16
	local goal = if moving
		then Vector3.new(math.cos(t * 6 * speed) * 0.15, math.abs(math.sin(t * 6 * speed)) * 0.2, 0)
		else Vector3.zero
	offset = offset:Lerp(goal, 1 - math.exp(-10 * dt))
	humanoid.CameraOffset = offset
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=0s) Intro
- [0:20](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=20s) What Is Trigonometry?
- [0:40](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=40s) Unit Circle
- [1:13](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=73s) Radians
- [2:17](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=137s) Sin, Cos, Tan
- [4:40](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=280s) Part Movement
- [7:53](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=473s) Part Movement w Rotation
- [9:33](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=573s) Part Circle
- [14:18](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=858s) Character Follows Mouse
- [19:51](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=1191s) Camera Bobble
- [23:00](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=1380s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:26](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=26s)**

![[stewiepfing-8QT2-0LF-3A-01.jpg]]

**[1:21](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=81s)**

![[stewiepfing-8QT2-0LF-3A-02.jpg]]

**[4:48](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=288s)**

![[stewiepfing-8QT2-0LF-3A-03.jpg]]

**[9:41](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=581s)**

![[stewiepfing-8QT2-0LF-3A-04.jpg]]

**[19:59](https://www.youtube.com/watch?v=8QT2-0LF-3A&t=1199s)**

![[stewiepfing-8QT2-0LF-3A-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise]]
- [[YouTube - stewiepfing - The Entire math Library]]
- [[YouTube - stewiepfing - Learning Quaternions with a Turret Example]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Cameras
- Skill - Player Movement and Character Controllers

**In the vault:**

- Luau math Library
- Humanoid CameraOffset
- CFrame lookAt and Angles
- Vector3 Math

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Hello everyone and welcome back to another video. Today I'm going to explain the basics of trigonometry and its application in Roblox. But before I go on to explain what trigonometry is and how it works, if this video helps you guys in any way, please leave a like and subscribe. I greatly appreciate it and it helps the channel out a lot.
>
> **[0:20] What Is Trigonometry?**
>
> `[0:21]` But what is trigonometry? Well, trigonometry is the study of triangles and the relationships between their angles and sides. And in game development, it's essential for rotating objects smoothly, calculating trajectories, creating wave motions, and a lot more. But something you first have to understand is the unit circle. So
>
> **[0:40] Unit Circle**
>
> `[0:42]` imagine a circle with a radius of one centered at the origin. Any point on this circle can be described by an angle. And that angle tells you where you are on the circle. Now an important thing to know pi is roughly [music] 3.14 etc. Pi represents 180°. So that means that 2 * pi equals a full circle or 360°.
>
> **[1:13] Radians**
>
> `[1:13]` Another important thing to understand [music] is radians. Radians are another form of measuring angles just like degrees. degrees go up to 360 for a full circle, while radians go up to 2 * pi, like I just covered. [music] So in radians, 90° would be pi / 2, which is roughly 1.57. 180° is basically pi, like I said before, which is 3.14 [music] radians. 270° would be 3 * / 2, which would be 4.71 radians. And then 360° is equal to * [music] 2 or roughly about 6.28 radians. And so you can convert any degree into radians by taking the degree and
>
> `[2:14]` multiplying it by pi / 180. So now let's
>
> **[2:17] Sin, Cos, Tan**
>
> `[2:18]` get into the three main functions for a right angle. [music] These functions are s cosine and tangent. [music] And these functions relate an angle to the ratio of the sides of a right triangle. So for example s is the ratio of the length of the opposite side to the length of the hypotenuse. And also referring back to the unit circle, s gives us the y-coordinate on the unit circle and has a default range of -1 to [music] 1. Cosine gives us the ratio of the length of the adjacent side of the triangle to the length of the hypotenuse. [music] And cosine gives us the x coordinate on the unit circle and also has a range of -1 to 1. Now tangent gives us the ratio of the length of the opposite side to the length of the adjacent side which you can also think of s / cosine and so tangent represents the slope of the
>
> `[3:19]` angle [music] and the range isative infinity to infinity. So this is a lot to take in but an easy way of memorizing this is soa where the first letter defines what it is. So s cosine or tangent [music] and then the next two letters give us the ratio. So for s we can see that it says s o h. So that would be s o opposite / the hypotenuse. And there are also inverse functions in trigonometry or arc functions. And these functions basically just work backwards. So it gives you the angle when you know the ratio. So for example, ark sign returns the angle whose sign is x. So if we were to find the sign of 30°, which would be 0.5 for ark sign, we would send in 0.5 and it would give us 30°.
>
> `[4:19]` So, with all that being said, on screen are the functions you will see in Roblox Studio dealing with trigonometry and everything like that. I also have up a little reference chart to help this make a little bit more sense.
>
> **[4:40] Part Movement**
>
> `[4:41]` So, now let's go ahead and create some simple systems using these functions. So let's start small with a part [music] moving up and down. So here is my part and then the next thing we are going to do [music] is insert a local script in starter player scripts and then we are going to get the run service and also the part that is in our game. So game.workspace workspace wafer child part. And then we're going to get some settings like amplitude and then frequency. And then we're going to get a base Y variable to get the starting Y position of our part. And then we're going to get elapse time. And so the next thing we're going to do is get the pre-render event from run service and also get delta time. The next thing we're going to do is add delta time to our elapse time. Just like
>
> `[5:42]` that. And then we're going to get an offset variable which will be equal to math sign E times frequency times amplitude. And then we are going to go down and set the parts position to a new vector [music] and use the same x position or x coordinate. And then we're going to add our offset onto our base yalue [music] and then also keep the same zvalue. So now what is this script actually doing? Well, every frame since we are using run service.preder, pre-render, we are making a sine wave or making a sinewave trail that the part will follow. And so some ways to configure this sine wave [music] is by changing the amplitude, which is how high or how low the part will go. The frequency, which will be
>
> `[6:43]` how much the part goes up and down in the wave. And so in our frame we are sending in E time [music] frequency to math dos sign. And so this basically determines the current position within the sine wave cycle. And it also factors in the speed or the frequency like I just said. And so math do sign gives us the sign of the value which produces a smooth repeating value that like I said earlier goes between -1 and one. And so then multiplying it by the amplitude scales the negative -1 to one value so that [music] the range is now -3 to three because that is what our amplitude [music] is. And so then we just keep the same x and z position but add the offset to our base y just like that. [music] And so if you go into your game, you see that the [music] part follows this wave
>
> `[7:43]` motion up and down. And it's kind of a cool effect to make using this function.
>
> **[7:53] Part Movement w Rotation**
>
> `[7:54]` And so to add on to this, to spice it up, we are going to add some rotation. So we're going to add another variable called rotation speed. And this will be set to one. And then along with our offset variable, we are going to have a rotation angle variable which will be E times rotation speed. And so then instead [music] of position we are going to use C frames because C frames hold position and orientation. So park C frame will be equal to C frame. And then oh another thing I forgot to get is a base position. So instead of a base y, we're going to get a base position for every axis. So part.position. [music] And so down here, we're going to say base position dox base position doy. And like we did before, we're going to add the offset onto that. And then keep the same z.
>
> `[8:56]` And then to add the rotation, we're going to say times cf frame. And since we want it to rotate on the Y axis, we're going to send in rotation angle on the Y just like this. And so if you go ahead and play test your game once again, you will see that not only the part goes up and down, but it also rotates on the Y-axis, giving us this cool little effect that can spice up your game no matter where you put it.
>
> **[9:33] Part Circle**
>
> `[9:33]` Okay, so the next thing we are going to make is a system where it spawns parts in a circle like something you would see in Beasttorm Simulator. So we are going to make a system where parts will spawn in [music] equal angles around the center of the world and it will look very nice. So to do this, we're going to go back in our local script [music] and first get a center vector where the parts will spawn around. So this will be at the center of the universe, but up a little bit on the y-axis. So 050. [music] And then we're going to get a radius variable, which will be 10. And a number of parts variable, which will be eight. And then we're going to make a for loop. So for i is equal to 1 number of objects do. So [music] this will run 8 times because that is the number of objects we have here. And
>
> `[10:35]` then the first thing we're going to do is get the angle which will be i / the number of objects. And then we're going to multiply that by math.pi * 2. So this angle variable gives us an angle in radians for the current object. [music] And so as you can see here, we're taking I divided by the number of objects. So what that means is I is the current number of the part we are on. So if it's the first part, then I would be 1. So for the first part, this would be one and we would divide it by 8. And so 1 / 8 is 0.125. And so then we multiply it by p * [music] 2 which gives us 0.78 radians roughly. And so if [music] we were to turn that into degrees, 0.78 radians is 45°. [music] And so if we did the same thing for two,
>
> `[11:36]` so we are on the second object. I would be 2. We would take 2 / 8 and multiply it by * 2. This would give us roughly 1.57 radians, which is 90°. So you guys can see what this variable is doing here. And so then from there, we're going to get an x and z variable. So this will be center.x plus math doc cosine. Send in our angle and then we're going to multiply it by the radius. And we're going to do the same thing for our Z. So Z and then center dot Z and then remember since sign or actually yeah we're just going to change this to sign. And so why we are using sign for the Z-axis is because that [music] is just the standard mathematical way to calculate points along the circumference of a circle for the 2D [music] plane. And so this is 2D because the parts are going to be lined
>
> `[12:36]` up just like this along the spawn location. So that is why we're using sign here. So what are these two variables doing? Well, they're just telling us where the x and z is at on the unit circle when we send in whatever angle. So at whatever angle we send in and we are multiplying it by the radius. So if we wanted the parts to spread out more, then that will apply to it. And then we're offsetting it by the centers X and the center Z. And so this just helps to ensure that it will move it around the center that we gave it up here. And so then finally we are going to get a part or make a new part. So instance new part [music] and then we're going to say part.position will be equal to a new vector and we're going to send in the x center. And then [music] z. And then we're going to say part.ored. anchored it's equal to true and then
>
> `[13:37]` part.parent will be equal to the workspace. So then if you head into your game you can see we have our parts here that are forming a circle around the center and they all look very very nice. And if we were to change some of the variables like the radius to 20. So we're going to double the radius. Well then the parts will be spread out more like this. And we can also change the [music] amount of parts. So let's double it as well to 16. And then as you can see, we have more parts.
>
> **[14:18] Character Follows Mouse**
>
> `[14:19]` Okay. So the next thing we're going to make is a system where your character's orientation will face wherever your mouse goes. So we're going to replace this or delete it. And the first thing we're going to get is the player. So game.players.local player. And then we're going to get their mouse. So player get mouse. [music] And then we're going to get the character. So player dot character or player. [music] Added colon. Wait. And then we're going to get the root part of the character. So character wait for child humanoid root part. And so before I go on, I also forgot to get the run service. So we're going to get that and come down here and say run service.preder connect function. And then the first thing we're going to get is the mouse position. So mouse position will be equal to vector 2
>
> `[15:22]` new mouse.x and then mouse.y. This just gets the 2D mouse position on the screen. And the next thing we're going to get is the center of the screen. So screen center, this will be a new vector 2 value. And then we're going to say workspace.curren camera dot viewport size.x divided by the viewport size y or well this should be two. And then we're going to divide the y by two just like this. So this will give us the center of the screen. And then we're going to go down and get a delta variable. So this will be mouse position minus screen center and then an angle. So angle will be equal to math a tan 2 or arc [music] tangent 2. The difference between arc tangent 2 and the regular
>
> `[16:23]` arc tangent is that a tan 2 gives us a y and a x value while the regular one does not. And so in here we're going to get delta or say delta.y and then delta.x. So delta here it finds the offset between the mouse position and screen center. So just by subtracting these and then [music] angle we are calculating the angle from the center to the mouse in radians. And then finally we're going to go down and set the root [music] part C frame. So C frame whoops C frame will be equal to C frame new and then root position. And then we're going to multiply that by C frame. and set angle negative on the Y and then zero. And so also if you guys are wondering why we are making the angle negative here, this
>
> `[17:24]` is so the character faces towards the mouse rather than away from it. So that is why we are making it negative here. And so if you guys go into your game, you can see that this system works, but I feel like we can make it a little bit better so that the character faces the mouse a little bit better. So, how can we fix this? Well, the first thing I think we could do to help this is instead of having the Y first, we're going to replace this with X and then Y. And then we're going to uh apply the angle relative to the camera's y position. So camera angle will be equal to arc tangent 2 and then say workspace.curren camera frame.look vector.x and [music] then the same for the Z. So Z and then we are going to
>
> `[18:27]` say in here time C fframe. And then in here we're going to say angle plus the camera angle. So why does this new script actually work? Well, the problem with the original script is that well the main problem is your screen doesn't rotate with the camera, but the world does. So when you point your mouse at the top of the screen, that could mean north, south, east, or west, depending on where your camera is looking. [music] And so the original script only knew the mouse is at the top of the screen, but didn't know what direction was actually in the game world. [music] So by adding the camera angle to the regular angle here, we're basically asking which way is the camera facing and then adding it to our calculation. So if the camera is rotated 90° to the right, then we rotate the character's target direction 90° as well. So that way the character always faces where your mouse is actually pointing in the world and not just on
>
> `[19:29]` not just on the flat screen. So that is the main reason why we made this fix. And so also if you guys wanted to see what this looks like now, it looks like this, which looks very nice and actually follows your mouse.
>
> **[19:51] Camera Bobble**
>
> `[19:51]` So, the last thing I'm going to make for this video is going to be a camera bobble system that you guys can use as well. So, I'm just going to type up a simple system here that when your character walks, your camera has a little bobble like in a first person game or something like that to add a little bit more to your games. So this time I'm going to add a script into starter player scripts. I'm going to go ahead type this up and you guys can follow along. [music] >> [music] [music]
>
> `[20:59]` >> Okay guys, so as you can see the script is done and you can see that I forgot to put a line. And I actually forgot to return the vector in our function. So that is my bad. That is now fixed. And so here every frame we're checking if the character exists and there is a root part. We are getting the humanoid root parts assembly linear velocity and also getting a speed vector and checking if the humanoid is grounded. So we're not shaking the camera if they're not actually walking and they're in air. So we're checking if they're grounded and they are actually walking then we are adding delta time to e time and then uh sending it [music] into the calculate bob offset function. And so if they are not grounded or not walking then it'll just be zero on all axes. And then down here I don't know if it makes too big of a difference but I feel like it did. I just basically made it so it smoothly lurped the current offset just a little
>
> `[22:01]` bit. I thought it maybe kind of made it look better, but that's just what this is doing [music] is having a little eased lurp here. And then the last thing the script does is just check if the camera type is equal to custom. So that means that just the camera type is set to the regular Roblox camera that follows your character. And if it is, then we'll set the C frame because I don't want this to be running or happening if uh our camera type is not just the basic custom. [music] And so then if you guys head into your game and we walk, as you can see, there is a little bobble to our camera offset. And if we go in first person, you will see that [music] same thing happens. and it has a nice little smooth effect that you guys can use in your games. [music] So, there we go.
>
> **[23:00] Outro**
>
> `[23:00]` And so, yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and the subscribe button. I will see you guys in the next video. Peace.
