> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to make a top down camera system (MOBAs, RTS) on Roblox"
tags: [source/youtube, type/technique, lesson/video, guide, topic-cutscenes-camera, topic-scripting-luau, topic-player-movement]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=qx7T7EDPqPA
video_id: "qx7T7EDPqPA"
original_title: "How to make a top down camera system (MOBAs, RTS) on Roblox"
date: 2026-08-04
duration: "10:02"
duration_seconds: 602
views: 20821
likes: 336
comments: 34
chapters: 4
quality: keep
quality_score: 21.9
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to make a top down camera system (MOBAs, RTS) on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=qx7T7EDPqPA) · 2026-08-04 · 10:02 · 20,821 views · 336 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-qx7T7EDPqPA-01_00008s_intro.jpg|480]]

## Summary

Marcus Mendoza (Mopier), a senior engineer at Roblox, builds a **top-down perspective camera** for MOBA/RTS-style games in three versions.

- **V1:** follows the character from a fixed offset.
- **V2:** adds click-to-move and smooth Q/E camera rotation, with on-screen buttons for mobile.
- **V3:** adds RTS-style free panning around a focus point.

He notes the difference between true isometric (orthographic) and this perspective top-down view. All input goes through the **Input Action System**, so keyboard/mouse, gamepad and touch work from day one. He also uses Luau's new `const` keyword. The downloadable place keeps tunables (offset, rotation step and speed, pan speed) in a Constants module per version.

## Key steps

1. Make a camera module with `enable()` and `disable()`. Guard against double-enabling, set `Camera.CameraType = Scriptable`, then `BindToRenderStep` an update function.
2. Each frame: origin = character position + offset, then `camera.CFrame = CFrame.lookAt(origin, characterPosition)`.
3. In `disable()`, disconnect everything, unbind from render step and restore the default camera, to avoid leaks.
4. Start it from a Script with `RunContext = Client` that requires the module and calls `enable()`.
5. V2: create an **InputContext** with InputActions:
   - a `ViewportPosition` action for the pointer, gamepad virtual cursor or touch;
   - a Bool "MoveCharacter" action;
   - RotateLeft and RotateRight actions, each with keyboard, gamepad and touch (UIButton) bindings.
6. Click-to-move: raycast from the viewport position into the world, then `Humanoid:MoveTo()` that point with a brief target marker. Disable the default control module while active.
7. Smooth rotation: step a target angle by a fixed amount per press and lerp the current angle toward it each frame.
8. V3 (RTS): add a `Direction2D` "MoveCamera" action. Pan a focus position by the axis × speed and orbit the camera around that focus instead of the character.

## Code and settings

Original sketch of V2's smooth orbit:

```lua
const OFFSET = Vector3.new(0, 40, 30)
const ROTATE_SPEED = 8
local targetAngle, angle = 0, 0

local function update(dt: number, focus: Vector3, camera: Camera)
	angle += (targetAngle - angle) * math.min(1, dt * ROTATE_SPEED)
	local origin = focus + CFrame.Angles(0, angle, 0):VectorToWorldSpace(OFFSET)
	camera.CFrame = CFrame.lookAt(origin, focus)
end

-- rotateRight.Pressed:Connect(function() targetAngle -= math.rad(45) end)
```

## API check (Creator Docs, 2026-10-24)

- `Camera.CameraType` (`Enum.CameraType.Scriptable`) and `RunService:BindToRenderStep()` / `UnbindFromRenderStep()` are current.
- `InputContext` (`Enabled`, `Priority`, `Sink`), `InputAction` (`Type`, `GetState()`, `Pressed`/`Released`/`StateChanged`) and `InputBinding` (`KeyCode`, `UIButton`, `Up`/`Down`/`Left`/`Right`) are current. `Enum.InputActionType` includes `Bool`, `Direction1D/2D/3D` and `ViewportPosition`.
- Luau `const` shipped in Luau 0.711 (March 2026) and is in the Roblox Variables docs. It makes the binding immutable, while table contents can still change.

## Chapters

- [0:00](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=0s) Intro
- [1:40](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=100s) Camera control logic
- [4:23](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=263s) Camera rotation, click to move
- [7:21](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=441s) RTS camera system

## Keyframes

![[robloxcreators-qx7T7EDPqPA-01_00008s_intro.jpg|360]]
[0:08](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=8s)

![[robloxcreators-qx7T7EDPqPA-02_00108s_camera-control-logic.jpg|360]]
[1:48](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=108s)

![[robloxcreators-qx7T7EDPqPA-03_00271s_camera-rotation-click-to-move.jpg|360]]
[4:31](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=271s)

![[robloxcreators-qx7T7EDPqPA-04_00449s_rts-camera-system.jpg|360]]
[7:29](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=449s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Cameras
- Extras - Cutscenes Camera
- Guide - Mobile and Console Input
- [[YouTube - RobloxCreators - How the Input Action System works on Roblox]]
- Skill - Player Movement and Character Controllers

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=0s) Intro**
>
> This video is for anyone who wants to build a mobile or real-time strategy game on Roblox, but isn't sure where to start. Hello, I'm Marcus Mendoza, also known as Mopier, and I'm a senior software engineer at Roblox. When you start making a game, it's a good idea to start with the camera behavior. The camera is a player's window into the game and it defines so much about how they interact with it. Mobas and real-time strategy games use what we call top-down view, which is what we'll be building today. As the name suggests, a top-down view consists of the game camera positioned above the action, looking downward to give players an overhead view of the environment and characters. It provides a broad perspective that helps with navigation, strategy, and spatial awareness, which fits well those game genres I mentioned earlier. A lot of people refer to this type of cameras as isometric, which is close but not quite right.
>
> An isometric view uses an orthographic projection, where objects stay the same size regardless of their distance from the camera, and parallel lines never converge. Generally seen in 2D games. Here, I'm rendering everything with a perspective projection, where distant objects appear smaller, just like in the real world. With that said, by the end of the video, you'll be able to understand the logic behind that behavior and how to apply in a very straightforward way on your Roblox game, with some bonus features, too. The place with the code will be available for download, so you'll be able to study more in depth and expand upon it. If you take a look at the replicated storage, I've organized the system within folders, modules, and a script, and we'll be going through each one of them in depth.
>
> **[1:40](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=100s) Camera control logic**
>
> So, the first thing we'll be looking into is the perspective camera view one, which is what contains all the logic related to our camera controls. First, we have a few variables defined at the top of the file, such as services, requiring some other module, constants, and some other volatile variables. And three other functions. Looking at the enable function, the first thing that we have is a guard clause checking for the state of our behavior, right? So, we check if it's enabled, and if it is, then we don't do anything else. Cuz, well, it's already enabled, right? If it's not enabled, though, we're going to be applying a scriptable camera type. This is what's going to allow us to actually make the different changes we want for the camera, and avoid the default behavior that we have. The next step is binding a function to run the step. In this case, I'm naming it update camera position, which is going to take the character position, apply an offset, and that's going to be serving as our origin position for the camera, and then building another CFrame using that origin, and then the character position itself to be serving as a camera goal position.
>
> And once we apply that, we have the intended behavior of the top-down view following the character. The logic isn't going to run by itself, though. We need something to actually start it. That's why I created a script with the run context of client over here to actually require our module, and then call the function, which is going to enable it. And this is what it looks like. We have the camera in a fixed position in relation to the character on a top-down view with some offset. This is what it looks like. I can still move around, but I cannot [snorts] rotate our camera or zoom in or out. Now, we can definitely improve our camera behavior, but before moving forward, I need to explain two things. First, although we're not using it, we have the disable function, which is going to clean up all connections, avoiding memory leaks, unbinding our function from render step, and setting back the default camera behavior, which is the function defined on the module script shown to the right.
>
> Second, you might have noticed I've been using const instead of local to define my variables. Const is a keyword that has been recently added to the wild and it's used to indicate an immutable binding, preventing reassignment. In our case, since the enabled variable has a changing value, it can't be defined as a const variable. Note though the connections table is defined as const, but we still make changes to it internally. That is because the table contents are allowed to be changed. So, your code will work just fine if you keep on using only local, but I find it to be a good practice declaring variables as const where applicable.
>
> **[4:23](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=263s) Camera rotation, click to move**
>
> So, to improve our system, we'll be adding camera rotation and a basic click to move logic to our character. Using the Roblox input action system, I set up a input context with a few input actions and each of them have input bindings for keyboard, mouse, gamepad, and touch. Meaning our system will support all devices from the get-go. In our case, I set up four input actions. The first one being input viewport position, which is going to continuously take the viewport position of the player interaction, such as the mouse position on desktop, the virtual ghost position on consoles, or touch position on mobile devices, to be used for character movement. Secondly, the move character, which is actually going to call function to move the character towards our goal positioning. And third, the rotate camera right and left, which will, guess what, rotate the camera. I also created a screen GUI with two buttons to be used as our bindings for mobile devices to rotate the camera.
>
> Besides that, we now have three new module scripts with helper functions. Move character to position, which will take a viewport position by a way to determine the target position in the world, and then move the local player humanoid to that position, momentarily creating a target indicator, and enable and disable player movement taking the Roblox default player control module and toggling it as needed. Now, looking at our perspective camera V2 module, we have a few variables defined at the top just like the previous version, but now we include references to the new module scripts and input action system instances that I mentioned earlier, as well as some new mutating variables, which we'll be using to move the character and rotate the camera. Scrolling down a little bit, you can notice how the structure roughly remains the same. In our enable function, we have event listeners for all our input actions.
>
> We apply the scriptable camera type, disable default player movement, and we bind to render step our update camera position function again. Our update camera position function has changed a bit. It now calculates an alpha to determine the rotation speed towards the target angle, allowing for smooth rotation between the different angles, and applies that rotation while still keeping the character position as our main focus point with the added offset, creating that nice effect that we just saw. And [clears throat] this is what our system looks like right now. I have a click-to-move system, which is what those MOBA games have, and I can press E or Q to rotate my camera, as well as press the buttons, and it's going to do the same thing. Right? So, this works for all devices, and we have something pretty cool to go with. What we have so far works nice for top-down shooter game or MOBA game, but
>
> **[7:21](https://www.youtube.com/watch?v=qx7T7EDPqPA&t=441s) RTS camera system**
>
> what if you wanted to make a camera system to work like a real-time strategy game does it? Well, in that case, I created another input action, which I'm naming move camera, which is going to be a direction 2D type, and I also modify our perspective camera now V3 to take that into account. Let's see how it looks like. So, in our perspective camera with three, we added two new variables, focus position and move camera axis, which we'll use to have our camera anchor point and determine the axis the camera should move to respectively. Inside our enable function, we added our move camera input action event listener to determine our move camera axis, and we set our focus position to be the world origin position. Under the map, I've now modified our update camera position function to calculate the proper positions and angles based on our move camera axis and focus position. This way, we have a free panning perspective camera just like a real-time strategy game.
>
> And this is what we have. We have a free panning camera, so you can look around other portions of the map, and you move your character by clicking around it. Now, one final comment. When you download the place file, you're going to see it organized like this. So, we have all the three versions of our perspective camera over here, and all you have to do is go to camera control bootstrapper, and then just change the reference to the one that you'd like to use. So, if I wanted to use the first one, it's going to be view one, the second one will be two, and the third one will be three. It's up to you. You're also able to modify some of the properties of each camera system we went through. Just open up the constants module script under each perspective camera module script and mess around with the values. In version three, for example, you can change the camera offset, rotation step, rotation speed, or pan speed, which can lead you to very different results.
>
> And that's it for me today. One final note, use this to learn integrating your projects and make even cooler systems. These are just few ways to have your custom perspective camera behavior, but I incentivize you to try making your own modifications that will suit your needs on your Roblox games. I hope you like the video. Let me know in the comments if this is useful to you, and feel free to ask me more interesting things you'd like to see in the channel. See you.
