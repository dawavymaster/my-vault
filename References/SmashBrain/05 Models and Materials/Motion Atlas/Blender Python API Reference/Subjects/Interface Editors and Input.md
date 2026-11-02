---
title: "Blender API \u2014 Interface Editors and Input"
tags: [index, blender-api]
---

# Interface Editors and Input

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [Area](../Types/Area.md) | Area in a subdivided screen, containing an editor | 9 | 2 |
| [AreaLight](../Types/AreaLight.md) | Directional area Light | 12 | 0 |
| [AreaSpaces](../Types/AreaSpaces.md) | Collection of spaces | 1 | 0 |
| [ConsoleLine](../Types/ConsoleLine.md) | Input line for the interactive console | 3 | 0 |
| [Event](../Types/Event.md) | Window Manager Event | 26 | 0 |
| [FileAssetSelectIDFilter](../Types/FileAssetSelectIDFilter.md) | Which asset types to show/hide, when browsing an asset library | 34 | 0 |
| [FileAssetSelectParams](../Types/FileAssetSelectParams.md) | Settings for the file selection in Asset Browser mode | 4 | 0 |
| [FileBrowserFSMenuEntry](../Types/FileBrowserFSMenuEntry.md) | File Select Parameters | 5 | 0 |
| [FileHandler](../Types/FileHandler.md) | Extends functionality to operators that manages files, such as adding drag and drop support | 5 | 1 |
| [FileSelectEntry](../Types/FileSelectEntry.md) | A file viewable in the File Browser | 4 | 0 |
| [FileSelectIDFilter](../Types/FileSelectIDFilter.md) | Which ID types to show/hide, when browsing a library | 42 | 0 |
| [FileSelectParams](../Types/FileSelectParams.md) | File Select Parameters | 29 | 0 |
| [Gizmo](../Types/Gizmo.md) | Collection of gizmos | 30 | 14 |
| [GizmoGroup](../Types/GizmoGroup.md) | Storage of an operator being executed, or registered after execution | 8 | 6 |
| [Gizmos](../Types/Gizmos.md) | Collection of gizmos | 0 | 3 |
| [Header](../Types/Header.md) | Editor header containing UI elements | 4 | 1 |
| [KeyConfig](../Types/KeyConfig.md) | Input configuration, including keymaps | 4 | 0 |
| [KeyConfigPreferences](../Types/KeyConfigPreferences.md) | No class description exposed; documented members are available. | 1 | 0 |
| [KeyConfigurations](../Types/KeyConfigurations.md) | Collection of KeyConfigs | 4 | 4 |
| [KeyMap](../Types/KeyMap.md) | Input configuration, including keymaps | 10 | 3 |
| [KeyMapItem](../Types/KeyMapItem.md) | Item in a Key Map | 24 | 2 |
| [KeyMapItems](../Types/KeyMapItems.md) | Collection of keymap items | 0 | 7 |
| [KeyMaps](../Types/KeyMaps.md) | Collection of keymaps | 0 | 5 |
| [Menu](../Types/Menu.md) | Editor menu containing buttons | 7 | 2 |
| [Operator](../Types/Operator.md) | Storage of an operator being executed, or registered after execution | 13 | 10 |
| [OperatorMacro](../Types/OperatorMacro.md) | Storage of a sub operator in a macro after it has been added | 1 | 0 |
| [OperatorMousePath](../Types/OperatorMousePath.md) | Mouse path values for operators that record such paths | 2 | 0 |
| [OperatorOptions](../Types/OperatorOptions.md) | Runtime options | 5 | 0 |
| [OperatorStrokeElement](../Types/OperatorStrokeElement.md) | No class description exposed; documented members are available. | 9 | 0 |
| [Panel](../Types/Panel.md) | Panel containing UI elements | 18 | 4 |
| [Preferences](../Types/Preferences.md) | Global preferences | 20 | 0 |
| [PreferencesApps](../Types/PreferencesApps.md) | Preferences that work only for apps | 3 | 0 |
| [PreferencesEdit](../Types/PreferencesEdit.md) | Settings for interacting with Blender data | 56 | 0 |
| [PreferencesExperimental](../Types/PreferencesExperimental.md) | Experimental features | 18 | 0 |
| [PreferencesExtensions](../Types/PreferencesExtensions.md) | Settings for extensions | 3 | 0 |
| [PreferencesFilePaths](../Types/PreferencesFilePaths.md) | Default paths for external files | 30 | 0 |
| [PreferencesInput](../Types/PreferencesInput.md) | Settings for input devices | 49 | 0 |
| [PreferencesKeymap](../Types/PreferencesKeymap.md) | Shortcut setup for keyboards and other input devices | 2 | 0 |
| [PreferencesSystem](../Types/PreferencesSystem.md) | Graphics driver and operating system settings | 42 | 0 |
| [PreferencesView](../Types/PreferencesView.md) | Preferences related to viewing data | 62 | 0 |
| [Region](../Types/Region.md) | Region in a subdivided screen area | 9 | 2 |
| [RegionView3D](../Types/RegionView3D.md) | 3D View region data | 16 | 1 |
| [Screen](../Types/Screen.md) | Screen data-block, defining the layout of areas in a window | 16 | 1 |
| [Space](../Types/Space.md) | Space data for a screen area | 3 | 0 |
| [SpaceClipEditor](../Types/SpaceClipEditor.md) | Clip editor space data | 47 | 0 |
| [SpaceConsole](../Types/SpaceConsole.md) | Interactive Python console | 7 | 0 |
| [SpaceDopeSheetEditor](../Types/SpaceDopeSheetEditor.md) | Dope Sheet space data | 24 | 0 |
| [SpaceFileBrowser](../Types/SpaceFileBrowser.md) | File browser space data | 15 | 3 |
| [SpaceGraphEditor](../Types/SpaceGraphEditor.md) | Graph Editor space data | 21 | 0 |
| [SpaceImageEditor](../Types/SpaceImageEditor.md) | Image and UV editor space data | 36 | 0 |
| [SpaceImageOverlay](../Types/SpaceImageOverlay.md) | Settings for display of overlays in the UV/Image editor | 2 | 0 |
| [SpaceInfo](../Types/SpaceInfo.md) | Info space data | 5 | 0 |
| [SpaceNLA](../Types/SpaceNLA.md) | NLA editor space data | 9 | 0 |
| [SpaceNodeEditor](../Types/SpaceNodeEditor.md) | Node editor space data | 22 | 1 |
| [SpaceNodeEditorPath](../Types/SpaceNodeEditorPath.md) | Get the node tree path as a string | 1 | 4 |
| [SpaceNodeOverlay](../Types/SpaceNodeOverlay.md) | Settings for display of overlays in the Node Editor | 8 | 0 |
| [SpaceOutliner](../Types/SpaceOutliner.md) | Outliner space data | 32 | 0 |
| [SpacePreferences](../Types/SpacePreferences.md) | Blender preferences space data | 2 | 0 |
| [SpaceProperties](../Types/SpaceProperties.md) | Properties space data | 6 | 0 |
| [SpaceSequenceEditor](../Types/SpaceSequenceEditor.md) | Sequence editor space data | 32 | 0 |
| [SpaceSpreadsheet](../Types/SpaceSpreadsheet.md) | Spreadsheet space data | 14 | 0 |
| [SpaceTextEditor](../Types/SpaceTextEditor.md) | Text editor space data | 20 | 2 |
| [SpaceUVEditor](../Types/SpaceUVEditor.md) | UV editor data for the image editor space | 17 | 0 |
| [SpaceView3D](../Types/SpaceView3D.md) | 3D View space data | 86 | 0 |
| [ToolSettings](../Types/ToolSettings.md) | No class description exposed; documented members are available. | 118 | 0 |
| [UILayout](../Types/UILayout.md) | User interface layout in a panel or header | 15 | 109 |
| [UIList](../Types/UIList.md) | UI list containing the elements of a collection | 10 | 3 |
| [UIPieMenu](../Types/UIPieMenu.md) | No class description exposed; documented members are available. | 1 | 0 |
| [UIPopover](../Types/UIPopover.md) | No class description exposed; documented members are available. | 1 | 0 |
| [UIPopupMenu](../Types/UIPopupMenu.md) | No class description exposed; documented members are available. | 1 | 0 |
| [View3DCursor](../Types/View3DCursor.md) | No class description exposed; documented members are available. | 6 | 0 |
| [View3DOverlay](../Types/View3DOverlay.md) | Settings for display of overlays in the 3D viewport | 94 | 0 |
| [View3DShading](../Types/View3DShading.md) | Settings for shading in the 3D viewport | 40 | 0 |
| [Window](../Types/Window.md) | Open window | 11 | 5 |
| [WindowManager](../Types/WindowManager.md) | Window manager data-block defining open windows and other user interface data | 20 | 23 |
| [WorkSpace](../Types/WorkSpace.md) | Workspace data-block, defining the working environment for the user | 8 | 1 |
| [WorkSpaceTool](../Types/WorkSpaceTool.md) | No class description exposed; documented members are available. | 10 | 4 |
| [wmOwnerID](../Types/wmOwnerID.md) | No class description exposed; documented members are available. | 1 | 0 |
| [wmOwnerIDs](../Types/wmOwnerIDs.md) | No class description exposed; documented members are available. | 0 | 3 |
| [wmTools](../Types/wmTools.md) | No class description exposed; documented members are available. | 0 | 4 |
