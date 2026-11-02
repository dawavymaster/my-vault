---
title: "Godot 4.7 - XR full screen effects"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "xr"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/xr/xr_full_screen_effects.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/xr/xr_full_screen_effects.rst) · [Unmodified local source](../../../Source%20Files/tutorials/xr/xr_full_screen_effects.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XR full screen effects


When adding custom full screen effects to your XR application, one approach is
using a full screen quad and applying effects to that quad's shader.
Add a [MeshInstance3D](../../classes/class_meshinstance3d.md) node
to your scene as a child of your [XRCamera3D](https://docs.godotengine.org/en/4.7/classes/class_xrcamera3d.html),
and set the `mesh` property to a [QuadMesh](https://docs.godotengine.org/en/4.7/classes/class_quadmesh.html).
Set the width and height of the quad to `2`.


[Source image: xr_full_screen_effects_starting_quad.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/xr/img/xr_full_screen_effects_starting_quad.webp)


You can then add a shader to your quad to make it cover the screen. This is done by setting the
vertex shader's `POSITION` built-in to `vec4(VERTEX.xy, 1.0, 1.0)`.
However, when creating an effect that is centered straight ahead in the user's view
(such as a vignette effect), the end result may look incorrect in XR.

Below shows captures of the right-eye view with a vignette shader, both from the headset and the render target itself.
The left captures are an unmodified shader; the right captures adjust the full screen quad using the projection matrix.
While the capture on the left is centered in the render target, it is off-center in the headset view.
But, after applying the projection matrix, we see that the effect is centered in the headset itself.


[Source image: xr_full_screen_effects_vignette_before_after.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/xr/img/xr_full_screen_effects_vignette_before_after.webp)



## Applying the projection matrix


To properly center the effect, the `POSITION` of the full screen quad
needs to take the asymmetric field of view into account. To do this while also ensuring the quad
has full coverage of the entire render target, we can subdivide the quad and apply the projection matrix
to the inner vertices. Let's increase the subdivide width and depth of the quad.


[Source image: xr_full_screen_effects_ending_quad.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/xr/img/xr_full_screen_effects_ending_quad.webp)


Then, in the vertex function of our shader, we apply an offset from the projection matrix to
the inner vertices. Here's an example of how you might do this with the above simple vignette shader:


```glsl
  shader_type spatial;
  render_mode depth_test_disabled, skip_vertex_transform, unshaded, cull_disabled;

  // Modify VERTEX.xy using the projection matrix to correctly center the effect.
  void vertex() {
	  vec2 vert_pos = VERTEX.xy;

	  if (length(vert_pos) < 0.99) {
		  vec4 offset = PROJECTION_MATRIX * vec4(0.0, 0.0, 1.0, 1.0);
		  vert_pos += (offset.xy / offset.w);
	  }

	  POSITION = vec4(vert_pos, 1.0, 1.0);
  }

  void fragment() {
	  ALBEDO = vec3(0.0);
	  ALPHA = dot(UV * 2.0 - 1.0, UV * 2.0 - 1.0) * 2.0;
  }
```


**Note:** For more info on asymmetric FOV and its purpose, see this

          [Meta Asymmetric Field of View FAQ](https://developers.meta.com/horizon/documentation/unity/unity-asymmetric-fov-faq/).


## Limitations


This full screen effect method has no performance concerns for per-pixel effects such as the above vignette shader.
However, it is not recommended to read from the screen texture when using this technique.
Full screen effects that require reading from the screen texture effectively disable all rendering performance optimizations in XR.
This is because, when reading from the screen texture, Godot makes a full copy of the render buffer;
this drastically increases the workload for the GPU and can create performance concerns.

Related: [Xr hub](../../../Topic%20Hubs/Xr.md) · [Library index](../../../INDEX.md) · [MeshInstance3D](../../classes/class_meshinstance3d.md)
