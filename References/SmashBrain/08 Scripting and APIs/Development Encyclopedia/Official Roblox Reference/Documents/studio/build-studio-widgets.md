---
title: Studio widgets — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/build-studio-widgets.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/build-studio-widgets.md
license: CC-BY-4.0 prose; MIT code samples
---

# Studio widgets

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/build-studio-widgets.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Studio gives you the power to create custom **widgets** and use them as tools and extensions. These widgets behave as custom windows/panels in Studio, and you can dock them inside of your interface or have them float as separate windows.

## Create widget UIs

All Studio widgets begin as [DockWidgetPluginGui](../reference/engine/classes/DockWidgetPluginGui.md) objects which you can fill with [GuiObjects](../reference/engine/classes/GuiObject.md), such as text labels and buttons. To create an empty widget GUI, call the [CreateDockWidgetPluginGui()](../reference/engine/classes/Plugin.md) function, passing in an ID and a [DockWidgetPluginGuiInfo](../reference/engine/datatypes/DockWidgetPluginGuiInfo.md) object.

Note the [DockWidgetPluginGuiInfo.new()](../reference/engine/datatypes/DockWidgetPluginGuiInfo.md) constructor expects its parameters in a **specific order** as follows:

<table>
  <thead>
    <tr>
      <th>#</th>
      <th>Property</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>[InitialDockState](../reference/engine/enums/InitialDockState.md)</td>
      <td>Enum</td>
      <td>One of the [InitialDockState](../reference/engine/enums/InitialDockState.md) enumerations.</td>
    </tr>
    <tr>
      <td>2</td>
      <td>`InitialEnabled`</td>
      <td>Boolean</td>
      <td>The initial enabled (visible) state of the widget GUI.</td>
    </tr>
    <tr>
      <td>3</td>
      <td>`InitialEnabledShouldOverrideRestore`</td>
      <td>Boolean</td>
      <td>If true, the value of **InitialEnabled** overrides the previously saved enabled state.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>`FloatingXSize`</td>
      <td>Integer</td>
      <td>The initial width of the GUI when **InitialDockState** is set to [InitialDockState.Float](../reference/engine/enums/InitialDockState.md).</td>
    </tr>
    <tr>
      <td>5</td>
      <td>`FloatingYSize`</td>
      <td>Integer</td>
      <td>The initial height of the GUI when **InitialDockState** is set to [InitialDockState.Float](../reference/engine/enums/InitialDockState.md).</td>
    </tr>
    <tr>
      <td>6</td>
      <td>`MinWidth`</td>
      <td>Integer</td>
      <td>The minimum width of the GUI, with some platform-specific variations.</td>
    </tr>
    <tr>
      <td>7</td>
      <td>`MinHeight`</td>
      <td>Integer</td>
      <td>The minimum height of the GUI, with some platform-specific variations.</td>
    </tr>
  </tbody>
</table>

```lua
-- Create new "DockWidgetPluginGuiInfo" object
local widgetInfo = DockWidgetPluginGuiInfo.new(
	Enum.InitialDockState.Float, -- Widget will be initialized in floating panel
	true,   -- Widget will be initially enabled
	false,  -- Don't override the previous enabled state
	200,    -- Default width of the floating window
	300,    -- Default height of the floating window
	150,    -- Minimum width of the floating window
	150     -- Minimum height of the floating window
)

-- Create new widget GUI
local testWidget = plugin:CreateDockWidgetPluginGui("TestWidget", widgetInfo)
testWidget.Title = "Test Widget"  -- Optional widget title
```



   You cannot use the [CreateDockWidgetPluginGui()](../reference/engine/classes/Plugin.md) function in scripts. You can only call it from the command bar or a [plugin](plugins.md) script.



### Customize widget UI

Once you create a widget, you can customize its user interface with [GuiObjects](../reference/engine/classes/GuiObject.md) such as informative [TextLabels](../reference/engine/classes/TextLabel.md) or interactive [ImageButtons](../reference/engine/classes/ImageButton.md). For example, the following code adds a basic [TextButton](../reference/engine/classes/TextButton.md) to the GUI window:

```lua
-- Create new widget GUI
local testWidget = plugin:CreateDockWidgetPluginGui("TestWidget", widgetInfo)
testWidget.Title = "Test Widget"  -- Optional widget title

local testButton = Instance.new("TextButton")
testButton.BorderSizePixel = 0
testButton.TextSize = 20
testButton.TextColor3 = Color3.new(1,0.2,0.4)
testButton.AnchorPoint = Vector2.new(0.5,0.5)
testButton.Size = UDim2.new(1,0,1,0)
testButton.Position = UDim2.new(0.5,0,0.5,0)
testButton.SizeConstraint = Enum.SizeConstraint.RelativeYY
testButton.Text = "Click Me"
testButton.Parent = testWidget
```



   Note that **you must parent the button to the widget** in the same way that you must parent any in-game screen [GuiObject](../reference/engine/classes/GuiObject.md) to a [ScreenGui](../reference/engine/classes/ScreenGui.md).





   To help you build consistent, effective Studio widgets, Roblox provides a [GitHub repo](https://github.com/Roblox/StudioWidgets) that contains GUI elements with a standard "Studio" look and feel. These include checkboxes, radio buttons, and input fields which have a Studio style, and they all support dark theme.



### Change Studio color themes

Effective Studio widgets ideally match the Studio **theme** setting and dynamically adjust when the theme changes. For instance, if a developer is using the dark theme, the widget's background color, images, and text labels should look nice alongside Studio's native theme colors.

The following code addition uses a `syncGuiColors()` function which is initially called along with a table of GUI objects to sync. Inside the function, a nested `setColors()` function loops through the objects and syncs specific aspects of them using [GetColor()](../reference/engine/classes/StudioTheme.md) with [StudioStyleGuideColor](../reference/engine/enums/StudioStyleGuideColor.md) enums. This `setColors()` function is immediately run to sync the Studio theme, then it's connected to the [ThemeChanged](../reference/engine/classes/Studio.md) event to detect future theme changes.

```lua
testButton.Parent = testWidget

local function syncGuiColors(objects)
	local function setColors()
		for _, guiObject in objects do
			-- Sync background color
			guiObject.BackgroundColor3 = settings().Studio.Theme:GetColor(Enum.StudioStyleGuideColor.MainBackground)
			-- Sync text color
			guiObject.TextColor3 = settings().Studio.Theme:GetColor(Enum.StudioStyleGuideColor.MainText)
		end
	end
	-- Run 'setColors()' function to initially sync colors
	setColors()
	-- Connect 'ThemeChanged' event to the 'setColors()' function
	settings().Studio.ThemeChanged:Connect(setColors)
end

-- Run 'syncGuiColors()' function to sync colors of provided objects
syncGuiColors({testButton})
```

### Customize mouse cursors

To improve the expected interaction with widget elements, you can set system-specific **mouse cursors** to GUI events, such as [MouseEnter](../reference/engine/classes/GuiObject.md) and [MouseLeave](../reference/engine/classes/GuiObject.md). The following code demonstrates how to connect a function to the [MouseEnter](../reference/engine/classes/GuiObject.md) and [MouseLeave](../reference/engine/classes/GuiObject.md) events of `testButton` to change the mouse cursor:

```lua
local function setCursor(cursorAsset)
	plugin:GetMouse().Icon = cursorAsset
end

testButton.MouseEnter:Connect(function()
	setCursor("rbxasset://SystemCursors/PointingHand")
end)
testButton.MouseLeave:Connect(function()
	setCursor("")
end)
```

Reference the following table for a list of mouse cursors and their potential use cases:

<table>
  <thead>
    <tr>
      <th>Mouse Cursor Icon</th>
      <th>Asset</th>
      <th>Use Case</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Pointer.png)</td>
      <td>`rbxasset://SystemCursors/Arrow`</td>
      <td>Default clicking and selection.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-PointingHand.png)</td>
      <td>`rbxasset://SystemCursors/PointingHand`</td>
      <td>Hovering over an active link/button.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-OpenHand.png)</td>
      <td>`rbxasset://SystemCursors/OpenHand`</td>
      <td>Hovering over a draggable item.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-GrabbingHand.png)</td>
      <td>`rbxasset://SystemCursors/ClosedHand`</td>
      <td>Dragging an item.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-IBeam.png)</td>
      <td>`rbxasset://SystemCursors/IBeam`</td>
      <td>Hovering in a text field.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNS.png)</td>
      <td>`rbxasset://SystemCursors/SizeNS`</td>
      <td>Hovering over a vertical resize handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeEW.png)</td>
      <td>`rbxasset://SystemCursors/SizeEW`</td>
      <td>Hovering over a horizontal resize handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNESW.png)</td>
      <td>`rbxasset://SystemCursors/SizeNESW`</td>
      <td>Hovering over a corner resize handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNWSE.png)</td>
      <td>`rbxasset://SystemCursors/SizeNWSE`</td>
      <td>Hovering over a corner resize handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeAll.png)</td>
      <td>`rbxasset://SystemCursors/SizeAll`</td>
      <td>Hovering over a multi-direction resize handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitV.png)</td>
      <td>`rbxasset://SystemCursors/SplitNS`</td>
      <td>Hovering over a vertical "split" handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitH.png)</td>
      <td>`rbxasset://SystemCursors/SplitEW`</td>
      <td>Hovering over a horizontal "split" handle.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Forbidden.png)</td>
      <td>`rbxasset://SystemCursors/Forbidden`</td>
      <td>Hovering over a locked/forbidden item.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Wait.png)</td>
      <td>`rbxasset://SystemCursors/Wait`</td>
      <td>Indicating an action is in progress.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Busy.png)</td>
      <td>`rbxasset://SystemCursors/Busy`</td>
      <td>	Indicating the system is busy.</td>
    </tr>
    <tr>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Crosshair.png)</td>
      <td>`rbxasset://SystemCursors/Cross`</td>
      <td>Hovering over a pinpoint selection area.</td>
    </tr>
  </tbody>
</table>



   Note that these cursor looks are only an approximation — the actual cursors match your default operating system cursors.



## Gather user input

UI elements such as [TextBox](../reference/engine/classes/TextBox.md) and [TextButton](../reference/engine/classes/TextButton.md) work normally in Studio widgets, and you can build interfaces just like you normally would on Roblox. However, [UserInputService](../reference/engine/classes/UserInputService.md) doesn't work since these services expect the main game window to be in focus.

One workaround for generic input events is to create a transparent [Frame](../reference/engine/classes/Frame.md) and overlay it over the entire screen. The following code sample creates a frame, and when the user clicks on the frame, the [GuiObject.InputBegan](../reference/engine/classes/GuiObject.md) event captures keyboard input on the frame until the user clicks away:

```lua
local frame = Instance.new("Frame")
frame.BackgroundTransparency = 1  -- Hide the frame
frame.Size = UDim2.new(1, 0, 1, 0)  -- Cover the screen
frame.Position = UDim2.new(0, 0, 0, 0)
frame.Parent = testWidget

local function onInputBegan(inputObject)
	-- Process the input object here, for example detect key presses
end
frame.InputBegan:Connect(onInputBegan)
```

## Drag-and-drop interaction

Using drag-and-drop interactions for your widgets is a simple way to improve the flow of data. To create this interaction, you must define the element to drag, initiate the drag, create a drop target, and process the drop action.

### Create drag source

You can start a drag action by calling
[Plugin:StartDrag()](../reference/engine/classes/Plugin.md) when the user
presses a mouse button on some UI element, typically a
[TextButton](../reference/engine/classes/TextButton.md) or
[ImageButton](../reference/engine/classes/ImageButton.md) within a widget. The following code sample creates a single
window widget with a text button inside it.

```lua
-- Create the widget first
local widgetInfo = DockWidgetPluginGuiInfo.new(Enum.InitialDockState.Float, true, true, 300, 200)
local dragSourceWidget = plugin:CreateDockWidgetPluginGui("Drag Source", widgetInfo)
dragSourceWidget.Title = "Drag Source"

-- Create a TextButton that will initiate the drag
local dragButton = Instance.new("TextButton")
dragButton.Size = UDim2.new(1, 0, 1, 0)
dragButton.Text = "Drag me!"
dragButton.Parent = dragSourceWidget
```

### Initiate the drag

When the user clicks on the
[TextButton](../reference/engine/classes/TextButton.md), you can initiate drag through the [MouseButton1Down()](../reference/engine/classes/GuiButton.md) event which fires as soon as the user presses the mouse button.

Within the connected function, determine the data to drag. The data's **type** should be
reflected in the `MimeType` key, the **content** of the drag should be reflected
within the `Data` key, and the **sender** should describe itself in the `Sender`
key. See the [Plugin:StartDrag()](../reference/engine/classes/Plugin.md) page for more details.

```lua
local function onButton1Down()
	local dragInfo = {
		Data = "Hello, world",      -- The data being dragged
		MimeType = "text/plain",    -- Describes the MIME type of the data
		Sender = "SomeDragSource",  -- Describes from where the data originated
		MouseIcon = "",             -- Image content to use for the cursor
		DragIcon = "",              -- Image content to render under the cursor during drag
		HotSpot = Vector2.zero      -- Where on the DragIcon to center the cursor
	}
	plugin:StartDrag(dragInfo)
end

dragButton.MouseButton1Down:Connect(onButton1Down)
```

### Create drop target

The [PluginGui.PluginDragDropped](../reference/engine/classes/PluginGui.md)
event fires when the user releases their mouse on a window during a drag. When
this occurs, you need to define a **drop target** such as a second widget with a
[TextLabel](../reference/engine/classes/TextLabel.md) to detect drops.

```lua
local dragTargetWidget = plugin:CreateDockWidgetPluginGui("Drop Target", widgetInfo)
dragTargetWidget.Title = "Drop Target"

-- This TextLabel will display what was dropped
local textLabel = Instance.new("TextLabel")
textLabel.Size = UDim2.new(1, 0, 1, 0)
textLabel.Text = "Drop here..."
textLabel.Parent = dragTargetWidget
```

### Process the drop action

After creating a drop target, connect the [PluginGui.PluginDragDropped](../reference/engine/classes/PluginGui.md) event on the drop target widget:

```lua
local function onDragDrop(dragData)
	print("PluginDragDropped")
	if dragData.MimeType == "text/plain" then
		textLabel.Text = dragData.Data
	else
		textLabel.Text = dragData.MimeType
	end
end

dragTargetWidget.PluginDragDropped:Connect(onDragDrop)
```

While a drag is still in progress, these three events fire as the user moves their mouse over a widget:

- [PluginDragEntered](../reference/engine/classes/PluginGui.md) – fires when the user hovers the mouse over a window
- [PluginDragMoved](../reference/engine/classes/PluginGui.md) –
  fires repeatedly as the user moves their mouse over a window. This is useful
  for showing a "Drop here!" message.
- [PluginDragLeft](../reference/engine/classes/PluginGui.md) – fires
  when the user's cursor leaves a window. This is useful for hiding a "Drop here!" message.

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
