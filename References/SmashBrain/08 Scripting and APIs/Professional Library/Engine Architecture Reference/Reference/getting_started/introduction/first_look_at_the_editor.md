---
title: "Godot 4.7 - First look at Godot's interface"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "introduction"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "getting_started/introduction/first_look_at_the_editor.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/first_look_at_the_editor.rst) · [Unmodified local source](../../../Source%20Files/getting_started/introduction/first_look_at_the_editor.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# First look at Godot's interface


This page will give you a brief overview of Godot's interface. We're going to
look at the different main screens and docks to help you situate yourself.


**Seealso:** For a comprehensive breakdown of the editor's interface and how to

             use it, see the [Editor manual](https://docs.godotengine.org/en/4.7/tutorials/editor/index.html).


## The Project Manager


When you launch Godot, the first window you see is the Project Manager. In the
default tab **Projects**, you can manage existing projects, import or create new
ones, and more.


[Source image: editor_intro_project_manager.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_project_manager.webp)


At the top of the window, there is another tab named **Asset Library**. The first
time you go to this tab you'll see a "Go Online" button. For privacy reasons, the Godot
project manager does not access the internet by default. To change this click
the "Go Online" button. You can change this option later in the settings.

Once your network mode is set to "online", you can search for demo projects in the open
source asset library, which includes many projects developed by the community:


[Source image: editor_intro_project_templates.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_project_templates.webp)


The Project Manager's settings can be opened using the **Settings** menu:


[Source image: editor_intro_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_settings.webp)


From here, you can change the editor's language (default is the system language), interface theme, display
scale, network mode, and also the directory naming convention.


**Seealso:** To learn the Project Manager's ins and outs, read




## First look at Godot's editor


When you open a new or an existing project, the editor's interface appears.
Let's look at its main areas:


[Source image: editor_intro_editor_empty.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_editor_empty.webp)


By default, along the window's top edge, it features **main menu** on the left, **workspace** switching
buttons in the center (active workspace is highlighted), and **playtest** buttons and the
**Movie Maker Mode** toggle on the right:


[Source image: editor_intro_top_menus.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_top_menus.webp)


Just below the workspace buttons, the opened [scenes](key_concepts_overview.md)
as tabs are seen. The plus (+) button right next to the tabs will add a new scene to the project.
With the button on the far right, distraction-free mode can be toggled, which maximizes or restores
the **viewport**'s size by hiding **docks** in the interface:


[Source image: editor_intro_scene_selector.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_scene_selector.webp)


In the center, below the scene selector is the **viewport** with its **toolbar** at the top, where you'll
find different tools to move, scale, or lock the scene's nodes (currently the 3D workspace is active):


[Source image: editor_intro_3d_viewport.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_3d_viewport.webp)


This toolbar changes based on the context and selected node. Here is the 2D toolbar:


[Source image: editor_intro_toolbar_2d.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_toolbar_2d.webp)


Below is the 3D one:


[Source image: editor_intro_toolbar_3d.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_toolbar_3d.webp)



**Seealso:** To learn more on workspaces, read `doc_intro_to_the_editor_interface_five_screens`.



**Seealso:** To learn more on the 3D viewport and 3D in general, read [doc_introduction_to_3d](../../tutorials/3d/introduction_to_3d.md).


On either side of the viewport sit the **docks**. And at the bottom of the
window lies the **bottom panel**.

Let's look at the docks. The **FileSystem** dock lists your project files, including
scripts, images, audio samples, and more:


[Source image: editor_intro_filesystem_dock.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_filesystem_dock.webp)


The **Scene** dock lists the active scene's nodes:


[Source image: editor_intro_scene_dock.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_scene_dock.webp)


The **Inspector** allows you to edit the properties of a selected node:


[Source image: editor_intro_inspector_dock.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_inspector_dock.webp)



**Seealso:** To read more on inspector, see [doc_editor_inspector_dock](../../tutorials/editor/inspector_dock.md).



**Seealso:** Docks can be customized. Read more on [doc_customizing_editor_moving_docks](../../tutorials/editor/customizing_editor.md).


The **bottom panel**, situated below the viewport, is the host for the debug
console, the animation editor, the audio mixer, and more. They can take precious
space, that's why they're folded by default:


[Source image: editor_intro_bottom_panels.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_bottom_panels.webp)


When you click on one, it expands vertically. Below, you can see the animation editor opened:


[Source image: editor_intro_bottom_panel_animation.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_bottom_panel_animation.webp)


Bottom panels can also be shown or hidden using the shortcuts defined in
**Editor Settings > Shortcuts**, under the **Bottom Panels** category.



## The five main screens


There are five main screen buttons centered at the top of the editor:
2D, 3D, Script, Game and Asset Library.

You'll use the **2D screen** for all types of games. In addition to 2D games,
the 2D screen is where you'll build your interfaces.


[Source image: editor_intro_workspace_2d.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_workspace_2d.webp)


In the **3D screen**, you can work with meshes, lights, and design levels for
3D games.


[Source image: editor_intro_workspace_3d.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_workspace_3d.webp)



**Note:** Read [doc_introduction_to_3d](../../tutorials/3d/introduction_to_3d.md) for more detail about the **3D

          main screen**.

The **Game screen** is where your project will appear when running it from
the editor. You can go through your project to test it, and pause it and
adjust it in real time. Note that this is for testing how adjustments would
work, any changes made here are not saved when the game stops running.


[Source image: editor_intro_workspace_game.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_workspace_game.webp)


The **Script screen** is a complete code editor with a debugger, rich
auto-completion, and built-in code reference.


[Source image: editor_intro_workspace_script.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_workspace_script.webp)


Finally, the **Asset Library** is a library of free and open source add-ons, scripts,
and assets to use in your projects.


[Source image: editor_intro_workspace_assetlib.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_workspace_assetlib.webp)



**Seealso:** You can learn more about the asset library in




## Integrated class reference


Godot comes with a built-in class reference.

You can search for information about a class, method, property, constant, or
signal by any one of the following methods:

* Pressing `F1` (or `Opt + Space` on macOS, or `Fn + F1` for laptops
  with a `Fn` key) anywhere in the editor.
* Clicking the "Search Help" button in the top-right of the Script main screen.
* Clicking on the Help menu and Search Help.
* `Ctrl + Click` (`Cmd + Click` on macOS) on a class name, function name,
  or built-in variable in the script editor.


[Source image: editor_intro_search_help_button.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_search_help_button.webp)


When you do any of these, a window pops up. Type to search for any item. You can
also use it to browse available objects and methods.


[Source image: editor_intro_search_help.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_search_help.webp)


Double-click on an item to open the corresponding page in the script main screen.


[Source image: editor_intro_help_class_animated_sprite.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/editor_intro_help_class_animated_sprite.webp)


Alternatively,

* Clicking while pressing `Ctrl` (`Cmd` on macOS) on a class name, function name,
  or built-in variable in the script editor.
* Right-clicking on nodes and choosing **Open Documentation** or choosing **Lookup Symbol**
  for elements in script editor will directly open their documentation.

Related: [Introduction hub](../../../Topic%20Hubs/Introduction.md) · [Library index](../../../INDEX.md) · [Using the Project Manager](../../tutorials/editor/project_manager.md) · [Overview of Godot's key concepts](key_concepts_overview.md) · [Introduction to 3D](../../tutorials/3d/introduction_to_3d.md) · [Inspector Dock](../../tutorials/editor/inspector_dock.md) · [Customizing the interface](../../tutorials/editor/customizing_editor.md) · [About the Asset Library](../../community/asset_library/what_is_assetlib.md)
