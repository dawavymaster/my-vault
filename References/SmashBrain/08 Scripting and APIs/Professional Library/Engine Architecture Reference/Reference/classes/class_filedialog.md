---
title: "Godot 4.7 - FileDialog"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_filedialog.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_filedialog.rst) · [Unmodified local source](../../Source%20Files/classes/class_filedialog.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FileDialog


**Inherits:** [ConfirmationDialog](https://docs.godotengine.org/en/4.7/classes/class_confirmationdialog.html) **<** [AcceptDialog](class_acceptdialog.md) **<** [Window](class_window.md) **<** [Viewport](class_viewport.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [EditorFileDialog](class_editorfiledialog.md)

A dialog for selecting files or directories in the filesystem.



## Description


**FileDialog** is a preset dialog used to choose files and directories in the filesystem. It supports filter masks. **FileDialog** automatically sets its window title according to the `file_mode`. If you want to use a custom title, disable this by setting `mode_overrides_title` to `false`.

**Note:** **FileDialog** is invisible by default. To make it visible, call one of the `popup_*` methods from [Window](class_window.md) on the node, such as [Window.popup_centered_clamped()](class_window.md).



## Properties




```text
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`Access<enum_FileDialog_Access>`             | :ref:`access<class_FileDialog_property_access>`                                           | ``0``                                                                                    |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`current_dir<class_FileDialog_property_current_dir>`                                 |                                                                                          |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`current_file<class_FileDialog_property_current_file>`                               |                                                                                          |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`current_path<class_FileDialog_property_current_path>`                               |                                                                                          |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`deleting_enabled<class_FileDialog_property_deleting_enabled>`                       | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | dialog_hide_on_ok                                                                         | ``false`` (overrides :ref:`AcceptDialog<class_AcceptDialog_property_dialog_hide_on_ok>`) |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`DisplayMode<enum_FileDialog_DisplayMode>`   | :ref:`display_mode<class_FileDialog_property_display_mode>`                               | ``0``                                                                                    |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`favorites_enabled<class_FileDialog_property_favorites_enabled>`                     | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`file_filter_toggle_enabled<class_FileDialog_property_file_filter_toggle_enabled>`   | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`FileMode<enum_FileDialog_FileMode>`         | :ref:`file_mode<class_FileDialog_property_file_mode>`                                     | ``4``                                                                                    |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`file_sort_options_enabled<class_FileDialog_property_file_sort_options_enabled>`     | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`filename_filter<class_FileDialog_property_filename_filter>`                         | ``""``                                                                                   |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`filters<class_FileDialog_property_filters>`                                         | ``PackedStringArray()``                                                                  |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`folder_creation_enabled<class_FileDialog_property_folder_creation_enabled>`         | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`hidden_files_toggle_enabled<class_FileDialog_property_hidden_files_toggle_enabled>` | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`layout_toggle_enabled<class_FileDialog_property_layout_toggle_enabled>`             | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`mode_overrides_title<class_FileDialog_property_mode_overrides_title>`               | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`option_count<class_FileDialog_property_option_count>`                               | ``0``                                                                                    |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`option_{index}/default<class_FileDialog_property_option_{index}/default>`           | ``0``                                                                                    |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`option_{index}/name<class_FileDialog_property_option_{index}/name>`                 | ``""``                                                                                   |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`option_{index}/values<class_FileDialog_property_option_{index}/values>`             | ``PackedStringArray()``                                                                  |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`overwrite_warning_enabled<class_FileDialog_property_overwrite_warning_enabled>`     | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`recent_list_enabled<class_FileDialog_property_recent_list_enabled>`                 | ``true``                                                                                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`root_subfolder<class_FileDialog_property_root_subfolder>`                           | ``""``                                                                                   |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`show_hidden_files<class_FileDialog_property_show_hidden_files>`                     | ``false``                                                                                |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`Vector2i<class_Vector2i>`                   | size                                                                                      | ``Vector2i(640, 360)`` (overrides :ref:`Window<class_Window_property_size>`)             |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | title                                                                                     | ``"Save a File"`` (overrides :ref:`Window<class_Window_property_title>`)                 |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`use_native_dialog<class_FileDialog_property_use_native_dialog>`                     | ``false``                                                                                |
+---------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------+
```




## Methods




```text
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_filter<class_FileDialog_method_add_filter>`\ (\ filter\: :ref:`String<class_String>`, description\: :ref:`String<class_String>` = "", mime_type\: :ref:`String<class_String>` = ""\ )          |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_option<class_FileDialog_method_add_option>`\ (\ name\: :ref:`String<class_String>`, values\: :ref:`PackedStringArray<class_PackedStringArray>`, default_value_index\: :ref:`int<class_int>`\ ) |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`clear_filename_filter<class_FileDialog_method_clear_filename_filter>`\ (\ )                                                                                                                        |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`clear_filters<class_FileDialog_method_clear_filters>`\ (\ )                                                                                                                                        |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`deselect_all<class_FileDialog_method_deselect_all>`\ (\ )                                                                                                                                          |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`get_favorite_list<class_FileDialog_method_get_favorite_list>`\ (\ ) |static|                                                                                                                       |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`LineEdit<class_LineEdit>`                   | :ref:`get_line_edit<class_FileDialog_method_get_line_edit>`\ (\ )                                                                                                                                        |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_option_default<class_FileDialog_method_get_option_default>`\ (\ option\: :ref:`int<class_int>`\ ) |const|                                                                                      |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`get_option_name<class_FileDialog_method_get_option_name>`\ (\ option\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`get_option_values<class_FileDialog_method_get_option_values>`\ (\ option\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`get_recent_list<class_FileDialog_method_get_recent_list>`\ (\ ) |static|                                                                                                                           |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`               | :ref:`get_selected_options<class_FileDialog_method_get_selected_options>`\ (\ ) |const|                                                                                                                  |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`VBoxContainer<class_VBoxContainer>`         | :ref:`get_vbox<class_FileDialog_method_get_vbox>`\ (\ )                                                                                                                                                  |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`invalidate<class_FileDialog_method_invalidate>`\ (\ )                                                                                                                                              |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`is_customization_flag_enabled<class_FileDialog_method_is_customization_flag_enabled>`\ (\ flag\: :ref:`Customization<enum_FileDialog_Customization>`\ ) |const|                                    |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`popup_file_dialog<class_FileDialog_method_popup_file_dialog>`\ (\ )                                                                                                                                |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_customization_flag_enabled<class_FileDialog_method_set_customization_flag_enabled>`\ (\ flag\: :ref:`Customization<enum_FileDialog_Customization>`, enabled\: :ref:`bool<class_bool>`\ )       |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_favorite_list<class_FileDialog_method_set_favorite_list>`\ (\ favorites\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |static|                                                        |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_get_icon_callback<class_FileDialog_method_set_get_icon_callback>`\ (\ callback\: :ref:`Callable<class_Callable>`\ ) |static|                                                                   |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_get_thumbnail_callback<class_FileDialog_method_set_get_thumbnail_callback>`\ (\ callback\: :ref:`Callable<class_Callable>`\ ) |static|                                                         |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_option_default<class_FileDialog_method_set_option_default>`\ (\ option\: :ref:`int<class_int>`, default_value_index\: :ref:`int<class_int>`\ )                                                 |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_option_name<class_FileDialog_method_set_option_name>`\ (\ option\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )                                                                |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_option_values<class_FileDialog_method_set_option_values>`\ (\ option\: :ref:`int<class_int>`, values\: :ref:`PackedStringArray<class_PackedStringArray>`\ )                                    |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_recent_list<class_FileDialog_method_set_recent_list>`\ (\ recents\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |static|                                                              |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`         | :ref:`file_disabled_color<class_FileDialog_theme_color_file_disabled_color>`            | ``Color(1, 1, 1, 0.25)`` |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`         | :ref:`file_icon_color<class_FileDialog_theme_color_file_icon_color>`                    | ``Color(1, 1, 1, 1)``    |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`         | :ref:`folder_icon_color<class_FileDialog_theme_color_folder_icon_color>`                | ``Color(1, 1, 1, 1)``    |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`int<class_int>`             | :ref:`thumbnail_size<class_FileDialog_theme_constant_thumbnail_size>`                   | ``64``                   |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`back_folder<class_FileDialog_theme_icon_back_folder>`                             |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`create_folder<class_FileDialog_theme_icon_create_folder>`                         |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`favorite<class_FileDialog_theme_icon_favorite>`                                   |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`favorite_down<class_FileDialog_theme_icon_favorite_down>`                         |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`favorite_up<class_FileDialog_theme_icon_favorite_up>`                             |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`file<class_FileDialog_theme_icon_file>`                                           |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`file_thumbnail<class_FileDialog_theme_icon_file_thumbnail>`                       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`folder<class_FileDialog_theme_icon_folder>`                                       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`folder_thumbnail<class_FileDialog_theme_icon_folder_thumbnail>`                   |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`forward_folder<class_FileDialog_theme_icon_forward_folder>`                       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`list_mode<class_FileDialog_theme_icon_list_mode>`                                 |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_copy_path<class_FileDialog_theme_icon_menu_copy_path>`                       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_delete<class_FileDialog_theme_icon_menu_delete>`                             |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_new_folder<class_FileDialog_theme_icon_menu_new_folder>`                     |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_open_bundle<class_FileDialog_theme_icon_menu_open_bundle>`                   |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_refresh<class_FileDialog_theme_icon_menu_refresh>`                           |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_show_in_file_manager<class_FileDialog_theme_icon_menu_show_in_file_manager>` |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`parent_folder<class_FileDialog_theme_icon_parent_folder>`                         |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`reload<class_FileDialog_theme_icon_reload>`                                       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`sort<class_FileDialog_theme_icon_sort>`                                           |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`thumbnail_mode<class_FileDialog_theme_icon_thumbnail_mode>`                       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`toggle_filename_filter<class_FileDialog_theme_icon_toggle_filename_filter>`       |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`toggle_hidden<class_FileDialog_theme_icon_toggle_hidden>`                         |                          |
+-----------------------------------+-----------------------------------------------------------------------------------------+--------------------------+
```



----



## Signals




**dir_selected**\ (\ dir\: [String](class_string.md)\ ) `🔗`

Emitted when the user selects a directory.


----



**file_selected**\ (\ path\: [String](class_string.md)\ ) `🔗`

Emitted when the user selects a file by double-clicking it or pressing the **OK** button.


----



**filename_filter_changed**\ (\ filter\: [String](class_string.md)\ ) `🔗`

Emitted when the filter for file names changes.


----



**files_selected**\ (\ paths\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Emitted when the user selects multiple files.


----



## Enumerations




enum **FileMode**: `🔗`




The dialog allows selecting one, and only one file.




The dialog allows selecting multiple files.




The dialog only allows selecting a directory, disallowing the selection of any file.




The dialog allows selecting one file or directory.




The dialog will warn when a file exists.


----



enum **Access**: `🔗`




The dialog only allows accessing files under the [Resource](class_resource.md) path (`res://`).




The dialog only allows accessing files under user data path (`user://`).




The dialog allows accessing files on the whole file system.


----



enum **DisplayMode**: `🔗`




The dialog displays files as a grid of thumbnails. Use `thumbnail_size` to adjust their size.




The dialog displays files as a list of filenames.


----



enum **Customization**: `🔗`




Toggles visibility of the favorite button, and the favorite list on the left side of the dialog.

Equivalent to `hidden_files_toggle_enabled`.




If enabled, shows the button for creating new directories (when using `FILE_MODE_OPEN_DIR`, `FILE_MODE_OPEN_ANY`, or `FILE_MODE_SAVE_FILE`).

Equivalent to `folder_creation_enabled`.




If enabled, shows the toggle file filter button.

Equivalent to `file_filter_toggle_enabled`.




If enabled, shows the file sorting options button.

Equivalent to `file_sort_options_enabled`.




If enabled, shows the toggle favorite button and favorite list on the left side of the dialog.

Equivalent to `favorites_enabled`.




If enabled, shows the recent directories list on the left side of the dialog.

Equivalent to `recent_list_enabled`.




If enabled, shows the layout switch buttons (list/thumbnails).

Equivalent to `layout_toggle_enabled`.




If enabled, the **FileDialog** will warn the user before overwriting files in save mode.

Equivalent to `overwrite_warning_enabled`.




If enabled, the context menu will show the "Delete" option, which allows moving files and folders to trash.

Equivalent to `deleting_enabled`.


----



## Property Descriptions






- |void| **set_access**\ (\ value\: `Access`\ )
- `Access` **get_access**\ (\ )

The file system access scope.

**Warning:** In Web builds, FileDialog cannot access the host file system. In sandboxed Linux and macOS environments, `use_native_dialog` is automatically used to allow limited access to host file system.


----





- |void| **set_current_dir**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_current_dir**\ (\ )

The current working directory of the file dialog.

**Note:** For native file dialogs, this property is only treated as a hint and may not be respected by specific OS implementations.


----





- |void| **set_current_file**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_current_file**\ (\ )

The currently selected file of the file dialog.


----





- |void| **set_current_path**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_current_path**\ (\ )

The currently selected file path of the file dialog.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, the context menu will show the "Delete" option, which allows moving files and folders to trash.


----





- |void| **set_display_mode**\ (\ value\: `DisplayMode`\ )
- `DisplayMode` **get_display_mode**\ (\ )

Display mode of the dialog's file list.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the toggle favorite button and favorite list on the left side of the dialog.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the toggle file filter button.


----





- |void| **set_file_mode**\ (\ value\: `FileMode`\ )
- `FileMode` **get_file_mode**\ (\ )

The dialog's open or save mode, which affects the selection behavior.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the file sorting options button.


----





- |void| **set_filename_filter**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_filename_filter**\ (\ )

The filter for file names (case-insensitive). When set to a non-empty string, only files that contains the substring will be shown. `filename_filter` can be edited by the user with the filter button at the top of the file dialog.

See also `filters`, which should be used to restrict the file types that can be selected instead of `filename_filter` which is meant to be set by the user.


----





- |void| **set_filters**\ (\ value\: [PackedStringArray](class_packedstringarray.md)\ )
- [PackedStringArray](class_packedstringarray.md) **get_filters**\ (\ )

The available file type filters. Each filter string in the array should be formatted like this: `*.png,*.jpg,*.jpeg;Image Files;image/png,image/jpeg`. The description text of the filter is optional and can be omitted. Both file extensions and MIME type should be always set.

**Note:** Embedded file dialogs and Windows file dialogs support only file extensions, while Android, Linux, and macOS file dialogs also support MIME types.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the button for creating new directories (when using `FILE_MODE_OPEN_DIR`, `FILE_MODE_OPEN_ANY`, or `FILE_MODE_SAVE_FILE`), and the context menu will have the "New Folder..." option.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the toggle hidden files button.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the layout switch buttons (list/thumbnails).


----





- |void| **set_mode_overrides_title**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_mode_overriding_title**\ (\ )

If `true`, changing the `file_mode` property will set the window title accordingly (e.g. setting `file_mode` to `FILE_MODE_OPEN_FILE` will change the window title to "Open a File").


----





- |void| **set_option_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_option_count**\ (\ )

The number of additional [OptionButton](class_optionbutton.md)\ s and [CheckBox](class_checkbox.md)\ es in the dialog.


----




The default value for the option at `index`.

**Note:** `index` is a value in the `0 .. option_count - 1` range.


----




The name of the option at `index`.

**Note:** `index` is a value in the `0 .. option_count - 1` range.


----




The list of values for the option at `index`.

**Note:** `index` is a value in the `0 .. option_count - 1` range.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, the **FileDialog** will warn the user before overwriting files in save mode.


----





- |void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_customization_flag_enabled**\ (\ flag\: `Customization`\ ) |const|

If `true`, shows the recent directories list on the left side of the dialog.


----





- |void| **set_root_subfolder**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_root_subfolder**\ (\ )

If non-empty, the given sub-folder will be "root" of this **FileDialog**, i.e. user won't be able to go to its parent directory.

**Note:** This property is ignored by native file dialogs.


----





- |void| **set_show_hidden_files**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_showing_hidden_files**\ (\ )

If `true`, the dialog will show hidden files.

**Note:** This property is ignored by native file dialogs on Android and Linux.


----





- |void| **set_use_native_dialog**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_native_dialog**\ (\ )

If `true`, and if supported by the current [DisplayServer](class_displayserver.md), OS native dialog will be used instead of custom one.

**Note:** On Android, it is only supported when using `ACCESS_FILESYSTEM`. For access mode `ACCESS_RESOURCES` and `ACCESS_USERDATA`, the system will fall back to custom FileDialog.

**Note:** On Linux and macOS, sandboxed apps always use native dialogs to access the host file system.

**Note:** On macOS, sandboxed apps will save security-scoped bookmarks to retain access to the opened folders across multiple sessions. Use [OS.get_granted_permissions()](class_os.md) to get a list of saved bookmarks.

**Note:** Native dialogs are isolated from the base process, file dialog properties can't be modified once the dialog is shown.

**Note:** This property is ignored in [EditorFileDialog](class_editorfiledialog.md).


----



## Method Descriptions




|void| **add_filter**\ (\ filter\: [String](class_string.md), description\: [String](class_string.md) = "", mime_type\: [String](class_string.md) = ""\ ) `🔗`

Adds a comma-separated file extension `filter` and comma-separated MIME type `mime_type` option to the **FileDialog** with an optional `description`, which restricts what files can be picked.

A `filter` should be of the form `"filename.extension"`, where filename and extension can be `*` to match any string. Filters starting with `.` (i.e. empty filenames) are not allowed.

For example, a `filter` of `"*.png, *.jpg"`, a `mime_type` of `image/png, image/jpeg`, and a `description` of `"Images"` results in filter text "Images (\*.png, \*.jpg)".

**Note:** Embedded file dialogs and Windows file dialogs support only file extensions, while Android, Linux, and macOS file dialogs also support MIME types.


----



|void| **add_option**\ (\ name\: [String](class_string.md), values\: [PackedStringArray](class_packedstringarray.md), default_value_index\: [int](class_int.md)\ ) `🔗`

Adds an additional [OptionButton](class_optionbutton.md) to the file dialog. If `values` is empty, a [CheckBox](class_checkbox.md) is added instead.

\ `default_value_index` should be an index of the value in the `values`. If `values` is empty it should be either `1` (checked), or `0` (unchecked).


----



|void| **clear_filename_filter**\ (\ ) `🔗`

Clear the filter for file names.


----



|void| **clear_filters**\ (\ ) `🔗`

Clear all the added filters in the dialog.


----



|void| **deselect_all**\ (\ ) `🔗`

Clear all currently selected items in the dialog.


----




Returns the list of favorite directories, which is shared by all **FileDialog** nodes. Useful to store the list of favorites between project sessions. This method can be called only from the main thread.


----




Returns the LineEdit for the selected file.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [CanvasItem.visible](class_canvasitem.md) property.


----




Returns the default value index of the [OptionButton](class_optionbutton.md) or [CheckBox](class_checkbox.md) with index `option`.


----




Returns the name of the [OptionButton](class_optionbutton.md) or [CheckBox](class_checkbox.md) with index `option`.


----




Returns an array of values of the [OptionButton](class_optionbutton.md) with index `option`.


----




Returns the list of recent directories, which is shared by all **FileDialog** nodes. Useful to store the list of recents between project sessions. This method can be called only from the main thread.


----




Returns a [Dictionary](class_dictionary.md) with the selected values of the additional [OptionButton](class_optionbutton.md)\ s and/or [CheckBox](class_checkbox.md)\ es. [Dictionary](class_dictionary.md) keys are names and values are selected value indices.


----




Returns the vertical box container of the dialog, custom controls can be added to it.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [CanvasItem.visible](class_canvasitem.md) property.

**Note:** Changes to this node are ignored by native file dialogs, use `add_option()` to add custom elements to the dialog instead.


----



|void| **invalidate**\ (\ ) `🔗`

Invalidates and updates this dialog's content list.

**Note:** This method does nothing on native file dialogs.


----




Returns `true` if the provided `flag` is enabled.


----



|void| **popup_file_dialog**\ (\ ) `🔗`

Shows the **FileDialog** using the default size and position for file dialogs, and selects the file name if there is a current file.


----



|void| **set_customization_flag_enabled**\ (\ flag\: `Customization`, enabled\: [bool](class_bool.md)\ ) `🔗`

Sets the specified customization `flag`, allowing to customize the features available in this **FileDialog**.


----



|void| **set_favorite_list**\ (\ favorites\: [PackedStringArray](class_packedstringarray.md)\ ) |static| `🔗`

Sets the list of favorite directories, which is shared by all **FileDialog** nodes. Useful to restore the list of favorites saved with `get_favorite_list()`. This method can be called only from the main thread.

**Note:** **FileDialog** will update its internal [ItemList](class_itemlist.md) of favorites when its visibility changes. Be sure to call this method earlier if you want your changes to have effect.


----



|void| **set_get_icon_callback**\ (\ callback\: [Callable](class_callable.md)\ ) |static| `🔗`

Sets the callback used by the **FileDialog** nodes to get a file icon, when `DISPLAY_LIST` mode is used. The callback should take a single [String](class_string.md) argument (file path), and return a [Texture2D](class_texture2d.md). If an invalid texture is returned, the `file` icon will be used instead.


----



|void| **set_get_thumbnail_callback**\ (\ callback\: [Callable](class_callable.md)\ ) |static| `🔗`

Sets the callback used by the **FileDialog** nodes to get a file icon, when `DISPLAY_THUMBNAILS` mode is used. The callback should take a single [String](class_string.md) argument (file path), and return a [Texture2D](class_texture2d.md). If an invalid texture is returned, the `file_thumbnail` icon will be used instead.

Thumbnails are usually more complex and may take a while to load. To avoid stalling the application, you can use [ImageTexture](class_imagetexture.md) to asynchronously create the thumbnail.


```text
func _ready():
    FileDialog.set_get_thumbnail_callback(thumbnail_method)

func thumbnail_method(path):
    var image_texture = ImageTexture.new()
    make_thumbnail_async(path, image_texture)
    return image_texture

func make_thumbnail_async(path, image_texture):
    var thumbnail_texture = await generate_thumbnail(path) # Some method that generates a thumbnail.
    image_texture.set_image(thumbnail_texture.get_image())
```


----



|void| **set_option_default**\ (\ option\: [int](class_int.md), default_value_index\: [int](class_int.md)\ ) `🔗`

Sets the default value index of the [OptionButton](class_optionbutton.md) or [CheckBox](class_checkbox.md) with index `option`.


----



|void| **set_option_name**\ (\ option\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Sets the name of the [OptionButton](class_optionbutton.md) or [CheckBox](class_checkbox.md) with index `option`.


----



|void| **set_option_values**\ (\ option\: [int](class_int.md), values\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Sets the option values of the [OptionButton](class_optionbutton.md) with index `option`.


----



|void| **set_recent_list**\ (\ recents\: [PackedStringArray](class_packedstringarray.md)\ ) |static| `🔗`

Sets the list of recent directories, which is shared by all **FileDialog** nodes. Useful to restore the list of recents saved with `set_recent_list()`. This method can be called only from the main thread.

**Note:** **FileDialog** will update its internal [ItemList](class_itemlist.md) of recent directories when its visibility changes. Be sure to call this method earlier if you want your changes to have effect.


----



## Theme Property Descriptions





The color tint for disabled files (when the **FileDialog** is used in open folder mode).


----




The color modulation applied to the file icon.


----




The color modulation applied to the folder icon.


----




The size of thumbnail icons when `DISPLAY_THUMBNAILS` is enabled.


----




Custom icon for the back arrow.


----




Custom icon for the create folder button.


----




Custom icon for favorite folder button.


----




Custom icon for button to move down a favorite entry.


----




Custom icon for button to move up a favorite entry.


----




Custom icon for files.


----




Icon for files when in thumbnail mode.


----




Custom icon for folders.


----




Icon for folders when in thumbnail mode.


----




Custom icon for the forward arrow.


----




Icon for the button that enables list mode.


----




Icon for the "Copy Path" context menu option.


----




Icon for the "Delete" context menu option.


----




Icon for the "New Folder..." context menu option. Usually it should be the same as `create_folder`; leave it empty if you want the context menu to show no icons.


----




Icon for the "Show Package Contents" context menu option. The option only appears for macOS bundles.


----




Icon for the "Refresh" context menu option. Usually it should be the same as `reload`; leave it empty if you want the context menu to show no icons.


----




Icon for the "Show in File Manager" context menu option.


----




Custom icon for the parent folder arrow.


----




Custom icon for the reload button.


----




Custom icon for the sorting options menu.


----




Icon for the button that enables thumbnail mode.


----




Custom icon for the toggle button for the filter for file names.


----




Custom icon for the toggle hidden button.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [AcceptDialog](class_acceptdialog.md) · [Window](class_window.md) · [Viewport](class_viewport.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorFileDialog](class_editorfiledialog.md) · [String](class_string.md) · [bool](class_bool.md) · [PackedStringArray](class_packedstringarray.md) · [int](class_int.md) · [Vector2i](class_vector2i.md) · [LineEdit](class_lineedit.md) · [Dictionary](class_dictionary.md) · [Callable](class_callable.md) · [Color](class_color.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [OptionButton](class_optionbutton.md) · [CheckBox](class_checkbox.md) · [DisplayServer](class_displayserver.md) · [Description](class_os.md) · [CanvasItem](class_canvasitem.md) · [ItemList](class_itemlist.md) · [ImageTexture](class_imagetexture.md)
