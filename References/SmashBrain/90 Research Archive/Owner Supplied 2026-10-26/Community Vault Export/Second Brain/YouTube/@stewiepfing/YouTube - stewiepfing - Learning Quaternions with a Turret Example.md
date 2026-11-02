> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Learning Quaternions with a Turret Example"
tags: [source/youtube, lesson/video]
original_title: "So You Want to Learn Quaternions.. | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=Apqkcrd_gz0
date: 2026-08-09
duration: "12:22"
duration_seconds: 742
video_id: "Apqkcrd_gz0"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "builds intuition from complex numbers up to quaternions, then uses Sleitnick's RbxUtil Quaternion module to aim a smooth turret"
---

# Learning Quaternions with a Turret Example

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Apqkcrd_gz0) · 2026-08-09 · 12:22

![[stewiepfing-Apqkcrd_gz0-01.jpg|320]]

## Summary

He explains quaternions from the ground up: a real number holds one value, a complex number `a + bi` adds one imaginary axis, and a quaternion `w + xi + yj + zk` adds three. W is the real part and x, y and z encode the rotation axis. In Studio he pulls in the Quaternion module from Sleitnick's RbxUtil and builds a turret that turns toward a target part, interpolating smoothly every frame without the gimbal problems of Euler angles.

## Key steps

1. Think of a unit quaternion as an axis plus an angle: rotation by θ around unit axis n is `(cos(θ/2), n·sin(θ/2))`.
2. Get the RbxUtil Quaternion module (from Sleitnick's RbxUtil on GitHub/Wally) into ReplicatedStorage. Treat it as third-party code and read it before use.
3. Each frame, compute the look rotation from the turret to the target, convert both rotations to quaternions, and slerp from current to goal by a small alpha.
4. Convert the result back to a CFrame and apply it with the turret's position.
5. Without a module, the built-ins `CFrame.fromAxisAngle`, `CFrame:Lerp` and `CFrame.lookAt` cover the same turret (CFrame rotations are already stored as quaternions internally).

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `CFrame.fromAxisAngle`
- `CFrame.lookAt`
- `CFrame:Lerp`
- `CFrame.new(x, y, z, qX, qY, qZ, qW)`
- `CFrame:ToAxisAngle`
- `RunService.Heartbeat`

## Gotchas

- Quaternions must stay unit length. Normalize after accumulating many multiplications or rotations drift and skew.
- q and -q describe the same rotation. Slerp between them can take the long way round unless you flip the sign when the dot product is negative.
- Alpha-per-frame smoothing depends on frame rate. Use `1 - math.exp(-speed * dt)` for frame-rate-independent turning.
- Sleitnick's module is community code. Pin a version rather than pulling whatever is latest.

## Example (original Luau, not the creator's code)

```lua
-- Turret that eases toward a target with built-in CFrame math (no module needed)
local RunService = game:GetService("RunService")

local turret = workspace:WaitForChild("Turret") :: BasePart
local target = workspace:WaitForChild("Target") :: BasePart
local TURN_SPEED = 6 -- higher = snappier

RunService.Heartbeat:Connect(function(dt)
	local goal = CFrame.lookAt(turret.Position, target.Position)
	local alpha = 1 - math.exp(-TURN_SPEED * dt) -- frame-rate independent
	-- CFrame:Lerp interpolates rotation spherically (quaternion slerp under the hood)
	turret.CFrame = turret.CFrame:Lerp(goal, alpha)
end)

-- Spin 90 degrees around an arbitrary axis
local tilted = CFrame.fromAxisAngle(Vector3.new(1, 1, 0).Unit, math.rad(90))
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=0s) Intro
- [0:53](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=53s) Numbers, Imaginary Numbers, Complex Numbers
- [2:46](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=166s) Quaternions
- [6:03](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=363s) Quaternion Module (Sleitnick RbxUtil)
- [8:17](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=497s) Turret with Quaternions
- [11:55](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=715s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[1:01](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=61s)**

![[stewiepfing-Apqkcrd_gz0-01.jpg]]

**[2:54](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=174s)**

![[stewiepfing-Apqkcrd_gz0-02.jpg]]

**[6:11](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=371s)**

![[stewiepfing-Apqkcrd_gz0-03.jpg]]

**[8:25](https://www.youtube.com/watch?v=Apqkcrd_gz0&t=505s)**

![[stewiepfing-Apqkcrd_gz0-04.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Trigonometry for Roblox Scripting]]
- [[YouTube - stewiepfing - The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise]]
- [[YouTube - stewiepfing - The Entire math Library]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Cameras

**In the vault:**

- CFrame Basics
- CFrame Interpolation
- CFrame lookAt and Angles
- CFrame Lerp

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Quaternions, they're probably one of the most confusing topics you'll ever run into in programming and math and you'll hear things like quaternions are a four-dimensional number system that extends complex numbers. And if you've never seen them before, then that sentence probably explains absolutely nothing. And you'll also see something like this and wonder what does that even supposed to mean? Well, you don't actually need to be a very advanced mathematician to understand quaternions. You just need to build your understanding one step at a time. And I'll be honest, you probably won't completely master quaternions in one video. They're a topic that takes some time to fully understand and in this video, I'm not going to go super in-depth with the math. I'm just going to give you guys a very solid idea of them and how they work and use that knowledge in Roblox [music] Studio. And if you want to dive more into quaternions, there are a lot of material out there including [music] three blue one brown's interactable quaternion visualizer. But, let's start with
>
> **[0:53] Numbers, Imaginary Numbers, Complex Numbers**
>
> `[0:54]` something simple. A number. A normal number only gives you one piece of information. So, if I were to tell you the [music] number five, then that could mean five anything. Five apples, five seconds, five studs. It's just one single value and you can also imagine it on a number line. But, what happens if one number isn't enough? What if I were to ask you where something was in the game with X and Y coordinates? We can't just say five because, well, five what? If we want to describe a position, we will need more information. Maybe it's five studs to the right and three studs forward. Then, we have two numbers and instead of a line, then we have a 2D plane. And so, another interesting thing is that mathematicians ran into equations that normal numbers couldn't solve and so, that led them to create a new type of number called imaginary numbers. And it sounds like they are made up, but imaginary numbers are a real math system
>
> `[1:54]` with their own rules. And they start with one special number I, and by definition, I squared is equal to [music] -1. And that seems impossible because every normal number multiplied by itself becomes positive. But instead of saying that these actually can exist, mathematicians just created a completely new type of number that allowed this. And so now we have imaginary numbers. We can then combine them with normal numbers. So, for example, 3 + 2i, that is an example of a complex number. And a simple way to think about it is like coordinates. So, the normal part moves you in one direction, and then the imaginary [music] part gives you another direction. And so then what happens if we add even more imaginary directions? Well, that is
>
> **[2:46] Quaternions**
>
> `[2:46]` where quaternions come in. So, a quaternion extends complex numbers by adding two more imaginary components, giving us three imaginary values instead of one. So, instead of two parts, for example, a + bi, we now have the four that makes up a whole quaternion. And W is what you would call the real component, [music] and the X, Y, and Z values make up the imaginary components. And right now it looks like this is a point in a four-dimensional space. And well, [music] mathematically that is true, but when we want to use quaternions for graphics, we're not going to use them as a way to move around in a four-dimensional world. [music] We're going to use those four numbers to describe a rotation in 3D space. Now, let's just take a look at this more [music] at what each part actually does. So, a quaternion rotation dumbed down basically is describing two things: an axis to rotate around, and then an amount to rotate. So, the
>
> `[3:46]` imaginary part contains the actual axis information, and the real part helps us basically encode the angle of rotation. So, together then all four values can describe one rotation. But, there are a couple rules to quaternions, [music] and the first one is is that in order for a quaternion to represent a proper rotation, it has to be a unit quaternion, and that means that the length of it has to equal one. So, just like vectors can be normalized to have a length of one, a quaternion [music] needs to be normalized as well. And also, another property about quaternions, and more specifically quaternion multiplication, is that it is not commutative. So, basically, A * B is not the same as multiplying B * A. And if you actually think about that, that actually makes sense because for Euler angles, rotating around the X axis first, then the Y axis, will give you a different result than [music] doing those rotations in reverse. So, order
>
> `[4:47]` matters with this. And so, now Roblox already has CFrames, which handle positions and rotations for us. And internally, the CFrames store that rotation with a 3 by 3 rotation matrix. So, why should we use a quaternions? Well, they make certain rotation problems much easier. [music] So, for example, quaternions are really good at combining rotations, and smoothly blending between two orientations, and also in other programs, avoiding problems that come with Euler angles such as gimbal lock. And that isn't an issue in Roblox specifically, but it's more of an issue in 3D computer programs like 3D modeling programs and other video games. And so, for most use cases in Roblox dealing with orientation, you'll probably just use CFrames, but [music] quaternions are really cool to learn about, and if you're going beyond Roblox, it's also something you should know about or have the idea of. And so
>
> `[5:48]` now, let's go take a look at a quaternion class, and that is Sleitnick's quaternion class from the Roblox [music] utils. So, let's hop into Roblox Studio and take a look at that.
>
> **[6:03] Quaternion Module (Sleitnick RbxUtil)**
>
> `[6:03]` Okay, so now we are in Roblox Studio, and first of all, we have this quaternion module that we're going to be using. So, this is made by Sleitnick, and it is a part of his Roblox util sort of library with a whole bunch of other utilities. >> [music] >> And one of the utilities in there is the quaternion module. So, this is the one I'm going to be using for all of these examples, >> [music] >> and just for everything I show here. So, you can go ahead go into the description. I have a GitHub link to basically just copy the code from [music] that and paste it directly into a module and rename it and all that, and then you're good to go. So, >> [music] >> there we go. We have our quaternion module right here. And now, before I get into the first example, I'm not going to say CFrame or quaternions are faster or better or whatever. For Roblox specifically, it kind of it depends, but I will say that quaternions can [music] make certain rotation problems easier to express, and
>
> `[7:06]` >> [music] >> it makes it much more elegant if you want to put it in those words. And so, a little more on what I mean by that. If I were to just require this script and then say .new, we could construct a quaternion just on ourselves with the X, Y, and Z and W. But, we can also construct one from a CFrame, from an axis angle, from a look rotation, from an [music] from Euler angles. And if we have a quaternion, we can then attach these methods onto it that just makes our life so much easier. So, for example, there's already angle, which just tells us how different are the two rotations of two quaternions. We have the dot product, then we have slurp, which spherically interpolates the two rotations. Well, more precisely, it interpolates the rotations along the shortest spherical path, so that's what makes slurp useful. [music] You have the inverse, the magnitude of the quaternion, a function called a rotate
>
> `[8:07]` toward, which we'll use here in a minute, which is very useful. We can then construct it back to a CFrame, and then we have conjugate and a whole bunch of other things that makes this really powerful.
>
> **[8:17] Turret with Quaternions**
>
> `[8:17]` Okay, so we're going to go ahead and dive into this first example with a turret [music] part and a target part. So, we're going to use the quaternion module to make this turret face the target like a turret, and I'll show you guys how that all looks with the quaternions and how it can make it just [music] look easier and more elegant. So, let's go ahead, hop into the script, type it all out, and I'll explain it when I'm done. >> [music] [music] >> Okay, guys, so this is the script done. Obviously, our goal here is to make the turret smoothly turn towards the target,
>
> `[9:17]` and we're going to do this at a maximum of 45° per second. So, first of all here, every frame in heartbeat, we are converting the turret CFrame [music] into a quaternion, and then we turn the rotation the turret [music] needs to take to face the target, we take that, and we have that variable here, and then we take that, and then we turn that into a quaternion. So, then we have a quaternion that is where the turret is, and then we also have a target quaternion that is where the turret needs to be. [music] And so now, down here, this method rotate toward that is in the module, this is us directly saying that we need to rotate this well, rotation towards that other rotation by a most of 45° [music] and so we don't actually have to type
>
> `[10:18]` out the angle between the rotations, the shortest path, the >> [music] >> interpolation factor, or how much it needs to rotate this frame. We don't have to do none of that. It handles it all here and gives us that quaternion. So, [music] then we set the CFrame of the turret back into a [music] normal CFrame, so new quaternion back to a normal CFrame, and is to that turret's position. So, pretty simple. It looks really clean, >> [music] >> and that is the full script. So, if we were to actually go ahead and play test this, you can see we have our two parts here, [music] and I can go ahead and move. Okay, so another thing I forgot to do is also multiply delta time here because we need to do that to make it frame consistent or frame rate consistent. So, now that we've done that, you can see that now it is smoother. So, that is >> [laughter] >> uh my bad on my part, but now, as you can see, it follows our target part very
>
> `[11:18]` smoothly, and it does it at a maximum of 45° per second. Now, we can obviously raise this to um if you wanted [music] to raise it to 90, then it would make it a lot faster. Which still looks really smooth, but there we go. Looks very very clean. So, there is one example of how you can do it and make it a little bit more elegant using [music] this module. Looks very clean. And yeah, there we go.
>
> **[11:55] Outro**
>
> `[11:55]` And so, yeah guys, this was today's video. If you guys did learn something from this video, or you guys enjoyed this video, and if you guys learned a little more about quaternions, and might consider using them in your games to make your code more elegant, then go ahead leave a comment down below. Let me know that you are considering it. And also, leave a like and subscribe. I'll see you guys in the next video, and peace.
