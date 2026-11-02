---
title: Detect user input — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/use-case-tutorials/input-and-camera/detect-user-input.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/input-and-camera/detect-user-input.md
license: CC-BY-4.0 prose; MIT code samples
---

# Detect user input

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/input-and-camera/detect-user-input.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Connecting user input to actions gives users much better and more intuitive control over your game's features. In this tutorial, you will bind a reloading action to a specific key.


	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/detecting-user-input/ReloadingSymbol.mp4)



## Get started

This tutorial uses the **Blaster** tool created in [Create Player Tools](../scripting/intermediate-scripting/create-player-tools.md). You can follow those instructions to create the tool or you can download the [Blaster](https://www.roblox.com/library/6571559694/Blaster) model and insert it into **StarterPack**.

Models can be added into your Inventory to be used between any game. To add a model to your game:

1. In a browser, open the [model](https://www.roblox.com/library/6571559694/Blaster) page, click the **Get** button. This adds the model into your inventory.
2. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../../projects/assets/toolbox.md) and select the **Inventory** tab.
3. Make sure the dropdown is on **My Models**.
4. Select the **Blaster** model to add it into the game.

## Create an action handler

First, you'll need a function to handle when user input is detected.

1. Open the **ToolController** [LocalScript](../../../reference/engine/classes/LocalScript.md) inside of the Blaster.

   [View of the Explorer where the ToolController script inside of the Blaster tool is selected](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/detecting-user-input/ToolControllerExplorer.png)

2. Make a variable to store a name for the action.

   ```lua
   local tool = script.Parent

   local RELOAD_ACTION = "reloadWeapon"

   local function toolEquipped()
   	tool.Handle.Equip:Play()
   end

   local function toolActivated()
   	tool.Handle.Activate:Play()
   end

   tool.Equipped:Connect(toolEquipped)
   tool.Activated:Connect(toolActivated)
   ```

3. Create a function named onAction that receives three arguments: `actionName`, `inputState`, and `inputObject`. This will be the function that runs when user input is detected.

   ```lua
   local tool = script.Parent

   local RELOAD_ACTION = "reloadWeapon"

   local function onAction(actionName, inputState, inputObject)

   end

   local function toolEquipped()
   	tool.Handle.Equip:Play()
   end
   ```

4. Inside the function, check that the given `actionName` matches the reload action name and make sure `inputState` is [UserInputState.Begin](../../../reference/engine/enums/UserInputState.md) (the beginning state). This is important because the function will run every time the `inputState` changes, but the reload only needs to happen once.

   ```lua
   local function onAction(actionName, inputState, inputObject)
   	if actionName == RELOAD_ACTION and inputState == Enum.UserInputState.Begin then

   	end
   end
   ```

5. To make it obvious when the user reloads, change the [TextureId](../../../reference/engine/classes/BackpackItem.md) of the tool to `"rbxassetid://6593020923"` for a moment, and then change it back to its original value of `"rbxassetid://92628145"`.

   ```lua
   local function onAction(actionName, inputState, inputObject)
   	if actionName == RELOAD_ACTION and inputState == Enum.UserInputState.Begin then
   		tool.TextureId = "rbxassetid://6593020923"
   		task.wait(2)
   		tool.TextureId = "rbxassetid://92628145"
   	end
   end
   ```

## Bind the action

[ContextActionService](../../../reference/engine/classes/ContextActionService.md) can be used to **bind** a function to a specific input by using the [BindAction](../../../reference/engine/classes/ContextActionService.md) function, which accepts several arguments:

- The name of the action.
- The function to handle the action (also called a "callback").
- Whether or not a touchscreen button should be displayed.
- Any amount of `KeyCodes` to detect and associate with the action.

KeyCodes are values that represent different input buttons, such as keyboard keys or controller buttons. A full list of codes is available [here](../../../reference/engine/enums/KeyCode.md).

1. Get [ContextActionService](../../../reference/engine/classes/ContextActionService.md) at the top of the script.

   ```lua
   local ContextActionService = game:GetService("ContextActionService")

   local tool = script.Parent

   local RELOAD_ACTION = "reloadWeapon"
   ```

2. Inside of the `toolEquipped` function, call `BindAction` and pass through the following arguments:

   - The name of the action (`RELOAD_ACTION`)
   - The action handler (`onAction`)
   - A value to create a touch button (`true`)
   - A key press to detect ([KeyCode.R](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)

   ```lua
   local RELOAD_ACTION = "reloadWeapon"

   local function onAction(actionName, inputState, inputObject)
   	if actionName == RELOAD_ACTION and inputState == Enum.UserInputState.Begin then
   		tool.TextureId = "rbxassetid://6593020923"
   		task.wait(2)
   		tool.TextureId = "rbxassetid://92628145"
   	end
   end

   local function toolEquipped()
   	ContextActionService:BindAction(RELOAD_ACTION, onAction, true, Enum.KeyCode.R)
   	tool.Handle.Equip:Play()
   end
   ```

3. Playtest by equipping the tool and pressing the <kbd>R</kbd> key on your keyboard. The backpack icon should momentarily change to a waiting symbol to signal that the weapon is reloading:


	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/detecting-user-input/ReloadingSymbolZoomInOnly.mp4)



## Unbind the action

When the user unequips the tool, the action needs to be **unbound** so they can't reload without the tool being equipped.

1. Create a new function called `toolUnequipped` and call [UnbindAction](../../../reference/engine/classes/ContextActionService.md), passing through the action name.

   ```lua
   local function toolEquipped()
   	ContextActionService:BindAction(RELOAD_ACTION, onAction, true, Enum.KeyCode.R)
   	tool.Handle.Equip:Play()
   end

   local function toolUnequipped()
   	ContextActionService:UnbindAction(RELOAD_ACTION)
   end

   local function toolActivated()
   	tool.Handle.Activate:Play()
   end

   tool.Equipped:Connect(toolEquipped)
   tool.Activated:Connect(toolActivated)
   ```

2. Connect the `toolUnequipped` function to the [Unequipped](../../../reference/engine/classes/Tool.md) event so the function will run when the event fires.

   ```lua
   local ContextActionService = game:GetService("ContextActionService")

   local tool = script.Parent

   local RELOAD_ACTION = "reloadWeapon"

   local function onAction(actionName, inputState, inputObject)
   	if actionName == RELOAD_ACTION and inputState == Enum.UserInputState.Begin then
   		tool.TextureId = "rbxassetid://6593020923"
   		task.wait(2)
   		tool.TextureId = "rbxassetid://92628145"
   	end
   end

   local function toolEquipped()
   	ContextActionService:BindAction(RELOAD_ACTION, onAction, true, Enum.KeyCode.R)
   	tool.Handle.Equip:Play()
   end

   local function toolUnequipped()
   	ContextActionService:UnbindAction(RELOAD_ACTION)
   end

   local function toolActivated()
   	tool.Handle.Activate:Play()
   end

   tool.Equipped:Connect(toolEquipped)
   tool.Unequipped:Connect(toolUnequipped)
   tool.Activated:Connect(toolActivated)
   ```

3. Playtest to confirm that everything works correctly. You should be able to reload when the tool is equipped, but not when it is unequipped.


	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/detecting-user-input/ReloadingSymbol.mp4)



Your reloading animation is now complete - for an extra challenge, try counting down an ammo counter each time the blaster is fired. You can then deactivate the `toolActivated` function when the gun has no ammo, then reactivate it once the reload animation is finished.

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
