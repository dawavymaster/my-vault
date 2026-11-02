---
title: "Keymap Customization"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/keymap_editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `keymap-customize`. ^rst-c5d34ef151e89310

# Keymap Customization

Section anchor. ^rst-e3cfb96bd49631e8

## Keys

Section anchor. ^rst-35417c17164755e4

### Available Keys

Section anchor. ^rst-b2fc030630f5c5f3

When customizing keymaps it's useful to use keys which won't conflict with Blender's default keymap.

Here are keys which aren't used and aren't likely to be used in the future.

**F-Keys (**F5** - **F8**)**
These F-keys (including modifier combination)
have been intentionally kept free for users to bind their own keys to.
****OSKey** (also known as the `Windows-Key`, `Cmd` or `Super`)**
Blender doesn't use this key for any bindings.

*macOS* is an exception, where **Cmd** replaces **Ctrl**
except in cases it would conflict with the system's key bindings.
****Hyper** is a modifier available on Wayland and X11**
Blender doesn't use this key for any bindings.

Note that this modifier typically needs to be configured,
see: [!136340 ](https://projects.blender.org/blender/blender/pulls/136340) for details.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst#L31).

**Modifier Double Click**
Binding modifier keys as primary keys is supported,
to avoid conflicts with regular usage you can bind them to double click.

### Multi-Action Keys

Section anchor. ^rst-ad5088232d32a588

#### Click/Drag

Section anchor. ^rst-a6101861f08ccb6e

It's possible to configure a single key to perform multiple operations
using *Click* event instead of *Press*. Then you may bind *Drag* to a separate action.

This is useful for mixing actions where one uses a drag event, e.g:
Toggle a setting using with **Tab**, drag to open a pie menu showing all options related to the setting.

This is used in the default keymap in the 3D Viewport,
**Alt-MMB** dragging in different directions rotates the view.

## Common Operations

Section anchor. ^rst-fc041fdc8d6c4d77

This section lists useful generic operations which can be used.

### Key Bindings for Pop-Ups

Section anchor. ^rst-683b70d33946c96b

Menus and panels can be assigned key shortcuts,
even if they're only accessible from submenus elsewhere.

**Open a Pop-up Menu (`wm.call_menu`)**
Open any menu on key press.
**Open a Pie Menu (`wm.call_menu_pie`)**
Open any pie menu on key press.
**Open a Panel (`wm.call_panel`)**
Open a pop-up panel (also known as a pop-over).

#### Menu & Panel Identifiers

Section anchor. ^rst-bd1cc0e2990bf172

To find the `name` of a menu,
enable the preference **Interface → Display → Python Tooltips**.

Then hover the cursor over the popover button or menu item.
For submenus you will need to use the back arrow to prevent the submenu from opening and gaining focus.

### Key Bindings for Properties

Section anchor. ^rst-6c34f9ea726e8f1b

There are many properties you might want to bind a key with.
To avoid having to define operators for each property,
there are generic operators for this purpose:

Operators for adjusting properties begin with `wm.context_`.

Some of these include:

- `wm.context_toggle` toggle a Boolean property.
- `wm.context_cycle_enum` cycle an enum (enumeration) property forwards or backwards.
- `wm.context_menu_enum` show a pop-up menu for an enum property.
- `wm.context_pie_enum` show a pie menu for an enum property.
- `wm.context_scale_float` scale a number (used for increasing / decreasing brush size for example).
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst) toggle between two options of an enum.
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst) moving the cursor to interactively change a value.

See [bpy.ops.wm ](https://docs.blender.org/api/current/bpy.ops.wm.html) for a complete list.

Each of these operators has a `data_path` setting to reference the property to change.

To find the `data_path`, basic Python knowledge is needed.

For example, you can use the Python Console to access a Boolean property you wish to map to a key:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst#L111).

To bind this to a key, add a new keymap item using the operator `wm.context_toggle`
with `data_path` set to `object.show_name` (notice the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst) prefix is implicit).

See [bpy.context ](https://docs.blender.org/api/current/bpy.context.html)
for other context attributes.

The Python API documentation can be used to find properties
or you may use the Python Console's auto-complete to inspect available properties.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/keymap_editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/keymap_editing.html)
