---
title: "Godot 4.7 - Manually changing application icon for Windows"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "export"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/export/changing_application_icon_for_windows.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/changing_application_icon_for_windows.rst) · [Unmodified local source](../../../Source%20Files/tutorials/export/changing_application_icon_for_windows.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Manually changing application icon for Windows


Windows applications use a Windows only format called ICO for their file icon and
taskbar icon. Since Godot 4.1, Godot can create an ICO file for you based on the
icon file defined in the Windows export preset. Supported formats are PNG, WebP,
and SVG. If no icon is defined in the Windows export preset, the
project setting is used automatically instead.

This means you no longer need to follow the steps in this section to
manually create an ICO file, unless you wish to have control over the icon
design depending on its displayed size.


## Creating a custom ICO file


You can create your application icon in any program but you will have to convert it
to an ICO file using a program such as GIMP.

[This video tutorial](https://www.youtube.com/watch?v=uqV3UfM-n5Y) goes over how to
export an ICO file with GIMP.

It is also possible to convert a PNG image to an hiDPI-friendly ICO file
using this [ImageMagick](https://www.imagemagick.org/) command:


```none
magick icon.png -define icon:auto-resize=256,128,64,48,32,16 icon.ico
```

Depending on which version of ImageMagick you installed, you might need to use this command instead:


```none
convert icon.png -define icon:auto-resize=256,128,64,48,32,16 icon.ico
```


**Warning:** 


    For the ICO file to effectively replace the default Godot icon, it must
    contain *all* the sizes included in the default Godot icon: 16×16, 32×32,
    48×48, 64×64, 128×128, 256×256. If the ICO file does not contain all the sizes,
    the default Godot icon will be kept for the sizes that weren't overridden.

    The above ImageMagick command takes this into account.


## Changing the taskbar icon


The taskbar icon is the icon that shows up on the taskbar when your project
is running.


[Source image: icon_taskbar_icon.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/icon_taskbar_icon.png)


To change the taskbar icon, go to
**Project > Project Settings > Application > Config**, make sure
**Advanced Settings** are enabled to see the setting, then go to
`Windows Native Icon`. Click on the folder icon and select your ICO file.


[Source image: icon_project_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/icon_project_settings.webp)


This setting only changes the icon for your exported game on Windows.
To set the icon for macOS, use `Macos Native Icon`. And for any other platform,
use the `Icon` setting.



## Changing the file icon


The file icon is the icon of the executable that you click on to start
the project.


[Source image: icon_file_icon.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/icon_file_icon.png)


To do that, you will need to specify the icon when exporting.
Go to **Project > Export**. Assuming you have already created
a Windows Desktop preset, select your icon in ICO format in
the **Application > Icon** field.


[Source image: icon_export_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/icon_export_settings.webp)



## Testing the result


You can now export the project. If it worked correctly, you should see this:


[Source image: icon_result.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/icon_result.png)



**Note:** 


    If your icon isn't showing up properly try clearing the icon
    cache. To do so, open the **Run** dialog and enter ``ie4uinit.exe
    -ClearIconCache` or `ie4uinit.exe -show``.

Related: [Export hub](../../../Topic%20Hubs/Export.md) · [Library index](../../../INDEX.md) · [ProjectSettings](../../classes/class_projectsettings.md)
