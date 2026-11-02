---
title: "Configuring Peripherals"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/configuration/hardware.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/hardware.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/hardware.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Configuring Peripherals

Section anchor. ^rst-30f9d561ac0f111b

## Displays

Section anchor. ^rst-b46b128324082884

A full HD display (1920x1080) or higher is recommended. Multi-monitor setups are supported, and workspaces can be
configured to span multiple monitors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_configuration_hardware_multi-monitor.jpg).
Example of Blender's multi-monitor support.

## Input Devices

Section anchor. ^rst-2047f2246da00f87

Blender supports various types of input devices:

- Keyboard (recommended: keyboard with numeric keypad, English layout works best)
- Mouse (recommended: three button mouse with scroll wheel)
- Graphic Tablet
- Touchpad
- NDOF Device (also known as *3D Mouse*)

**Note**
If you don't have a middle mouse button or numeric keypad, you can emulate these in the
[Input Preferences](../../editors/preferences/input.md). However, be aware that these emulations may cause the loss
of some shortcut keys. Where possible, it is suggested to use the recommended hardware.

### Mouse

Section anchor. ^rst-341e87bf42ef5737

A number of Blender interactions utilize the middle button (clicking the scroll wheel), or the use of the scroll
wheel. This is why the recommendation for a mouse is a two-button mouse with an added scroll wheel that acts as a
middle button (effectively a 3-button mouse). This will allow for the most efficient workflow within all of Blender's
modules.

#### Mouse Button Emulation

Section anchor. ^rst-e3f18e711df37420

If you do not have a 3 button mouse, you will need to emulate it by checking the option in the
[Preferences](../../editors/preferences/input.md).

The following table shows the combinations used:

**Table — structured rows**
Table option: :stub-columns: 1
**Row 1**
**Column 1:**
3-button Mouse
**Column 2:**
**LMB**
**Column 3:**
**MMB**
**Column 4:**
**RMB**
**Row 2**
**Column 1:**
2-button Mouse
**Column 2:**
**LMB**
**Column 3:**
**Alt-LMB**
**Column 4:**
**RMB**

### Keyboard

Section anchor. ^rst-af45890c4b3fb495

A number of Blender interactions utilize the keyboard's number pad (or numpad).  This is the set of 10 numeric keys
plus mathematical functions that appears on the right side of a
[traditional 104-key full-sized keyboard ](https://en.wikipedia.org/wiki/Keyboard_layout#/media/File:Qwerty.svg).
This will allow for the most efficient workflow within all of Blender's modules.

#### Numpad Emulation

Section anchor. ^rst-855319ce79902463

If you do not have a number pad on the side of your keyboard, you may want to emulate one. You can then use the number
row at the top of the keyboard instead, but will no longer have access to these keys' original functions (such as
switching between vertex/edge/face selection in Edit Mode).

**See also**
Read more about *Numpad Emulation* in the [Preferences](../../editors/preferences/input.md).

#### Non-English Keyboards

Section anchor. ^rst-6e053cab5ea1d2f2

If you use a keyboard with a non-English layout, you may still benefit from switching to the UK or US layout while
working with Blender.

**Note**
You can also change the keymap from the [Preferences](../../editors/preferences/input.md). However, this manual
assumes you are using the default keymap.

Reference anchor: `hardware-touch`. ^rst-05a7a296ecfe3dca

### Touch Screens

Section anchor. ^rst-0616550e3ccb2ddb

Blender has several settings that can be enabled to improve the experience on touch-enabled devices.
These options make it easier to manage areas, menus, and interactions without relying on precise
mouse input.

- Enable [Show Handles](../../editors/preferences/interface.md#^rst-5681bdefb7d060a4)
to simplify resizing and rearranging [Areas](../../interface/window_system/areas.md).
- Increase the [Border Width](../../editors/preferences/interface.md#^rst-62bf920ee9d3d238)
to make area edges easier to select with a finger.

Reference anchor: `hardware-tablet`. ^rst-a2c3c080c225cce7

### Graphic Tablet

Section anchor. ^rst-88f17073c4bb531c

Graphics tablets can be used to provide a more traditional method of controlling the mouse cursor using a pen. This
can help provide a more familiar experience for artists who are used to painting and drawing with similar tools, as
well as provide additional controls such as pressure sensitivity.

**Note**
If you are using a graphic tablet instead of a mouse and pressure sensitivity does not work properly, try to place
the mouse pointer in the Blender window and then disconnect/reconnect your graphic tablet. This might help.

Reference anchor: `hardware-ndof`. ^rst-48230af4a5ebd4a6

### Touchpad

Section anchor. ^rst-9b7fd9ece31d4ad3

Touchpad controls are available on Windows, macOS and Linux with Wayland. If you are working from a laptop without a
mouse, you can emulate controls using multi-touch gestures with the trackpad from
[Preferences](../../editors/preferences/input.md).

**Table: Supported multi-touch gestures — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Gesture
**Column 2:**
Effect
**Row 2**
**Column 1:**
Pan
**Column 2:**
Hold the **Shift** key while dragging two fingers on the pad.
**Row 3**
**Column 1:**
Zoom
**Column 2:**
Hold the **Ctrl** or **OSKey** key while dragging two fingers on the pad.
**Row 4**
**Column 1:**
Orbit
**Column 2:**
Drag two fingers on the pad.
**Row 5**
**Column 1:**
Emulate right-click
**Column 2:**
Tap two fingers on the pad.

### NDOF (3D Mouse)

Section anchor. ^rst-a3d07860a7a94833

3D mice or NDOF (N-Degrees of Freedom) devices are hardware that you can use to navigate a scene in Blender.
Currently only devices made by 3Dconnexion, such as the SpaceMouse™, are supported. These devices allow you to explore
a scene, and make [Fly/Walk Navigation](../../editors/3dview/navigate/walk_fly.md#^rst-dfb50a324a3d29c3) easier to control. The NDOF device can be configured in
the [Preferences](../../editors/preferences/input.md#^rst-bc633d1bbf4bc49d). These settings can also be accessed directly from the
viewport using the **NDOFMenu** button on the NDOF device.

**See also**
See [Input Preference](../../editors/preferences/input.md) for more information on configuring peripherals.

Reference anchor: `hardware-head-mounted-displays`. ^rst-b61d74720e76b705

## Head-Mounted Displays (Virtual Reality)

Section anchor. ^rst-cdfd5a0a500217c6

HMDs (Head-Mounted Displays) make it possible to place users in an interactive, virtual environment. Attached
to the head, they track head movements to project a seemingly surrounding world onto small screens in front of the
user's eyes. If the system works well, they experience the virtual environment as if they were really inside of it.

### Supported Platforms

Section anchor. ^rst-867ea255cb226627

Virtual reality support in Blender is implemented through the multi-platform OpenXR standard. This standard is new and
therefore support for it is still limited.

**Table: OpenXR compatible platforms. — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Platform
**Column 2:**
Operating System
**Column 3:**
Notes
**Row 2**
**Column 1:**
[HTC Vive Cosmos](hardware.md#^rst-9267dc7739cb6046)
**Column 2:**
Windows
**Column 3:**
[Developer Preview ](https://forum.htc.com/topic/9046-vive-openxr-support-for-vive-cosmos/)
**Row 3**
**Column 1:**
[HTC Vive Focus 3](hardware.md#^rst-03565e1c54caf2b0)
**Column 2:**
Windows
**Column 3:**
[Developer Preview ](https://forum.htc.com/topic/9876-focus-3-openxr-support-status/page/3/)
**Row 4**
**Column 1:**
[Monado](hardware.md#^rst-cac84ab6741293a0)
**Column 2:**
GNU/Linux
**Column 3:**
*Not* recommended for general use yet.
**Row 5**
**Column 1:**
[Meta (formerly Oculus)](hardware.md#^rst-861d78a9e73ee551) (Rift and Quest)
**Column 2:**
Windows
**Column 3:**
Requires Oculus v31 Software Update. Oculus Link required for Quest.
**Row 6**
**Column 1:**
[SteamVR](hardware.md#^rst-e3672618d68cb2b1)
**Column 2:**
Windows, GNU/Linux
**Column 3:**
Requires SteamVR 1.16 or greater.
**Row 7**
**Column 1:**
[Varjo](hardware.md#^rst-ac5d45c2bbb58af8)
**Column 2:**
Windows
**Column 3:**
--
**Row 8**
**Column 1:**
[Windows Mixed Reality](hardware.md#^rst-1c18e5e6502da678)
**Column 2:**
Windows
**Column 3:**
Requires Windows 10 May 2019 Update (1903).

### Getting Started

Section anchor. ^rst-e3e251a3374429e0

The following subsections describe how an HMD can be set up for usage with the [supported platforms](hardware.md#^rst-867ea255cb226627). If this is not
done, Blender will report an error when trying to start a virtual reality session.

#### HTC Vive Cosmos

Section anchor. ^rst-9267dc7739cb6046

The dedicated platform for the [HTC Vive Cosmos ](https://www.vive.com/sea/product/#vive%20cosmos) is currently
targeted at developers and may lack features found in other platforms.

- Follow the steps from the
[Vive Developer Forums ](https://forum.htc.com/topic/9046-vive-openxr-support-for-vive-cosmos/).
- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

#### HTC Vive Focus 3

Section anchor. ^rst-03565e1c54caf2b0

The dedicated platform for the [HTC Vive Focus 3 ](https://www.vive.com/eu/product/vive-focus3/overview/) is
currently targeted at developers and may lack features found in other platforms.

- Follow the steps from the
[Vive Developer Forums ](https://forum.htc.com/topic/9876-focus-3-openxr-support-status/page/3/).
- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

#### Monado

Section anchor. ^rst-cac84ab6741293a0

[Monado ](https://monado.dev/) is a [free and open source](../about/license.md) XR platform for
Linux. It is not yet ready for production usage and should only be used for testing purposes.

- Packages are available for the following distributions:

- Ubuntu ([Eoan, Focal ](https://launchpad.net/~monado-xr/+archive/ubuntu/monado))
- Debian ([bullseye ](https://packages.debian.org/bullseye/libopenxr1-monado),
[sid ](https://packages.debian.org/sid/libopenxr1-monado))

For other systems, it has to be compiled from source, which in this case is not recommended for people with little
experience in compiling software. Follow the
[Getting Started Guides ](https://gitlab.freedesktop.org/monado/monado/-/blob/main/README.md) from Monado to do so
nevertheless.
- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

#### Meta (formerly Oculus)

Section anchor. ^rst-861d78a9e73ee551

[Meta (formerly Oculus) ](https://www.meta.com/quest/) provides full support for OpenXR as of the Oculus v31
Software Update.

- Download and install the [Oculus Rift/Oculus Link software ](https://www.meta.com/quest/setup/).
- Set Oculus as the active OpenXR runtime via the *General* tab in the Oculus App Settings.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_configuration_hardware_xr_runtime_oculus.jpg).
> Figure option: :scale: 50 %
- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

**Passthrough Support**
:class: note
Currently, passthrough support over OpenXR is disabled by default in the Quest Link app, and must be manually
enabled in its settings to use this feature.

The performance of the passthrough render varies with the quality of the connection between the headset and the
computer. For better results, connecting the headset directly through USB to the PC, or at least connecting the
computer to the local network over Ethernet, is recommended.

#### SteamVR

Section anchor. ^rst-e3672618d68cb2b1

[SteamVR ](https://www.steamvr.com/en/) provides full support for OpenXR as of SteamVR 1.16.

- Set SteamVR as the active OpenXR runtime via the *Developer* tab in the SteamVR Settings.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_configuration_hardware_xr_runtime_steamvr.jpg).
> Figure option: :scale: 50 %
- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

**Note**
The SteamVR runtime can also be used for HTC Vive Cosmos, Oculus, and Windows Mixed Reality HMDs.

#### Varjo

Section anchor. ^rst-ac5d45c2bbb58af8

[Varjo ](https://varjo.com/) includes full OpenXR support with its required Varjo Base software.

- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

#### Windows Mixed Reality

Section anchor. ^rst-1c18e5e6502da678

[Windows Mixed Reality ](https://www.microsoft.com/windows/windows-mixed-reality) provides full support for OpenXR.
To check if a PC meets the requirements to run the software, Microsoft offers the
[Windows Mixed Reality PC Check ](https://www.microsoft.com/en-us/p/windows-mixed-reality-pc-check/9nzvl19n7cnc)
application.

- Make sure the Windows 10 May 2019 Update (1903) is installed.
- If the system meets all requirements, the Mixed Reality Portal should already be installed. It is also available in
the [Microsoft Store ](https://apps.microsoft.com/detail/9ng1h8b3zc7m).
- Launch the Mixed Reality Portal. Click the menu button `...` in the lower left corner. In the menu it opens,
select the *Set up OpenXR*.
- Enable the [VR Scene Inspection add-on](../../addons/vr_scene_inspection.md) in Blender.

**Note**
To switch to Windows Mixed Reality from another OpenXR runtime (e.g. SteamVR), download the OpenXR Developer Tools
from the [Microsoft Store ](https://www.microsoft.com/en-us/p/openxr-developer-tools-for-windows-mixed-reality/9n5cvvl23qbt) and set
Windows Mixed Reality as the active runtime.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_configuration_hardware_xr_runtime_wmr.jpg).
> Figure option: :scale: 50 %

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/hardware.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/configuration/hardware.html)
