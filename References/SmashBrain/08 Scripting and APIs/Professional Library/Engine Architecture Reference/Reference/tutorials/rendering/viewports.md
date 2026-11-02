---
title: "Godot 4.7 - Using Viewports"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/rendering/viewports.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/viewports.rst) · [Unmodified local source](../../../Source%20Files/tutorials/rendering/viewports.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using Viewports



## Introduction


Think of a [Viewport](../../classes/class_viewport.md) as a screen onto which the game is projected. In order
to see the game, we need to have a surface on which to draw it. That surface is
the Root Viewport.


[Source image: subviewportnode.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/subviewportnode.webp)


are multiple surfaces to draw on. When we are drawing to a SubViewport, we call it a render target. We can access the contents
of a render target by accessing its corresponding [texture](../../classes/class_viewport.md).
By using a SubViewport as render target, we can either render multiple scenes simultaneously or we can render to
a [ViewportTexture](../../classes/class_viewporttexture.md) which is applied to an object in the scene, for example a dynamic
skybox.


- Rendering 3D objects within a 2D game
- Rendering 2D elements in a 3D game
- Rendering dynamic textures
- Generating procedural textures at runtime
- Rendering multiple cameras in the same scene

What all these use cases have in common is that you are given the ability to
draw objects to a texture as if it were another screen and can then choose
what to do with the resulting texture.

Another kind of Viewports in Godot are [Windows](../../classes/class_window.md). They allow their content to be projected onto a window. While the Root Viewport is a Window, they are less
flexible. If you want to use the texture of a Viewport, you'll be working with [SubViewports](../../classes/class_subviewport.md) most of the time.


## Input


scaled input events to their children nodes. By default [SubViewports](../../classes/class_subviewport.md) don't
automatically receive input, unless they receive it from their direct
disabled with the [Disable Input](../../classes/class_viewport.md) property.


[Source image: input.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/input.webp)


For more information on how Godot handles input, please read the [Input Event Tutorial](../inputs/inputevent.md).


## Listener


Godot supports 3D sound (in both 2D and 3D nodes). More on this can be
found in the [Audio Streams Tutorial](../audio/audio_streams.md). For this type of sound to be
audible, the [Viewport](../../classes/class_viewport.md) needs to be enabled as a listener (for 2D or 3D).
If you are using a [SubViewport](../../classes/class_subviewport.md) to display your [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html) or


## Cameras (2D & 3D)


When using a [Camera3D](../../classes/class_camera3d.md) or
closest parent [Viewport](../../classes/class_viewport.md) (going towards the root). For example, in the
following hierarchy:


[Source image: cameras.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/cameras.webp)


`CameraA` will display on the Root [Viewport](../../classes/class_viewport.md) and it will draw `MeshA`. `CameraB`
will be captured by the [SubViewport](../../classes/class_subviewport.md) along with `MeshB`. Even though `MeshB` is in the scene
hierarchy, it will still not be drawn to the Root Viewport. Similarly, `MeshA` will not
be visible from the SubViewport because SubViewports only
capture nodes below them in the hierarchy.

There can only be one active camera per [Viewport](../../classes/class_viewport.md), so if there is more
than one, make sure that the desired one has the [current](../../classes/class_camera3d.md) property set,
or make it the current camera by calling:


```gdscript
camera.make_current()
```


```csharp
camera.MakeCurrent();
```

By default, cameras will render all objects in their world. In 3D, cameras can use their
property to restrict which objects are rendered.


## Scale & stretching


in pixels. For SubViewports which are children of [SubViewportContainers](../../classes/class_subviewportcontainer.md),
these values are overridden, but for all others, this sets their resolution.

It is also possible to scale the 2D content and make the [SubViewport](../../classes/class_subviewport.md) resolution
different from the one specified in size, by calling:


```gdscript
sub_viewport.set_size_2d_override(Vector2i(width, height)) # Custom size for 2D.
sub_viewport.set_size_2d_override_stretch(true) # Enable stretch for custom size.
```


```csharp
subViewport.Size2DOverride = new Vector2I(width, height); // Custom size for 2D.
subViewport.Size2DOverrideStretch = true; // Enable stretch for custom size.
```

For information on scaling and stretching with the Root Viewport visit the [Multiple Resolutions Tutorial](multiple_resolutions.md)


## Worlds


For 3D, a [Viewport](../../classes/class_viewport.md) will contain a [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html). This
is basically the universe that links physics and rendering together.
Node3D-based nodes will register using the World3D of the closest Viewport.
By default, newly created Viewports do not contain a World3D but
use the same as their parent Viewport. The Root Viewport always contains a
World3D, which is the one objects are rendered to by default.

A [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html) can
be set in a [Viewport](../../classes/class_viewport.md) using the [World 3D](../../classes/class_viewport.md) property, that will separate
all children nodes of this [Viewport](../../classes/class_viewport.md) and will prevent them from interacting with the parent
Viewport's World3D. This is especially useful in scenarios where, for
example, you might want to show a separate character in 3D imposed over
the game (like in StarCraft).

As a helper for situations where you want to create [Viewports](../../classes/class_viewport.md) that
display single objects and don't want to create a [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html), Viewport has
the option to use its [Own World3D](../../classes/class_viewport.md). This is useful when you want to
instance 3D characters or objects in [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html).

For 2D, each [Viewport](../../classes/class_viewport.md) always contains its own [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html).
This suffices in most cases, but in case sharing them may be desired, it
is possible to do so by setting [world_2d](../../classes/class_viewport.md) on the Viewport through code.

For an example of how this works, see the demo projects [3D in 2D](https://github.com/godotengine/godot-demo-projects/tree/master/viewport/3d_in_2d) and [2D in 3D](https://github.com/godotengine/godot-demo-projects/tree/master/viewport/2d_in_3d) respectively.


## Capture


It is possible to query a capture of the [Viewport](../../classes/class_viewport.md) contents. For the Root
Viewport, this is effectively a screen capture. This is done with the
following code:


```gdscript
# Retrieve the captured Image using get_image().
var img = get_viewport().get_texture().get_image()
# Convert Image to ImageTexture.
var tex = ImageTexture.create_from_image(img)
# Set sprite texture.
sprite.texture = tex
```


```csharp
// Retrieve the captured Image using get_image().
var img = GetViewport().GetTexture().GetImage();
// Convert Image to ImageTexture.
var tex = ImageTexture.CreateFromImage(img);
// Set sprite texture.
sprite.Texture = tex;
```

But if you use this in `_ready()` or from the first frame of the [Viewport's](../../classes/class_viewport.md) initialization,
you will get an empty texture because there is nothing to get as texture. You can deal with
it using (for example):


```gdscript
# Wait until the frame has finished before getting the texture.
await RenderingServer.frame_post_draw
# You can get the image after this.
```


```csharp
// Wait until the frame has finished before getting the texture.
await ToSignal(RenderingServer.Singleton, RenderingServer.SignalName.FramePostDraw);
// You can get the image after this.
```


## Viewport Container


If the [SubViewport](../../classes/class_subviewport.md) is a child of a [SubViewportContainer](../../classes/class_subviewportcontainer.md), it will become active and display anything it has inside. The layout looks like this:


[Source image: container.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/container.webp)


The [SubViewport](../../classes/class_subviewport.md) will cover the area of its parent [SubViewportContainer](../../classes/class_subviewportcontainer.md) completely
if [Stretch](../../classes/class_subviewportcontainer.md) is set to `true` in the SubViewportContainer.


**Note:** 


    The size of the [SubViewportContainer](../../classes/class_subviewportcontainer.md) cannot be smaller than the size of the [SubViewport](../../classes/class_subviewport.md).


## Rendering


Due to the fact that the [Viewport](../../classes/class_viewport.md) is an entryway into another rendering surface, it exposes a few
rendering properties that can be different from the project settings. You can
choose to use a different level of [MSAA](../../classes/class_viewport.md) for each Viewport. The default behavior is `Disabled`.

If you know that the [Viewport](../../classes/class_viewport.md) is only going to be used for 2D, you can [Disable 3D](../../classes/class_viewport.md). Godot will then
restrict how the Viewport is drawn.
Disabling 3D is slightly faster and uses less memory compared to enabled 3D. It's a good idea to disable 3D if your viewport doesn't render anything in 3D.


**Note:** 


    If you need to render 3D shadows in the viewport, make sure to set the viewport's [positional_shadow_atlas_size](../../classes/class_viewport.md) property to a value higher than `0`.
    Otherwise, shadows won't be rendered. By default, the equivalent project setting is set to `4096` on desktop platforms and `2048` on mobile platforms.

Godot also provides a way of customizing how everything is drawn inside [Viewports](../../classes/class_viewport.md) using [Debug Draw](../../classes/class_viewport.md).
Debug Draw allows you to specify a mode which determines how the Viewport will display things drawn
inside it. Debug Draw is `Disabled` by default. Some other options are `Unshaded`, `Overdraw`, and `Wireframe`. For a full list, refer to the [Viewport Documentation](../../classes/class_viewport.md).

-  **Debug Draw = Disabled** (default): The scene is drawn normally.


[Source image: default_scene.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/default_scene.webp)


-  **Debug Draw = Unshaded**: Unshaded draws the scene without using lighting information so all the objects appear flatly colored in their albedo color.


[Source image: unshaded.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/unshaded.webp)


-  **Debug Draw = Overdraw**: Overdraw draws the meshes semi-transparent with an additive blend so you can see how the meshes overlap.


[Source image: overdraw.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/overdraw.webp)


-  **Debug Draw = Wireframe**: Wireframe draws the scene using only the edges of triangles in the meshes.


[Source image: wireframe.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/wireframe.webp)



**Note:** 


    Debug Draw modes are currently **not** supported when using the
    Compatibility rendering method. They will appear as regular draw modes.


## Render target


When rendering to a [SubViewport](../../classes/class_subviewport.md), whatever is inside will not be
visible in the scene editor. To display the contents, you have to draw the SubViewport's [ViewportTexture](../../classes/class_viewporttexture.md) somewhere.
This can be requested via code using (for example):


```gdscript
# This gives us the ViewportTexture.
var tex = viewport.get_texture()
sprite.texture = tex
```


```csharp
// This gives us the ViewportTexture.
var tex = viewport.GetTexture();
sprite.Texture = tex;
```

Or it can be assigned in the editor by selecting "New ViewportTexture"


[Source image: texturemenu.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/texturemenu.webp)


and then selecting the [Viewport](../../classes/class_viewport.md) you want to use.


[Source image: texturepath.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/rendering/img/texturepath.webp)


Every frame, the [Viewport's](../../classes/class_viewport.md) texture is cleared away with the default clear color (or a transparent
color if [Transparent BG](../../classes/class_viewport.md) is set to `true`). This can be changed by setting [Clear Mode](../../classes/class_subviewport.md) to `Never` or `Next Frame`.
As the name implies, Never means the texture will never be cleared, while next frame will
clear the texture on the next frame and then set itself to Never.

By default, re-rendering of the [SubViewport](../../classes/class_subviewport.md) happens when
its [ViewportTexture](../../classes/class_viewporttexture.md) has been drawn in a frame. If visible, it will be
rendered, otherwise, it will not. This behavior can be changed by setting [Update Mode](../../classes/class_subviewport.md) to `Never`, `Once`, `Always`, or `When Parent Visible`.
Never and Always will never or always re-render respectively. Once will re-render the next frame and change to Never afterwards. This can be used to manually update the Viewport.
This flexibility allows users to render an image once and then use the texture without incurring the cost of rendering every frame.


**Note:** 


    Make sure to check the Viewport demos. They are available in the
    viewport folder of the demos archive, or at
    https://github.com/godotengine/godot-demo-projects/tree/master/viewport.

Related: [Rendering hub](../../../Topic%20Hubs/Rendering.md) · [Library index](../../../INDEX.md) · [Viewport](../../classes/class_viewport.md) · [SubViewport](../../classes/class_subviewport.md) · [ViewportTexture](../../classes/class_viewporttexture.md) · [Window](../../classes/class_window.md) · [SubViewportContainer](../../classes/class_subviewportcontainer.md) · [Using InputEvent](../inputs/inputevent.md) · [Audio streams](../audio/audio_streams.md) · [Camera3D](../../classes/class_camera3d.md) · [Camera2D](../../classes/class_camera2d.md) · [VisualInstance3D](../../classes/class_visualinstance3d.md) · [Multiple resolutions](multiple_resolutions.md)
