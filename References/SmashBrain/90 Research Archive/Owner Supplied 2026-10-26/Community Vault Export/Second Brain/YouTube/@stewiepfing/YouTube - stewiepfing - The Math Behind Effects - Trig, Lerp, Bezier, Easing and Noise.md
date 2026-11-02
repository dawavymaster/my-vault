> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise"
tags: [source/youtube, lesson/video]
original_title: "The Math Behind INSANE Roblox Effects! | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=1nPi3xsAPwM
date: 2026-03-29
duration: "22:01"
duration_seconds: 1321
video_id: "1nPi3xsAPwM"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "code-first tour of the math behind effects: RunService loops, sine and cosine motion, lerp camera smoothing, quadratic Bezier paths, easing functions and math.noise"
---

# The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=1nPi3xsAPwM) · 2026-03-29 · 22:01

![[stewiepfing-1nPi3xsAPwM-01.jpg|320]]

## Summary

His thesis is that RunService plus a little math drives almost every effect. Sine and cosine give orbits, bobbing and pulses. `math.lerp` and `CFrame:Lerp` smooth a follow camera toward a target. A quadratic Bezier curve (lerp of lerps through a control point) gives curved projectile and VFX paths. Easing functions from easings.net (cubic, back, elastic) reshape the time value `t` before you lerp. `math.noise` adds organic shake and flicker.

## Key steps

1. Drive the effect from `RunService.RenderStepped` or `Heartbeat` using elapsed time or `dt`.
2. Circle motion: `center + Vector3.new(math.cos(a) * r, 0, math.sin(a) * r)`, where `a` grows with time.
3. Smoothing: `current = current:Lerp(goal, alpha)` each frame for a camera or follower.
4. Bezier: `p = (1 - t)^2 * p0 + 2 * (1 - t) * t * p1 + t^2 * p2`, sampled as t goes from 0 to 1.
5. Easing: feed `t` through an easing function (for example `1 - (1 - t)^3` for out-cubic) before using it.
6. Noise: offset a camera or light by `math.noise(time * freq, seed) * amplitude`.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `RunService.RenderStepped`
- `RunService.Heartbeat`
- `math.sin / math.cos`
- `math.lerp`
- `CFrame:Lerp`
- `Vector3:Lerp`
- `math.noise`
- `TweenService:GetValue`

## Gotchas

- Lerp with a fixed alpha per frame runs faster at high FPS. Scale alpha by `dt` (`1 - math.exp(-k * dt)`).
- Render-loop effects should run on the client. Moving server parts every frame floods replication.
- `TweenService:GetValue(t, style, direction)` gives built-in easings without copying formulas.
- Cache `os.clock()` once per frame rather than calling it per object.

## Example (original Luau, not the creator's code)

```lua
-- Fire a part along an eased quadratic Bezier arc
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local function bezier(p0: Vector3, p1: Vector3, p2: Vector3, t: number): Vector3
	local a = p0:Lerp(p1, t)
	local b = p1:Lerp(p2, t)
	return a:Lerp(b, t)
end

local function launch(part: BasePart, from: Vector3, to: Vector3, duration: number)
	local control = (from + to) / 2 + Vector3.new(0, (to - from).Magnitude * 0.4, 0)
	local start = os.clock()
	local conn
	conn = RunService.RenderStepped:Connect(function()
		local raw = math.min((os.clock() - start) / duration, 1)
		local t = TweenService:GetValue(raw, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
		part.Position = bezier(from, control, to, t)
		if raw >= 1 then conn:Disconnect() end
	end)
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=0s) Intro
- [0:17](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=17s) RunService Is King
- [0:41](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=41s) Trigonometry (Sine & Cosine)
- [5:42](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=342s) Lerp (Camera System)
- [11:39](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=699s) Bezier Curves
- [16:11](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=971s) Easing Functions (easings.net)
- [19:10](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=1150s) math.noise()
- [21:44](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=1304s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:24](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=24s)**

![[stewiepfing-1nPi3xsAPwM-01.jpg]]

**[0:49](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=49s)**

![[stewiepfing-1nPi3xsAPwM-02.jpg]]

**[5:50](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=350s)**

![[stewiepfing-1nPi3xsAPwM-03.jpg]]

**[16:19](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=979s)**

![[stewiepfing-1nPi3xsAPwM-04.jpg]]

**[19:18](https://www.youtube.com/watch?v=1nPi3xsAPwM&t=1158s)**

![[stewiepfing-1nPi3xsAPwM-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Trigonometry for Roblox Scripting]]
- [[YouTube - stewiepfing - The Entire math Library]]
- [[YouTube - stewiepfing - Sigmoids for Probability, Damage Dropoff and Loot]]
- [[YouTube - stewiepfing - Underrated Effects Pt 10 - ViewportFrame Cubes, Coin Collect and Mesh Gradient]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - Cameras
- Skill - Scripting (Luau)

**In the vault:**

- RunService
- RunService Frame Events
- CFrame Lerp
- math.noise
- TweenService
- TikTok - pr0_devv - Bezier Curves for VFX
- k_tween_procedural_effects

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're going to go over the most important math you need to know to be able to instantly take your effects from looking basic to professional. And by the end of the video, you will be able to understand more complex math that creates these cool-looking effects that I use in every single one of my effect videos.
>
> **[0:17] RunService Is King**
>
> `[0:17]` And one thing you see me using in every one of my effect videos and in a lot of my videos in general is a run service. So, something you guys need to understand is run service is king when making special effects. Run service in combination with the topics I'm going to cover is how you're going to be able to create these cool effects. Now, that takes us into our first topic, which is trigonometry, and
>
> **[0:41] Trigonometry (Sine & Cosine)**
>
> `[0:42]` more specifically sine and cosine. Now, I've made a video on trigonometry already that is a lot more in-depth, so if you want to dive more into trigonometry and more how it works and more examples than I have an entire video on that already, but I will still give you guys some code examples of stuff I haven't showed yet and explain how that all works. So, let's use trigonometry along with run service to make some effects. So, first effect I'm going to make is a wave effect with parts. Now, in an actual game, you're going to use bones or editable meshes, but just for an example of using sine and cosine for movement, this is what we are going to make. So, I'm going to go ahead, [music] type the script up, and I will explain it when I'm done.
>
> `[1:53]` >> [music] >> Okay, guys. So, here is our wave script done. First off, we are defining some settings up here. So, speed is how fast the wave moves, amplitude is how high and low the blocks will move, frequency is how close together the waves are >> [music] >> or the parts basically, and the base height is the center that everything floats around. So, now we create a folder which we will store all of our parts in, so we name it wave parts and put it in our workspace. Now, here is where we make our parts. [music] So, we have two loops, which is X and Z, and they run together to place blocks across the X [music] and Z axis. So, from this we form a 21 by 21 grid, and each block is spaced two studs apart,
>
> `[2:55]` and every block gets saved to our parts table along with its X and Z [music] coordinate so we can easily change it in our run service loop. And so, if you know how run service works, you know that all run service events fire every frame, and the events The only thing that is different about the run service events is when they are ran in the frame. So, pre-render, as it says in the name, is ran before the frame is rendered. So, every frame we add delta time to our e-time, [music] which is like a timer, so our elapsed time. And every frame every block's height gets recalculated using this wave formula we have here. And so, to dive more in-depth on what all of this does, if you don't know already, math.sign is a math function that endlessly oscillates between -1 and positive one, so it's like a smooth repeating up and down cycle, [music] and so that is what we are using to create this wave effect.
>
> `[3:57]` >> [music] >> And so, when we multiply the frequency by the info.x, we [music] are taking the whatever number that part is assigned. So, for the X, it would be >> [music] >> whatever number 0 through 20, and we multiply it by the frequency, [music] which basically spreads the wave across the grid. And a low frequency would mean that the blocks are far apart and have similar heights, which would result in long smooth waves, and a high frequency would mean that the neighboring blocks would have very different heights, which would be [music] like tight choppy waves. And so, when we subtract >> [music] >> speed times e-time, we are just shifting the sine wave forward over [music] time. So, if we didn't have this, then the wave would basically be frozen [music] in place, and so this is the only reason why it actually moves because e-time, as I said, is elapsed time, and the speed determines how much, you know, how fast it updates or how fast it moves up and down. So, we have the X sine wave again,
>
> `[4:57]` like I said, and then we do the same thing for the Z. And then in the parts position, we create a new vector, set the parts X position, take the base height plus the amplitude setting, and multiply it by our sine waves, and then we do or just put in the Z position for the part. And so, that is the full script, and if we were to play test this to see what it looks like, as you can see, we have this cool wave effect, and so you can play around with the values, and right now, it's very crazy, like a very big ocean wave, but you can configure the values, make the parts look however you want, and if you want to use this in your guys' games in any way, then you [music] guys can.
>
> **[5:42] Lerp (Camera System)**
>
> `[5:42]` Now, another super important part of Roblox effects is lerp. Now, lerp can be useful for a lot of different things. For example, if you don't know what lerp is, it is a linear interpolation, and it is how we can find a value between two given points. So, we have a function called math.lerp, and if we were to send in 0 uh 10 0.5, and we were to print this, this would give us a value of five because this first number is the one point, which is zero. This second one, which is B, this is the other point, and then we have a T number, which is a number between zero [music] and one, and that tells us how far along to basically look for the value. So, for this example, since we have 0.5 here, it will be in the middle, which [music] means that this would give us a value of five. So, if we ran this, look at the output, we got a five because
>
> `[6:42]` 0.5 is in the middle, and in the middle of a zero and 10 is five. Now, this is pretty cool and [music] can be used for quite a few things already, but we are going to be using lerp with C frames. So, I'm basically going to show you guys how to make a system where your [music] camera lerps or smoothly moves to a part, and as the part moves, then your camera will be able to follow that as well. So, once again, I will type up the script, and I'll explain everything when I'm done.
>
> `[7:47]` Okay, guys. So, here is our smooth camera script done. First off, we have a smoothness variable, which basically controls how laggy the camera feels. So, the lower this number is, the smoother or I meant slower. The slower it is to catch up, and the faster this number, it is faster and snaps to the position faster. Now, this offset is where the camera sits relative to the part. So, [music] zero studs on the axis, five studs up, and then 15 studs back. And then here, we are >> [music] >> using run service bind to render step, which is pre-render. We give it the name of smooth camera, we give it the priority of the cam the render priority of camera.value + 1, so it runs just after Roblox's default camera update, so it overrides it. And then we have a function here that runs every frame. So, we're checking if the root part exists, and if it does, then we are going to change the camera type >> [music]
>
> `[8:47]` >> to scriptable so we can set it ourself, and we get a target C frame here, which makes a new C frame, and makes it so that the uh position is to the part's position with the offset, and then we make it so the orientation of the C frame is the part's position, so the camera will look at the part's position. Now, this alpha variable, which I just seen I spelled wrong, so let me change that. This alpha variable is very important, and it is the key to making this basically all work and make it frame rate independent. [music] So, this math.pow math.power, this shrinks the smoothness value based on how much time has passed [music] this frame, which is what delta time is. And so, we take this and we subtract it from one, so then we can use it in lerp, which as I said before, it has an alpha uh number that is between zero and one. So, the result of this alpha is a number
>
> `[9:49]` between zero and one, and so closer to zero means that we barely move the camera or barely change, and closer to one mean it snaps more. >> [music] >> And then we come down here and lerp the camera CFrame. So, we have the camera CFrame, we set it equal to itself, and then we call lerp. So, target CFrame is where we want to go, and alpha, which I just explained, decides [music] how far to travel between the two points in this frame. So, then every frame the camera gets a little closer, but it never fully snaps, which makes it look smooth and >> [music] >> not snappy. And so, also if you guys want to know what this does, if we do not find the root part, then it just resets the camera's type back to custom, which is the default >> [music] >> Roblox camera system. Now, I am going to change one thing before I test this, and that is I'm going to make it so it waits for the humanoid root part just like this, just so it doesn't error cuz it loads in
>
> `[10:50]` too fast. So, now when we test this, I also inserted a script a a local script to make this part go in random directions just to show you guys this. And so, as you can see, our camera goes with the part [music] and smoothly goes with it. If we wanted to just do this in normal play test, then as you can see, our camera goes to the part, and [music] as the part moves, the camera follows it. And we can change some of the variables, so 0.05, see, it's a little bit laggier, a little bit slower. And so, there we go. There is our smooth lerp camera system.
>
> **[11:39] Bezier Curves**
>
> `[11:39]` Okay, guys. So, the next topic is once again something I have covered on the channel a couple times already, but I will cover it again, and that is Bezier curves. And so, the curve I am going to show you guys is a quadratic Bezier curve. So, if you've already seen my video on Bezier curves, you know that a quadratic Bezier curve is a Bezier curve with three points. So, you have the start and end point, and then you have one midpoint. And also, if you've seen my Bezier curve video, you would know that a curve with four points or four control points is called a cubic Bezier curve, but that is not what we are going to cover right now. And you guys know the drill, I will type out the script, and I will explain it at the end. >> [music]
>
> `[12:58]` >> Okay, guys. So, here is our script done. Now, before I actually explain the script, I forgot to show you guys what I have set up here. So, here I have a part which will move across these points we have here, which also has a trail. And then I have my second mid or control point, which is my midpoint, and then [music] the end point. So, we're going to use these three points to create a quadratic Bezier curve. So, here I have a duration set of 1.5 seconds, a connection we'll set to the run service event, and then once again elapsed time. [music] And then here is a quadratic Bezier curve formula. Now, this can look different, [music] but this is the way I'm doing it, and basically all I did was search up quadratic Bezier curve formula in the Google, and I just copied it over and made it so it's usable in Roblox. So, I just turned it into a function that you can see here. Now, then I'm doing this just so we can
>
> `[14:00]` see the effect a couple of times. So, when there is input detected in user input service, and if the key code is E, so we're pressing the E key, then we're going to play the effect. So, this function will run. So, every time we reset the elapsed time, which basically resets the effect and sets the part's position back to the start position. And then once again, you see run service pre-render, which runs every frame. We add the delta time to the elapsed time, and then there is that same alpha variable, which we clamp between value zero and one. And here is where we take the duration into account. So, we take the elapsed time divided by duration, which is how we apply the duration variable. So, then we have our alpha variable, and then we feed all of our values into the Bezier function. So, the Bezier function gives us the vector with to [music] which to position the part along the curve. So, here we have our first point, P0, which is the start, [music] our midpoint
>
> `[15:02]` position, which is P1, and then our end position, which is P2, and then our alpha, which is the number between zero and one that tells us how far along we are in the curve. So, then since we clamp the alpha to be zero and one, if the alpha is at one or greater than one in any way possible, which isn't going to be, then we are going to stop moving the part, which we just disconnect the connection, which basically makes it so this no longer runs and sets it to nil. So, that [music] is our entire script. And if we were to play test this, and we are going to press E, you will see that this part moves in a curve and goes to the final position just like that. Now, the cool thing about this is we can control our midpoint, and we will have a different behavior with our part. So, it will be pulled more to the left, like you can see there, which is very, very cool. Can even move our green part in a
>
> `[16:03]` different way. And there we go. That is very, very cool.
>
> **[16:11] Easing Functions (easings.net)**
>
> `[16:11]` Now, this system is pretty cool already, but now I want to show you guys how you can use easing functions along with everything I've showed you guys so far. So, I'm going to show you guys a few different easing functions and a very cool website I use to get these easing functions, and how to put them in this script. So, I would like to present to you guys [music] easings.net. This website is how we can find whatever easing function we want to use in our system. So, as you can see here, we can hover over all the different ones, and it shows you how they work, and how fast they move, and everything like that. And if we want to look into more of a function, we can just click on it, and it gives us all of this information on it, a gradient. Now, the one thing I'm looking at the most is the math function you [music] see down here, which is in TypeScript, but we can easily turn it into a format we can use in Roblox Studio.
>
> `[17:12]` So, it's a very cool website, not sponsored, by the way. Very cool website that I use quite regularly to get more easing functions and find the right one for my systems. All right. So, I'm going to go ahead and use the ease in court easing function. And so, [music] that basically just makes it so it gets faster over time. So, if I were to copy this over to Roblox, this is pretty simple. So, ease in court >> [music] >> takes in X, which is a number, and then returns a number. This is just basically multiplying X four times, so it gets faster over time. So, there is the ease in court function straight from the website. And how to make this work is we basically just send alpha into the function, and that's as simple as it gets. So, eased alpha is equal to ease in court, and then alpha, and then instead of alpha, we send in eased alpha. Play test our game.
>
> `[18:15]` Press E, and as you can see, it gets faster over time, and we can check that again. I don't think this updates very much, cuz we would have to be at a new position. Oh, yeah. Okay, never mind. But, as you can tell, very, very cool. It speeds up over time. Let me go ahead and check another one for you guys. Okay, so I have another one copied over, which is ease in out elastic, and can play test this. And we're going to press E. Certainly doesn't look as good, but the ease in out elastic function basically has that little stutter, which means it goes back and then it overshoots the target a little bit, and it goes really fast in the middle. So, that's what ease in out elastic looks like, but there is all those other easing functions you guys can play with over on easings.net.
>
> **[19:10] math.noise()**
>
> `[19:10]` Okay, guys. So, the last thing I am going to cover in this video is something I have done on the channel, and that is math.noise. So, I have made two of videos on making effects in math.noise, and one of them was from a while back ago, I think almost two years ago now, which definitely go check out that video. And also, I heavily recommend if you are interested in math.noise and making more effects with those, >> [music] >> I have a more recent video going over loads of effects with math.noise that could be used in your games, and you could learn a lot from that. So, another effect that I just came up with on the spot is a [music] lightning wiggle beam effect. Like, you guys might find it cool, but I'm going to insert a script, [music] and I'll just type this out real quick. Okay, guys. So, here is the script every
>
> `[20:11]` frame. Once again, adding delta time to our elapsed time, and then we have an offset variable, which is math.noise, and we send in our elapsed time * 10. So, what we are doing here is multiplying this 10 multiplier to elapsed time. So, [music] the 10 is basically just making it wiggle more, basically. And then, when we multiply two, just gives us a bigger range. So, if we didn't have this two here that we multiplied by, then the beam wouldn't bend as much. [music] So, that is why we multiply these values so we can actually see what's happening and make it look nice. So, then we set the curve size zero [music] to the offset and curve size one to the negative offset. And if you guys don't know, curve size zero is how much the beam curves at the start point or more toward the start point, and size one is how much [music] it curves toward its end point. So, setting one
>
> `[21:12]` to a offset and the other to the negative offset means that they always curve in opposite directions, so it makes it look natural and all good. So, go ahead, play test your game. And as you can see, we have a cool [music] beam wiggle effect, which might maybe lightning or [music] rope swing or maybe might be used in some type of way, but it's just random movement. Another cool example of what you can use [music] with math.noise aside from what I have already shown you guys. So, there we go.
>
> **[21:44] Outro**
>
> `[21:44]` And so, yeah, guys. This was today's video. If you guys did learn something from this video, or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video, and peace.
