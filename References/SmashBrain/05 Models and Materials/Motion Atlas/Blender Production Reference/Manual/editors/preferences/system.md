---
title: "System"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/system.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/system.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/system.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.PreferencesSystem`. ^rst-b6547981fc5af352

# System

Section anchor. ^rst-8fee48eb9a14fba5

The *System* section allows you to set graphics card options, memory limits & sound settings.

If your hardware does not support some of the options described on this page,
then they will either not be displayed or be corrected on startup.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_system.webp).
Preferences System section.

Reference anchor: `editors_preferences_cycles`. ^rst-a4c158734a712df0

## Cycles Render Devices

Section anchor. ^rst-e26ed20c2e5909d8

Changes the [Computing Device](../../render/cycles/render_settings/index.md#^rst-05e3cf2553c7e607)
the [Cycles](../../render/cycles/index.md) render engine uses to render images.
Cycles can use either the CPU or certain GPUs to render images,
for more information see the [GPU Rendering](../../render/cycles/gpu_rendering.md) page.

**:None:**
When set to *None* or when the only option is *None*:
the CPU will be used as the computing device for Cycles.
**:CUDA:**
If the system has a compatible NVIDIA CUDA device, it will be available as an option for rendering with Cycles.
**:OptiX:**
If the system has a compatible NVIDIA OptiX device, it will be available as an option for rendering with Cycles.
**:HIP:**
If the system has a compatible AMD HIP device, it will be available as an option for rendering with Cycles.
**:oneAPI:**
If the system has a compatible Intel oneAPI device, it will be available as an option for rendering with Cycles.
**:Metal:**
If the system has a compatible Apple Metal device, it will be available as an option for rendering with Cycles.

Reference anchor: `prefs-system-cycles-distributive-memory`. ^rst-06d5df30de0d1fe6

**Distribute Memory Across Devices**
Allocates resources across multiple GPUs rather than duplicating data,
effectively freeing up space for larger scenes. Note that in order for this option to be available,
the GPUs must be connected together with a high bandwidth communication protocol.

Currently only NVLink on NVIDIA GPUs is supported.

**Embree on GPU**
Enables the use of hardware ray tracing on Intel GPUs, providing better overall performance.

Only supported with oneAPI rendering devices.

**HIP RT**
Speeds up rendering by enabling AMD hardware ray tracing on RDNA2 and above.

This feature is only available when using a *HIP* render device.

**MetalRT**
MetalRT for ray tracing uses less memory for scenes which use curves extensively,
and can give better performance in specific cases.

- :Off: Disable MetalRT (uses BVH2 layout for intersection queries).
- :On: Enable MetalRT for intersection queries.
- :Auto: Automatically pick the fastest intersection method.

Reference anchor: `editors_preferences_display_graphics`. ^rst-86e625f332c30c8f

## Display Graphics

Section anchor. ^rst-4be59b03dba47023

Settings that control how Blender draws its user interface and other display graphics.
These options can influence performance and compatibility.

Reference anchor: `bpy.types.PreferencesSystem.gpu_backend`. ^rst-0b7270697427a05a

**Backend**
Selects the graphics API used for drawing the interface and rendering display content.

Changing the backend requires restarting Blender for the change to take effect.

**:OpenGL:**
Uses the OpenGL backend.
This is the traditional backend, compatible with a wide range of systems.
**:Vulkan:**
Uses the Vulkan backend. Vulkan may offer improved performance and better support for modern GPU features,
but compatibility may vary depending on the system and drivers.

Reference anchor: `bpy.types.PreferencesSystem.gpu_preferred_device`. ^rst-0d54abf98f958790

**Device **Vulkan****
Specifies which GPU device to use for display drawing operations.

This setting is useful for systems with multiple GPUs (e.g., integrated + discrete)
where you want to force Blender to use a specific GPU for UI rendering.

Changing the backend requires restarting Blender for the change to take effect.

**:Auto:**
Automatically selects the most appropriate GPU based on system configuration and driver support.

## Operating System Settings

Section anchor. ^rst-5782ba018e3f1087

Make this installation your default Blender (MS-Windows & Linux only).

On Linux, if Blender is installed from a package manager such as Snap,
file association is handled by the package manager.

Reference anchor: `bpy.ops.preferences.associate_blend`. ^rst-692a34642470177a

**Register**
Make the currently in use Blender installation the default
for generating thumbnails and the default for opening blend-files.

Reference anchor: `bpy.ops.preferences.unassociate_blend`. ^rst-0b7c53a162d43a55

**Unregister**
Remove file association & thumbnailer.

Reference anchor: `bpy.types.PreferencesSystem.register_all_users`. ^rst-7963732822bc01c1

**For All Users**
Register Blender for all users, requires escalated privileges.

**Linux Registration**
:class: note
Files are setup files under: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/system.rst) for all users, otherwise `~/.local` is used.

- A desktop file & icon is installed so the application is available in launchers.
- A file association for `*.blend` is setup.
- The thumbnailer is installed so blend-file thumbnails will be shown in file managers (**For All Users** only).

## Network

Section anchor. ^rst-aa8c8995d68e0649

Reference anchor: `bpy.types.PreferencesSystem.use_online_access`. ^rst-e177e3b50a093412

**Allow Online Access**
Allow Blender to access the internet.

Add-ons that follow this setting will only connect to the internet if enabled.
However, Blender cannot prevent third-party add-ons from violating this rule.

Reference anchor: `bpy.types.PreferencesSystem.network_timeout`. ^rst-c6995b77fe20856a

**Time Out**
The time (in seconds) that online operations may wait before timing out.

Use the system's default when zero.

Reference anchor: `bpy.types.PreferencesSystem.network_connection_limit`. ^rst-9547ccf4018c29be

**Connection Limit**
The maximum number of simultaneous connections an online operation may make.

Do not limit the number of connections when zero.

Reference anchor: `prefs-system-memory-and-limits`. ^rst-a82c543d377c4ece

## Memory & Limits

Section anchor. ^rst-3fa6255583231fef

Reference anchor: `bpy.types.PreferencesEdit.undo_steps`. ^rst-208a0ffd40cc895a

**Undo Steps**
Number of Undo steps available.

Reference anchor: `bpy.types.PreferencesEdit.undo_memory_limit`. ^rst-de4ec782b209b7b9

**Undo Memory Limit**
Maximum memory usage in Mb (0 is unlimited).

Reference anchor: `bpy.types.PreferencesEdit.use_global_undo`. ^rst-373684f833fbbc06

**Global Undo**
This enables Blender to save actions done when you are **not** in *Edit Mode*.
For example, duplicating objects, changing panel settings or switching between modes.

**Warning**
While disabling this option does save memory,
it stops the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel from functioning,
also preventing tool options from being changed in some cases.
For typical usage, it's best to keep this enabled.

**See also**
[Read more about Undo and Redo options](../../interface/undo_redo.md).
Reference anchor: `bpy.types.PreferencesSystem.scrollback`. ^rst-c597f28781b36dac

**Console Scroll-back Lines**
The number of lines, buffered in memory of the console window.
Useful for debugging purposes and command-line rendering.

Reference anchor: `bpy.types.PreferencesSystem.texture_time_out`. ^rst-0c706eb3023f6e88

**Texture Time Out**
Time since last access of a GL texture in seconds, after which it is freed.
Set this to 0 to keep textures allocated.

Reference anchor: `bpy.types.PreferencesSystem.texture_collection_rate`. ^rst-4bdb2a3e7ff9ac45

**Garbage Collection Rate**
Number of seconds between each run of the GL texture garbage collector.

Reference anchor: `bpy.types.PreferencesSystem.vbo_time_out`. ^rst-fb7d1e207476be66

**VBO Time Out**
Time since last access of a GL vertex buffer object (VBO) in seconds after which it is freed
(set to 0 to keep VBO allocated).

Reference anchor: `bpy.types.PreferencesSystem.vbo_collection_rate`. ^rst-788fed1593ab0035

**Garbage Collection Rate**
Number of seconds between each run of the GL vertex buffer object garbage collector.

Reference anchor: `bpy.types.PreferencesSystem.shader_compilation_method`. ^rst-c8c78aa6ed5c9fc2

**Shader Compilation Method**
Defines the method used for compiling GPU shaders in parallel.

  - This option is not available on macOS and requires using OpenGL backend.
  - Changing this setting requires restarting Blender to take effect.

**:Thread:**
Uses multiple threads within a single process to compile shaders concurrently.
This method is more memory-efficient but may be slower on some systems.
**:Subprocess:**
Uses multiple separate subprocesses to compile shaders in parallel.
This can be faster, especially on systems with high core counts, but consumes significantly more RAM.

Reference anchor: `bpy.types.PreferencesSystem.gpu_shader_workers`. ^rst-48657fe55e5733e3

**Threads / Subprocesses**
The number of shader compilation threads or subprocesses to use.
The maximum value is limited by the number of logical CPU cores on the system.

Increasing the number can reduce shader compilation time at the cost of higher memory usage.
A value of 0 lets Blender automatically choose a suitable number based on the system configuration.

  - This option is not available on macOS and requires using OpenGL backend.
  - Changing this setting requires restarting Blender to take effect.

Reference anchor: `bpy.types.PreferencesSystem.nodes_stack_limit`. ^rst-a6b3ac1dc97098e3

**Geometry Nodes Stack Limit**
Approximate maximum size of the call stack used by node group evaluation.
For example, this corresponds to the number of allowed nested node groups.
Setting this too high can result in crashes caused by running out of stack memory.

Reference anchor: `prefs-system-video-sequencer`. ^rst-903db2378f79ab90

## Video Sequencer

Section anchor. ^rst-1030c2fb693b98a3

Reference anchor: `bpy.types.PreferencesSystem.memory_cache_limit`. ^rst-e039d7054e028a31

**Memory Cache Limit**
Upper limit of the Video Sequencer and Movie Clip Editor memory cache (in megabytes).
For an optimal Clip editor and Sequencer performance, high values are recommended.

Reference anchor: `bpy.types.PreferencesSystem.sequencer_proxy_setup`. ^rst-31ff28ce041b49b2

**Proxy Setup**
When and how [Proxies](../video_sequencer/sequencer/sidebar/proxy.md) are created.

- :Automatic: Build proxies for added movie and image strips in each preview size.
- :Manual: Set up proxies manually.

**See also**
[Sequencer Cache Properties](../video_sequencer/sequencer/sidebar/cache.md)
Reference anchor: `prefs-system-sound`. ^rst-b4d389f1f8e158ad

## Sound

Section anchor. ^rst-8f3e06c02ef8675d

This panel contains the sound settings for live playback
within Blender and are only available with a device other than *None*.
To control these settings for exporting sound
see the [Encoding Panel](../../render/output/properties/output.md#^rst-9e39b998b361672a)
and [Audio Panel](../../scene_layout/scene/properties.md#^rst-e903b13d9b6176d2).

Reference anchor: `bpy.types.PreferencesSystem.audio_device`. ^rst-8e9cb23be5b0e30c

**Audio Device**
Sets the audio engine to use to process and output audio.

**:None:**
No audio playback support (audio strips can still be loaded and rendered normally).
**:CoreAudio:**
On macOS, CoreAudio is the native audio API.
This is the default setting for macOS users and should be preferred.
**:PulseAudio:**
PulseAudio is the most commonly used sound server on modern Linux distributions.
If PulseAudio is available, this should be the preferred setting on Linux.
**:WASAPI:**
On Windows, WASAPI is the native audio API introduced with Windows Vista.
This is the default setting for Windows users and should be preferred.
**:Jack:**
High quality professional audio engine that needs a properly configured server running on your system.
Supports accurate synchronization with other professional audio applications using Jack.
**:OpenAL:**
Available on all platforms in case the native engines do not work.
The played back 3D audio might sound different than when rendered.
**:SDL:**
Uses Simple Direct Media Layer API from [libsdl.org ](https://www.libsdl.org)
which supports all platforms. Might be of lower quality and thus should only be used as backup.

Reference anchor: `bpy.types.PreferencesSystem.audio_channels`. ^rst-9c99fe51f85cca04

**Channels**
The number of audio source "locations" to output.

- :Mono: Output a single audio channel.
- :Stereo: Output two audio channels; typically a left and right channel.
:4 Channels: Output a four audio channels.
:5.1 Surround:  Output a five audio channels with one LFE (low-frequency effects) channel.
:7.1 Surround: Output a seven audio channels with one LFE (low-frequency effects) channel.

Reference anchor: `bpy.types.PreferencesSystem.audio_mixing_buffer`. ^rst-88182d8193e3925b

**Mixing Buffer**
Sets the number of samples used by the audio mixing buffer.
Higher buffer sizes can cause latency issues,
but if you hear clicks or other problems, try to increase the size.

Reference anchor: `bpy.types.PreferencesSystem.audio_sample_rate`. ^rst-4084e61b2dd8feea

**Sample Rate**
Sets the audio [sampling rate ](https://en.wikipedia.org/wiki/Sampling_%28signal_processing%29#Sampling_rate).

Reference anchor: `bpy.types.PreferencesSystem.audio_sample_format`. ^rst-e541c0b95fe744c4

**Sample Format**
Sets the audio sample format.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/system.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/system.html)
