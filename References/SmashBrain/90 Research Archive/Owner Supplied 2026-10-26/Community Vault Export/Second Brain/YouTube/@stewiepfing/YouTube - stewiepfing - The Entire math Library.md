> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "The Entire math Library"
tags: [source/youtube, lesson/video, reference]
original_title: "I Covered The ENTIRE Roblox Math Library in 30 Minutes | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=v-uvMfiSFlI
date: 2026-06-07
duration: "30:55"
duration_seconds: 1855
video_id: "v-uvMfiSFlI"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "covers every math function and constant, from clamp and floor through randomness, trig, lerp and map, noise, frexp and ldexp, with use cases"
---

# The Entire math Library

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=v-uvMfiSFlI) · 2026-06-07 · 30:55

![[stewiepfing-v-uvMfiSFlI-01.jpg|320]]

## Summary

A full reference pass over Luau's `math` library, grouped by how often you'll use it. Everyday functions: `abs`, `floor`, `ceil`, `round`, `clamp`, `min`, `max`, `sign`. Randomness: `math.random` and `math.randomseed` (he prefers `Random.new`). Angles: `rad`, `deg`, `sin`, `cos`, `tan`, `atan2`. Advanced utilities: `sqrt`, `pow`, `exp`, `log`, `fmod`, `modf`, `lerp`, `map`. Procedural generation with `math.noise`. Rarely used: `frexp`, `ldexp`, `isnan`, `isinf`, `isfinite`, hyperbolic functions. Constants: `pi`, `tau`, `huge`, `e`, `phi`, `sqrt2`, `nan`.

## Key steps

1. Clamp anything a player can influence: `math.clamp(value, min, max)`.
2. Convert degrees with `math.rad` before calling trig functions or `CFrame.Angles`.
3. Use `math.atan2(dy, dx)` for the angle toward a point. It handles every quadrant.
4. Use `math.lerp(a, b, t)` for blending and `math.map(x, inMin, inMax, outMin, outMax)` to remap ranges, for example distance to volume.
5. Use `math.noise(x, y, z)` with scaled, non-integer inputs for smooth terrain or wobble.
6. Guard divisions and user input with `math.isnan` and `math.isfinite`.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `math.clamp`
- `math.floor / math.ceil / math.round`
- `math.abs / math.sign`
- `math.random / math.randomseed`
- `math.rad / math.deg`
- `math.sin / math.cos / math.tan / math.atan2`
- `math.sqrt / math.pow / math.exp / math.log`
- `math.fmod / math.modf`
- `math.lerp`
- `math.map`
- `math.noise`
- `math.frexp / math.ldexp`
- `math.isnan / math.isinf / math.isfinite`
- `math.pi / math.tau / math.huge / math.e / math.phi / math.sqrt2`

## Gotchas

- `math.noise` returns 0 at integer coordinates. Divide your inputs by a scale such as 0.1 or 7.3.
- `math.random()` shares one global generator. Use `Random.new()` objects for isolated or seeded streams.
- `math.round` rounds half away from zero, so -2.5 becomes -3.
- `math.fmod` keeps the sign of the dividend, while `%` follows the divisor, so they differ for negatives.
- NaN is not equal to itself (`x ~= x`). One bad division can poison every later value.

## Example (original Luau, not the creator's code)

```lua
-- Distance-based sound volume and a smooth bobbing light, using math utilities
local RunService = game:GetService("RunService")
local light = workspace:WaitForChild("Lantern") :: BasePart
local sound = light:WaitForChild("Hum") :: Sound
local camera = workspace.CurrentCamera
local baseY = light.Position.Y

RunService.RenderStepped:Connect(function()
	local t = os.clock()
	local dist = (camera.CFrame.Position - light.Position).Magnitude
	-- 5 studs -> full volume, 60 studs -> silent
	sound.Volume = math.clamp(math.map(dist, 5, 60, 1, 0), 0, 1)

	local wobble = math.noise(t * 0.7, 0.5) * 0.4        -- smooth randomness
	local bob = math.sin(t * math.tau * 0.5) * 0.25       -- one bob every 2 s
	light.Position = Vector3.new(light.Position.X, baseY + bob + wobble, light.Position.Z)
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=0s) Intro
- [0:24](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=24s) Everyday Math Functions
- [4:34](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=274s) Randomness
- [5:46](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=346s) Angles & Rotation (Trigonometry)
- [10:48](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=648s) Advanced Math Utils
- [20:18](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=1218s) Procedural Generation
- [21:50](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=1310s) Rarely Used Math Functions
- [26:43](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=1603s) Math Properties (Constants)
- [30:40](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=1840s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:32](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=32s)**

![[stewiepfing-v-uvMfiSFlI-01.jpg]]

**[5:54](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=354s)**

![[stewiepfing-v-uvMfiSFlI-02.jpg]]

**[10:56](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=656s)**

![[stewiepfing-v-uvMfiSFlI-03.jpg]]

**[20:26](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=1226s)**

![[stewiepfing-v-uvMfiSFlI-04.jpg]]

**[26:51](https://www.youtube.com/watch?v=v-uvMfiSFlI&t=1611s)**

![[stewiepfing-v-uvMfiSFlI-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Trigonometry for Roblox Scripting]]
- [[YouTube - stewiepfing - The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise]]
- [[YouTube - stewiepfing - Predictable RNG and Better Randomness]]
- [[YouTube - stewiepfing - Sigmoids for Probability, Damage Dropoff and Loot]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Procedural Generation and Terrain

**In the vault:**

- Luau math Library
- math.noise
- Random
- Vector3 Math

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're going to go over every function and property in Roblox's math library from commonly used functions like math.clamp and math.floor all the way to more advanced functions like math.ldexp and math.fmod. Now, before you click off because you heard the word math, most of these functions are actually a lot simpler than they sound and many of them can help you in ways you wouldn't expect.
>
> **[0:24] Everyday Math Functions**
>
> `[0:24]` Now, let's start off with the everyday math functions. These are functions you use the most in practice and overall see a lot in code. So, the first one in this category is math.absolute and this stands for absolute value. And if you don't know what the absolute value of a number is, it is how far away from zero that number is. And so, basically, whatever number you put in here will always be positive because if we sent in [music] a -15 in here, this function would give us 15 because -15 is 15 away from zero. So, basically, the absolute value of a number is always going to be the positive of that number. And one use case I can think of just off the top of my head is if you want a distance or score to be always positive, then you can send [music] it through math.absolute and then you'll have the positive of that number. The next function is math.floor, which when you send in a number here, this rounds a number down it to the nearest whole number. So, for example, if we were to send in 8.9 in math.floor,
>
> `[1:25]` then this would just become eight even though it is 8.9 and it's almost nine. And so, similar to this is also math.ceil or ceiling. If we were to send in 8.1 here, then this would give us nine because this rounds up to the nearest whole number. And so, if neither of those rounding functions suit your needs, then there is also math.round, which just rounds the number to the nearest whole number. So, if we send in 8.4, then this would give us eight and if we we to send in 8.5, then this would give us nine, so it doesn't round automatically round up or round down, just round it to the nearest whole number. [music] And another function that you see a lot is math.clamp. What this function does is it keeps a number in between [music] a minimum value and a maximum value. So, for example, if we were to send in 150 as our X and the minimum was zero [music] and the maximum is 100, what this function would return is a number
>
> `[2:25]` of 100 because if the X number is greater than the maximum number, then the X number from this function is automatically going to be 100. And if it's less than zero, [music] then the number from this function will automatically reset to zero. And you guys have seen this in my videos as well. You have more than likely seen me use it so that I have a time variable here and then also a zero-to-one number here so that it just stays in between zero and one for my animations. Another use case is progression bars or even health bars, so it doesn't go under the certain health and over the maximum health your character can have, so very cool function. Okay, so these next two are very similar to each other, but they are math.min or minimum and also math.max. So, what these give us is math.min returns the smallest number among the arguments that we send in. So, if we were to send in something like two, five, 10, 15, maybe
>
> `[3:27]` 17, eight, [music] nine, this would give us a number of two because two is the smallest number in this list and same thing for max. If we were to have this same exact list here, then this would give us a number of 17. And so, math.max might be really useful for finding the highest score in a number of player scores or math.minimum is, you know, just finding the lowest amount in [music] a table. And so, the last function in this category is math.sign. So, this will [music] return us one if the number that we send in here is positive, it will give us negative one if X is negative, and zero [music] if X is exactly zero. So, for example, if we were to send in -7 here into math.sign, [music] this would give us -1 because it is negative. And if we were to give a zero, then it would give us zero. And any positive number, it would return us one. So, this is just a cool way to check if a number is zero, if it's positive, if
>
> `[4:29]` it's negative, this is how you can do it with math.sign.
>
> **[4:34] Randomness**
>
> `[4:34]` Okay, so the next section of functions is randomness. Now, if you watched my previous video, you would know I'm not a huge fan of these, and there are multiple reasons for it, but they are still in the math library, so I will still go [music] over them. And so, the first function we have is math.random, which if you don't send in a minimum or a maximum value to math.random, then it will give us a random number between [music] zero and one. Or we can send in a certain range ourselves, so maybe between zero [music] and 10, and this will give us a pseudo-random number between zero and 10, which, you know, don't use this. You should use random.new objects and add entropy, but anyways, there's also with this math.randomseed because we need a seed for a pseudo-random number generator. So, math.randomseed is how you can set the global seed for math.random, and this can be any number. And be aware, if you have a seed of, say, 50, and you reuse that seed, you will get the same numbers, same output of numbers every
>
> `[5:35]` time you call math.random. So, another reason why you shouldn't use these two functions and why you should look at my other video, but they are here and still in the math library, but there we go.
>
> **[5:46] Angles & Rotation (Trigonometry)**
>
> `[5:46]` Okay, so the next section we have is angles and rotation and a little bit of trigonometry. So, to start it off, we have math.rad or radians. And what this does is it converts degrees into radians. And so, degrees and radians are a way to describe the measure of an angle, but most functions in Roblox, especially the trigonometry functions, require radians. So, you might be using this quite a bit because you need to convert degrees into radians. And so, if you want to learn more about what radians are, then you can go check out my trigonometry video where I explain that in depth with radians and degrees and the trigonometric functions. But, if you want a little example, 180° gives us about 3.14159 radians, which is also pi. And so, the opposite of math.rad is then math.degrees, which takes a angle in radians and gives us it in degrees. So, again,
>
> `[6:49]` if we were to send in math.pi here, which I haven't covered quite yet, but is the value of pi, which is 3.14159, then this would give us 180°. All right, so now let's get into some more trigonometry. So, we have math.sign, which returns the sign of an angle that is given in radians. And [music] so, this is a number between -1 and 1, or you can also scale that, but the base of it for a sign value is -1 and 1. [music] And sign, you can think of it as like the vertical position on the unit circle at a certain angle. And so, you see this a lot, and it's great for making things move up and down smoothly. For example, I've used it in pet systems and just so many of my animations. [music] This is an insane function. And another function that goes well with sign is math.cosine. So, same idea. This gives us the cosine of an angle X in radians, and this
>
> `[7:51]` result is also between -1 and 1, >> [music] >> but you can think of it like giving the horizontal position on the unit circle. And so, sine and cosine are used together for wave motion and circles and the all the circular animation that you see, you use sine and cosine together to create those magnificent animations. And so, again, a really useful function. And another trigonometric function is math.tangent. So, this, again, as you can tell, returns the tangent of an angle in radians. And what tangent is in trigonometry is is basically sine, a value of sine divided by cosine. So, this is a function that can produce [music] values outside of the range of -1 and 1, and even to infinity when cosine is uh zero, but tangent is most useful for slopes, or also you can use this with angles that have an incline.
>
> `[8:52]` And you don't usually see math.tangent that often, but it is still a very useful function that you can use for a lot of use cases, and so here is why Roblox has it in the math library. All right, so now let's get into the arc functions. And to start it off, we have math.arcsin, or also seen like this for Roblox. And so, this is just the inverse of sine. So, if you have a sine value between -1 [music] and 1, this function gives you the angle in radians that produced that angle. So, for example, if we were to send in a 0.5 here, this would return us [music] the amount of radians that makes up this sine value. So, use this if you have a sine value and you just want to know what it is in radians and then you can also convert that into degrees. So, very, very cool. And these other two functions are very similar to arc sine. We have math. arc
>
> `[9:53]` cosine and then also math. arc tangent. So, these do the same things. You send in a cosine value and it gives you the angle in radians that made that cosine and also same thing for the tangent. And so you guys might also have seen math. arc tangent two. And so what are the differences between these two? Well, first of all, you can see that arc tangent just has one single number and arc tangent two takes a Y and an X number. So, basically, the regular arc tangent returns an angle between -90 and 90° and so that is limited to the first and second quadrants of the unit circle [music] and so by having this Y and X value here, arc tangent two can give us a value from -180° to 180°. So, then we can have an angle that spans the entire circle. Okay,
>
> **[10:48] Advanced Math Utils**
>
> `[10:48]` guys, so now let's get into the advanced math utilities and so all of these functions have to deal with math and are a little bit more advanced for some of you that don't know about all of the math. So, to start it off, we have math. square root, which just returns the square root [music] of X, which is the number we send in. So, for example, if you were to send in 16, >> [music] >> then the square root of 16 is four. And so, if you really don't know what square roots are, you can also think of it as like what number [music] times itself gives this number and so since 4 * 4 = 16, the [music] square root of 16 is four. And you would most likely see this function in formulas like distance calculations and so that is where you would normally seen this or at least that's where I've seen it the most. So, [music] there is math.sqrt. There is math.pow which is also known as math.power [music] and so this raises X to the power of Y and [music] so this is also the same
>
> `[11:49]` thing as having the little I forgot what you'd call this uh character but it's where you hold down shift and then press six on your keyboard. That's how you get this but it's basically the same thing. So, if you were to say one to the power of literally one >> [laughter] >> and you would order to have one and one in here then this is just the same thing but Roblox has a math function for it. But this is how you would basically use exponents in Roblox Studio. And now we have math.exp or also exponential. So, this raises the number E or constant E to the power of the number we send in and so what E is, it's the constant called Euler's number and it's the base of natural logarithms. >> [music] >> And so for example, if we were to send in one here then that would just give us E or it would be the negative of that number and it's generally used for advanced math growth calculations and probability. And this is another one you
>
> `[12:49]` might not see too often but it's just a function Roblox has for us developers to use. And then there is math.log which is the logarithm function and so this just returns the logarithm of X and so by default this function has the base of E which I just talked about and that's called the natural log but you can give it a second argument, [music] the base and we can use that for a different base. So, for example, if we were to send in 110 then this would give us an answer of two because if you don't know what logarithms are, it's basically the opposite of exponents. 10 to the power of two is 100. So, that is why we would have an answer of two here. But, let's say we didn't have this second number in here, we just sent in 100, then this would use [music] the natural logarithm, and so this would give us about 4.605.
>
> `[13:50]` And so, you might want to use a natural logarithm if you want the exponential decay or growth modeling like in real applications or data scaling or anything like that with actual logarithms that are used in actual programming applications, and you can apply it here in Roblox as well with the log function. And so, another logarithm function is math.log10. This is the log base 10 logarithm, and so it just returns the base 10 logarithm of X. So, if we were to send in 1,000 here, then we would get three from this [music] because 10 to the power of three is 1,000. And so, we could do this with math.log X or whatever number we send in, and then put 10, but Roblox just provides us with math.log10 just for convenience, so there we go. And so, on the home stretch of this section, we have math.fmod, which I covered in the intro, and this
>
> `[14:50]` [music] is a floating-point modulo. So, it returns the remainder of dividing X by Y, and this is similar to when you do something like this using the modulo operator. How these are different is that [music] fmod keeps the sign of X, and the regular modulo operator keeps the sign of Y. So, what that means is if we just have regular positive numbers, right? We have 10 and three, >> [music] >> and same thing down here, 10 three And so, the result of this would be one because the remainder of 10 / 3 is one. And so, let's try it with negative numbers now. Let's say we had -10 and three. And same thing down here, if we were to [music] print this in the output, -10 three fmod would give us -1. The answer is negative because the first [music] number is negative.
>
> `[15:51]` And so, if we were to run the same thing down here, this would give us two because the answer is positive and the [music] second number is positive. So, those are the differences between these two. And if you guys are a little confused on why these are giving different numbers, well, the reason is because these two differ on which multiple of three to use for this certain example. So, for fmod, it uses -9 because -9 is what you get when you fit three into -10 [music] exactly three times. And so, since -10 is one less than -9, then the remainder is -1. But, on the other hand down here for the regular modulo operator it uses -12 because it is the next lower multiple of three. And since -10 is two more than -12, then the remainder is two. And so, that is the difference between these two and how I got those numbers. [music]
>
> `[16:52]` Okay, so the last function in this category is math.modf. And so, what this does is it splits a number into its integer part [music] and fractional part. And so, what that means is if we sent in a number of 8.7 from this, we would get two numbers, [music] and those numbers would be the integer part and also the fraction part. >> [music] >> And so, what these would be is the integer part would be eight and the fraction [music] part would be point seven. Because the int part is the whole number here, which is eight, and the fraction part is the leftover part, which [music] is point seven. And so, again, if we were to have 5.25 then the integer part would be five and the fraction part would be point 25. So, that's a cool way you can break up [music] your number into the whole number or integer and then the decimal
>
> `[17:52]` [music] part of that number. So, there we go. Okay, I'm sorry, guys. I actually looked at my list wrong and that was not the final one. We still have two left and so, second to last one is math.lerp, which is linear interpolation. So, this mixes basically mixes between two numbers, A and B, by a fraction T. So, if T is zero, then you get A, and if T is one, then you get B. And T, if that was 0.1, then you get [music] the midpoint. And so, for example if we had a starting number of 10 and a B value of 20 and we had a T value of 0.5, which is any number between zero and one, then we would get a number of 15 because [music] 15 is the midway number between 10 and 20. And so, if we were to be 0.3, then it would be 13. And so, you guys get the idea. And you see lerp all the time with all sorts of smoothing animations of all
>
> `[18:55]` sorts of things in your games. And so, that is one way you can use this function, math.lerp, but that's just a basic example of how you can use it. Okay, so, the last function for this category is math.map, which is how you can map a value X in an input [music] range and it maps it to an output range. And so, basically in more simple terms, if X is halfway between in minimum and in maximum, then the result will be halfway between out minimum and out [music] maximum. So, for example, if we had an original value of five here, and then zero, 10, zero, and one, this or sorry, 100, this would give us a value of 50 because five is in between zero and 10, and so this would give us 50 because 50 is in between zero [music] and 100. And one actual in-game example
>
> `[19:58]` of this is you could map loudness of maybe like a sound to light brightness. That's just another cool thing you can maybe do with it, but again, math.map, very cool function of how you can map a range of a num- or a number in a range to another number in a different range. Okay, guys. So, now we're going to talk
>
> **[20:18] Procedural Generation**
>
> `[20:18]` about procedural generation using Roblox's implementation of Perlin noise. And so, that function is math.noise. And [music] so, we can send in an X, Y, and Z value here. And so, this generates smooth values using Perlin noise. And so, it returns usually a decimal number or a float between -1 and 1, but it can go beyond that as well. But, the same input always gives the same output. [music] And nearby values give similar outputs, which is how it creates a smooth-looking pattern. So, for example, if we were to send [music] in 1.5 and maybe 2.5 here, just for a 2D Perlin noise value, and we can print this and then print math.noise and just [music] change up the number just a little bit like maybe like 1.51 and so we're going to run this
>
> `[21:20]` and open up the output. As you can see we have these two numbers. Here we have one or 0.125 and then this longer decimal here which is kind of similar to this first number. And so this is more [music] how like procedural generation works where you see those hills and different stuff like that where they have the dips and the peaks. This is how we can create that because the numbers are similar to each other and it creates that smooth looking terrain or just any natural looking randomness in your games.
>
> **[21:50] Rarely Used Math Functions**
>
> `[21:50]` Okay, so now let's get into the rarely used math functions in Roblox Studio. Starting out we have math. I'm not too sure how you say it but it's f r e x p and it kind of looks complicated. But what it all basically does is it takes a number and splits it into two pieces. So the first piece is a smaller number and the second piece tells you how many times you need to multiply by two to get back to the original number. So for example if we have a smaller number here and then also the power and we have the function and we were to send in eight, this would return us 0.5 and four because if we took 0.5 times two to the fourth power then that would give us eight. And you can also think of it as like take this number eight and break it into
>
> `[22:52]` a smaller number and a power of two. And so the opposite of this is math.ldxp where instead of breaking a number at part, it puts it back together. So again, if we were to put in 0.5 for the smaller number and then four, then we would get the result of eight as you can see here cuz if we look back in here, uh if we have X which is 0.5 and we multiply that by two to the power of the second number which is four, then we would get eight here. And if I'm being honest to you guys, I've never used these two functions in my life and in my opinion, they are lower level functions that mainly exist because Roblox's math library is based on standard math libraries used in other programming languages. So you know, you might not ever use these, but the more you know, that's how these work. And so now we have the three hyperbolic functions which are math. sign with the
>
> `[23:54]` H at the end. We also [music] then have math with the cosine with the H on the end and then math. tangent with the H on the end and I believe what they're recommending here doesn't actually exist in Roblox. They do not have the inverse hyperbolic functions. So we have these three. And so they're called hyperbolic functions and they're related to sine, cosine, and tangent, but instead of them being based on circles for trigonometry, they're based on a shape called a hyperbola. And so if you want a quick rundown, hyperbolic sine is kind of like sine, but except the bit just smoothly going between -1 and 1, it keeps growing larger and larger as the input increases. And cosine or hyperbolic cosine is similar to the sine one, it's just it has a different starting or offset. And it will just keep growing larger and larger. And then we have the hyperbolic tangent which is probably the most useful one. Unlike sine and cosine,
>
> `[24:54]` it is actually bounded. So tangent is bounded. So, no matter how large the number you send in here, the value that you get from it will never be below -1 or go beyond 1. And so, now you guys might be wondering what is the difference between hyperbolic tangent and the regular sine and cosine functions? Well, the thing is sine and cosine repeat forever, while hyperbolic tangent eventually will settle near a limit and it will stop changing as much. [music] So, the bigger the value send into the tangent one here, it gets closer and closer to -1. So, instead of it oscillating like sine and cosine, it will just eventually level off. All right. And to end off the rarely used functions, we have math.isFinite. We then have math.isInfinite. We then have math.isNaN. So, starting out with math.isFinite,
>
> `[25:55]` [music] this will return true if the number we send in here x, it will return true if x is either is neither infinite nor not a number. Otherwise, it will be false. And so, this is useful if you are checking if the number is a normal finite number. We then have math.isInfinite. And so, this will return true if x is infinite like math.huge, which I will cover here pretty soon, or negative math.huge. Otherwise, this will be false. So, you can check if the number is quote-unquote infinite. And then we have math.isNaN or is not a number. So, this will return true if x is not a number and will return false if is not.
>
> **[26:43] Math Properties (Constants)**
>
> `[26:43]` Okay, guys. So, now the last section of this video is the math constants or properties of of math library. So, to start off, we have math.pi, which is pretty obvious. This gives us the value of pi, which is 3.14159, etc. And so, it's what you would use in trigonometry, and it's just a fundamental circle constant. And [music] similar to this, we have math.tau, or tau, I'm not too sure how to >> [music] >> actually pronounce it, but it is another Greek uh letter in the alphabet in the Greek alphabet, similar to pi, but it just gives us 2 * pi, which would then be 6.283, etc. >> [music] >> And so, you can just type this instead of having to say 2 * math.pi, like so. So, that is a constant you can use there. And also, this, as I just mentioned, is 6.28, which is then 6.28 radians. So, there you go.
>
> `[27:43]` And then, we have math.e, which is Euler's number, and that is about 2.718, and as I mentioned before with the logarithms, it is the base of natural logarithms. And so, there's not much else to this constant. You use it for stuff like exponential decay, or even damped spring physics, and other exponential formulas, but that is about it for math.e. The next constant is math.phi, which is another Greek letter in the Greek alphabet, and it is known as the golden ratio, and it's approximately 1.61, etc. And it's mostly used in geometry and art. And if I'm being honest, I've never used it in my life, but it's there. All right, so we're getting closer to the end, but the next constant is math.sqrt2. And so, this is the constant that represents the square root of 2, which is about 1.414.
>
> `[28:45]` >> [music] >> And so, again, just another constant that Roblox has, so you don't need to type it out if you need it. And I believe this is used in squares if you want to find the diagonal. And you can also use it in vector normalization in 2D spaces. So, pretty pretty cool function. I also just realized I haven't been putting the previous ones down for this category. So, now those are back. But, >> [laughter] >> the next constant is math.huge. And so, I went over this earlier. It is the I guess infinite number in Roblox, but it basically just represents positive infinity >> [music] >> and a value larger than any other number that you can ever think of. And it is basically 1 / 0. And I mean, you could put 1 / 0, but we still have math.huge, so we can use that and we can make it negative if we want negative infinity, basically. But, you can use it for body movers. I know I've used it before in physics, like the old body movers.
>
> `[29:45]` >> [music] >> And you can also just check if a number is somehow greater or overflowed to infinity. So, there is math.huge. Okay, so I'm going to really quick cover this last constant because just in case there was lightning strike outside of my house and I lose this entire recording, I'm going to cover the last constant, which is math.nan. Which is not a number. And so, this is used to indicate an undefined or unrepresentable number. And so, for example, 0 / 0 or taking the square root of a negative number. So, you can use it if you need to mark data that is invalid, so like numeric data that is invalid, or just detect calculation in scripts. Last property, math.nan or nan, however you want to say it. There we go. [music]
>
> **[30:40] Outro**
>
> `[30:40]` And so, yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
