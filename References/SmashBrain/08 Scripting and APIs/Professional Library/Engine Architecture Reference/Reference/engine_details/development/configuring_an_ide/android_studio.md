---
title: "Godot 4.7 - Android Studio"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/configuring_an_ide/android_studio.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/android_studio.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/configuring_an_ide/android_studio.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Android Studio


[Android Studio](https://developer.android.com/studio) is a free
IDE for Android development made by [Google](https://about.google/) and [JetBrains](https://www.jetbrains.com/).
It's based on [IntelliJ IDEA](https://www.jetbrains.com/idea/) and has a
feature-rich editor which supports Java and C/C++. It can be used to
work on Godot's core engine as well as the Android platform codebase.


## Importing the project


- From the Android Studio's welcome window select **Open**.


[Source figure: android_studio_setup_project_1.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_setup_project_1.png)


   Android Studio's welcome window.

- Navigate to `<Godot root directory>/platform/android/java` and select the `settings.gradle` file.
- Android Studio will import and index the project.


## Android Studio project layout


The project is organized using [Android Studio's modules](https://developer.android.com/studio/projects#ApplicationModules):

- **lib** module:

   - Located under `<Godot root directory>/platform/android/java/lib`, this is a **library module** that organizes the Godot java and native code and make it available as a reusable [Android library](https://developer.android.com/studio/projects/android-library).
   - The generated [Godot Android library](../../../tutorials/platform/android/android_library.md) is made available for other Android modules / projects via [MavenCentral](https://central.sonatype.com/artifact/org.godotengine/godot), along with [its documentation](https://javadoc.io/doc/org.godotengine/godot/latest/index.html).

- **editor** module:

   - Located under `<Godot root directory>/platform/android/java/editor`, this is an **application module** that holds the source code for the [Android and XR ports](https://godotengine.org/download/android/) of the Godot Editor.
   - This module has a dependency on the **lib** module.

- **app** module:

   - Located under `<Godot root directory>/platform/android/java/app`, this is an **application module** that holds the source code for the Android build templates.
   - This module has a dependency on the **lib** module.


## Building & debugging the editor module


- To build the `editor` module:

   - Select the [Run/Debug Configurations drop down](https://developer.android.com/studio/run/rundebugconfig#running) and select `editor`.


[Source figure: android_studio_editor_configurations_drop_down.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_editor_configurations_drop_down.webp)


   - Select **Run > Run 'editor'** from the top menu or [click the Run icon](https://developer.android.com/studio/run/rundebugconfig#running).

- To debug the `editor` module:

   - Open the **Build Variants** window using **View > Tools Windows > Build Variants** from the top menu.
   - In the **Build Variants** window, make sure that in the **Active Build Variant** column, the `:editor` entry is set to one of the **Debug** variants.


[Source figure: android_studio_editor_build_variant.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_editor_build_variant.webp)


   - Open the **Run/Debug Configurations** window by clicking on **Run > Edit Configurations...** on the top menu.
   - In the **Run/Debug Configurations** window, select the `editor` entry, and under **Debugger** make sure the **Debug Type** is set to `Dual (Java + Native)`
   - Click the `+` sign under the **Symbol Directories** section, and add the `platform/android/java/lib/libs/tools/debug` directory.


[Source figure: android_studio_editor_debug_type_setup.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_editor_debug_type_setup.webp)


   - Select **Run > Debug 'editor'** from the top menu or [click the Debug icon](https://developer.android.com/studio/run/rundebugconfig#running).


## Building & debugging the app module


The `app` module requires the presence of a Godot project in its `assets` directory (`<Godot root directory>/platform/android/java/app/src/main/assets`) to run.
This is usually handled by the Godot Editor during the export process.
While developing in Android Studio, it's necessary to manually add a Godot project under that directory to replicate the export process.
Once that's done, you can follow the instructions below to run/debug the `app` module:

- To build the `app` module:

   - Select the [Run/Debug Configurations drop down](https://developer.android.com/studio/run/rundebugconfig#running) and select `app`.


[Source figure: android_studio_app_configurations_drop_down.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_app_configurations_drop_down.webp)


   - Select **Run > Run 'app'** from the top menu or [click the Run icon](https://developer.android.com/studio/run/rundebugconfig#running).

- To debug the `app` module:

   - Open the **Build Variants** window using **View > Tools Windows > Build Variants** from the top menu.
   - In the **Build Variants** window, make sure that in the **Active Build Variant** column, the `:app` entry is set to one of the **Debug** variants.


[Source figure: android_studio_app_build_variant.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_app_build_variant.webp)


   - Open the **Run/Debug Configurations** window by clicking on **Run > Edit Configurations...** on the top menu.
   - In the **Run/Debug Configurations** window, select the `app` entry, and under **Debugger** make sure the **Debug Type** is set to `Dual (Java + Native)`
   - Click the `+` sign under the **Symbol Directories** section, and add the `platform/android/java/lib/libs/debug` directory.


[Source figure: android_studio_app_debug_type_setup.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/android_studio_app_debug_type_setup.webp)


   - Select **Run > Debug 'app'** from the top menu or [click the Debug icon](https://developer.android.com/studio/run/rundebugconfig#running).


If you run into any issues, ask for help in
[Godot's Android dev channel](https://chat.godotengine.org/channel/android).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Godot Android library](../../../tutorials/platform/android/android_library.md)
