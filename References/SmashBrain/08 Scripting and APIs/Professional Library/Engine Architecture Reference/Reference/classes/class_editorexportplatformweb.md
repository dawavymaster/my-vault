---
title: "Godot 4.7 - EditorExportPlatformWeb"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorexportplatformweb.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorexportplatformweb.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorexportplatformweb.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorExportPlatformWeb


**Inherits:** [EditorExportPlatform](class_editorexportplatform.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Exporter for the Web.



## Description


The Web exporter customizes how a web build is handled. In the editor's "Export" window, it is created when adding a new "Web" preset.

**Note:** Godot on Web is rendered inside a `<canvas>` tag. Normally, the canvas cannot be positioned or resized manually, but otherwise acts as the main [Window](class_window.md) of the application.



## Tutorials


- [Exporting for the Web](../tutorials/export/exporting_for_web.md)

- [Web documentation index](https://docs.godotengine.org/en/4.7/tutorials/platform/web/index.html)



## Properties




```text
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`custom_template/debug<class_EditorExportPlatformWeb_property_custom_template/debug>`                                                                         |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`custom_template/release<class_EditorExportPlatformWeb_property_custom_template/release>`                                                                     |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`html/canvas_resize_policy<class_EditorExportPlatformWeb_property_html/canvas_resize_policy>`                                                                 |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`html/custom_html_shell<class_EditorExportPlatformWeb_property_html/custom_html_shell>`                                                                       |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`html/experimental_virtual_keyboard<class_EditorExportPlatformWeb_property_html/experimental_virtual_keyboard>`                                               |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`html/export_icon<class_EditorExportPlatformWeb_property_html/export_icon>`                                                                                   |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`html/focus_canvas_on_start<class_EditorExportPlatformWeb_property_html/focus_canvas_on_start>`                                                               |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`html/head_include<class_EditorExportPlatformWeb_property_html/head_include>`                                                                                 |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`   | :ref:`progressive_web_app/background_color<class_EditorExportPlatformWeb_property_progressive_web_app/background_color>`                                           |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`progressive_web_app/display<class_EditorExportPlatformWeb_property_progressive_web_app/display>`                                                             |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`progressive_web_app/enabled<class_EditorExportPlatformWeb_property_progressive_web_app/enabled>`                                                             |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`progressive_web_app/ensure_cross_origin_isolation_headers<class_EditorExportPlatformWeb_property_progressive_web_app/ensure_cross_origin_isolation_headers>` |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`progressive_web_app/icon_144x144<class_EditorExportPlatformWeb_property_progressive_web_app/icon_144x144>`                                                   |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`progressive_web_app/icon_180x180<class_EditorExportPlatformWeb_property_progressive_web_app/icon_180x180>`                                                   |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`progressive_web_app/icon_512x512<class_EditorExportPlatformWeb_property_progressive_web_app/icon_512x512>`                                                   |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`progressive_web_app/offline_page<class_EditorExportPlatformWeb_property_progressive_web_app/offline_page>`                                                   |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`progressive_web_app/orientation<class_EditorExportPlatformWeb_property_progressive_web_app/orientation>`                                                     |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`threads/emscripten_pool_size<class_EditorExportPlatformWeb_property_threads/emscripten_pool_size>`                                                           |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`threads/godot_pool_size<class_EditorExportPlatformWeb_property_threads/godot_pool_size>`                                                                     |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`variant/extensions_support<class_EditorExportPlatformWeb_property_variant/extensions_support>`                                                               |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`variant/thread_support<class_EditorExportPlatformWeb_property_variant/thread_support>`                                                                       |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`vram_texture_compression/for_desktop<class_EditorExportPlatformWeb_property_vram_texture_compression/for_desktop>`                                           |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`vram_texture_compression/for_mobile<class_EditorExportPlatformWeb_property_vram_texture_compression/for_mobile>`                                             |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions





File path to the custom export template used for debug builds. If left empty, the default template is used.


----




File path to the custom export template used for release builds. If left empty, the default template is used.


----




Determines how the canvas should be resized by Godot.

- **None:** The canvas is not automatically resized.

- **Project:** The size of the canvas is dependent on the [ProjectSettings](class_projectsettings.md).

- **Adaptive:** The canvas is automatically resized to fit as much of the web page as possible.


----




The custom HTML page that wraps the exported web build. If left empty, the default HTML shell is used.

For more information, see the [Customizing HTML5 Shell](../tutorials/platform/web/customizing_html5_shell.md) tutorial.


----




**Experimental:** This property may be changed or removed in future versions.

If `true`, embeds support for a virtual keyboard into the web page, which is shown when necessary on touchscreen devices.


----




If `true`, the project icon will be used as the favicon for this application's web page.


----




If `true`, the canvas will be focused as soon as the application is loaded, if the browser window is already in focus.


----




Additional HTML tags to include inside the `<head>`, such as `<meta>` tags.

**Note:** You do not need to add a `<title>` tag, as it is automatically included based on the project's name.


----




The background color used behind the web application.


----




The [display mode](https://developer.mozilla.org/en-US/docs/Web/Manifest/display/) to use for this progressive web application. Different browsers and platforms may not behave the same.

- **Fullscreen:** Displays the app in fullscreen and hides all of the browser's UI elements.

- **Standalone:** Displays the app in a separate window and hides all of the browser's UI elements.

- **Minimal UI:** Displays the app in a separate window and only shows the browser's UI elements for navigation.

- **Browser:** Displays the app as a normal web page.


----




If `true`, turns this web build into a [progressive web application](https://en.wikipedia.org/wiki/Progressive_web_app) (PWA).


----




When enabled, the progressive web app will make sure that each request has cross-origin isolation headers (COEP/COOP).

This can simplify the setup to serve the exported game.


----




File path to the smallest icon for this web application. If not defined, defaults to the project icon.

**Note:** If the icon is not 144×144, it will be automatically resized for the final build.


----




File path to the small icon for this web application. If not defined, defaults to the project icon.

**Note:** If the icon is not 180×180, it will be automatically resized for the final build.


----




File path to the largest icon for this web application. If not defined, defaults to the project icon.

**Note:** If the icon is not 512×512, it will be automatically resized for the final build.


----




The page to display, should the server hosting the page not be available. This page is saved in the client's machine.


----




The orientation to use when the web application is run through a mobile device.

- **Any:** No orientation is forced.

- **Landscape:** Forces a horizontal layout (wider than it is taller).

- **Portrait:** Forces a vertical layout (taller than it is wider).


----




The number of threads that emscripten will allocate at startup. A smaller value will allocate fewer threads and consume fewer system resources, but you may run the risk of running out of threads in the pool and needing to allocate more threads at run time which may cause a deadlock.

**Note:** Some browsers have a hard cap on the number of threads that can be allocated, so it is best to be cautious and keep this number low.


----




Override for the default size of the [WorkerThreadPool](class_workerthreadpool.md). This setting is used when [ProjectSettings.threading/worker_pool/max_threads](class_projectsettings.md) size is set to `-1` (which it is by default). This size must be smaller than `threads/emscripten_pool_size` otherwise deadlocks may occur.

When using threads, this size needs to be large enough to accommodate features that rely on having a dedicated thread like [ProjectSettings.physics/2d/run_on_separate_thread](class_projectsettings.md) or [ProjectSettings.rendering/driver/threads/thread_model](class_projectsettings.md). In general, it is best to ensure that this is at least `4` and is at least `2` or `3` less than `threads/emscripten_pool_size`.


----




If `true` enables [GDExtension](class_gdextension.md) support for this web build.


----




If `true`, the exported game will support threads. It requires [a "cross-origin isolated" website](https://web.dev/articles/coop-coep), which may be difficult to set up and is limited for security reasons (such as not being able to communicate with third-party websites).

If `false`, the exported game will not support threads. As a result, it is more prone to performance and audio issues, but will only require to be run on an HTTPS website.


----




If `true`, allows textures to be optimized for desktop through the S3TC/BPTC algorithm.


----




If `true` allows textures to be optimized for mobile through the ETC2/ASTC algorithm.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [EditorExportPlatform](class_editorexportplatform.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Window](class_window.md) · [String](class_string.md) · [int](class_int.md) · [bool](class_bool.md) · [Color](class_color.md) · [ProjectSettings](class_projectsettings.md) · [WorkerThreadPool](class_workerthreadpool.md) · [GDExtension](class_gdextension.md) · [Exporting for the Web](../tutorials/export/exporting_for_web.md) · [Custom HTML page for Web export](../tutorials/platform/web/customizing_html5_shell.md)
