---
title: "Godot 4.7 - Resolving crashes on Android"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "platform"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/platform/android/resolving_crashes_on_android.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/resolving_crashes_on_android.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/platform/android/resolving_crashes_on_android.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Resolving crashes on Android


When your game crashes on Android, you often see obfuscated stack traces in Play Console
or other crash reporting tools like Firebase Crashlytics. To make these stack traces human-readable (symbolicated),
you need native debug symbols that correspond to your game's exported build.

Godot now provides downloadable native debug symbols for each official export template.


## Getting Native Debug symbols for official templates


Native debug symbol files are provided for every stable Godot release
and can be downloaded from the [GitHub release page](https://github.com/godotengine/godot/releases/).

For example, to get the native debug symbols for version `4.5.1.stable`:

- Go to the [4.5.1.stable release page](https://github.com/godotengine/godot/releases/)
- Download the release artifact `Godot_native_debug_symbols.4.5.1.stable.template_release.android.zip`


## Getting Native Debug symbols for custom builds


Your exported template and its native debug symbols must come from the **same build**,
so you can use the official symbols only if you are using the **official export templates**.
If you are building **custom export templates**, you need to generate matching symbol files yourself.

To do so, add `debug_symbols=yes separate_debug_symbols=yes` to your scons build command.
This will generate a file named `android-template-release-native-symbols.zip` containing the native debug symbols for your custom build.

For example,


```text
scons platform=android target=template_release debug_symbols=yes separate_debug_symbols=yes generate_android_binaries=yes
```

If you are building for multiple architectures, you should include the `separate_debug_symbols=yes` only in the last build command,
similar to how `generate_android_binaries=yes` is used.


```text
scons platform=android arch=arm32 target=template_release debug_symbols=yes
scons platform=android arch=arm64 target=template_release debug_symbols=yes
scons platform=android arch=x86_32 target=template_release debug_symbols=yes
scons platform=android arch=x86_64 target=template_release debug_symbols=yes separate_debug_symbols=yes generate_android_binaries=yes
```


## Uploading Symbols to Google Play Console


Follow these steps to upload the native debug symbols:

1. Open [Play Console](https://play.google.com/console).
2. Select any app.
3. In the left menu, navigate to `Test and release > Latest releases and bundles`.


[Source image: play_console_latest_release_bundles.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_latest_release_bundles.webp)


4. Now choose the relevant bundle and open it.


[Source image: play_console_latest_release_bundles2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_latest_release_bundles2.webp)


5. Select the `Downloads` tab, and scroll down to the `Assets` section.


[Source image: play_console_app_bundle_explorer.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_app_bundle_explorer.webp)


6. Next to `Native debug symbols`, click the upload arrow icon.


[Source image: play_console_app_bundle_explorer2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_app_bundle_explorer2.webp)


7. Select and upload the corresponding native debug symbols file for that build version.


[Source image: play_console_upload_native_debug_symbols.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_upload_native_debug_symbols.webp)


Alternatively, you can upload the symbols when creating a new release:

1. On the Create release page, locate your new release bundle.


[Source image: play_console_create_new_release.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_create_new_release.webp)


2. Click the three-dot menu beside it.
3. Choose `Upload native debug symbols (.zip)` from the menu.


[Source image: play_console_create_new_release2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/platform/android/img/play_console_create_new_release2.webp)


4. Select and upload the corresponding native debug symbols file for that build version.


## Manually Symbolicating Crash Logs


You can also symbolicate the crash logs manually using the [ndk-stack](https://developer.android.com/ndk/guides/ndk-stack) tool included in the Android NDK.


**Note:** 


    If you already have the Android SDK installed, you can find the `ndk-stack` tool inside the `ndk` folder in your SDK location.
    Otherwise, you can download the NDK directly from the [NDK downloads page](https://developer.android.com/ndk/downloads).

1. Extract the native debug symbols zip you downloaded earlier (or generated with your custom build).
2. Save your crash log to a text file (for example, `crash.txt`).


**Important:** 


    `ndk-stack` looks for an initial line of asterisks when parsing the crash log.
    Make sure your `crash.txt` starts with the following line:


```text
*** *** *** *** *** *** *** *** *** *** *** *** *** *** *** ***
```

3. Run ndk-stack with the path to the symbol directory that matches the crash's CPU architecture (for example, `arm64-v8a`):


```text
ndk-stack -sym path/to/native_debug_symbols/arm64-v8a/ -dump crash.txt
```

4. The output will display a symbolicated trace, showing file names and line numbers in Godot's source code (or your custom build).

Related: [Platform hub](../../../../Topic%20Hubs/Platform.md) · [Library index](../../../../INDEX.md)
