---
title: "Camera"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/sidebar/track/camera.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/camera.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/camera.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.MovieTrackingCamera`. ^rst-d6229f950b43c936

# Camera

Section anchor. ^rst-06a05e897432247f

This panel contains all settings of the camera used for filming the movie
which is currently being edited in the Clip editor.
Different predefined settings can be used here and can be chosen from the panel header.
But such settings as distortion coefficients and principal point are not included in the presets and
should be filled in even if camera presets are used.

Reference anchor: `bpy.types.MovieTrackingCamera.sensor_width`. ^rst-fb6551f6b5ed54a7

**Sensor Width**
Is the width of the CCD sensor in the camera. This value can be found in camera specifications.

Reference anchor: `bpy.types.MovieTrackingCamera.pixel_aspect`. ^rst-f093eb0c3370a15e

**Pixel Aspect**
Is the pixel aspect of the CCD sensor. This value can be found in camera specifications,
but can also be guessed. For example, you know that the footage should be 1920×1080,
but the images themselves are 1280×1080. In this case, the pixel aspect is: 1920 / 1280 = 1.5.

Reference anchor: `motion_tracking-camera-lens`. ^rst-56649c5d4b4cdded

## Lens

Section anchor. ^rst-16f8e8e2a6522c72

Reference anchor: `bpy.types.MovieTrackingCamera.focal_length`. ^rst-3323fa0f145dbebd

**Focal Length**
The focal length with which the movie was shot.
It can be set in millimeters or pixels.

Reference anchor: `bpy.types.MovieTrackingCamera.principal_point`. ^rst-3fcb982ad81edb86

**Optical Center**
Defines the optical center (also known as the *principal point*) of the lens used by the camera.
In most cases this coincides with the center of the image, but certain lenses may have
an offset optical center. Refer to the specifications of camera or lens used if needed.

The values are given in normalized image coordinates.

Reference anchor: `bpy.types.MovieTrackingCamera.distortion_model`. ^rst-f22768c78926dfb6

**Lens Distortion**
Mathematical function to convert distorted to undistorted coordinates.

**:Polynomial:**
Polynomial radial distortion. Uses three distortion coefficients: K1, K2, and K3.
**:Division:**
It defines high distortions, which makes this model suitable much better for cameras with fisheye lenses.
Use two distortion coefficients: K1, K2.
**:Nuke:**
Distortion model used by the Nuke compositor. Use two distortion coefficients K1, K2.
**:Brown:**
Brown-Conrady is one of most advanced mathematical lens distortion models.
Used to model both radial and tangential distortion. Can use up to four
radial distortion coefficients: K1 - K4 and up to two tangential distortion coefficients: P1 and P2.

**Coefficients**
Coefficients are used to compensate for lens distortion when the movie was shot.
Currently these values can be tweaked by hand only (there are no calibration tools yet)
using tools available in Distortion mode. To do this tweak K1 until the solving is the closest to
the known focal length (but also take grid and annotations into account
to prevent "impossible" distortion).

Reference anchor: `bpy.types.MovieTrackingCamera.k`. ^rst-fdab13ab883bd4b3

Reference anchor: `bpy.types.MovieTrackingCamera.division_k`. ^rst-6ba2107bf41255fa

Reference anchor: `bpy.types.MovieTrackingCamera.nuke_k`. ^rst-6d5c7b7e19d2f812

Reference anchor: `bpy.types.MovieTrackingCamera.brown_k`. ^rst-98032db39682ccc8

**Radial Distortion Coefficients (K1 - K4)**
The coefficients in lens distortion models work independent from each other.
Positive values will give a barrel distortion while negative values give a pincushion distortion.
With a mixture of both negative and positive coefficients you can define more complicated
mustache distortions or other complex distortions, that are less common but not rare.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_clip_sidebar_track_camera_lens-distortion-k.png).
Example of radial distortion for positive and negative K coefficients.

Reference anchor: `bpy.types.MovieTrackingCamera.brown_p`. ^rst-1cfb2c8795d33828

Reference anchor: `bpy.types.MovieTrackingCamera.nuke_p`. ^rst-92580d07423d9b2c

**Tangential Distortion Coefficients (P1, P2)**
Works independent and allow to compensate for situations when the sensor is not
perpendicular to a group of lens. The optical center (also called principal point)
will be shifted (distorted) from the center of the sensor.
P1 is used to compensate for sensor rotation in Z (vertical) axes,
while P2 is for compensating sensor rotation in X (horizontal) axes.
Such distortions can be found in sources from cameras with a sensor stabilization system.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_clip_sidebar_track_camera_lens-distortions-p.png).
Example of tangential distortion for P coefficients.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/camera.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/sidebar/track/camera.html)
