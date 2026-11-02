---
title: Control the user's camera — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/use-case-tutorials/input-and-camera/control-the-users-camera.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera.md
license: CC-BY-4.0 prose; MIT code samples
---

# Control the user's camera

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The user's view of the world is represented by a [Camera](../../../reference/engine/classes/Camera.md) object. You can change the camera behavior to suit your game in a variety of ways. For example, the camera can react to events in the world, such as shaking when a monster walks by, or locked to the side of the user character, as in a side-scroller.

## Create a first-person camera

A first-person camera is a view where the camera stays locked with the character's head, which is more accurate to real life. It's common in shooter and story games where the goal is to make the user feel immersed in the world.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/FirstPersonCameraExample.jpg)
    
First Person Camera

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/ThirdPersonCameraExample.jpg)
    
Classic Roblox Camera

  

</GridContainer>

In Studio, the [StarterPlayer](../../../reference/engine/classes/StarterPlayer.md) object contains a number of properties that affects the user's camera. The **CameraMode** property determines how the camera behaves.

1. Select **StarterPlayer**.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/StarterPlayerSelection.png)

2. Change CameraMode to **LockFirstPerson**. This ensures the user's camera doesn't move away from their head.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/CameraModeProperty.png)

3. Playtest to see the first person camera in action.

    


   If your cursor is stuck in the middle of the screen while testing, you can free up your mouse by pressing the <kbd>Escape</kbd> key or press <kbd>Shift</kbd><kbd>F5</kbd> to end the test.
   


## Create a side-scrolling camera

A side-scrolling view keeps the camera at a fixed position relative to the side of the character, giving the world a two-dimensional feel.

[alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/SidescrollingCameraExample.jpg)

### Script the camera

1. Expand StarterPlayer, and in StarterPlayerScripts add a **LocalScript** named `CameraManager`.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/CameraManagerScript.png)

2. At the top of the script, copy and paste the following code sample to get the **Players service**, and then in a new variable get the local user.

   ```lua
   local Players = game:GetService("Players")

   local player = Players.LocalPlayer
   ```

3. Create a function called `updateCamera`. This holds the logic needed to get and set a new position for the camera.

   ```lua
   local Players = game:GetService("Players")

   local player = Players.LocalPlayer

   local function updateCamera()

   end
   ```

4. Inside the function, get the user's character model and check if it exists by using an if statement.

   ```lua
   local Players = game:GetService("Players")

   local player = Players.LocalPlayer

   local function updateCamera()
       local character = player.Character
       if character then

       end
   end
   ```



Only a user can see their own camera configuration, so it is always controlled from a client script.



### Point the camera

All character models contain a part named **HumanoidRootPart**, which can be used to get the character's position in the world. This sets position the camera points at.

1. Use `FindFirstChild` to get the HumanoidRootPart and check it exists using an if statement.

   ```lua
   local Players = game:GetService("Players")

   local player = Players.LocalPlayer

   local function updateCamera()
       local character = player.Character
       if character then
           local root = character:FindFirstChild("HumanoidRootPart")
           if root then

           end
       end
   end
   ```

2. The position of the HumanoidRootPart is actually 2 studs below the user's head. To fix this, add a new [Vector3](../../../reference/engine/datatypes/Vector3.md) with a height of **2 studs** to the root's position.

   ```lua
   local Players = game:GetService("Players")

   local player = Players.LocalPlayer

   local HEIGHT_OFFSET = 2

   local function updateCamera()
       local character = player.Character
       if character then
           local root = character:FindFirstChild("HumanoidRootPart")
           if root then
               local rootPosition = root.Position + Vector3.new(0, HEIGHT_OFFSET, 0)
           end
       end
   end
   ```

   


   Separate individual numbers into variables to make them easier to tweak later.
   


### Set the camera position

The camera also needs a position. To give the user's view a 2D side-scrolling look, the camera needs to look directly at the side of the character. Place the camera to the side of the user by adding depth to just the **Z axis** of the camera's position using a [Vector3](../../../reference/engine/datatypes/Vector3.md).

```lua
local player = Players.LocalPlayer

local CAMERA_DEPTH = 24
local HEIGHT_OFFSET = 2

local function updateCamera()
    local character = player.Character
    if character then
        local root = character:FindFirstChild("HumanoidRootPart")
        if root then
            local rootPosition = root.Position + Vector3.new(0, HEIGHT_OFFSET, 0)
            local cameraPosition = Vector3.new(rootPosition.X, rootPosition.Y, CAMERA_DEPTH)
        end
    end
end

```

### Update CurrentCamera

Now that the variables for the camera's position and the camera's target are ready, it's time to update the camera's position. You can access the user's camera through the `CurrentCamera` property of Workspace. The camera has a [CFrame](../../../reference/engine/datatypes/CFrame.md) property to determine its position.

You can use [CFrame.lookAt()](../../../reference/engine/datatypes/CFrame.md) to update the camera. It takes two positions and creates a CFrame located at the first position pointed towards the second. Use [CFrame.lookAt()](../../../reference/engine/datatypes/CFrame.md) to create a CFrame that is positioned at `cameraPosition` and pointed toward `rootPosition`.

```lua
local player = Players.LocalPlayer
local camera = workspace.CurrentCamera

local CAMERA_DEPTH = 24
local HEIGHT_OFFSET = 2

local function updateCamera()
    local character = player.Character
    if character then
        local root = character:FindFirstChild("HumanoidRootPart")
        if root then
            local rootPosition = root.Position + Vector3.new(0, HEIGHT_OFFSET, 0)
            local cameraPosition = Vector3.new(rootPosition.X, rootPosition.Y, CAMERA_DEPTH)
            camera.CFrame = CFrame.lookAt(cameraPosition, rootPosition)
        end
    end
end
```

### Sync the camera

The last step is to run this function repeatedly to keep the camera in sync with the user. The image the user sees is constantly refreshing. The split second it takes to do all of the calculations necessary is called the **render step**.

[RunService:BindToRenderStep()](../../../reference/engine/classes/RunService.md) makes it simple to execute a function on every frame by accepting these three parameters:

- `name` - The name of this binding, which should be unique so it won't clash with other functions of the same name.
- `priority` - The higher the number, the higher the priority. This function should run **after** Roblox's default camera update, so the priority is set to 1 level higher than the internal camera's RenderPriority.
- `function` - The function to be bound to the render step.

1. Use [RunService:BindToRenderStep()](../../../reference/engine/classes/RunService.md) to bind the `updateCamera` function to the render step.

   ```lua
   local Players = game:GetService("Players")
   local RunService = game:GetService("RunService")

   local player = Players.LocalPlayer
   local camera = workspace.CurrentCamera

   local CAMERA_DEPTH = 24
   local HEIGHT_OFFSET = 2

   local function updateCamera()
       local character = player.Character
       if character then
           local root = character:FindFirstChild("HumanoidRootPart")
           if root then
               local rootPosition = root.Position + Vector3.new(0, HEIGHT_OFFSET, 0)
               local cameraPosition = Vector3.new(rootPosition.X, rootPosition.Y, CAMERA_DEPTH)
               camera.CFrame = CFrame.lookAt(cameraPosition, rootPosition)
           end
       end
   end

   RunService:BindToRenderStep("SidescrollingCamera", Enum.RenderPriority.Camera.Value + 1, updateCamera)
   ```

2. Playtest your code. Use the <kbd>A</kbd> and <kbd>D</kbd> keys to move your character from side to side.

## Create an isometric camera

The basic structure of getting the user's position and updating the camera's position every frame can be adapted to many other camera styles, such as an **isometric camera**. An isometric camera is a 3D view pointing slightly down at a fixed angle towards the user character.

[alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/IsometricCameraExample.jpg)

### Modify position and view

1. Using the code from the previous example, modify `cameraPosition` to add the same amount to all 3 dimensions.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/controlling-the-players-camera/VectorComponentDemonstration.jpg)

   ```lua
   local function updateCamera()
       local character = player.Character
       if character then
           local root = character:FindFirstChild("HumanoidRootPart")
           if root then
               local rootPosition = root.Position + Vector3.new(0, HEIGHT_OFFSET, 0)
               local cameraPosition = rootPosition + Vector3.new(CAMERA_DEPTH, CAMERA_DEPTH, CAMERA_DEPTH)
               camera.CFrame = CFrame.lookAt(cameraPosition, rootPosition)
           end
       end
   end

   RunService:BindToRenderStep("IsometricCamera", Enum.RenderPriority.Camera.Value + 1, updateCamera)
   ```

2. Changing the camera's [FieldOfView](../../../reference/engine/classes/Camera.md) property simulates zooming it in and out, which can give the view a flatter look. Try setting it to a value of `20` to zoom in, and increasing the camera's distance from the user to compensate.

   ```lua
   local Players = game:GetService("Players")
   local RunService = game:GetService("RunService")

   local player = Players.LocalPlayer
   local camera = workspace.CurrentCamera

   local CAMERA_DEPTH = 64
   local HEIGHT_OFFSET = 2

   camera.FieldOfView = 20

   local function updateCamera()
   ```

By changing the way the camera behaves, you can achieve a whole new look for your game. See if you can change the `cameraPosition` to achieve a top-down camera with the same script. Try tweaking settings to get a result you like!

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
