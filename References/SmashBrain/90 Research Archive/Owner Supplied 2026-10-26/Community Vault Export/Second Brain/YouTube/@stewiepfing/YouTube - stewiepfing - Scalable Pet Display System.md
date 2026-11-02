> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Scalable Pet Display System"
tags: [source/youtube, lesson/video]
original_title: "The ONLY Pet Display System You’ll Ever Need | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=ErTOTGmAjNA
date: 2026-02-15
duration: "21:13"
duration_seconds: 1273
video_id: "ErTOTGmAjNA"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "builds a camera-relative pet display from one pet to an auto-sized grid (ceil of sqrt n times 1.5 columns), then explains his reusable PetDisplay module"
---

# Scalable Pet Display System

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=ErTOTGmAjNA) · 2026-02-15 · 21:13

![[stewiepfing-ErTOTGmAjNA-01.jpg|320]]

## Summary

Pet hatch reveals usually hard-code positions. He sets up pet models with a transparent PrimaryPart wrapping the model (facing forward), then a LocalScript that places pets in front of the camera every frame with `RunService.PreRender` so they stay screen-locked. For multiple pets, a grid function picks columns as `ceil(sqrt(n * 1.5))` (wider than tall) and rows as `ceil(n / columns)`, then centres each row and spaces pets by model size. He finishes with his PetDisplay module (linked in the description) that wraps this with spacing, distance and animation options.

## Key steps

1. Give every pet model a PrimaryPart (a transparent box around the model) with its front face aligned to the model's front.
2. In a LocalScript, each PreRender set `model:PivotTo(camera.CFrame * CFrame.new(offsetX, offsetY, -distance) * CFrame.Angles(0, math.pi, 0))` so pets face the camera.
3. Compute the grid: columns = `math.ceil(math.sqrt(n * 1.5))` and rows = `math.ceil(n / columns)`.
4. For index i, `col = (i - 1) % columns` and `row = (i - 1) // columns`. Centre the offsets by subtracting half the row width and height.
5. Scale the camera distance with the grid size so big hatches still fit on screen.
6. Clean up the models and the RenderStep connection when the display closes.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `RunService.PreRender`
- `Camera.CFrame`
- `Model:PivotTo`
- `Model.PrimaryPart`
- `Model:GetExtentsSize`
- `CFrame.Angles`
- `math.ceil / math.sqrt`

## Gotchas

- Use `PivotTo` rather than setting PrimaryPart.CFrame directly so the whole model moves together.
- Anchor display pets and turn off CanCollide/CanQuery so they don't hit the player's character or raycasts.
- Different FOVs and aspect ratios crop wide grids. Derive distance from `Camera.ViewportSize` if it matters.
- The hatch result itself must come from the server. This system only displays it.

## Example (original Luau, not the creator's code)

```lua
-- Client: lay out N pet models in a centred grid in front of the camera
local RunService = game:GetService("RunService")
local camera = workspace.CurrentCamera

local function gridSize(n: number): (number, number)
	if n <= 1 then return 1, 1 end
	local cols = math.ceil(math.sqrt(n * 1.5))
	return cols, math.ceil(n / cols)
end

local function showPets(models: { Model }, spacing: number)
	local cols, rows = gridSize(#models)
	local distance = 6 + math.max(cols, rows) * spacing * 0.8
	local conn = RunService.PreRender:Connect(function()
		for i, model in models do
			local col, row = (i - 1) % cols, (i - 1) // cols
			local x = (col - (cols - 1) / 2) * spacing
			local y = ((rows - 1) / 2 - row) * spacing
			model:PivotTo(camera.CFrame * CFrame.new(x, y, -distance) * CFrame.Angles(0, math.pi, 0))
		end
	end)
	return function() conn:Disconnect(); for _, m in models do m:Destroy() end end
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=0s) Intro
- [0:46](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=46s) Setting Up Pets
- [1:34](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=94s) Basic Display (1 Pet)
- [3:27](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=207s) Advanced Display (Grid)
- [12:40](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=760s) PetDisplay Module
- [20:57](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=1257s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:54](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=54s)**

![[stewiepfing-ErTOTGmAjNA-01.jpg]]

**[1:42](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=102s)**

![[stewiepfing-ErTOTGmAjNA-02.jpg]]

**[3:35](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=215s)**

![[stewiepfing-ErTOTGmAjNA-03.jpg]]

**[12:48](https://www.youtube.com/watch?v=ErTOTGmAjNA&t=768s)**

![[stewiepfing-ErTOTGmAjNA-04.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Underrated Effects Pt 10 - ViewportFrame Cubes, Coin Collect and Mesh Gradient]]
- [[YouTube - stewiepfing - Designing a Scalable Skill Tree System]]
- [[YouTube - stewiepfing - The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise]]

**Skill hubs:**

- Skill - Cameras
- Skill - UI and GUI
- Skill - Game Design

**In the vault:**

- Pets
- Guide - Pet Follow System
- Pet Equip and Fuse Systems
- Camera

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` If you've ever built an advanced pet hatching system in Roblox, you know how annoying the pet displays can get with hard-coded positions and settings that don't scale with the number of pets. So, in this video, I'm going to show you how to build a modular pet display system that dynamically arranges models in grids or columns, scales to a lot of pets, and works perfectly for hatching [music] systems. And if this does help you guys with your pet hatching systems, please consider leaving a like and subscribe. But let's get right into it. So before I get into an advanced system with rows and columns, I first want to cover the basics with displaying one pet in front of our camera and then work our way towards the advanced system. And then I will also show you guys a cool display module that you can use in your games. So currently in my workspace, I
>
> **[0:46] Setting Up Pets**
>
> `[0:48]` just have one pet and this is the cat model that I have. So this is what it looks like. And if you guys want to know how to set up your models correctly, you need to have a primary part in your model. So here, my primary part for this cat model is a transparent [music] part that just wraps around the entirety of the cat. So looks like this. And then also I have it facing the correct direction like as you can see here. So if I turn on the front-facing indicator, you can see that it is facing in the right direction. And also you can ignore all of these things in here. That's for an actual PET system to make it work. But aside from that, you can see that I have everything welded with these weld constraints inside the primary part. And
>
> **[1:34] Basic Display (1 Pet)**
>
> `[1:35]` so then I'm going to insert a local script inside of my starter player script. [music] And we can begin with the simple camera system. Okay. So, here is our simple camera system. Very basic as you can tell where basically every frame. So, here we have run service.preder. So this runs every frame. We are getting the camera's C frame and then we are getting a position variable to set our pet to that position. So we have the camera C frames position and then we're adding the look vector onto that which is the direction in which the camera is facing. And you can think of it as an arrow pointing out
>
> `[2:36]` from where the camera is facing and then we multiply that by the distance which is six. So then it will be six studs out from the camera. So this position variable is constantly updating and basically just getting us the position to where the pet should be. And so then when we set the pet clones pivot so pivot to we are then making a new C frame and setting the position of that C frame to this variable and then also setting the look at part [music] of this to the position. So basically that the pet will be in the correct position but will also be facing the camera. So that is how this script works. And if we go ahead and play test our game, you will see that we have our cat model that is then facing our camera and constantly in the correct position like you can see here.
>
> **[3:27] Advanced Display (Grid)**
>
> `[3:27]` All right, so now let's get into how we can make our pet display system work with multiple pets using columns and grids. So it's very similar but also with the extra features. So, I'm going to go ahead and type this up and I'll explain it right after
>
> `[4:36]` Okay. All right, so this is our script almost done. Uh, the only thing we still have to do yet is actually set it up and send in the pets to make it work, but we will get into that in just a second. As you can see, we have a little bit more here. And so, starting off, we have the same variables, same distance and spacing variables, and then we have these two very important functions right here. And so basically what this first calculate grid function does it takes in the number of pets and then it returns us columns and rows needed for that display. So here we are handling an edge case where if there's only one pet then we are going to return one column and one row. But if we have anything other than one pet then we're going to come down here and calculate [music] the columns by using the square root of the number of pets times 1.5. And then [music] basically we're rounding it up using math. See which makes the grid wider uh than how [music] you know basically just makes it more wider than how tall it is. And then we have rows where it
>
> `[5:37]` calculates the rows needed and we do that by dividing the number of pets by the columns. And then we use maps again to round up. And then we return our columns and rows back to wherever we called the function. [music] And then what this next function down here does get grid offset. This calculates where a specific pet should be at in the grid. So it takes the index of the pet, the columns and the rows and then it returns us the x offset and y offset for that pet. So first of all, we find which column using the modulo operator and then we find which row by dividing and rounding down using math.floor floor and then we come down here to calculate the X offset. [music] And so we basically this X offset and Y offset it centers the grid horizontally and we multiply it by the spacing and then the Y offset it centers the grid vertically and so then we flip it so that row zero is at the top. So basically to kind of go over what I just said first of all we find
>
> `[6:39]` the column and row for the pet. And so for example, if our index for the pet was five and the total amount of columns was three, then we would then determine that the pet would be in the second column. And so then we come down to the row and using that same logic, then we would find which row the pet was in. And then we come down here to the x offset and y offset. And this part right here where we take the columns and subtract one, divide by two. This is where we find the middle column of the grid. And then by taking column by the middle of the grid, this moves the pet left or right and multiply it by the spacing to spread out each of the pets by distance. And it does the same thing for the Y offset or the vertical offset. But the Y offset is a little bit different because we have to flip the subtraction to have the top row positive and bottom row negative so that Y goes up and down correctly. And then once again multiplying it by the spacing so that the pet is spaced out like how it should be. And so then we come down here to the
>
> `[7:41]` update pet position function where it positions every pet in the grid each frame. So we first get the camera C frame, the camera position and then the look vector up vector and right vector of the camera C frame. And what we do with that is well we will use it later on down here. But first before we do that we calculate the grid dimensions based on the pet count. So number of pet models and then [music] we loop through each pet and get this pet's offset in the grid. So we send in the index with the columns and the rows and then we calculate the final world position for each pet. So we start at the camera position and then we move forward by the forward vector and then multiply it by whatever the distance is. We then also shift left or right by the x offset. So as you can see here, right vector and multiply it by the x offset. And then we do the same thing for up and down with the Y vector multiplying it by the Y offset. And then this look at C frame.
>
> `[8:42]` This creates a rotation that makes the pet face the same direction as the camera. And we don't want the pet to always be looking at the camera's actual C frame because then that results in weird movement. And it's harder to explain it, but I'll have a video of it on screen of basically what it does. and it just doesn't look very good and not what we're going for. So that is why we have this. And then we have a side angle which creates a subtle tilt for each pet so you can see it a little bit better. So pets on the left tilt left and on the right they tilt right. And then we construct a final C frame using the look at C frame and then also adding that side angle like I just said and then pivoting the model to that final C frame. And then down here is how we can stop and start it. So stop it disconnects the connection and sets it to nil and destroys every pet and sets the table back to empty. And then when we call start, we can send in our pets
>
> `[9:43]` first. Stop it to make sure that if there was a display before that, it would no longer be running. And so then we loop through each pet, clone it, set the name, parent it to the workspace, store it in our table, [music] and then we have another column rows calculate grid here just to start it off, just to initialize it. And then here is where we basically make it work every frame. And now I just noticed I had render stepped here. This should be pre-render. So there we set update connection to pre-render so it runs every frame. Okay. So now let's go ahead and actually make this work. So I believe I don't have replicated storage. So we're going to get that and I'm just going to have it down here. And then we're going to get our pet which is in replicated storage. That is our cat. And so then we need to get our pets table which is a table of models. And so let's start off with three pets. So we're going to have Well, I should probably make this a little bit easier.
>
> `[10:43]` So I'm just going to say cat three cats just like so. And then after that we can call start and send in our pets table just like that. And so then when you head into your game you will see that you will have your pets displayed on your screen. And we can see here that we have our three cats. And so now let's add a few more. Let's say we wanted six cats. Then we're going to add another row here. So then we will have six cats just like that. That looks very nice. And so we can keep adding pets to it. We can go up to 12. 12 pets look like this. We can do 15. 15 looks pretty nice. And now I am going to tell you guys something and that is that there is a limit to this. So, you can't completely copy Pet Simulator 99. And so, here we have
>
> `[11:45]` 15. If we were to go up to 30, then it gets pretty full on your screen. It still looks pretty okay, but I think when you get to like 40 or even 50, then it starts to bug out with the spacing. Now, this is pretty decent, but it's still there's some cats you can't see. Now, if we keep adding them, eventually the spacing will start to be weird, or it might actually. But, as you can see there, it gets to a point where we can't see all the cats. So, it isn't completely perfect if we wanted 99 pets, but for most games, [music] it will work just fine because usually the max you can have is with a game pass, and that is eight. So, this works just fine for many games. [music] And yeah, it looks very nice when we play test it.
>
> **[12:40] PetDisplay Module**
>
> `[12:41]` Okay, so now I want to show you guys how you can use this pet display module that I have here. And so I'm going to briefly cover this module and how it works. And so I'll leave a link to this module in the description so that you guys can use this in your games as well. And so taking a look at it, it's very similar to the script that we just covered, but there's just more to it. And obviously, it's in a module, so you can use it a lot easier and from different scripts. So first of all, let's go in this local script and get the module. So get the pet display module. And then we are going to get our cat that is in replicated storage. So replicated storage and then get the cat. And then we're going to call pet display.st start. And inside of pet display.st start here, it takes pet models and then [music] our configuration. So if we take a look at the configuration that we can send in, this is what we can change. So
>
> `[13:44]` there are default values to this and the default values are distance is 8, spacing is 2.5 and then vertical offset is zero. And so if we head back down here we can set all of that in through start here. And so right now in the system when you call start when it actually creates the pets it clones them. So, how this actually works is we're going to have a table called pets. And in here, we're going to send in the amount of cats we want. So, for example, if we wanted three cats, we're going to type cat three [music] times because then in here, it'll clone those clone the same cat three times. So, that is how this works. And if we wanted to add more pets, then we would just copy cat and just keep putting over and over again. But obviously for an actual system, you would store all of your pets inside a table once they are hatched and send
>
> `[14:46]` them in here. But obviously this is not an actual game. So this is what we are working with. But we are going to have three cats. So we're going to send in the pets table here. And I actually don't want to change any of the configurations. So I'm just going to leave this empty. And so then if we go ahead and play test our game, you will see we have our three cats in front of our camera. And if we wanted to add more pets, 30 still looks pretty good, but beyond that, if you were to do like 40 or 50, it starts to look squished with the spacing. And so with this system, you can't actually [music] be a complete ripoff of Pet Simulator 99 and have 99 pets. But basically, you really don't need that. You don't see a lot of games other than Pet Simulator 99 being able
>
> `[15:47]` to do that. And so, usually the maximum number of pets you see a simulator have is eight. And this can go up to 20 25. And if you wanted to push 30 40, then that is possible, too. But usually, if you're just a regular simulator or a regular pet system or whatever displaying system, you usually don't have that many items to show at one time. So, do keep that in mind. There is a little bit of a limit, but that is just how the system [music] works. But there you go. All right. So, now let's check out some of the other things we can do with pet display. So we can say pet display and check out here we have a stop which just stops the pet hatching obviously and then here's an optional >> [music] >> uh parameter where if you send in true for destroy models then it will destroy them when you stop it which the default is true which is probably what you want in most cases uh because if you set in
>
> `[16:49]` false it just stops the pets in their tracks and you can still see them but I just set it so you know it's there if you want. And then there is also a way to set the different pets and spacing and distance while you have a current pet display happening. So let's say that we start the pet display, we wait a few seconds, and we add a few more pets. So let's say we have a new table, but this time we're going to display five cats. So then we can head into the game. Here we have three. Few seconds later, then we have five in our display. And you [music] can do the same thing for set spacing. If you want to [music] change the spacing and also set distance. And then down here, I haven't covered much yet. It is set vertical offset. And so it's pretty self-explanatory, the vertical offset.
>
> `[17:50]` Say if we wanted one on the vertical offset, then the pet display will be one stud up. So if I were to play this again, then you do see that it moves up by one stud. And if you guys did catch a glimpse [music] there, you can see that there is a speed option here. So the default I believe I have it set to five. And so if we were to change that to say eight, so it's a little bit faster, then it'll move up faster. Just like that. And so that usually just comes in handy when you're doing a little animation so that they go up and then down as a little out animation as you would call it. But that is what [music] mainly vertical offset is there to do. Now, I have something in vertical offset that makes this a little bit cooler. So,
>
> `[18:52]` let's say you were doing an animation and then you had another animation right after that, which would make the pets go down. So, then you can't see them anymore. Now, usually this would run and then this would run right after. So, the second call would override the first one. And so what we can do to fix that is there is a little promise feature here where if you say await at the end of this call then it will wait to go on to the next line of code. [music] Now we can do the same thing here but clearly there's no other lines of code below this. So now if [music] we were to well actually let's well no I'll just play test this. So you can see that then we will have the pets go up and then they go down and there is nothing overwriting it or anything like that. Now you could do a weight or you could also do
>
> `[19:53]` set vertical offset and weight which does the same thing but you don't have to have a weight at the end here. So if we were to do the same thing set vertical offset and weight and play test again same thing would happen. And it's just we don't have a weight at the end. So just like that. And so the last three things in this module is set vertical offset instant. This is if for whatever reason you wanted to set the vertical uh offset instantly instead of having an animation then that is there for you if you wanted to go with that instead. And then there is get current vertical offset which just gives you the vertical offset [music] for the display. And then if the vertical offset is at the target which returns true or false. So that is everything inside of this module. So there's quite a bit in here that I have for you guys and can definitely be pretty useful for all of your games.
>
> **[20:57] Outro**
>
> `[20:58]` But yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
