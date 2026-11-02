---
title: "Godot 4.7 - Compiling for Android"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/compiling/compiling_for_android.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/compiling/compiling_for_android.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/compiling/compiling_for_android.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Compiling for Android




**Seealso:** 


    This page describes how to compile Android export template binaries from source.
    If you're looking to export your project to Android instead, read [doc_exporting_for_android](../../../tutorials/export/exporting_for_android.md).


## Note


In most cases, using the built-in deployer and export templates is good
enough. Compiling the Android APK manually is mostly useful for custom
builds or custom packages for the deployer.

Also, you still need to follow the steps mentioned in the
a custom export template.


## Requirements


For compiling under Windows, Linux or macOS, the following is required:

- [Python 3.9+](https://www.python.org/downloads/).
- [SCons 4.4+](https://scons.org/pages/download.html) build system.
- Android SDK

   - To install the Android SDK, follow the steps [here](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html).
   - On Linux, **do not use an Android SDK provided by your distribution's repositories** as it will often be outdated.
   - On macOS, **do not use an Android SDK provided by Homebrew** as it will not be installed in a unified location.

- Gradle (will be downloaded and installed automatically if missing).
- JDK 17 (either OpenJDK or Oracle JDK).

   - You can download a build from [Adoptium](https://adoptium.net/temurin/releases?variant=openjdk17&version=17&os=any&arch=any).


**Seealso:** To get the Godot source code for compiling, see


             For a general overview of SCons usage for Godot, see



## Setting up the buildsystem


-  Set the environment variable `ANDROID_HOME` to point to the Android
   SDK. If you downloaded the Android command-line tools, this would be
   the folder where you extracted the contents of the ZIP archive.

    -  Windows: Press `Windows + R`, type "control system",
       then click on **Advanced system settings** in the left pane,
       then click on **Environment variables** on the window that appears.

    -  Linux or macOS: Add the text `export ANDROID_HOME="/path/to/android-sdk"`
       to your `.bashrc` or `.zshrc` where `/path/to/android-sdk` points to
       the root of the SDK directories.

-  After setting up the SDK and environment variables, be sure to
   **restart your terminal** to apply the changes. If you are using
   an IDE with an integrated terminal, you need to restart the IDE.

-  Run `scons platform=android`. If this fails, go back and check the steps.
   If you completed the setup correctly, the NDK will begin downloading.
   If you are trying to compile GDExtension, you need to first compile
   the engine to download the NDK, then you can compile GDExtension.


## Building the export templates


Godot needs three export templates for Android: the optimized "release"
template (`android_release.apk`), the debug template (`android_debug.apk`),
and the Gradle build template (`android_source.zip`).
As Google requires all APKs to include ARMv8 (64-bit) libraries since August 2019,
the commands below build templates containing both ARMv7 and ARMv8 libraries.

Compiling the standard export templates is done by calling SCons from the Godot
root directory with the following arguments:

-  Release template (used when exporting with **Debugging Enabled** unchecked)


```text
scons platform=android target=template_release arch=arm32
scons platform=android target=template_release arch=arm64 generate_android_binaries=yes
```

-  Debug template (used when exporting with **Debugging Enabled** checked)


```text
scons platform=android target=template_debug arch=arm32
scons platform=android target=template_debug arch=arm64 generate_android_binaries=yes
```

The resulting templates will be located under the `bin` directory:

- `bin/android_release.apk` for the release template
- `bin/android_debug.apk` for the debug template
- `bin/android_source.zip` for the Gradle build template


**Note:** 


   - If you are changing the list of architectures you're building, remember to add `generate_android_binaries=yes` to the *last* architecture you're building, so that the template files are generated after the build.

   - To enable dev build (for use when troubleshooting) in the generated templates, add the `dev_build=yes` parameters to the SCons command.

   - To include debug symbols in the generated templates, add the `debug_symbols=yes` parameters to the SCons command.

       - Note that you can include `separate_debug_symbols=yes` to generate the debug symbols in a separate `*-native-debug-symbols.zip` file.


**Seealso:** 


    If you want to enable Vulkan validation layers, see


### Adding support for x86 devices


If you also want to include support for x86 and x86_64 devices, run the SCons
command a third and fourth time with the `arch=x86_32`, and
`arch=x86_64` arguments before building the APK with Gradle. For
example, for the release template:


```text
scons platform=android target=template_release arch=arm32
scons platform=android target=template_release arch=arm64
scons platform=android target=template_release arch=x86_32
scons platform=android target=template_release arch=x86_64 generate_android_binaries=yes
```

This will create template binaries that works on all platforms.
The final binary size of exported projects will depend on the platforms you choose
to support when exporting; in other words, unused platforms will be removed from
the binary.


### Cleaning the generated export templates


You can use the following commands to remove the generated export templates:


```text
cd platform/android/java
# On Windows
.\gradlew clean
# On Linux and macOS
./gradlew clean
```


## Using the export templates


Godot needs release and debug binaries that were compiled against the same
version/commit as the editor. If you are using official binaries
for the editor, make sure to install the matching export templates,
or build your own from the same version.

When exporting your game, Godot uses the templates as a base, and updates their content as needed.


### Installing the templates


The newly-compiled templates (`android_debug.apk`
, `android_release.apk`, and `android_source.zip`) must be copied to Godot's templates folder
with their respective names. The templates folder can be located in:

-  Windows: `%APPDATA%\Godot\export_templates\<version>\`
-  Linux: `$HOME/.local/share/godot/export_templates/<version>/`
-  macOS: `$HOME/Library/Application Support/Godot/export_templates/<version>/`

`<version>` is of the form `major.minor[.patch].status` using values from
`version.py` in your Godot source repository (e.g. `4.1.3.stable` or `4.2.dev`).
You also need to write this same version string to a `version.txt` file located
next to your export templates.

However, if you are writing your custom modules or custom C++ code, you
might instead want to configure your template binaries as custom export templates
in the project export menu. You must have **Advanced Options** enabled to set this.


[Source image: andtemplates.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/compiling/img/andtemplates.webp)


You don't even need to copy them, you can just reference the resulting
file in the `bin\` directory of your Godot source folder, so that the
next time you build you will automatically have the custom templates
referenced.


## Building the Godot editor


Compiling the editor is done by calling SCons from the Godot
root directory with the following arguments:


```text
scons platform=android arch=arm32 production=yes target=editor
scons platform=android arch=arm64 production=yes target=editor
scons platform=android arch=x86_32 production=yes target=editor
scons platform=android arch=x86_64 production=yes target=editor generate_android_binaries=yes
```

- You can add the `dev_build=yes` parameter to generate a dev build of the Godot editor.

- You can add the `debug_symbols=yes` parameters to include the debug symbols in the generated build.

    - Note that you can include `separate_debug_symbols=yes` to the *last* architecture you're building, to generate the debug symbols in a separate `*-native-debug-symbols.zip` file.

- You can skip certain architectures depending on your target device to speed up compilation.

Remember to add `generate_android_binaries=yes` to the *last* architecture you're building, so that binaries are generated after the build.

The resulting binaries will be located under `bin/android_editor_builds/`.


## Removing the Editor binaries


You can use the following commands to remove the generated editor binaries:


```text
 cd platform/android/java
 # On Windows
.\gradlew clean
# On Linux and macOS
./gradlew clean
```


## Installing the Godot editor APK


With an Android device with Developer Options enabled, connect the Android device to your computer via its charging cable to a USB/USB-C port.
Open up a Terminal/Command Prompt and run the following commands from the root directory with the following arguments:


```text
adb install ./bin/android_editor_builds/android_editor-android-debug.apk
```


## Troubleshooting



### Platform doesn't appear in SCons


Double-check that you've set the `ANDROID_HOME`
environment variable. This is required for the platform to appear in SCons'
list of detected platforms.
See `Setting up the buildsystem`
for more information.


### Application not installed


Android might complain the application is not correctly installed.
If so:

-  Check that the debug keystore is properly generated.
-  Check that the jarsigner executable is from JDK 8.

If it still fails, open a command line and run [logcat](https://developer.android.com/studio/command-line/logcat):


```text
adb logcat
```

Then check the output while the application is installed;
the error message should be presented there.
Seek assistance if you can't figure it out.


### Application exits immediately


If the application runs but exits immediately, this might be due to
one of the following reasons:

-  Make sure to use export templates that match your editor version; if
   you use a new Godot version, you *have* to update the templates too.
-  `libgodot_android.so` is not in `libs/<arch>/`
   where `<arch>` is the device's architecture.
-  The device's architecture does not match the exported one(s).
   Make sure your templates were built for that device's architecture,
   and that the export settings included support for that architecture.

In any case, `adb logcat` should also show the cause of the error.

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Exporting for Android](../../../tutorials/export/exporting_for_android.md) · [Getting the source](getting_source.md) · [Introduction to the buildsystem](introduction_to_the_buildsystem.md) · [Validation layers](../debugging/vulkan/vulkan_validation_layers.md)
