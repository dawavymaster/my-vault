---
title: "Godot 4.7 - Validation layers"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/debugging/vulkan/vulkan_validation_layers.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/debugging/vulkan/vulkan_validation_layers.rst) · [Unmodified local source](../../../../../Source%20Files/engine_details/development/debugging/vulkan/vulkan_validation_layers.rst) · [CC-BY-3.0 license](../../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Validation layers


Validation layers enable developers to verify their application's correct use of
the Vulkan API. Validation layers can be enabled in both debug and release
builds, including in exported projects.


**Note:** 


    Enabling validation layers has a performance impact, so only enable them
    when you actually need the output to debug the application.


## Windows


Install the Vulkan SDK `<https://vulkan.lunarg.com/sdk/home>`__, which contains
validation layers as part of its default installation. No need to enable any
optional features in the installer; installing the core Vulkan SDK suffices. You
don't need to reboot after installing the SDK, but you may need to close and
reopen your current terminal.

After installing the Vulkan SDK, run Godot with the `--gpu-validation`
`--gpu-abort` which will make Godot quit as soon as a validation error happens.
This can prevent your system from freezing if a validation error occurs.


## macOS



**Warning:** 


    Official Godot macOS builds do **not** support validation layers, as these
    are statically linked against the Vulkan SDK. Dynamic linking must be used
    instead.

    In practice, this means that using validation layers on macOS **requires**
    you to use a Godot build compiled with the `use_volk=yes` SCons option.
    project, you must recompile the export template and specify it as a custom
    export template in your project's macOS export preset.

Install the Vulkan SDK `<https://vulkan.lunarg.com/sdk/home>`__, which contains
validation layers as part of its default installation. No need to enable any
optional features in the installer; installing the core Vulkan SDK suffices. You
don't need to reboot after installing the SDK, but you may need to close and
reopen your current terminal.

After installing the Vulkan SDK, run a Godot binary that was compiled with
`use_volk=yes` SCons option. Specify the `--gpu-validation`
You can also specify `--gpu-abort` which will make Godot quit as soon
as a validation error happens. This can prevent your system from freezing
if a validation error occurs.


## Linux, \*BSD


Install Vulkan validation layers from your distribution's repositories:



**Alpine Linux**



```text
vulkan-validation-layers
```


**Arch Linux**



```text
pacman -S vulkan-validation-layers
```


**Debian/Ubuntu**



```text
apt install vulkan-validationlayers
```


**Fedora**



```text
dnf install vulkan-validation-layers
```


**FreeBSD**



```text
pkg install graphics/vulkan-validation-layers
```


**Gentoo**



```text
emerge -an media-libs/vulkan-layers
```


**Mageia**



```text
urpmi vulkan-validation-layers
```


**OpenBSD**



```text
pkg_add graphics/vulkan-validation-layers
```


**openSUSE**



```text
zypper install vulkan-validationlayers
```


**Solus**



```text
eopkg install -c vulkan-validation-layers
```

You don't need to reboot after installing the validation layers, but you may
need to close and reopen your current terminal.

After installing the package, run Godot with the `--gpu-validation`
`--gpu-abort` which will make Godot quit as soon as a validation error happens.
This can prevent your system from freezing if a validation error occurs.


## iOS


Validation layers are currently **not** supported on iOS.


## Web


Validation layers are **not** supported on the web platform, as there is no support
for Vulkan there.



## Android


After enabling validation layers on Android, a developer can see errors and
warning messages in the `adb logcat` output.


### Enabling validation layers



#### Build validation layers from official sources


To build Android libraries, follow the instructions on
[Khronos' repository ](https://github.com/KhronosGroup/Vulkan-ValidationLayers/blob/master/BUILD.md#building-on-android).
After a successful build, the libraries will be located in `Vulkan-ValidationLayers/build-android/libs`.


#### Copy libraries


Copy libraries from `Vulkan-ValidationLayers/build-android/libs` to
`godot/platform/android/java/app/libs/debug/vulkan_validation_layers`.

Your Godot source directory tree should look like on the example below:


```text
godot
|-- platform
    |-- android
        |-- java
            |-- app
                |-- libs
                    |-- debug
                        |-- vulkan_validation_layers
                            |-- arm64-v8a
                            |-- armeabi-v7a
                            |-- x86
                            |-- x86_64
```

If the subdirectory `libs/debug/vulkan_validation_layers` doesn't exist, create it.


#### Compile and run the Android app


Linked validation layers are automatically loaded and enabled in Android debug builds.
You can use Godot's [doc_one-click_deploy](../../../../tutorials/export/one-click_deploy.md) feature to quickly test your project with the validation layers enabled.

Related: [Development hub](../../../../../Topic%20Hubs/Development.md) · [Library index](../../../../../INDEX.md) · [Command line tutorial](../../../../tutorials/editor/command_line_tutorial.md) · [Compiling for macOS](../../compiling/compiling_for_macos.md) · [One-click deploy](../../../../tutorials/export/one-click_deploy.md)
