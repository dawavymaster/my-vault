---
title: "Godot 4.7 - Gradle builds for Android"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "export"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/export/android_gradle_build.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/android_gradle_build.rst) · [Unmodified local source](../../../Source%20Files/tutorials/export/android_gradle_build.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Gradle builds for Android


Godot provides the option to build using the [Gradle](https://gradle.org/) build system.
Instead of using the already pre-built template that ships with Godot, an Android
Java project gets installed into your project folder. Godot will then build it
and use it as an export template every time you export the project.

There are some reasons why you may want to do this:

- Export an AAB file for Google Play.
- Modify the project before it's built.
- Add external SDKs that build with your project.

The native portion of the template (the `.so` library included in the APK)
remains precompiled. This means that unlike
you don't need to install a C++ toolchain or clone the Godot source code.

Configuring the Gradle build is a fairly straightforward process. But first,
you need to follow the steps in [exporting for android](exporting_for_android.md)
up to **Setting it up in Godot**. After doing that, follow the steps below.


## Set up the Gradle build environment


Go to the Project menu, and install the *Gradle Build* template:


[Source image: gradle_build_install_template.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/gradle_build_install_template.webp)


Make sure export templates are downloaded. If not, this menu will help you
download them.

A Gradle-based Android project will be created under `res://android/build`.
Editing these files is not needed unless you really need to modify the project.


## Performing Gradle builds from the Android editor


Since Godot 4.6, it is possible to perform Gradle builds from the Android editor.
This requires installing the
[Godot Android Build Environment (GABE)](https://godotengine.org/download/android/#gabe)
application on the same device the editor is running on.


**Note:** 


    This application is *not* required when exporting from the Android editor with
    pre-built APK templates, or when exporting to other platforms.

This application lets you install everything required to build Android projects with Gradle.
It is called by the editor to perform Gradle builds when exporting to Android.

To set up the build environment, open the app and follow these instructions:

- Ensure you have an active Internet connection.
- Open the `Rootfs` tab from the bottom navigation bar.
- Click `Install Rootfs`.

After the installation completes, you can export projects using Gradle builds
from the Godot editor.


## Enabling the Gradle build and exporting


When setting up the Android project in the **Project > Export** dialog,
**Gradle Build** needs to be enabled:


[Source image: gradle_build_enable.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/export/img/gradle_build_enable.webp)


From now on, attempting to export the project or one-click deploy will call the
Gradle build system to generate fresh templates. The templates built will be
used automatically afterwards, so no further configuration is needed.


**Note:** 


    When using the Gradle Android build system, assets that are placed within a
    folder whose name begins with an underscore will not be included in the
    generated APK. This does not apply to assets whose *file* name begins with
    an underscore.

    For example, `_example/image.png` will **not** be included as an asset,
    but `_image.png` will.

Related: [Export hub](../../../Topic%20Hubs/Export.md) · [Library index](../../../INDEX.md) · [Compiling for Android](../../engine_details/development/compiling/compiling_for_android.md) · [Exporting for Android](exporting_for_android.md)
