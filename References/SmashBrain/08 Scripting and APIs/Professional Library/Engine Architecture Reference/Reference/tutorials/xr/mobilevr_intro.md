---
title: "Godot 4.7 - Mobile VR"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "xr"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/xr/mobilevr_intro.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/xr/mobilevr_intro.rst) · [Unmodified local source](../../../Source%20Files/tutorials/xr/mobilevr_intro.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Mobile VR


Godot has a mobile VR implementation that is meant to be used with phones placed inside of a VR holder.
It is implemented through the [MobileVRInterface](../../classes/class_mobilevrinterface.md).
This is a bare bones implementation that outputs a side by side stereoscopic image.
It supports basic 3DOF tracking on phones that provide gyroscope and accelerometer data.


**Warning:** 


    This implementation is not actively maintained. As it allows maintainers and reviewers the ability
    to test stereoscopic rendering without the need for expensive XR hardware,
    this XR interface is mostly used for diagnostic purposes.



```gdscript
extends Node3D

var xr_interface: XRInterface

func _ready() -> void:
    xr_interface = XRServer.find_interface("Native mobile")
    if xr_interface and xr_interface.initialize():
        print("Mobile VR initialized successfully")

        # Change our main viewport to output to the HMD.
        get_viewport().use_xr = true
    else:
        print("Mobile VR not initialized, please check if your headset is connected")
```


```csharp
using Godot;

public partial class MyNode3D : Node3D
{
    private XRInterface _xrInterface;

    public override void _Ready()
    {
        _xrInterface = XRServer.FindInterface("Native mobile");
        if(_xrInterface != null && _xrInterface.Initialize())
        {
            GD.Print("Mobile VR initialized successfully");

            // Change our main viewport to output to the HMD.
            GetViewport().UseXR = true;
        }
        else
        {
            GD.Print("Mobile VR not initialized, please check if your headset is connected");
        }
    }
}
```

The mobile VR interface has various settings that control the output provided to screen.
The most important two are the `k1` and `k2` constants that affect the amount of barrel distortion
that is applied to counter the lens distortion of the VR phone holder used.
Many have a QR code you can scan that provides this information.

It is also important to provide the correct dimensions of the device and the phone's display, these metrics are stored in centimeters.

Related: [Xr hub](../../../Topic%20Hubs/Xr.md) · [Library index](../../../INDEX.md) · [MobileVRInterface](../../classes/class_mobilevrinterface.md)
