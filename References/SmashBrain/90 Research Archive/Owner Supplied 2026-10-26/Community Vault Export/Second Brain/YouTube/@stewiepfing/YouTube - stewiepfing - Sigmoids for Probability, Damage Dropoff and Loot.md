> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Sigmoids for Probability, Damage Dropoff and Loot"
tags: [source/youtube, lesson/video]
original_title: "Sigmoids... Why Big Devs Use Them | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=7DisaruqPPg
date: 2026-03-01
duration: "28:44"
duration_seconds: 1724
video_id: "7DisaruqPPg"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains the sigmoid S-curve and builds three practical systems: level-based success chance, shotgun damage dropoff and level-weighted loot tables"
---

# Sigmoids for Probability, Damage Dropoff and Loot

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=7DisaruqPPg) · 2026-03-01 · 28:44

![[stewiepfing-7DisaruqPPg-01.jpg|320]]

## Summary

A sigmoid `1 / (1 + e^(-x))` maps any input onto a smooth S-curve between 0 and 1: slow start, fast middle, slow finish. He touches on its role in neural networks and on mapping and transitions (a tween alternative), then focuses on game balance. (1) Success chance that rises with player level and levels off instead of reaching 100%. (2) Shotgun damage that holds up close, drops fast at mid range and tails off far away. (3) A loot table whose rare-item weights grow smoothly with level. He cites a well-known developer using sigmoids for probability.

## Key steps

1. Write `sigmoid(x) = 1 / (1 + math.exp(-x))`.
2. Shift and scale it: `sigmoid((input - midpoint) / steepness)` puts the 50% point at `midpoint`. A smaller steepness gives a sharper curve.
3. Remap the 0 to 1 output to your range, for example `minChance + (maxChance - minChance) * s`.
4. Damage dropoff: use `1 - sigmoid((distance - falloffStart) / k)` as a multiplier.
5. Loot: multiply each rare item's base weight by `1 + bonus * sigmoid((level - L) / k)` and roll weighted on the server.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `math.exp`
- `math.clamp`
- `math.map`
- `Random:NextNumber`
- `Humanoid:TakeDamage`

## Gotchas

- `math.exp` overflows for large negative inputs. Clamp x to about ±40 first.
- A sigmoid never reaches exactly 0 or 1. Clamp the output if you need hard limits.
- Tune midpoint and steepness with a quick printed table of inputs to outputs before shipping.
- All gameplay probabilities must be computed on the server.

## Example (original Luau, not the creator's code)

```lua
local function sigmoid(x: number): number
	x = math.clamp(x, -40, 40)
	return 1 / (1 + math.exp(-x))
end

-- Shotgun damage: full damage to ~8 studs, half at 15, near zero by 25
local function shotgunDamage(base: number, distance: number): number
	local falloff = 1 - sigmoid((distance - 15) / 2.5)
	return base * falloff
end

-- Success chance from 20% to 90% centred on level 30
local function craftChance(level: number): number
	return 0.2 + (0.9 - 0.2) * sigmoid((level - 30) / 6)
end

for _, d in { 5, 10, 15, 20, 25 } do
	print(d, math.round(shotgunDamage(40, d)))
end
print(string.format("%.0f%%", craftChance(30) * 100)) --> 55%
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=7DisaruqPPg&t=0s) Intro
- [0:17](https://www.youtube.com/watch?v=7DisaruqPPg&t=17s) Sigmoids Explained
- [3:09](https://www.youtube.com/watch?v=7DisaruqPPg&t=189s) Machine Learning
- [3:47](https://www.youtube.com/watch?v=7DisaruqPPg&t=227s) Mapping & Transitions
- [9:41](https://www.youtube.com/watch?v=7DisaruqPPg&t=581s) Probability
- [12:36](https://www.youtube.com/watch?v=7DisaruqPPg&t=756s) Probability Example
- [15:51](https://www.youtube.com/watch?v=7DisaruqPPg&t=951s) Damage Dropoff
- [19:44](https://www.youtube.com/watch?v=7DisaruqPPg&t=1184s) Luckier Loot
- [28:28](https://www.youtube.com/watch?v=7DisaruqPPg&t=1708s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:25](https://www.youtube.com/watch?v=7DisaruqPPg&t=25s)**

![[stewiepfing-7DisaruqPPg-01.jpg]]

**[3:55](https://www.youtube.com/watch?v=7DisaruqPPg&t=235s)**

![[stewiepfing-7DisaruqPPg-02.jpg]]

**[9:49](https://www.youtube.com/watch?v=7DisaruqPPg&t=589s)**

![[stewiepfing-7DisaruqPPg-03.jpg]]

**[12:44](https://www.youtube.com/watch?v=7DisaruqPPg&t=764s)**

![[stewiepfing-7DisaruqPPg-04.jpg]]

**[19:52](https://www.youtube.com/watch?v=7DisaruqPPg&t=1192s)**

![[stewiepfing-7DisaruqPPg-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Predictable RNG and Better Randomness]]
- [[YouTube - stewiepfing - The Entire math Library]]
- [[YouTube - stewiepfing - The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise]]

**Skill hubs:**

- Skill - Game Design
- Skill - Scripting (Luau)

**In the vault:**

- Luau math Library
- Random
- Guide - Tools and Combat Hitboxes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're going to talk about a powerful function with an interesting but simple name, the sigmoid. What are they? What can they do? And how do you use them in Roblox Studio? And I'll even show you how a major Roblox developer used it in one of their games. So, let's
>
> **[0:17] Sigmoids Explained**
>
> `[0:17]` say you're making a game and you want something to feel natural, like smooth UI scaling, balance probability, or gradual power scaling. [music] Obviously, you don't want this to change instantly. You want it to start slow, speed up, and then slow down again. And this exact behavior is something we can find in a singular function [music] called the sigmoid function. And this is a simple formula that maps any input value into a smooth sshaped curve between 0 and one. And it might sound a little bit complicated, but what all that really means is that no matter how big or small your input is, the output will always smoothly move between 0 and one for a default sigmoid. And so if the input is more negative then the result is closer to zero. And if the input is more positive then the result is closer to one. And obviously right in the middle would be 0.5. [music] Now compare that to something linear. A linear function increases at a constant rate and it goes up evenly the entire time. But the sigmoid doesn't do this.
>
> `[1:18]` As I said it starts slow, speeds up in the middle and then slows down again at the top. And so this behavior is what makes things feel natural. So now let's talk about some examples in games. So let's say you're increasing a player's luck stat. And if you were to increase the probability linearly, it might get overpowered really fast. But with the sigmoid, it feels more natural with the upgrades. Another example is enemy aggression. You don't want an enemy in your game to instantly be aggressive. You want it to slowly ramp up, maybe as the player gets closer or as the player does an action. And so those are two examples of how you can use sigmoids in your games. The formula for a sigmoid looks a little something like this. And since you're watching this do a thing video, you are probably a Roblox developer and you care more about this right here. This is a basic sigmoid in Roblox Studio. It's
>
> `[2:19]` pretty simple, but let's still break apart each piece and explain it. So, math.exp this function just takes Oilers's number, which is the e, which is approximately equal to 2.718. It takes that raised to the power ofx, and [music] then we add one to this so that the bottom of the fraction is always at least one. And so, this is what keeps the output from ever reaching or exceeding one. And then dividing by one or dividing one by something that's always greater than one means your result is always less than one. [music] And since nothing here can go negative, it's always going to be greater than zero. So the whole formula is essentially a fence as you can think of it and it keeps the output trapped between 0 and one no matter what goes in. So now let's get into some actual
>
> **[3:09] Machine Learning**
>
> `[3:11]` code examples and use cases [music] of sigmoid. So, first off, there is machine learning. Sigmoids are very essential activation functions for neural network libraries. And I'm not going to go in depth about this because I found a 2hour long live stream by Mr. Module script making a neural network [music] and everything that goes into it. And you can even see the sigmoid function and everything in that live stream. And I would highly recommend if you're interested in that, go ahead and check that out because there is a lot of info in that live stream. But that is one use case of a sigmoid. Now, another thing
>
> **[3:47] Mapping & Transitions**
>
> `[3:49]` that is possible with sigmoids is transitions. And now for most use cases, you are going to be using tween service or run service for most scenarios for your transitions. And also I have a video on why run service can be better than tween service in some systems. But anyways, in most [music] scenarios, you will be using run surface between service. But something you can do as an example is map stamina in a sprinting system to a speed multiplier using a sigmoid. I'm going to go ahead and insert a local script in my starter player script, and I will type up this script, and I will explain everything when I'm done. Heat. Heat.
>
> `[5:08]` Okay guys, so here is our sprinting script. One thing I did forget to do, and what you should always do is set the walk speed of the humanoid on the server and not the client. So, I'm just going to go ahead and change that. So and then we will set that player's character's humanoid equal to that. Just like that. And so then there we go. All right. So now let's get into how this script actually [music] works. So we have our sigmoid function and then we have a function called get speed from stamina. So this just gives us the sigmoid speed curve [music] and this changes on what our current stamina is. So it's basically going to
>
> `[6:10]` give us the speed for whatever amount of stamina that our player has. So this x here will be sent to a sigmoid and the math here in this [music] is the -50 subtracted from the current stamina. This centers the curve. So x for example if stamina was 50 then x becomes zero which would then give us 50% speed and then multiplying it by 0.1 stretches this curve. And so then it's just I guess an easier way to put it is it glides across the full [music] uh stamina range. So then it's a lot more smooth and it doesn't snap. [music] And then down here in our input, so when there is input, we're checking if it is the left shift. And if it is, then we're going to enable sprinting. And same thing when input is ended, then we're going to set sprinting to false. And then every frame in a pre-render we set the stamina depending on some values. So
>
> `[7:13]` here we have delta time and that is very crucial because that is the time in seconds since the last frame and it's a very small number. So we mainly use delta time for [music] stamina drain and recovery because it's going to work regardless of the frame rate. [music] And so here if we are sprinting then we're going to decrease the stamina by delta time times 20. So this [music] is 20 units per second. So that means that if we were at 100 stamina then it would deplete in 5 seconds. [music] And then if we aren't then we're going to recover the stamina by adding delta time and multiplying it by [music] 10. So then it would take 10 seconds to fully recharge because you know if you take 100 divid by 10 then it's 10. And so we put this in math domax and math.min so that it can't go above 100 or below zero.
>
> `[8:16]` So then down here we get our speed multiplier for our current stamina. And then [music] we fire to the server to change that character's humanoid walk speed. And so when you go ahead and play test your game, as you can see, we are running pretty fast. And then when we hold down shift, over time, our character gets slower and slower until we are running at this speed. And we're very slow. So I'm going to let go of shift. And then our stamina starts to go back up again. Now, why I am running pretty fast is because when we set the walk speed, I am multiplying the speed multiplier by 24. and then also adding eight here. So, which would mean that the max speed is 32. So, you guys could just see the speed better. Now, if you were just doing regular basic Roblox default settings, then you would say eight because the default walk speed is 16. So, then we would have 8 and 8, which would give you about the same walk speed. But, as I said earlier, that was
>
> `[9:18]` a larger number. So, that is why I'm walking this fast. But, as you guys can see, it is working very fine. And and if you guys are concerned about some performance with this because it's firing every frame, you could change this so it isn't firing every frame or there is the option of unreliable remote events. But overall, it is better to set it on the server because of security.
>
> **[9:41] Probability**
>
> `[9:41]` Now the main use cases of sigmoids mainly involve probability and calculating the probability of an event occurring based on an input score or calculating a value based on some type of value. So, as I mentioned in the intro, a well-known developer has shown that he has used sigmoids before for probability and calculating chances, and that is David from Big Games, who has worked on a lot of projects with big games and is a very well-known developer. And where he used Sigmoids is in my restaurant. And so how we know about this is he made a tweet back in October of 2020. And it says, "For those of you that are curious, this is the code that is used to calculate the chance multiplier for the Headless Horseman." So there was a Halloween event happening in my restaurant at the time. [music] And then he says, "Hopefully someone will make will take this and make a nice spreadsheet." And how we know it's a sigmoid other than by just looking at the code snippet [music]
>
> `[10:42]` is there is also a couple replies and by him and he says well I can ignore the first one because that's just explaining more of what is happening but it [music] says note that these are sigmoid functions so there's a cap on how high the multiplier can reach and it's not a linear multiplier so that is very cool and when I stumbled upon that that was very very cool to see and I thought I would include this in this video and so let me talk more about what is actually happening in the code because there are a few more values added on to that. So if we look at the first number the first number that is being divided by the entire thing is the height. So remember I said that dividing by one that makes it the cap. Well then in that code we have 18 6 and 90. So those are the height limit or caps for those sigmoids. And then as you can see when we divide by two in there that is
>
> `[11:44]` controlling [music] the steepness or how fast the multiplier ramps up. So a smaller multiplier like one has a steeper curve and a bigger number like five would have a slower curve and so dividing it by two then helps balance it out. Then finally this number being subtracted at the end shifts the entire curve downward. And a normal scaled sigmoid starts near zero and rises to a maximum value. But sometimes you don't want it to start at zero. You might want it centered around zero or even starting slightly negative. So then subtracting this value moves the whole curve down without actually changing how it works or changing the shape. So basically the vertical offset and basically the baseline of the entire sigmoid.
>
> **[12:36] Probability Example**
>
> `[12:36]` Okay. So now let's get into some actual use cases of using probability with sigmoid. So first we're going to make a system where we calculate a success percentage based on a player's level. And so as our player's level goes up then the percentage increases. So, let me go ahead insert a local script in my starter player scripts. And I'm going to go ahead and type this up and I will explain everything when I'm done. Okay guys, so here is our first script. Here we have one function which is calculate success. And so we are going to give it a skill which is basically the level of a player for example and then a difficulty which is how hard is
>
> `[13:38]` it to get for example and then it'll return us if we successfully got it and the probability of it. So first here we have x which is subtracting the difficulty from the skill. So this gives us a number that just basically represents how ahead or behind we are. So for example, if our skill like we have here is 10 and the difficulty is 12, then this would give us X would equal -2 which means that it is harder to get. If the skill was 10 and difficulty was 10, then it would X would be zero, which would be evenly matched. And then if skill was 12 and difficulty was 10, then X would be two. So then we have more of an edge of getting it. And so then when we send x into the chance here to for the actual sigmoid if x was zero then we would have a 50% chance and the more positive x is then the more the chance approaches 100%. And if the x that we get from up here is more negative then the chance approaches zero
>
> `[14:38]` and not as likely. So then we get the difference, get the chance and then we get a random number between 0 and 1 from math.random which is what rule is. And then if this random number is less than the calculated chance then you succeeded. And then we return everything back here. And so in this certain example here, I sent in a skill of 10 and a difficulty of 12. And then I printed the success and the probability of this. So, let's go ahead and test this out. Okay, so I only went through it once as you can see here. And for this attempt, we can see that there is an 11% chance of us getting us getting it and we did not get it. So, let's say we were level 11 and we were to try it again, we still didn't get it, but our chances increase from 11 to 26. And let's say if we were at level 12 then oh this time we did get it cuz it is a 50/50 chance. So there we can see our chances were 50%. And so as
>
> `[15:40]` you can tell at as our level increases then it gets easier for us. So at level 15 then we have a 95% chance of getting it and we got it that time. So there we go.
>
> **[15:51] Damage Dropoff**
>
> `[15:52]` Okay guys. So for this next example I want you guys to imagine an FPS game. And in that FPS game, you have a shotgun. And as you know, shotguns are used for close combat and they are close combat weapons. So the farther you get from your opponent that you are trying to shoot at, then it is going to deal less damage. And so that is exactly what we are going to create is a shotgun pellet damage drop off with distance. And so once again, I'm going to code it real quick and then I'll explain it. And it's only two functions, so it'll be very quick. Okay guys, so here is our two functions. Let's start off with get damage fall-off which as it says in the name gets us the fall-off. So first here we have this x variable and here we are taking distance
>
> `[16:56]` away from effective range. So this is basically just getting how far inside or outside of the r of the effective range we are in. So I'll get over go over that in just a second. [music] So if we are closer than the effective range then we'll have a positive number and it'll do more damage. And if we're further than the effective range then we'll have a negative number and there will be low damage. So then this denominator here that we divide it by effective range time 0.15 for this example I have an effective range of 30 studs. So with an effective range of 30 this would equal 4.5. [music] So this number here just controls the steepness of the drop off. So if we were to divide it by a small number then that makes the curve steeper and that means the damage falls off sharply rather than gradually. So we can change 0.15 to a bigger number and the drop off would become more gradual and smaller would mean more sudden. But for
>
> `[17:57]` this I'm going to stick with what I have here. And then here we are returning our sigmoid which just converts that number into a clean multiplier between 0 and one that we can then use and calculate damage. And this calculate damage function is very simple. Basically you just give it a base damage number and then the effective distance or distance. It's not the effective distance because we have distance and then the effective distance is 30. And so we just get the fall-off from get damage fall-off and we send in the current distance and then the effective distance that we want and then we just multiply the fall-off by the base damage and that is as simple as it gets. So if we were to test this and call calculate damage and we had a base damage of 100 and let's say our distance was 10 and we're going to go ahead and play test this. Look at the output. Oh, I forgot to print it. That is my bad. Let me
>
> `[18:57]` put that in a print statement. And then we get 98. So from 10 studs away, our damage only decreased by two. Now let's up it a little bit. So let's go to the effective distance, which is 30. So let me go ahead and change that. Whoops. then we are at 50 because the effective distance at 30 and so then we get 50 damage and if we were to keep increasing the distance and as you can see then at 50 studs away then we would only do one damage. So everything is working fine and yeah there we go. There is our shotgun damage fall-off script.
>
> **[19:44] Luckier Loot**
>
> `[19:44]` All right. So, for this final possibility example, we are going to make a loot table [music] and it will increase the chances of rare items as our level increases. And as usual, I will make everything and then I'll explain it all at the end.
>
> `[20:59]` Okay guys, so here is our roll loot script. I'm going to add on a little bit more to this, but to start off, I'm going to print what we get when we roll for loot [music] with a level of one. So, we're going to go ahead play test our game. Look at the output. And surprisingly, we actually got a rare sword. I will play test again. There we got a common. And then we're actually getting kind of lucky for some reason. I don't really know why. We've gotten commons and rares. actually rare. I was getting that switched up. We're actually not getting that lucky now that I'm looking at it. So, that works fine. Now, let's actually get into what is happening here. So, here we have a loot table which has four items, common, rare, epic, and then a legendary sword with all of their chances. And also, this adds up to one. So, it all adds up to an [music] equal whole part, which is one. Then we have a sigmoid function
>
> `[22:00]` here which we will use in get adjusted chances which basically just gives us the new set of chances based on what the level is. So here we have the bias which uses the sigmoid and [music] we take the level minus 20 so that it centers the effect around level 20. [music] And so basically below 20 you're barely affected. At 20 then you know halfway it's getting there. And then above 20 is where the bias really helps you. And then dividing by five again controls the steepness or speed. So it determines how many levels it takes to go from barely biased to heavily biased. And a smaller number would make the shift more sudden. Then we're looping through every item in the loot table and getting a boosted variable that is based on a few things. So I is very crucial here because it is the position and then we're taking it
>
> `[23:00]` minus one. So common would be zero, rare would be one, epic would be two because and legendary would be three because they are that is what the positions in the table are. And then we subtract one. And so then bias is that 0 to one value and then we multiply it by 1.5 to control the ceiling of how much rare items can be boosted. And we can raise it and if we were to raise it more then highle players would see a more significant change in better drop. So we have it at 1.5 so it's a little bit lower for a more subtle effect. And so from this for example if a 40 level 40 level player would have a bias of 0.98 [music] and if we were to apply this to the legendary sword then the outcome of this would be about 08 which is quite a bit better than the
>
> `[24:02]` base chance of 0.02. So that is what get adjusted chances does just increases everything based on the level. But something important to note is that down here is where we normalize it which basically makes everything [music] 100%. So after boosting then the numbers don't add up to the whole one or 100% like we had here. And so everything is inflated. And so what we have to do is divide the item chance by every value by the whole total. So then it scales them all back down. And then everything is all good and normalized. And so the ratios between the items are still the same. They're preserved, but the sum still is one. So this is very crucial that everything still stays the same and normalized. And so then we have the actual roll loot
>
> `[25:03]` function which is a very basic roll system. It's what you would see in almost every game in a lot of games. And so it just gives us the loot depending on the player level. So to help understand this, you can imagine a number line from 0 to one. And let's say that each item claims a slice of that line and it's proportional to its chance. So, this roll loot function is going to generate a random number and it walks through each item or slice in the loot table and it finds which one the number lands in. So for example, if we go back at the chances, 0 to 0.70 or 0, yeah, 0 to 0.7 would be a common sword. And then 0.7 to 0.90 would be a rare sword because 0.2 + 0.7 is 0.9. And so then 0.9 to
>
> `[26:05]` 0.98 would be the epic sword. And then 0.98 to 1 would be the legendary sword. So let's say for example we rolled a 0.85 from math.random. Then we would get a rare axe because it is in the range. And if we were to roll a 0.99 then we would get the legendary sword. So that is very simple. Now what we have already here is pretty cool. But now I'm going to change it so it rolls a lot of times for different levels. and we'll see the percentages, the average percentages across all of them. So, let me go ahead and format this real quick.
>
> `[27:08]` Okay, so now we are comparing what we get at levels 1, 20, and 40. So at each level, we are rolling 10,000 times, and we're going to get the percentages and what we get from that. So let's go ahead and run our game. Let's go ahead look at the output and let's take a look at everything here. So here we can see our level 20 and 40. And we can see looking at the common at level one [music] for a common sword we got 68.8%. 20 for a common sword we got 53.6%. So it's becoming less likely we'll get a common sword. And then at level 40 it is a 43% chance to get a common sword. Now let's take a look at the legendary sword. So level one is 2.2%. Level 20 it is a 4.8% chance [music] and then at level 40 we then have a 6.6%
>
> `[28:10]` chance to get a legendary sword. So everything is working very nicely. Our percentages are changing depending on our level and everything is working the way it's supposed to be and that is very cool and a good way to scale your game. So there [music] we go.
>
> **[28:28] Outro**
>
> `[28:28]` And so yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
