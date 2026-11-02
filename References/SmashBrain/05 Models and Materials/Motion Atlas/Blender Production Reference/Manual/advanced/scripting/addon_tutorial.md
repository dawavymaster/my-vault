---
title: "Add-on Tutorial"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/scripting/addon_tutorial.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L2).

# Add-on Tutorial

Section anchor. ^rst-9623478492164073

## Intended Audience

Section anchor. ^rst-f1826262b158409e

This tutorial is designed to help technical artists or developers learn to extend Blender.
An understanding of the basics of Python is expected for those working through this tutorial.

### Prerequisites

Section anchor. ^rst-1ceb37d2a9d5f975

Before going through the tutorial you should...

- Be familiar with the basics of working in Blender.
- Know how to run a script in Blender's Text editor.
- Have an understanding of Python primitive types (integer, Boolean, string, list, tuple, dictionary, and set).
- Be familiar with the concept of Python modules.
- Have a basic understanding of classes (object orientation) in Python.

Suggested reading before starting this tutorial.

- [Dive Into Python ](https://finderiko.com/python-book) sections (1, 2, 3, 4, and 7).
- [Blender API Quickstart ](https://docs.blender.org/api/current/info_quickstart.html)
to help become familiar with Blender/Python basics.

To best troubleshoot any error message Python prints while writing scripts, you run Blender from a terminal.
See [Use The Terminal ](https://docs.blender.org/api/current/info_tips_and_tricks.html#use-the-terminal).

**Tip**
You can enable [Developer Extras](../../editors/preferences/interface.md#^rst-2b58ff2e7ebff4e9)
in the preferences to enable features that make developing add-ons easier.

## Documentation Links

Section anchor. ^rst-01731fe76ff37453

While going through the tutorial, you may want to look into our reference documentation.

- [Blender API Overview ](https://docs.blender.org/api/current/info_overview.html):
This document is rather detailed but helpful if you want to know more on a topic.
- `blender_api:bpy.context` API reference --
Handy to have a list of available items your script may operate on.
- `blender_api:bpy.types.Operator` --
The following add-ons define operators, these docs give details and more examples of operators.

## What is an Add-on?

Section anchor. ^rst-9fed87a19de528d7

An add-on is simply a Python module with some additional requirements so Blender
can display it in a list with useful information.

To give an example, here is the simplest possible add-on:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L64).

**`bl_info`**
is a dictionary containing add-on metadata such as the title,
version and author to be displayed in the Preferences add-on list.
It also specifies the minimum Blender version required to run the script;
older versions won't display the add-on in the list.
**`register`**
is a function which only runs when enabling the add-on,
this means the module can be loaded without activating the add-on.
**`unregister`**
is a function to unload anything setup by `register`,
this is called when the add-on is disabled.

Notice this add-on does not do anything related to Blender
(the `blender_api:bpy` module is not imported for example).

This is a contrived example of an add-on that serves to illustrate the point
that the base requirements of an add-on are simple.

An add-on will typically register operators, panels, menu items, etc,
but it's worth noting that *any* script can do this,
when executed from the Text editor or even the interactive console --
there is nothing inherently different about an add-on that allows it to integrate with Blender,
such functionality is just provided by the `blender_api:bpy` module for any script to access.

So an add-on is just a way to encapsulate a Python module in a way a user can easily utilize.

**Note**
Running this script within the Text editor won't print anything,
to see the output it must be installed through the Preferences.
Messages will be printed when enabling and disabling.

## Your First Add-on

Section anchor. ^rst-9ddb990f4fed48a5

The simplest possible add-on above is useful as an example but not much else.
This next add-on is simple but shows how to integrate a script into Blender using an `Operator`
which is the typical way to define a tool accessed from menus, buttons and keyboard shortcuts.

For the first example we will make a script that simply moves all objects in a scene.

### Write the Script

Section anchor. ^rst-3bed42090f05375d

Add the following script to the Text editor in Blender:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L122).

Click the [Run Script button](../../editors/text_editor.md#^rst-69846f525cae4290),
all objects in the active scene are moved by 1.0 unit.

Reference anchor: `advanced-scripting-write-the-add-on-simple`. ^rst-031e20269ed137d3

### Write the Add-on (Simple)

Section anchor. ^rst-09f257557b2d5220

This add-on takes the body of the script above, and adds it to an operator's [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst) function. :
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L139).

**Note**
`bl_info` is split across multiple lines, this is just a style convention used to more easily add items.

**Note**
Rather than using [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst), we use the `context.scene` argument passed to [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst).
In most cases these will be the same. However in some cases, operators will be passed a custom context
so script authors should prefer the `context` argument passed to operators.

To test the script, you can copy and paste it into Blender's Text editor and run it.
This will execute the script directly and call register immediately.

However running the script won't move any objects. For this, you need to execute the newly registered operator.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_scripting_addon-tutorial_operator-search-menu.png).
Operator Search menu.

Open the [Operator Search](../../interface/operators.md#^rst-f6bd213212351fe0) menu
and type in "Move X by One" (the `bl_label`), then **Return**.

The objects should move as before.

*Keep this add-on open in Blender for the next step - Installing.*

### Install the Add-on

Section anchor. ^rst-1012425887773796

Once you have your add-on within in Blender's Text editor,
you will want to be able to install it so it can be enabled in the Preferences to load on startup.

Even though the add-on above is a test, let's go through the steps anyway so you know how to do it for later.

To install the Blender text as an add-on, you will first have to save it on drive. Take care to obey the naming
restrictions that apply to Python modules and end with a `.py` extension.

Once the file is on drive, you can install it as you would for an add-on downloaded online.

Open the **Preferences → Add-ons → Install...** and select the file.

Now the add-on will be listed and you can enable it by pressing the checkbox,
if you want it to be enabled on restart, press *Save as Default*. The operator
can be run in the same way as described in the [previous section](addon_tutorial.md#^rst-031e20269ed137d3).

When the add-on is enabled, Blender executes the code and runs the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst) function.
When the add-on is disabled, Blender runs the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst) function.

**Note**
The destination of the add-on depends on your Blender configuration.
When installing an add-on the source and destination paths are printed in the console.
You can also find add-on path locations by running this in the Python Console:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L234).

More is written on this topic here:
[Directory Layout](../blender_directory_layout.md#^rst-cfd169f1b9771b9c).

## Your Second Add-on

Section anchor. ^rst-4a736526cc106d81

For our second add-on, we will focus on object instancing -- this is -- to make linked
copies of an object in a similar way to what you may have seen with the Array modifier.

### Write the Script

Section anchor. ^rst-6bfd7f21e926b18e

As before, first we will start with a script, develop it, then convert it into an add-on. :
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L253).

Now try copying this script into Blender and run it on the default Cube.
Make sure you click to move the 3D cursor before running as the duplicate will appear at the cursor's location.

After running, notice that when you go into *Edit Mode* to change the Cube -- all of the copies change.
In Blender, this is known as *Linked Duplicates*.

Next, we're going to do this in a loop, to make an array of objects between the active object and the cursor. :
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L282).

Try running this script with the active object and the cursor spaced apart to see the result.

With this script you'll notice we're doing some math with the object location and cursor,
this works because both are 3D `blender_api:mathutils.Vector` instances,
a convenient class provided by the `blender_api:mathutils` module which
allows vectors to be multiplied by numbers and matrices.

If you are interested in this area, read into `blender_api:mathutils.Vector`
-- there are many handy utility functions such as getting the angle between vectors,
cross product, dot products as well as more advanced functions in `blender_api:mathutils.geometry`
such as Bézier spline interpolation and ray-triangle intersection.

For now we will focus on making this script an add-on, but it's good to know that this
3D math module is available and can help you with more advanced functionality later on.

### Write the Add-on

Section anchor. ^rst-b3f240b8187a87cd

The first step is to convert the script as-is into an add-on:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L323).

Everything here has been covered in the previous steps, you may want to try run
the add-on still and consider what could be done to make it more useful.

Two of the most obvious missing things are -- having the total fixed at 10,
and having to access the operator with [bpy.ops.wm.search_operator](../../interface/operators.md#^rst-f6bd213212351fe0) is not very convenient.

Both these additions are explained next, with the final script afterwards.

#### Operator Property

Section anchor. ^rst-195b844d9a3ead13

There are a variety of property types that are used for tool settings, common property types include:
int, float, vector, color, Boolean and string.

These properties are handled differently to typical Python class attributes
because Blender needs to display them in the interface,
store their settings in keymaps and keep settings for reuse.

While this is handled in a fairly Pythonic way, be mindful that you are in fact defining tool settings that
are loaded into Blender and accessed by other parts of Blender, outside of Python.

To get rid of the literal 10 for `total`, we'll use an operator property.
Operator properties are defined via bpy.props module, this is added to the class body:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L390).

These properties from `blender_api:bpy.props` are handled specially by Blender
when the class is registered so they display as buttons in the user interface.
There are many arguments you can pass to properties to set limits,
change the default and display a tooltip.

**See also: `blender_api:bpy.props.IntProperty`**
This document doesn't go into details about using other property types.
However, the link above includes examples of more advanced property usage.

#### Menu Item

Section anchor. ^rst-084c8d3afe0b15fe

Add-ons can add to the user interface of existing panels, headers and menus defined in Python.

For this example we'll add to an existing menu.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_scripting_addon-tutorial_menu-id.png).
Menu Identifier.

To find the identifier of a menu, first enable *Python Tooltips* in the preferences.
Then you can hover your mouse over the menu item and the identifier is displayed.

The method used for adding a menu item is to append a draw function into an existing class:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L424).

For docs on extending menus, see: `blender_api:bpy.types.Menu`.

#### Keymap

Section anchor. ^rst-44b333a2294a5dd7

In Blender, add-ons have their own keymaps so as not to interfere with Blender's built-in keymaps.

In the example below, a new object mode `blender_api:bpy.types.KeyMap` is added,
then a `blender_api:bpy.types.KeyMapItem` is added to the keymap which references
our newly added operator, using **Shift-Ctrl-T** as the key shortcut to activate it. :
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L443).

Notice how the keymap item can have a `total` setting different than the default set by the operator,
this allows you to have multiple keys accessing the same operator with different settings.

**Note**
While **Shift-Ctrl-T** is not a default Blender key shortcut,
it is hard to make sure add-ons will not overwrite each other's keymaps.
Thus at least take care when assigning keys that they do not
conflict with important functionality of Blender
(see also [is key free add-on ](https://projects.blender.org/extensions/development_iskeyfree)).

For API documentation on the functions listed above, see:

- `blender_api:bpy.types.KeyMaps.new`
- `blender_api:bpy.types.KeyMap`
- `blender_api:bpy.types.KeyMapItems.new`
- `blender_api:bpy.types.KeyMapItem`

#### Bringing It All Together

Section anchor. ^rst-184e5101a7511c0e

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst#L488).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_scripting_addon-tutorial_in-menu.png).
In the menu.

Run the script (or save it and add it through the Preferences like before) and it will appear in the *Object* menu.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_scripting_addon-tutorial_op-prop.png).
Operator Property.

After selecting it from the menu, you can choose how many instances of the cube you want create.

**Note**
Directly executing the script multiple times will add the menu each time too.
While not useful behavior, there is nothing to worry about since add-ons will not
register themselves multiple times when enabled through the Preferences.

## Conclusions

Section anchor. ^rst-35459e40d92d30c9

Add-ons can encapsulate certain functionality neatly for writing tools
to improve your workflow or for writing utilities for others to use.

While there are limits to what Python can do within Blender,
there is certainly a lot that can be achieved without having to dive into Blender's C/C++ code.

The example given in the tutorial is limited, but shows the Blender API used
for common tasks that you can expand on to write your own tools.

### Further Reading

Section anchor. ^rst-ff2bab7f648578e2

Blender comes with commented templates which are accessible from the Text editor's header.
If you have specific areas you want to see example code for, this is a good place to start.

Here are some sites you might like to check on after completing this tutorial.

- [Blender/Python API Overview ](https://docs.blender.org/api/current/info_overview.html) --
For more background details on Blender/Python integration.
- [How to Think Like a Computer Scientist ](https://runestone.academy/ns/books/published/thinkcspy/index.html) --
Great info for those who are still learning Python.
- [Blender Development ](https://developer.blender.org/) --
Blender Development, general information and helpful links.
- [Blender Developer Forum ](https://devtalk.blender.org/tag/python) --
Forum where people ask Python development questions.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/addon_tutorial.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/scripting/addon_tutorial.html)
