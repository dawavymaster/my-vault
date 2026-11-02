---
title: Plugin — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Plugin.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Plugin

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The main object responsible for creating custom Studio widgets, toolbars,
buttons, and other plugin UI elements.


`Plugin` is the main object responsible for creating custom Studio widgets,
plugin toolbars, plugin buttons, and more. The `Plugin` object can be accessed
through the `RobloxGlobals.plugin` global reference in a [Script](Script.md)
that is executed as a plugin.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

**Code Samples:** ["Plugin-Global-Pass", "Plugin-Global-Receive"]

## Properties

### Plugin.CollisionEnabled

Returns whether the user has enabled **Collisions** in Studio's toolbar.


Returns whether the user has enabled **Collisions** in Studio's toolbar.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### Plugin.DisableUIDragDetectorDrags

If `true`, toolbars and buttons for the plugin will ignore dragging
related to a [UIDragDetector](UIDragDetector.md) instance.


If `true`, toolbars and buttons for the plugin will ignore dragging
related to a [UIDragDetector](UIDragDetector.md) instance.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### Plugin.GridSize

Returns the grid snapping size the user has set in Studio.


Returns the grid snapping size the user has set in Studio's toolbar. Note
that this property may have slight rounding errors; for example it may be
`0.0099999997764826` for a user setting of `0.01`, or `0.4000000059604645`
for a user setting of `0.4`.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### Plugin.IsDebuggable

Indicates whether the plugin's scripts can be debugged in Studio.


Indicates whether the plugin's scripts can be debugged in Studio. This
property is not accessible through scripts.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### Plugin:Activate

Sets the state of the calling plugin to activated.


This method sets the state of the calling plugin to activated. Activating
the plugin allows mouse control through the
[GetMouse()](Plugin.md) method.

At any given time, there are either 0 or 1 activated plugins. Activating a
plugin will deactivate all other plugins and they will receive a
[Deactivation](Plugin.md) event.

#### See Also

- [IsActivatedWithExclusiveMouse()](Plugin.md)
  which returns `true` if the plugin is currently active with an exclusive
  mouse, after having been activated via this method.
- [Unloading](Plugin.md) which fires immediately before the
  plugin is unloaded or reloaded via uninstallation, deactivation, or
  updating.


**Parameters**

- exclusiveMouse (`boolean`): A boolean specifying whether to activate the plugin with exclusive
mouse. If `true`, a [PluginMouse](PluginMouse.md) can be retrieved via
[GetMouse()](Plugin.md).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:CreateDockWidgetPluginGui

Creates a [DockWidgetPluginGui](DockWidgetPluginGui.md) given a
[DockWidgetPluginGuiInfo](../datatypes/DockWidgetPluginGuiInfo.md).


This method has been superseded by
[CreateDockWidgetPluginGuiAsync()](Plugin.md).
It creates a new [DockWidgetPluginGui](DockWidgetPluginGui.md) from the given
[DockWidgetPluginGuiInfo](../datatypes/DockWidgetPluginGuiInfo.md).


**Parameters**

- pluginGuiId (`string`): A unique and consistent identifier used to storing the widget's dock
state and other internal details.


- dockWidgetPluginGuiInfo (`DockWidgetPluginGuiInfo`): Describes the [DockWidgetPluginGui](DockWidgetPluginGui.md) to create (initial state,
size, etc).


**Returns**

- result (`DockWidgetPluginGui`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Plugin:CreateDockWidgetPluginGuiAsync()|CreateDockWidgetPluginGuiAsync()`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:CreateDockWidgetPluginGuiAsync

Creates a [DockWidgetPluginGui](DockWidgetPluginGui.md) given a
[DockWidgetPluginGuiInfo](../datatypes/DockWidgetPluginGuiInfo.md).


This method creates a new [DockWidgetPluginGui](DockWidgetPluginGui.md) from the given
[DockWidgetPluginGuiInfo](../datatypes/DockWidgetPluginGuiInfo.md). The first parameter, `pluginGuiId`,
should be a unique and consistent string. It is used to save the state of
the widget's dock state and other internal details.


**Code Samples:** ["DockWidgetPluginGui-Hello-World-Example"]

**Parameters**

- pluginGuiId (`string`): A unique and consistent identifier used to storing the widget's dock
state and other internal details.


- dockWidgetPluginGuiInfo (`DockWidgetPluginGuiInfo`): Describes the [DockWidgetPluginGui](DockWidgetPluginGui.md) to create (initial state,
size, etc).


**Returns**

- result (`DockWidgetPluginGui`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:CreatePluginAction

Creates a [PluginAction](PluginAction.md) which represents a generic performable
action in Studio with no directly‑associated [PluginToolbarButton](PluginToolbarButton.md).


This method creates a [PluginAction](PluginAction.md) which represents a generic
performable action in Studio with no directly‑associated
[PluginToolbarButton](PluginToolbarButton.md).

See also [CreatePluginMenu()](Plugin.md) which
creates a Studio [PluginMenu](PluginMenu.md) that can display a list of
[PluginActions](PluginAction.md).


**Code Samples:** ["creating-a-pluginaction"]

**Parameters**

- actionId (`string`): Must be a unique string that identifies this PluginAction from others.


- text (`string`): The displayed name of the action.


- statusTip (`string`): The displayed description of the action.


- iconName (`string`): The name of the icon used to display the plugin.


- allowBinding (`boolean`): Whether the [PluginAction](PluginAction.md) will be hidden from Studio's
shortcuts view. Useful for contextual actions. Defaults to true.


**Returns**

- result (`PluginAction`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:CreatePluginMenu

Creates a new plugin menu.


This function creates a new [PluginMenu](PluginMenu.md) which is a context menu
that can be shown in Studio that displays a list of
[PluginActions](PluginAction.md) and also supports submenus.


**Code Samples:** ["creating-a-pluginaction-and-pluginmenu"]

**Parameters**

- id (`string`): Unique ID for the menu.


- title (`string`): The text to be displayed when used as a submenu.


- icon (`string`): The icon to be displayed when used as a submenu.


**Returns**

- result (`PluginMenu`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:CreateToolbar

Creates a new [PluginToolbar](PluginToolbar.md) with the given name.


This method creates a new [PluginToolbar](PluginToolbar.md) with the given name. The
toolbar can then be used to create plugin buttons.


**Code Samples:** ["Plugin-CreateToolbar1"]

**Parameters**

- name (`string`): The visible text on the toolbar, labeling the group of buttons
contained within.


**Returns**

- result (`PluginToolbar`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:Deactivate

Deactivates the plugin.


Deactivates the plugin. This will disengage the associated
[PluginMouse](PluginMouse.md) if it has been activated.

#### See Also

- [Activate()](Plugin.md) which sets the state of the calling
  plugin to activated.
- [Deactivation](Plugin.md) which fires when the plugin is
  deactivated.
- [Unloading](Plugin.md) which fires immediately before the
  plugin is unloaded or reloaded via uninstallation, deactivation, or
  updating.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:GetJoinMode

Returns the [JointCreationMode](../enums/JointCreationMode.md) the user has set in Studio's toolbar.


Returns the [JointCreationMode](../enums/JointCreationMode.md) the user has set in Studio's toolbar.


**Returns**

- result (`JointCreationMode`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:GetMouse

Returns a [Mouse](Mouse.md) that can be used while the plugin is active.


This method returns a [PluginMouse](PluginMouse.md) that can be used while the
plugin is active through [Activate()](Plugin.md).


**Code Samples:** ["Plugin-GetMouse1"]

**Returns**

- result (`PluginMouse`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:GetSelectedRibbonTool

Returns the currently selected [RibbonTool](../enums/RibbonTool.md).


This method returns the currently selected [RibbonTool](../enums/RibbonTool.md).


**Code Samples:** ["Plugin-GetSelectedRibbonTool1"]

**Returns**

- result (`RibbonTool`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:GetSetting

Retrieves a previously stored value with the given key, or `nil` if the
given key doesn't exist.


Retrieves a previously stored value with the given key, or `nil` if the
given key doesn't exist.

Because multiple instances of the same plugin can run simultaneously (for
example, if multiple Studio windows are open), you shouldn't depend on
this value staying the same over time. The other plugin instances can
update the setting at any time.

This call can silently fail and return `nil` if multiple instances of the
same plugin are actively reading and writing data. If your plugin expects
to write to settings frequently, you should double-check the returned
value from this call after a short while to distinguish between a setting
being temporarily unavailable and a setting not existing.


**Code Samples:** ["Plugin-GetSetting1"]

**Parameters**

- key (`string`): The string key that was previously passed to
[SetSetting()](Plugin.md).


**Returns**

- result (`Variant`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:GetStudioUserId

Returns the Studio user's userId if they're logged in, otherwise
returns 0.


Returns the Studio user's userId if they're logged in, otherwise
returns 0.


**Returns**

- result (`int64`): 

**Tags:** ["Deprecated"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:ImportFbxAnimation

Prompts the user to open a `.fbx` animation file that can be loaded onto
the `rigModel`, then proceeds to insert the animation as a
[KeyframeSequence](KeyframeSequence.md) in the [Workspace](Workspace.md).


This method prompts the user to open a `.fbx` animation file that can be
loaded onto the `rigModel`, then proceeds to insert the animation as a
[KeyframeSequence](KeyframeSequence.md) named "ImportedAnimation" in the
[Workspace](Workspace.md). The `isR15` parameter determines whether the file is
interpreted as an R15 rig and defaults to `true`.

Returns the resulting [KeyframeSequence](KeyframeSequence.md) instance. Errors if
`rigModel` is `nil` or if the user cancels the file dialog without
selecting a file.


**Parameters**

- rigModel (`Instance`): The rig model that the imported animation will be applied to.


- isR15 (`boolean`): Whether the animation file should be interpreted as an R15 rig.
Defaults to `true`.


**Returns**

- result (`Instance`): 

**Tags:** ["Yields", "Deprecated"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:ImportFbxAnimationAsync

Prompts the user to open a `.fbx` animation file that can be loaded onto
the `rigModel`, then proceeds to insert the animation as a
[KeyframeSequence](KeyframeSequence.md) in the [Workspace](Workspace.md).


This function prompts the user to open a `.fbx` animation file that can be
loaded onto the `rigModel`, then proceeds to insert the animation as a
[KeyframeSequence](KeyframeSequence.md) in the [Workspace](Workspace.md).


**Parameters**

- rigModel (`Instance`): The rig model that the imported animation will be applied to.


- isR15 (`boolean`): Whether the animation file should be interpreted as an R15 rig.
Defaults to `true`.


**Returns**

- result (`Instance`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:ImportFbxRig

Prompts the user to open a `.fbx` file, uploads the individual components
of the model as meshes, and generates a character rig for use in
animation, which is loaded into the [Workspace](Workspace.md).


This method has been superseded by
[ImportFbxRigAsync()](Plugin.md). It prompts the
user to open a `.fbx` file, uploads the individual components of the model
as meshes, and generates a character rig for use in animation, which is
loaded into the [Workspace](Workspace.md).


**Parameters**

- isR15 (`boolean`): Whether the rig file should be interpreted as R15. Defaults to `true`.


**Returns**

- result (`Instance`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Plugin:ImportFbxRigAsync()|ImportFbxRigAsync()`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:ImportFbxRigAsync

Prompts the user to open a `.fbx` file, uploads the individual components
of the model as meshes, and generates a character rig for use in
animation, which is loaded into the [Workspace](Workspace.md).


Prompts the user to open a `.fbx` file, uploads the individual components
of the model as meshes, and generates a character rig for use in
animation, which is loaded into the [Workspace](Workspace.md).


**Parameters**

- isR15 (`boolean`): Whether the rig file should be interpreted as R15. Defaults to `true`.


**Returns**

- result (`Instance`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:Intersect

Intersects the given parts and returns the resulting
[IntersectOperation](IntersectOperation.md).


Intersects the given parts and returns the resulting
[IntersectOperation](IntersectOperation.md).


**Parameters**

- objects (`Instances`): The array of [BaseParts](BasePart.md) to intersect.


**Returns**

- result (`Instance`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:IsActivated

Returns `true` if this plugin is currently active, after having been
activated via the [Activate()](Plugin.md) function.


This function returns true if this plugin is currently active, after
having been activated via the [Activate()](Plugin.md)
function.


**Returns**

- result (`boolean`): A boolean indicating whether the plugin is currently active.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:IsActivatedWithExclusiveMouse

Returns `true` if this plugin is currently active with an exclusive mouse.


This function returns `true` if this plugin is currently active with an
exclusive mouse, after having been activated via the
[Activate()](Plugin.md) function. If this returns `true`, a
[PluginMouse](PluginMouse.md) can be retrieved via
[GetMouse()](Plugin.md).

#### See Also

- [Deactivation](Plugin.md) which fires when the plugin is
  deactivated.
- [Unloading](Plugin.md) which fires immediately before the
  plugin is unloaded or reloaded via uninstallation, deactivation, or
  updating.


**Returns**

- result (`boolean`): Whether this plugin is currently active with an exclusive mouse.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:Negate

Negates the given parts and returns the resulting
[NegateOperations](NegateOperation.md).


Negates the given parts and returns the resulting
[NegateOperations](NegateOperation.md).


**Parameters**

- objects (`Instances`): The array of [BaseParts](BasePart.md) to negate.


**Returns**

- result (`Instances`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:OpenScript

Used to open the given script instance in an editor window, in Roblox
studio, at the given line. If no line is given as an argument it will
default to 1.


Used to open the given script instance in an editor window, in Roblox
studio, at the given line. If no line is given as an argument it will
default to 1.

Prefer
[ScriptEditorService:OpenScriptDocumentAsync()](ScriptEditorService.md),
which provides better integration with other script editor APIs and is
more extensible.


**Code Samples:** ["Plugin-OpenScript1"]

**Parameters**

- script (`LuaSourceContainer`): The [LuaSourceContainer](LuaSourceContainer.md) script instance to open.


- lineNumber (`int`): The line number to navigate to in the editor. Defaults to `1`.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:OpenWikiPage

Opens the context help window to the wiki page that `url` links to.


Opens the context help window to the wiki page that `url` links to.


**Code Samples:** ["Plugin-OpenWikiPage1"]

**Parameters**

- url (`string`): The URL of the wiki/documentation page to open.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:PromptForExistingAssetId

Opens a window in Roblox Studio that prompts the user to select an
existing [AssetType.Animation](../enums/AssetType.md) asset. The `assetType` parameter must
be `Animation`; other values are not supported and cause an error.


Opens a window in Roblox Studio that prompts the user to select an
existing animation asset from the user's inventory. Pass `Animation` as
the `assetType` argument.

Returns the selected animation asset ID as an `int64`, or `-1` if the user
closes the dialog without selecting an asset. If `assetType` is not
`Animation`, this method errors.


**Parameters**

- assetType (`string`): The asset type to browse. Only `Animation` is supported.


**Returns**

- result (`int64`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:PromptForExistingAssetIdAsync

Opens a window in Roblox Studio that prompts the user to select an
existing [AssetType.Animation](../enums/AssetType.md) asset. The `assetType` parameter must
be `Animation`; other values are not supported and cause an error.


Opens a window in Roblox Studio that prompts the user to select an
existing animation asset from the user's inventory. Pass `Animation` as
the `assetType` argument.

Returns the selected animation asset ID as an `int64`, or `-1` if the user
closes the dialog without selecting an asset. If `assetType` is not
`Animation`, this method errors.


**Parameters**

- assetType (`string`): The asset type to browse. Only `Animation` is supported.


**Returns**

- result (`int64`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:PromptSaveSelection

Prompts the user to save their current selection with the specified file
name.


This method has been superseded by
[PromptSaveSelectionAsync()](Plugin.md). It
prompts the user to save their current selection with the specified file
name and returns whether the user completed the save.


**Parameters**

- suggestedFileName (`string`): The default file name shown in the save dialog. Defaults to an empty
string.


**Returns**

- result (`boolean`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Plugin:PromptSaveSelectionAsync()|PromptSaveSelectionAsync()`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:PromptSaveSelectionAsync

Prompts the user to save their current selection with the specified file
name.


Prompts the user to save their current selection with the specified file
name. Returns `true` if the user did save the file.


**Parameters**

- suggestedFileName (`string`): The default file name shown in the save dialog. Defaults to an empty
string.


**Returns**

- result (`boolean`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:SaveSelectedToRoblox

Opens an upload window for the user's current selection.


Opens an upload window for the user's current selection.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:SelectRibbonTool

Activates the specified Roblox Studio tool.


Activates the specified Roblox Studio tool. If the tool opens a window,
the position parameter specifies where it should be shown on the screen.

An object must be selected in order for this to work correctly. Also note
that altering the scale fields of the `position` property will not affect
the dialog popups.


**Parameters**

- tool (`RibbonTool`): The [RibbonTool](../enums/RibbonTool.md) to activate.


- position (`UDim2`): The [UDim2](../datatypes/UDim2.md) screen position at which to show the tool's
dialog window, if applicable.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:Separate

Separates the given [UnionOperations](UnionOperation.md) and returns the
resulting parts.


Separates the given [UnionOperations](UnionOperation.md) and returns the
resulting parts.


**Parameters**

- objects (`Instances`): The array of [UnionOperations](UnionOperation.md) to separate.


**Returns**

- result (`Instances`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:SetSetting

Stores a given value for later use under the given key. The value will
persist even after Studio is closed.


Stores a given value for later use under the given key. The value will
persist even after Roblox Studio is closed. These settings are saved in
`.json` format as a map with string keys. Arrays are automatically
converted to maps by converting the numeric keys to strings first.

Note that the `.json` format imposes additional restrictions, including
the following characters which can corrupt the settings file:

- Backslashes (`\`) in keys or values, in particular escaped quotes
  (`\"`).
- Newlines (`\n`) in keys.
- Quotes (`"`) in keys.
- Periods (`.`) in keys.

This call can silently fail if multiple instances of the same plugin are
actively reading and writing data. If your plugin expects to write to
settings frequently, you may check that the data has been properly written
by calling [GetSetting()](Plugin.md).


**Code Samples:** ["Plugin-SetSetting1"]

**Parameters**

- key (`string`): The string key to store the value under.


- value (`Variant`): The value to store. Must be JSON-serializable (string, number,
boolean, table, or `nil`).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:StartDrag

Starts a drag action given a dictionary of parameters.


This method initiates a drag action using a dictionary of parameters. The
parameters are as follows:

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Type</th>
            <th>Default</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>Sender</code></td>
        <td>string</td>
        <td><code>""</code></td>
        <td>
            Identifies the source of the drag action to the drop target
        </td>
        </tr>
        <tr>
        <td><code>MimeType</code></td>
        <td>string</td>
        <td><code>""</code></td>
        <td>
            The MIME type of <code>Data</code>.
        </td>
        </tr>
        <tr>
        <td><code>Data</code></td>
        <td>string</td>
        <td><code>""</code></td>
        <td>
            Information about the drag action, for example what is being dragged. Should be used by the drop target.
        </td>
        </tr>
        <tr>
        <td><code>MouseIcon</code></td>
        <td><code>Datatype.Content</code></td>
        <td><code>""</code></td>
        <td>
            The icon to use for the mouse cursor during the drag. If empty, uses the default cursor.
        </td>
        </tr>
        <tr>
        <td><code>DragIcon</code></td>
        <td><code>Datatype.Content</code></td>
        <td><code>""</code></td>
        <td>
        	An image to render under the mouse cursor during the drag. This should represent the item being dragged.
        </td>
        </tr>
        <tr>
        <td><code>HotSpot</code></td>
        <td><code>Datatype.Vector2</code></td>
        <td><code>Datatype.Vector2.new(0, 0)</code></td>
        <td>
        	The pixel offset from the top-left where the cursor should "hold" the <code>DragIcon</code>.
        </td>
        </tr>
    </tbody>
</table>

See also [PluginGui.PluginDragEntered](PluginGui.md),
[PluginGui.PluginDragMoved](PluginGui.md), [PluginGui.PluginDragDropped](PluginGui.md),
and [PluginGui.PluginDragLeft](PluginGui.md).


**Code Samples:** ["plugin-drag-and-drop"]

**Parameters**

- dragData (`Dictionary`): A dictionary describing the drag, including fields such as `Sender`,
`MimeType`, `Data`, `MouseIcon`, `DragIcon`, and `HotSpot`.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Plugin:Union

Unions the given parts and returns the resulting [UnionOperation](UnionOperation.md).


Unions the given parts and returns the resulting [UnionOperation](UnionOperation.md).


**Parameters**

- objects (`Instances`): The array of [BaseParts](BasePart.md) to union together.


**Returns**

- result (`Instance`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### Plugin.Deactivation

Fired when the plugin is deactivated.


Fired when the [Plugin](Plugin.md) is deactivated. This occurs when either the
plugin code calls [Deactivate()](Plugin.md), or because
some other plugin called [Activate()](Plugin.md), which
forces all other plugins to lose their active state.

See also [Unloading](Plugin.md) which fires immediately before
the plugin is unloaded or reloaded via uninstallation, deactivation, or
updating.


**Security:** PluginSecurity

### Plugin.Unloading

Fires immediately before the [Plugin](Plugin.md) stops running.


This event fires immediately before the [Plugin](Plugin.md) stops running.
Plugins are unloaded when disabled, uninstalled, about to be updated, or
when the place is closing.

It enables a plugin to clean up after itself before its scripts stop
running, e.g. to remove unnecessary instances from the [DataModel](DataModel.md).
If a plugin does not clean up properly, the old copies will remain. When
this occurs, users may be forced to close and reopen the place which is a
bad user experience.

Plugin-related instances such as
[PluginToolbarButtons](PluginToolbarButton.md),
[DockWidgetPluginGuis](DockWidgetPluginGui.md), and
[PluginGuis](PluginGui.md) are automatically cleaned up when the plugin
is unloaded so there is no need to remove them.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#plugin) — 27 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
