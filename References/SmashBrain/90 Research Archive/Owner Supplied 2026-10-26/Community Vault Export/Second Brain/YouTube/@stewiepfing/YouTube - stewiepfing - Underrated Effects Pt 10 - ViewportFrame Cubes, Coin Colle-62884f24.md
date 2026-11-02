> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Underrated Effects Pt 10 - ViewportFrame Cubes, Coin Collect and Mesh Gradient"
tags: [source/youtube, lesson/video, art-assets]
original_title: "Making Underrated Effects For YOUR Roblox Game! Pt 10 | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=sGt-OFy6JPw
date: 2026-05-10
duration: "17:32"
duration_seconds: 1052
video_id: "sGt-OFy6JPw"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "builds three effects step by step: fake-3D spinning cubes in a ViewportFrame, a coin burst that homes to the player, and a Blender vertex-color hologram mesh"
---

# Underrated Effects Pt 10 - ViewportFrame Cubes, Coin Collect and Mesh Gradient

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=sGt-OFy6JPw) · 2026-05-10 · 17:32

![[stewiepfing-sGt-OFy6JPw-01.jpg|320]]

## Summary

Three polished effects. (1) Reflective 3D cubes are parts rendered inside a ViewportFrame with their own camera. They bob, spin with even column spacing, and run a shine that flickers faster as spin speed rises, with an FOV change when toggled. (2) A coin jump and collect (Bee Garden style): a module spawns N coins at a point, launches each along an arc to a random spot on the floor, and once all have landed tweens them to the character. (3) A mesh gradient hologram (the Pet Simulator 99 pad glow): in Blender he adds a Color attribute to an extruded circle, paints a vertical gradient in the shader, and exports the mesh so the glow comes from the mesh instead of beams.

## Key steps

1. Cubes: put a ViewportFrame in a ScreenGui, give it a Camera (set `ViewportFrame.CurrentCamera`), and parent cube parts to the ViewportFrame or a WorldModel inside it.
2. Animate the cubes from RenderStepped: bob with a sine offset, rotate each frame, and map spin speed to how fast the face shine pulses.
3. Coins: clone a coin from ReplicatedStorage N times, give each a random landing point in a radius, and move it along a parabolic arc (lerp plus a height term) or with an arc module.
4. When every coin has landed, tween each one to the character's HumanoidRootPart, then award currency on the server and destroy the clones.
5. Hologram: in Blender add a Color attribute, build a top-to-bottom gradient with transparency in the shader, bake or export with vertex colors, import as a MeshPart, and set Material/Transparency so it glows.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ViewportFrame`
- `ViewportFrame.CurrentCamera`
- `WorldModel`
- `Camera.FieldOfView`
- `RunService.RenderStepped`
- `TweenService:Create`
- `MeshPart`
- `Debris:AddItem`

## Gotchas

- ViewportFrames don't run physics or real lighting. Fake shine with ImageLabels or `ViewportFrame.LightColor` and `Ambient`.
- Spawn reward coins on the client for looks, but grant the currency on the server, or players can award themselves.
- Many ViewportFrames each re-render every frame. Keep part counts low on mobile.
- Vertex-color transparency depends on how the mesh imports. Test in Studio before building a whole pad set around it.

## Example (original Luau, not the creator's code)

```lua
-- Client: burst coins from a point, then pull them to the player (visual only)
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local coinTemplate = game.ReplicatedStorage:WaitForChild("Coin") :: BasePart
local rng = Random.new()

local function burst(origin: Vector3, count: number)
	local root = (Players.LocalPlayer.Character or Players.LocalPlayer.CharacterAdded:Wait()):WaitForChild("HumanoidRootPart") :: BasePart
	local coins = {}
	for i = 1, count do
		local coin = coinTemplate:Clone()
		coin.Anchored = true
		coin.Position = origin
		coin.Parent = workspace
		local landing = origin + Vector3.new(rng:NextNumber(-8, 8), 0, rng:NextNumber(-8, 8))
		TweenService:Create(coin, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
			{ Position = landing }):Play()
		coins[i] = coin
	end
	task.wait(0.8)
	for _, coin in coins do
		local t = TweenService:Create(coin, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.In),
			{ Position = root.Position, Size = coin.Size * 0.3 })
		t.Completed:Once(function() coin:Destroy() end)
		t:Play()
	end
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=0s) Intro
- [0:16](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=16s) Reflective 3D Cubes (Using ViewportFrames)
- [5:11](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=311s) Coin Jump & Collect (Bee Garden)
- [12:44](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=764s) Mesh Gradient (Pet Sim 99 Hologram)
- [17:16](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=1036s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:24](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=24s)**

![[stewiepfing-sGt-OFy6JPw-01.jpg]]

**[5:19](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=319s)**

![[stewiepfing-sGt-OFy6JPw-02.jpg]]

**[12:52](https://www.youtube.com/watch?v=sGt-OFy6JPw&t=772s)**

![[stewiepfing-sGt-OFy6JPw-03.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - The Math Behind Effects - Trig, Lerp, Bezier, Easing and Noise]]
- [[YouTube - stewiepfing - Underrated Modules Every Game Should Use]]
- [[YouTube - stewiepfing - Scalable Pet Display System]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - UI and GUI
- Skill - Blender and Model Making

**In the vault:**

- ViewportFrame
- TweenService
- Pets

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're finally bringing back the underrated effects series with part 10. And we're going to be looking at some insanely useful systems and tricks you can use in your Roblox games. And even the developers of Pet Simulator 99 use one of the tricks in this video. And the first effect I'm going to get
>
> **[0:16] Reflective 3D Cubes (Using ViewportFrames)**
>
> `[0:17]` into in this video are these 3D looking cubes that are actually 2D. And also shout out to sale for brain loss because that's where this effect comes from. And also shout out to Demis because he gave me this idea. So here I had this cube 3D module. [music] And what it does is it creates these cubes inside of a viewport frame. So it renders these parts inside of a viewport frame. And it [music] makes them go up and down. They have even column spacing. They rotate around. And they have animating shine effects [music] on them, which makes everything come together. So starting off, we have some utilities like the FOV when the effect is not working, the FOV when it's enabled, the time it takes to change between FOVs, the image, the amount of cubes we want, the screen width, bob range, column spacing. Then we have some face normals, which is all the faces of a part, the opposite faces for the
>
> `[1:19]` actual shine effect. And so then we have the update shine function, which these three lines calculate how fast the cube is spinning overall. And so then if the cube is spinning faster, then the shine flicker, whatever kind of effect you want to call it, that will happen faster as well. So this ranges from 0.5, which is slower, to 1.3, which is faster. And so then down here in this block of code, we are looping through all of the faces. And we move the alpha up or down each frame. So when it hits one or zero, then it flips the direction. And basically, you know, just makes it go back and forth. And so then down here, the two opposite faces always add up to one. So, when one is bright, then the other is dark. And so that's again the cool effect we get from this. And then we have the spawn cubes function. So, what this does is, as it says name, it spawns all the cubes and stores all the data for that part inside the table. So, [music] for
>
> `[2:19]` the amount of cubes that we have, which right now is six, we then make six parts and change all the properties like so. We then determine the column basically, or where the cube is at on the screen for the [music] x-axis. So, this moves from left to right and it depends on the screen [music] width, the number of cube that we're on, which is I, and also the column spacing, which gives us whatever column or space on the screen this cube should have. And then we store all of this data inside of the cube data for our part, and we store the face details, the x-position, and we have some other things that make each cube unique. So, for example, bob phase, each cube gets its own or randomized bob phase, which is the starting point in the sine wave, and also a randomized bob speed. And the same can be said for the size interval. Each cube picks a new random target size every few seconds. So, that's another thing that makes each
>
> `[3:20]` cube unique. And also we have the rotating x, y, and z. We have a random number for all those. So, just random rotation for each cube as well. And so then our two main functions here, start and stop. Start, as it says, it sets everything up, like [music] the camera and the world model. And then we set up the run service connection here, which runs every frame and changes all the values every frame and all of that good stuff that makes it all run, which uses sine waves for the up and down movement. And then we have stop here, which just disconnects everything, sets everything to nil, destroys everything, and yeah, that is the entire module. So, to get this actually working, you guys want to make sure you have a viewport frame inside of your game. So, here in my screen GUI, I have a viewport frame. I have the anchor point set. The size takes up the entire screen. That's just what I have it as. Positions in the middle. Size one on the X, 1.5 for the Y scale, and that is [music] pretty much it. Then, we can just insert
>
> `[4:21]` a local script in here. And then, we can get Cube 3D. And I'm going to wait a few seconds to see the effects. So, past I wait three, and then Cube 3D {dot} start. And we also can get our viewport, which is just script {dot} parent. Viewport. Send that in there. And also, to show the exiting effect, I will wait 5 seconds, and then say Cube 3D {dot} stop. And there we go. So, then when you guys head into your game, you will see that there we go. We have the nice little pop-in animation there, and after a few seconds, they zoom out just like so. So, very cool effect that you guys can use inside your game for maybe a loading screen or anything you would like you would like to use this system [music] for.
>
> **[5:11] Coin Jump & Collect (Bee Garden)**
>
> `[5:11]` Okay, guys. So, for the next system, I have a cool coin jumping effect where coins pop out of a certain location, and then once all of them are out and on the floor, then they all go to your character for a nice cool collecting effect. So, everything I'm using for this system, you can find in the Roblox model in the description. So, so far, I have this coin in replicated storage, which will be in the model as well that we're going to be using for this. And then, I also have an updated jump animation module, which jumps an object around a certain point instead of just your character like an old module I had, so that will be in there. But, the only thing is this coin jump module is empty. So, the only way you can get the code is by seeing what I type here in just a second. So, without a further ado, let's go ahead and type out this coin jump module and I'll explain it when I am done.
>
> `[6:14]` >> [music] [music] >> Okay, guys. So, here is our coin script done pretty much. What we're doing is we have this function here called spawn. So, when we call that, we send in the position we want the coins to spawn out of it, also the amount of coins we want. So, then we create all of those coins, however many we send in here. We then [music] store the data for that part or that coin. So, part set the lerping to false and also the lerp time to zero. Then, we insert
>
> `[7:14]` that data inside of a table. We then do the jump animation here from this module to make them jump out. And here are the basic settings I have for the system. So, uh for 15, that is my height. I have a duration of 0.5 and math.random 10 to 25, which I believe is the distance, uh random distance around the point. And I also have a spawn interval of 0.1. And so then, once all of the coins have jumped out of the certain point, we then Well, first we wait 0.4 seconds, and then we start running this start lerp function, which then sets all of the data in our active coins. It sets the lerp time to zero, and sets lerping to true. So, that means that this loop in here can start running. So, already in Run Service dot PreRender, every frame we're already making the coin rotate with this line, but then, when lerping is set to true, then all of the coins start going towards the character.
>
> `[8:15]` So, the target, which is the root part position, so it's constantly changing every frame. We then have the current position where the coin is at. We have this vector, which is the direction from the target, which is the root part, to the coin. And then, we get the distance of that vector, so how far from [music] the coin to the character. And if that distance is less than collect distance, which is very small, 0.001, then we're going to destroy the coin, get its data, and set it to nil, and we come down here, and this gives us a two-step speed ramp. So, we have distance divided by speed range inside of math.clamp, so this gives us a zero-to-one value, meaning one is far away, and zero is close. So, we're subtracting from one, so it flips this so that close, the closer it is, it has a higher value. And so then, this gets multiplied down here, so that
>
> `[9:16]` the coin accelerates as it approaches the character. And then, we have the ease time with the ease out cubic function, which just makes this smoother. And so then, we clamp the lerp time divided by duration between zero and one. So, this just tells us how far through the ease we are for the system. So, lerp time is again the elapsed time. So, when we added delta time up here to the lerp time, that's the elapsed time and we divide that by the duration so that it applies the duration and we clamp it between 0 and 1 so we can easily tell if the effect or ease is done or not. And now that I'm looking at this again, this is incorrect. I typed this out wrong. So, the clamp has no effect right now because it's just not how it's supposed to be. So, in the clamp, we should have after duration. I believe this should be ease duration. And then 0,1. There we go. That should be a lot better and that should work
>
> `[10:17]` better now. Okay, so ease T is how far along the ease we are and so then from that we have a speed variable which takes the distance speed multiplied by the ease T. And so step tells us how far to move for this particular frame. And so it's capped at the distance. So, we just take speed times delta time. And then we have a new position variable which is the current position. Then we add that vector.unit on there and multiply it by the step so that the coin gets closer to the character each frame. And then set the coin CFrame here to the new position while still keeping its rotation like so. Okay, so to actually make this work again, we're going to insert a local script here and we are going to get the coin jump module just like that. Coin jump. We're going to wait 3 seconds for this to run. And so then we're going to say coin jump.spawn. And then I'm going to send in a vector which will just be 10 studs in the air and I'm going to spawn let's start with
>
> `[11:18]` five coins. So, now go ahead play our game. It should be 10 studs 10 studs up in the air. There we go. It's five coins spawned just like that and it's very very nice. Let's up it a little bit, maybe 25. So, then it takes longer and you will notice that the coins fly out, they stay there while they rotate, and then they move towards the character. Now, that one got stuck on something, which [music] might be issue with when we spawn the coin. It might be uh actually it's interfering with the other coins. So, can query, we're going to set that to false. Now, that should help it uh so it doesn't get caught on other coins. Just like so. And yeah, there we go. Very, very cool. One more time, let's up it to 50. And then run it again. If we move away a little bit, they will still go to our character and update. So, there they all spawn. And then they all go [music] to the
>
> `[12:18]` character and it's very, very nice. So, one more time, if you guys want the entire script, coin jump, here we go. Here is the entire coin jump script. And again, if you want jump animation, if you don't have it, this is the entire jump animation script. And there we go. There is our coin jump script done.
>
> **[12:44] Mesh Gradient (Pet Sim 99 Hologram)**
>
> `[12:45]` Okay, guys. So, the last effect I'm going to show you how to make is this mesh gradient sort of effect. And it basically just allows us to have this cool hologram effect on our meshes, and it's what Pet Simulator does in their games to create the glowing effect around their pads instead of having beams. So, to actually show you how to make this, we are going to go ahead and go into Blender. So, let's go ahead and go over there right now. All right. So, now we are in Blender and just to give you guys a heads up, this is, I believe, the newest version of Blender or one of the newest. So, everything that I am showing you guys how to do is in the newer version of Blender. So, keep that in mind. But, the first thing we need to do is actually insert our shape. So, to begin, I'm going to hold down shift A, get our mesh, and then our circle, and I'm going to extrude on the Z axis just to bring it up like this. So, there we have a circle that looks like this. So, the next thing we're going to do is
>
> `[13:45]` head on down to the data tab right here, and we're going to go to attributes, and we're going to add a new attribute, and I'm going to call it color, and set the data type to a color as well, and then click add. The next thing we're going to do is then go down to the material tab, and just add a new material, or oh, I That was the wrong button. I actually clicked that one. So, there we added [music] a new material. And then, we can head on up to the shading tab, and in here, we can go down to the material tab once again, and we're going to head down to settings, and we're going to ensure backface culling is enabled for the camera and shadow, just like that. And we're also going to set the render method to blended. So, this might look different on other versions, but again, this is how we're doing it for this newer version of Blender. And so, before we actually change anything, we need to make it so we're actually going to be able to see it. So, I'm going to right click,
>
> `[14:47]` and hover over add input, and we're going to add a color attribute, and we're going to move it over here to the left. And so then, I'm going to connect color to base color, and alpha to alpha. And so then, after that, we can then go up to object mode, and do vertex paint. And so now we have vertex paint enabled. We are then going to come here to the brush blending mode, and set it from mix to erase alpha. And now, we can just drag on all the vertices here. As you can see, it's turning it into a gradient. So, can take a look around. Make sure you have all of them, just like so. And as you can see, there we have it. There is our mesh, and can go back to modeling. It won't look any different here, but in shading, there we go. That is the final product. And so then, after this, you can go up to file,
>
> `[15:47]` and then export, and then you can export it as an FBX. And so, go ahead and do that, and then I'll go back to Studio and show you guys where to go from there, if you don't know how. So, once you're back in Studio, you want to head up to import, [music] and this will show you your file. So, go ahead and find your FBX file of the mesh. Click on it, and then it will bring it up in here. Don't think we need to change anything. Uh I just won't upload it to Roblox, because it's just an example. And so then, I'll click import. And it is a very big mesh, so we're going to scale that down, just like this. And now, to actually give it the actual look, going to parent that to the workspace. I'm going to set the actual transparency of it to like 0.05. We're going to make sure double-sided is enabled. I'm going to set the material to neon, and there we have it. There is our little glow for the circle,
>
> `[16:48]` and we can set it to blue, or whatever color you'd like. So, very, very cool. And this will work for whatever mesh you guys want to apply it to. So, if you've seen those >> [music] >> rounded squares also with like maybe some voting zones or something like that, that's how you can make this work. But overall, that's how you do it. Very cool. And yeah, there we go. That is the very cool gradient mesh effect.
>
> **[17:16] Outro**
>
> `[17:16]` And so yeah, guys, this was today's If you guys did learn something from this video, or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video, and peace.
