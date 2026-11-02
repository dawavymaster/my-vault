---
title: ContextActionService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ContextActionService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ContextActionService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service used to bind user input to contextual actions.


Allows an experience to bind user input to contextual actions, or actions that
are only enabled under some condition or period of time. For example, allowing
a player to open a door only while close by. In code, an action is simply a
string (the name of the action) used by the service to differentiate between
unique actions. The action string is provided to
[BindAction](ContextActionService.md) and
[UnbindAction](ContextActionService.md), among other member
functions. If two actions are bound to the same input, the most recently bound
will take priority. When the most recent action is unbound, the one bound
before that takes control again. Since this service deals with user input, you
can only use it in client-side [LocalScripts](LocalScript.md).

#### Context and Action

A **context** is simply a condition during which a player may perform some
action. Some examples include holding a [Tool](Tool.md), being
[seated](Seat.md) in a car or standing near a door. Whatever the case may
be, it is up to your [LocalScripts](LocalScript.md) to call
[BindAction](ContextActionService.md) when the context is
entered and [UnbindAction](ContextActionService.md) when the
context is left.

An **action** is simply some input that can be performed by the player while
in that context. Such an action could open/close some menu, trigger a
secondary tool action or send a request to the server using
[RemoteFunction:InvokeServer()](RemoteFunction.md). An action is identified by a unique
string as the first parameter of both
[BindAction](ContextActionService.md) and
[UnbindAction](ContextActionService.md). The string can be
anything, but it should reflect the **action being performed, not the input
being used**. For example, don't use "KeyH" as an action name - use "CarHorn"
instead. It is best to define your actions as a constant at the top of your
script since you will use it in at least three different places in your code.

#### Binding Actions Contextually

It's better to use ContextActionService's
[BindAction](ContextActionService.md) than
[UserInputService.InputBegan](UserInputService.md) for most cases. For
[UserInputService.InputBegan](UserInputService.md), your connected function would have to
check if the player is in the context of the action being performed. In most
cases, this is harder than just calling a function when a context is entered/
left. For example, if you want to have the `H` key trigger a car horn sound
while the player is sitting in it, the player might type "hello" in chat or
otherwise use the `H` key for something else. It is harder to determine if
something else is using the H key (like chat) - the car might honk when the
player didn't mean to. If you instead use
[BindAction](ContextActionService.md) and
[UnbindAction](ContextActionService.md) when the player
enters/leaves the car, [ContextActionService](ContextActionService.md) will make sure that `H`
key presses trigger the honk action only when it is the most recently bound
action. If something else (like chat) takes control, you won't have to worry
about checking that.

#### Inspecting Bound Actions

To see a list of actions and their bound inputs, you can inspect the "Action
Bindings" tab in the Developer Console (F9 while in game). This shows all
bindings, including those bound by Roblox core scripts and default
camera/control scripts too. This is useful for debugging if your actions are
being bound/unbound at the correct times, or if some other action is stealing
input from your actions. For example, if you are attempting to bind
<kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd>, it may be the case that
default character movement scripts are binding over those same keys.
Similarly, the camera control script can steal right-click input if the script
runs after yours.

#### Keyboardless Input

This service is especially useful for supporting gamepad and touch input. For
gamepad input, you might choose to bind the B button to an action that returns
the user to the previous menu when they enter another menu. For touch,
on-screen touch buttons can be used in place of key presses: these buttons
display only while the action is bound, and the position, text and/or images
of these buttons can be configured through this service. They're somewhat
limited in the amount of customization provided by this service; it's usually
a better idea to make your own on-screen buttons using [ImageButton](ImageButton.md) or
[TextButton](TextButton.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["ContextActionService-Tool-Reload"]

## Methods

### ContextActionService:BindAction

Bind user input to an action given an action handling function.


Bind an action to user input given an action handling function. Upon a
matching input being performed, the action handler function will be called
with the arguments listed below. Valid input enum items include those
within the following: [KeyCode](../enums/KeyCode.md), [UserInputType](../enums/UserInputType.md) or
[PlayerActions](../enums/PlayerActions.md) . Call this function when a player **enters the
context** in which an action can be performed. When the player leaves the
context, call [UnbindAction()](ContextActionService.md)
with the same `actionName`.

The code sample below shows how a [Sound](Sound.md) can be
[played](Sound.md) while a key (<kbd>H</kbd>), game pad button,
or touch screen button is pressed.

```lua
local ContextActionService = game:GetService("ContextActionService")

-- A car horn sound
local honkSound = Instance.new("Sound", workspace)
honkSound.Looped = true
honkSound.SoundId = "rbxassetid://9120386436"

local function handleAction(actionName, inputState, inputObject)
	if actionName == "HonkHorn" then
		if inputState == Enum.UserInputState.Begin then
			honkSound:Play()
		else
			honkSound:Pause()
		end
	end
end

-- When the player sits in the vehicle:
ContextActionService:BindAction("HonkHorn", handleAction, true, Enum.KeyCode.H, Enum.KeyCode.ButtonY)

-- When the player gets out:
ContextActionService:UnbindAction("HonkHorn")
```

#### Action Handler Parameters

The action handler functions are called with the following parameters:

<table>
<tr>
  <th>#</th>
  <th>Type</th>
  <th>Description</th>
</tr>
<tr>
  <td>1</td>
  <td><code>string</code></td>
  <td>The same string that was originally passed to <code>Class.ContextActionService:BindAction()|BindAction()</code>.
  This allows one function to handle multiple actions at once, if necessary.</td>
</tr>
<tr>
  <td>2</td>
  <td><code>Enum.UserInputState</code></td>
  <td>The state of the input. <code>Enum.UserInputState|Cancel</code> is sent
  if some input was in progress and another action bound over that in-progress
  input, or if the in-progress bound action was unbound through <code>Class.ContextActionService:UnbindAction()|UnbindAction()</code>.</td>
</tr>
<tr>
  <td>3</td>
  <td><code>InputObject</code></td>
  <td>An object that contains information about the input (varies based on
  <code>Enum.UserInputType</code>). The <code>Class.InputObject</code> sometimes won't match the inputs the action
  was bound to: when the <code>Enum.UserInputState|Cancel</code> state is sent, this object will be
  <code>Enum.KeyCode.Unknown</code> and <code>Enum.UserInputType.None</code>.</td>
</tr>
</table>

#### Action Bindings Stack

Action bindings behave like a stack: if two actions are bound to the same
user input, the **most recently bound** action handler will be used. If an
action handler returns [ContextActionResult.Pass](../enums/ContextActionResult.md), the next most
recently bound action handler will be called, and so on until a handler
sinks the input (by returning `nil` or [ContextActionResult.Sink](https://create.roblox.com/docs/reference/engine/enums/ContextActionResult.md%29).
When [UnbindAction](ContextActionService.md) is called,
the action handler is removed from the stack. This stack behavior can be
overridden using
[BindActionAtPriority](ContextActionService.md),
where an additional priority parameter after `createTouchButton` may
override the order in which actions are bound (higher before lower).

#### Touch Buttons

In addition to input types, this function's third parameter controls
whether a button is created for
[TouchEnabled](UserInputService.md) devices. Upon the first
touch button's creation, a [ScreenGui](ScreenGui.md) named "ContextActionGui" is
added to the [PlayerGui](PlayerGui.md). Inside the ScreenGui is a [Frame](Frame.md)
called "ContextButtonFrame" is added. It is in this frame in which
[ImageButtons](ImageButton.md) for bound actions are parented; you can
use [GetButton()](ContextActionService.md) to retrieve such
buttons for customization. A maximum of 7 touch buttons can be created
through [BindAction()](ContextActionService.md).


**Code Samples:** ["ContextActionService-Tool-Reload", "General-Action-Handler", "Stacked-Action-Handlers"]

**Parameters**

- actionName (`string`): A string representing the action being performed (e.g. "HonkHorn" or
"OpenDoor").


- functionToBind (`Function`): The action-handling function, called with the following parameters
when the bound inputs are triggered: string (actionName),
[UserInputState](../enums/UserInputState.md) and an InputObject.


- createTouchButton (`boolean`): Whether a GUI button should be created for the action on touch input
devices.


- inputTypes (`Tuple`): Any number of [KeyCode](../enums/KeyCode.md) or [UserInputType](../enums/UserInputType.md) representing the
inputs to bind to the action.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:BindActionAtPriority

Behaves like [BindAction](ContextActionService.md) but also
allows a priority to be assigned to the bound action for overlapping input
types (higher before lower).


BindActionAtPriority behaves like
[BindAction](ContextActionService.md) but also allows a
priority to be assigned to the bound action. If multiple actions are bound
to the same input, the higher priority function is called regardless of
the order in which the actions were bound. In other words, this function
overrides the normal "stack" behavior of BindAction.


**Code Samples:** ["contextactionservice-bindaction-priorities"]

**Parameters**

- actionName (`string`): A string representing the action being performed (e.g. "HonkHorn" or
"OpenDoor").


- functionToBind (`Function`): The action-handling function, called with the following parameters
when the bound inputs are triggered: string (actionName),
[UserInputState](../enums/UserInputState.md) and an InputObject.


- createTouchButton (`boolean`): Whether a GUI button should be created for the action on touch input
devices.


- priorityLevel (`int`): The priority level at which the action should be bound (higher
considered before lower).


- inputTypes (`Tuple`): Any number of Enum.KeyCode or Enum.UserInputType representing the
inputs to bind to the action.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:BindActionToInputTypes

Binds _functionToBind_ to input events such as key presses, mouse
movement, or controller input.


This function binds _functionToBind_ to input events such as key presses,
mouse movement, or controller input. The specific input types the engine
listens for are listed as parameters of BindAction. Whenever a player uses
any of these input types, the Roblox Engine calls "functionToBind".
BindAction sets the priorityLevel via [ContextActionPriority](../enums/ContextActionPriority.md) to
Default.Value, which is 2000. Use [ContextActionService:GetButton()](ContextActionService.md)
to control the priority of bound events.

In addition to input types, BindAction has a createTouchButton parameter.
When this is set to true it creates an [ImageButton](ImageButton.md) on any device
with a touchscreen. A [ScreenGui](ScreenGui.md) is also created to put the context
buttons into named ContextActionGui and is parented to [PlayerGui](PlayerGui.md).
The created ImageButton is parented to this ContextActionGui. GetButton
can be used to retrieve the button that was created.

If an input has more than one function bound to it, each function will be
placed on a stack. A stack obeys the principle of last in first out. So
the first object placed on the stack will be on the top. The next object
placed on the stack becomes the top and the previous object moves one
position down (like a stack of books). When the input is triggered, the
function at the top of the stack is called. If the function returns
[ContextActionResult](../enums/ContextActionResult.md).Pass this will continue down the stack. To
remove a function from being called by all input that it was bound by use
[ContextActionService:UnbindAction()](ContextActionService.md).

BindAction allows control over whether or not a bound action should be
processed by other actions on the stack using [ContextActionResult](../enums/ContextActionResult.md).
If [ContextActionResult.Pass](../enums/ContextActionResult.md) is returned in the callback function,
every action below it in the stack (last function called gets executed
first) will get a chance to process it. Anything other than Pass will be
treated as [ContextActionResult.Sink](../enums/ContextActionResult.md), including `nil`. It will also
sink if the callback is yielded.


**Parameters**

- actionName (`string`): 

- functionToBind (`Function`): 

- createTouchButton (`boolean`): 

- inputTypes (`Tuple`): 

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.ContextActionService:BindAction()`
which should be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:BindActivate

Bind a [KeyCode](../enums/KeyCode.md) with a specific [UserInputType](../enums/UserInputType.md) to trigger
[Tool.Activation](Tool.md) and [ClickDetector](ClickDetector.md) events.


Bind a [KeyCode](../enums/KeyCode.md) that can be used with a [UserInputType](../enums/UserInputType.md) to
activate [ClickDetector](ClickDetector.md) events, [Tools](Tool.md), and
[GuiButtons](GuiButton.md). When the given key/button is pressed, it
fires the [Mouse.Button1Down](Mouse.md) event on the mouse sent to
[Tool.Equipped](Tool.md). This in turn fires the [Tool.Activated](Tool.md) event
if [Tool.ManualActivationOnly](Tool.md) is not set to true. For gamepad
input, this function is called by the default control scripts in order to
bind the ButtonR2 [KeyCode](../enums/KeyCode.md).

Note that the [UserInputType](../enums/UserInputType.md) specified must be `Keyboard` or
`Gamepad1` through `Gamepad8` in order to be valid.


**Parameters**

- userInputTypeForActivation (`UserInputType`): Must be Keyboard or Gamepad1 through Gamepad8.


- keyCodesForActivation (`Tuple`): Any number of [KeyCode](../enums/KeyCode.md) values that trigger [Tool](Tool.md)
activation for the specified [UserInputType](../enums/UserInputType.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:GetAllBoundActionInfo

Get a table of information about all bound actions (key is the name passed
to [BindAction](ContextActionService.md), value is a table
from [GetBoundActionInfo](ContextActionService.md)
when called with the key).


GetAllBoundActioninfo returns a table which maps all actions' names (those
originally passed to [BindAction](https://create.roblox.com/docs/reference/engine/classes/ContextActionService.md%29)
to a table returned by
[GetBoundActionInfo](ContextActionService.md) when
called with the action name itself. Using this function, you can inspect
all presently bound actions. This is useful when debugging their priority
levels or stack orders.


**Returns**

- result (`Dictionary`): A dictionary mapping each bound action name to its info table.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:GetBoundActionInfo

Get a table of information about a bound action given its name originally
passed to [BindAction](ContextActionService.md).


GetBoundActionInfo returns a table with the following keys describing a
bound action given its name. To get the same information for all actions
at once, use
[GetAllBoundActionInfo](ContextActionService.md).

<table>
<tr>
  <th>Name</th>
  <th>Type</th>
  <th>Description</th>
</tr>
<tr>
  <td><code>stackOrder</code></td>
  <td>number</td>
  <td>

Describes the index of the action on the stack (increasing)

</td>
</tr>
<tr>
  <td><code>priorityLevel</code>*</td>
  <td>number</td>
  <td>

Describes the
<code>Class.ContextActionService:BindActionAtPriority()|priority</code>
level of the action

</td>
</tr>
<tr>
  <td><code>createTouchButton</code></td>
  <td>bool</td>
  <td>

Describes whether a touch button should be created on
<code>Class.UserInputService.TouchEnabled|TouchEnabled</code> devices

</td>
</tr>
<tr>
  <td><code>inputTypes</code></td>
  <td>table</td>
  <td>

The input types passed to
<code>Class.ContextActionService:BindAction()|BindAction</code> for which
this action will trigger

</td>
</tr>
<tr>
  <td><code>description</code>†</td>
  <td>string</td>
  <td>

The description of action set by
<code>Class.ContextActionService:SetDescription()|SetDescription</code>

</td>
</tr>
<tr>
  <td><code>title</code>†</td>
  <td>string</td>
  <td>

The title of the action set by
<code>Class.ContextActionService:SetTitle()|SetTitle</code>

</td>
</tr>
<tr>
  <td><code>image</code>†</td>
  <td>string</td>
  <td>

The image of the action's touch button set by
<code>Class.ContextActionService:SetImage()|SetImage</code>

</td>
</tr>
</table>

\* Priority level will still be included even if
[BindActionAtPriority](ContextActionService.md)
wasn't used - by default it will be 2000.

† Indicates that this field will be `nil` if the associated method was not
called for the given action.


**Parameters**

- actionName (`string`): The name of the action originally passed to BindAction.


**Returns**

- result (`Dictionary`): A dictionary with keys describing the bound action, including
stackOrder, priorityLevel, createTouchButton, inputTypes, description,
title, and image.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:GetButton

Retrieves a [ImageButton](ImageButton.md) of a
[bound](ContextActionService.md) action that had a touch
input button created.


GetButton returns the [ImageButton](ImageButton.md) created by
[BindAction](ContextActionService.md) if its third
parameter was true and the device is
[TouchEnabled](UserInputService.md). The only parameter to
this function must match exactly the name of the action originally sent to
BindAction.

If no such action was bound or if a button was not created, this function
returns `nil`.


**Parameters**

- actionName (`string`): The name of the action originally passed to BindAction.


**Returns**

- result (`Instance`): An ImageButton created by BindAction.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:GetCurrentLocalToolIcon

Return the [BackpackItem.TextureId](BackpackItem.md) of a [Tool](Tool.md) currently
[equipped](Tool.md) by the [Player](Player.md).


GetCurrentLocalToolIcon will return the [BackpackItem.TextureId](BackpackItem.md) of
a [Tool](Tool.md) currently [equipped](Tool.md) by the
[Player](Player.md), or `nil` if there is no such Tool or if the player lacks a
[Character](Player.md).


**Returns**

- result (`string`): A content string from the Tool's TextureId, or `nil` if one could not
be found.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:SetDescription

Given the name of a bound action with a touch button, sets the description
of the action.


SetDescription will set the description of an action bound by
[BindAction](ContextActionService.md). In a list of
available actions, this would be text that describes the given action.

Although the name may suggest that this method is related to the family of
functions that customize a touch button for actions that create them
([SetTitle](ContextActionService.md),
[SetImage](ContextActionService.md) and
[SetPosition](https://create.roblox.com/docs/reference/engine/classes/ContextActionService.md%29), this method does
not affect such a button. This method merely sets a text description of an
action, and nothing more.


**Code Samples:** ["contextactionservice-touch-button"]

**Parameters**

- actionName (`string`): The name of the action originally passed to BindAction.


- description (`string`): A text description of the action, such as "Honk the car's horn" or
"Open the inventory".


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:SetImage

If `actionName` key contains a bound action, then `image` is set as the
image of the touch button.


This method sets the image shown on a touch button created by
[BindAction()](ContextActionService.md). Specifically, it
sets the [ImageLabel.Image](ImageLabel.md) property of the [ImageLabel](ImageLabel.md)
within the [ImageButton](ImageButton.md) that would be returned by
[GetButton](ContextActionService.md). If no such bound
action exists (e.g. nothing is returned by GetButton), this function does
nothing and throws no error.

This function is part of a family of methods that customize the touch
button of an action. Others in this family include
[SetPosition](ContextActionService.md) and
[SetTitle](ContextActionService.md).


**Code Samples:** ["contextactionservice-touch-button"]

**Parameters**

- actionName (`string`): The name of the action originally passed to BindAction.


- image (`string`): The value to which the Image property should be set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:SetPosition

Given the name of a bound action with a touch button, sets the position of
the button within the ContextButtonFrame.


This method sets the position of a touch button created by
[BindAction()](ContextActionService.md). Specifically, it
sets the [GuiObject.Position](GuiObject.md) property of the [ImageButton](ImageButton.md)
that would be returned by
[GetButton](ContextActionService.md). If no such bound
action exists (e.g. nothing is returned by GetButton), this function does
nothing and throws no error.

This function is part of a family of methods that customize the touch
button of an action. Others in this family include
[SetImage](ContextActionService.md) and
[SetTitle](ContextActionService.md).


**Code Samples:** ["contextactionservice-touch-button"]

**Parameters**

- actionName (`string`): The name of the action originally passed to BindAction.


- position (`UDim2`): The position within the ContextButtonFrame.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:SetTitle

Given the name of a bound action with a touch button, sets the text shown
on the button.


SetTitle will set the text shown on a touch button created by
[BindAction](ContextActionService.md). Specifically, this
sets the [TextLabel.Text](TextLabel.md) property of a [TextLabel](TextLabel.md) within the
[ImageButton](ImageButton.md) that would be returned by
[GetButton](ContextActionService.md). If no such bound
action exists (e.g. nothing is returned by GetButton), this function does
nothing and throws no error.

This function is part of a family of methods that customize the touch
button of an action. Others in this family include
[SetImage](ContextActionService.md) and
[SetPosition](ContextActionService.md).


**Code Samples:** ["contextactionservice-touch-button"]

**Parameters**

- actionName (`string`): The name of the action originally passed to BindAction.


- title (`string`): The text to display on the button.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:UnbindAction

Unbind an action from input given its name.


UnbindAction will unbind an action by name from user inputs so that the
action handler function will no longer be called. Call this function when
the context for some action is no longer applicable, such as closing a
user interface, exiting a car or [unequipping](Tool.md) a
[Tool](Tool.md). See [BindAction](ContextActionService.md) for
more information on how bound actions operate.

This function **will not** throw an error if there is no such action bound
with the given string. Using
[GetAllBoundActionInfo](ContextActionService.md)
or the Developer Console's "Action Bindings" tab, you can find out what
actions are presently bound.


**Code Samples:** ["ContextActionService-Tool-Reload"]

**Parameters**

- actionName (`string`): The name of the action to unbind, as originally passed to BindAction.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:UnbindActivate

Unbind a [KeyCode](../enums/KeyCode.md) with a specific [UserInputType](../enums/UserInputType.md) from
triggering [Tool.Activation](Tool.md) when bound with
[ContextActionService:BindActivate()](ContextActionService.md).


UnbindActivate unbinds an [KeyCode](../enums/KeyCode.md) used with an [UserInputType](../enums/UserInputType.md)
for activating a [Tool](Tool.md) (or a [HopperBin](https://create.roblox.com/docs/reference/engine/classes/HopperBin.md%29) using
[BindActivate](ContextActionService.md). This function
essentially undoes the action performed by that function.


**Parameters**

- userInputTypeForActivation (`UserInputType`): The same UserInputType originally sent to BindActivate.


- keyCodeForActivation (`KeyCode`): The same KeyCode originally sent to BindActivate.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### ContextActionService:UnbindAllActions

Removes all functions bound. No actionNames will remain. All touch buttons
will be removed.


Removes all functions bound. No actionNames will remain. All touch buttons
will be removed. If a button was manipulated manually there is no
guarantee it will be cleaned up.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

## Events

### ContextActionService.LocalToolEquipped

Fires when the current player equips a [Tool](Tool.md).


Fires when a [Tool](Tool.md) is added as a child of the local player's
[Character](Player.md) model, which occurs when the player
equips the tool. The `toolEquipped` parameter is the [Tool](Tool.md) instance
that was equipped.

This event fires only for [Tool](Tool.md) children added to the character, so
it does not fire for non-Tool children. The connection is re-established
each time the player's character respawns.

This event is useful for updating contextual action bindings when a tool
is equipped. For example, you can call
[BindAction](ContextActionService.md) inside a handler
connected to this event to set up tool-specific input, then call
[UnbindAction](ContextActionService.md) in the
corresponding [ContextActionService.LocalToolUnequipped](ContextActionService.md) handler.


**Parameters**

- toolEquipped (`Instance`): The [Tool](Tool.md) instance that was equipped.


**Security:** None

**Capabilities:** ["Input"]

### ContextActionService.LocalToolUnequipped

Fires when the current player unequips a [Tool](Tool.md).


Fires when a [Tool](Tool.md) is removed from the local player's
[Character](Player.md) model, which occurs when the player
unequips the tool. The `toolUnequipped` parameter is the [Tool](Tool.md)
instance that was unequipped.

This event fires only for [Tool](Tool.md) children removed from the
character, so it does not fire for non-Tool children. The connection is
re-established each time the player's character respawns.

This event is useful for tearing down contextual action bindings when a
tool is unequipped. For example, you can call
[UnbindAction](ContextActionService.md) inside a handler
connected to this event to remove tool-specific input that was bound in
the corresponding [ContextActionService.LocalToolEquipped](ContextActionService.md) handler.


**Parameters**

- toolUnequipped (`Instance`): The [Tool](Tool.md) instance that was unequipped.


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#contextactionservice) — 17 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
