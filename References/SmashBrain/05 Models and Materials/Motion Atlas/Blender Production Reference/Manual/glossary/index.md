---
title: "Glossary"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: glossary/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/glossary/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/glossary/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `glossary`. ^rst-3f5dcb46d4381c49

# Glossary

Section anchor. ^rst-da0051385cbf8899

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/glossary/index.rst#L7).

This page lists definitions for terms used in Blender and this manual.

### Active

Glossary term anchor. ^rst-ba5d4c21c3e5957a

When many items are selected, the last selected item will be the active one.
Used in situations where the interface only shows options for one item at a time.

See also [selection states](../scene_layout/object/selecting.md#^rst-962a2335bc64a6e2).

### [Action](../animation/actions.md)

Glossary term anchor. ^rst-8d22d5e561acfa5e

Blender's container for animation data.  In Blender, animatable [data-blocks](index.md#^rst-8311f57dcb8a1f2c) do not store
their own animation data, but instead store their animation data in actions.

### Action Safe

Glossary term anchor. ^rst-2ca4c828e470fb3e

Area of the screen visible on most devices. Place content inside it to ensure it does not get cut off.

### Aliasing

Glossary term anchor. ^rst-5d4bb9a85f27ec13

Rendering artifacts in the form of jagged lines.

### Alpha Channel

Glossary term anchor. ^rst-d714d34d3fc1b4f7

Additional channel in an image for transparency.

**Straight Alpha**
Method where RGBA channels are stored as (R, G, B, A)
channels, with the RGB channels unaffected by the alpha channel.
This is the alpha type used by paint programs such as Photoshop or Gimp,
and used in common file formats like PNG, BMP or TARGA.
So, image textures or output for the web are usually straight alpha.

**Premultiplied Alpha**
Method where RGBA channels are stored as (R × A, G × A, B × A, A),
with the alpha multiplied into the RGB channel.

This is the natural output of render engines, with the RGB channels representing the amount
of light that comes toward the viewer, and alpha representing how much of the light from
the background is blocked. The OpenEXR file format uses this alpha type. So, intermediate files
for rendering and compositing are often stored as premultiplied alpha.

**Conversion (Straight/Premultiplied) Alpha**
Conversion between the two alpha types is not a simple operation and can involve data loss,
as both alpha types can represent data that the other cannot, though it is often subtle.

Straight alpha can be considered to be an RGB color image with a separate alpha mask.
In areas where this mask is fully transparent, there can still be colors in the RGB channels.
On conversion to premultiplied alpha, this mask is *applied* and the colors in such areas
become black and are lost.

Premultiplied alpha, on the other hand, can represent renders that are both emitting light
and letting through light from the background. For example, a transparent fire render might
be emitting light, but also letting through all light from objects behind it.
On converting to straight alpha, this effect is lost.

**Channel Packed**
A separate image map is stored for each color and alpha channel.
Channel packing is commonly used by game engines to save memory and to optimize memory access.

### Ambient Light

Glossary term anchor. ^rst-2c0e6384a61c9387

The light that comes from the surrounding environment as a whole.

### Ambient Occlusion

Glossary term anchor. ^rst-d914b48a87ba2463

A ratio of how much [Ambient Light](index.md#^rst-2c0e6384a61c9387) a surface point would be likely to receive.
If a surface point is under a foot or table,
it will end up much darker than the top of someone's head or the tabletop.

### Animation

Glossary term anchor. ^rst-54ce64e22d153b17

Simulation of motion.

### Anti-Aliasing

Glossary term anchor. ^rst-405bd1c1aae40c90

Is the technique of minimizing [Aliasing](index.md#^rst-5d4bb9a85f27ec13), by e.g. rendering multiple samples per pixel.

### Armature

Glossary term anchor. ^rst-39e06164987ccc18

An [Object](index.md#^rst-26fee881d92e3727) consisting of [Bones](index.md#^rst-736466c83ee47015). Used to [Rig](index.md#^rst-1f4f572ac409d7ce) characters, props, etc.

### Asset

Glossary term anchor. ^rst-a09f0572375cddac

Curated data-blocks that are meant for reuse, usually contained in an [Asset Library](index.md#^rst-57b2764e13f352c1).
See also [Asset Libraries](../files/asset_libraries/introduction.md).

Note that there are other meanings of the word "asset" -- sometimes this
is used more generically, and refers to any "useful thing", like images,
models, materials, and more.

### Asset Catalog

Glossary term anchor. ^rst-d8d78e8c2978ca07

Container for assets, similar to what a directory is for files.
See also [Asset Catalogs](../files/asset_libraries/catalogs.md).

### Asset Library

Glossary term anchor. ^rst-57b2764e13f352c1

Directory on drive, registered in the list of asset libraries in the preferences.
See also [Asset Libraries](../files/asset_libraries/introduction.md) and [Current File Asset Library](index.md#^rst-274fbdf79254def1).

### Asset Metadata

Glossary term anchor. ^rst-f4f1ef22a5b327d0

Asset-related information, such as its [catalog](index.md#^rst-d8d78e8c2978ca07),
description, author, preview, and tags. See [editing-asset-metadata](../editors/asset_browser.md#^rst-ac77e22850432d4e).

### Attribute

Glossary term anchor. ^rst-9f92166dd94831d6

A generic term to describe data stored per-element in a geometry data-block.

### Current File Asset Library

Glossary term anchor. ^rst-274fbdf79254def1

Asset library that is not a directory on drive, but only reflects the assets in
the current blend-file. This library is available regardless of the location of
the blend-file. See [asset-library-current-file](../files/asset_libraries/introduction.md#^rst-3b1d67182ccd250b).

### Axis

Glossary term anchor. ^rst-ee595921d3f6751d

A reference line which defines coordinates along one cardinal direction in n-dimensional space.

### Axis Angle

Glossary term anchor. ^rst-0b68477d17ca1306

Rotation method where X, Y, and Z correspond to the axis definition,
while W corresponds to the angle around that axis, in radians.

### Baking

Glossary term anchor. ^rst-0770d7490cacf460

The process of computing and storing the result of a potentially
time-consuming calculation so as to avoid needing to calculate it again.

### Bevel

Glossary term anchor. ^rst-2f0c8776da001eea

The operation to chamfer or bevel edges of an object.

### Bone

Glossary term anchor. ^rst-736466c83ee47015

The building block of an [Armature](index.md#^rst-39e06164987ccc18). Made up of a [Head](index.md#^rst-482faec66df856e3),
[Tail](index.md#^rst-dbe797b65eed8806) and [Roll Angle](index.md#^rst-7826f7c873e02dae) which define a set of local axes and a
point of rotation at the Head. Also see [Pose Bone](index.md#^rst-a8e613ff5306bdc2).

### Bone Collection

Glossary term anchor. ^rst-6a661ed0a684a8cb

Collection of [bones](index.md#^rst-736466c83ee47015) of an [Armature](index.md#^rst-39e06164987ccc18), identified by
its name. Bone collections can be used to organize bones and toggle their
visibility. See [bone-collections](../animation/armatures/bones/bone_collections.md#^rst-5436f4765c1e29c9).

### Boolean

Glossary term anchor. ^rst-1c8e3c196b995457

A type of logic dealing with binary true/false states.

See also [Boolean Modifier](../modeling/modifiers/generate/booleans.md).

### Bounding Box

Glossary term anchor. ^rst-749b8100b1db7b73

The box that encloses the shape of an object. The box is aligned with the local space of the object.

### Bump Mapping

Glossary term anchor. ^rst-9d3e8858380635a7

Technique for simulating slight variations in surface height using a grayscale "heightmap" texture.

### Bézier

Glossary term anchor. ^rst-afcfdb177ae1810f

A computer graphics technique for generating and representing curves.

### Bit Depth

Glossary term anchor. ^rst-5dd50a4fdc854f18

The exponent value (with base two) for how many colors can be represented within a single color channel.
A higher bit depth will allow more possible colors, reducing banding, and increasing precision.
Yet a higher bit depth will increase memory usage exponentially.

### BVH

Glossary term anchor. ^rst-5b0309494530a34d

### Bounding Volume Hierarchy

Glossary term anchor. ^rst-1fb92e73fa5080fa

A hierarchical structure of geometric objects.

See also [Bounding Volume Hierarchy ](https://en.wikipedia.org/wiki/Bounding_volume_hierarchy) on Wikipedia.

### Caustics

Glossary term anchor. ^rst-6ae77a0a22b793ef

The optical phenomenon of light concentration focused by specular reflections or refracting objects.
In example observable on light passing through a glass of water onto a table or
the pattern at the bottom of a swimming pool.

In rendering this refers to diffuse reflected light paths after a glossy or refraction bounce.

See also [Caustics ](https://en.wikipedia.org/wiki/Caustic_%28optics%29) on Wikipedia.

### Child

Glossary term anchor. ^rst-589fb299838c45c9

An [Object](index.md#^rst-26fee881d92e3727) that is affected by its [Parent](index.md#^rst-5f1a210fb8f1a50a).

### Chromaticities

Glossary term anchor. ^rst-5aae187bb0a952da

The coordinates of the [Primaries](index.md#^rst-1e65be64cdfc29cc) on the CIE 1931 xy chromaticity diagram.

### Chroma

Glossary term anchor. ^rst-49dd7bfd8e216685

### Chrominance

Glossary term anchor. ^rst-85fd54f32cd5e633

In general, a resulting image color decomposition, where its (*L* or *Y*) luminance channel is separated.
There are two different contexts whereas this term is used:

**Video Systems**
Refers to the general color decomposition resulting in *Y* (Luminance) and *C* (Chrominance) channels,
whereas the chrominance is represented by: U = ( Blue minus Luminance ) and V = ( Red minus Luminance ).
**Matte Compositing**
Refers to a point in the color gamut surrounded by a mixture of a determined spectrum of its RGB
neighboring colors. This point is called *Chroma key* and this key (a chosen color) is used to create
an *Alpha Mask*. The total amount of gamut space for this chrominance point is defined by users
in a circular or square-shaped format.

### Clamp

Glossary term anchor. ^rst-fbe5a8cdb0a5e84a

### Clamping

Glossary term anchor. ^rst-48281fb63d46b586

Limits a variable to a range. The values over or under the range are set
to the constant values of the range's minimum or maximum.

### Collection

Glossary term anchor. ^rst-e25cbb7cf95e7634

A device for organizing objects. See also [Collections](../scene_layout/collections/collections.md).

### Blend Modes

Glossary term anchor. ^rst-bad9ea916d15ff43

### Color Blend Modes

Glossary term anchor. ^rst-7db04645b0aabb8d

Methods for blending two colors together.

See also [Blend Modes ](https://docs.krita.org/en/reference_manual/blending_modes.html) on Krita docs.

### Color Gamut

Glossary term anchor. ^rst-c25d2a907cf0a330

A gamut traditionally refers to the volume of color a particular color model/space can cover.
In many instances, it is illustrated via a 2D model using CIE Yxy coordinates.

### Color Model

Glossary term anchor. ^rst-8f08fd3ea27bdb65

A mechanism for representing colors as numbers.

**RGB**
An additive system where three primaries; red, green, and blue are combined to make other colors.
**HSV**
Three values often considered as more intuitive (human perception) than the RGB system.
In this model, colors are represented as [Hue](index.md#^rst-a1d225fdd7276a39), [Saturation](index.md#^rst-2fa82789463e0b66), and [Value](index.md#^rst-41ce375af23a66e2).
**HSL**
Similar to *HSV* except the colors are represented as
[Hue](index.md#^rst-a1d225fdd7276a39), [Saturation](index.md#^rst-2fa82789463e0b66), and [Luminance](index.md#^rst-4cff2258f3ebd4a0).
**YUV**
Luminance-Chrominance standard used in broadcasting analog PAL (European) video.
**YCbCr**
Luminance-ChannelBlue-ChannelRed component video for digital broadcast use,
whose standards have been updated for HDTV and commonly referred to as the HDMI format for component video.

### Color Space

Glossary term anchor. ^rst-cfa5ec2cb224adbe

A color space is a coordinate system in which a vector represents a color value.
The definition of a color space specifies three things:

- The exact color of each of the [Primaries](index.md#^rst-1e65be64cdfc29cc).
- The [White Point](index.md#^rst-359404c988a12ffe).
- A transfer function (also called a tone response curve).

The color spaces available in Blender depend on the active [OCIO config](../render/color_management/opencolorio.md#^rst-d00792367982dbd6).
The default supported color spaces are described in detail at
[Default OpenColorIO Configuration](../render/color_management/color_spaces.md#^rst-d9e160ff99903b4e).

**Linear**
A linear color space means that the numerical values of the color channels are directly proportional
to light intensity. This is the most physically accurate representation of color and is used internally
for rendering, shading, and compositing to ensure correct blending and lighting calculations.

**sRGB**
A widely used display-referred color space that uses the Rec.709 [Primaries](index.md#^rst-1e65be64cdfc29cc) and a D65 white point.
It applies an approximate 2.2 gamma transfer function to better match human perception of brightness.
sRGB is the standard for monitors, images, and the web, making it the most common format for saving
or displaying images outside of Blender.

- Linear color space is recommended for internal work, such as rendering and compositing.
- sRGB is typically used for output images intended for screens and general distribution.
- Wide gamut and high dynamic range workflows may use other color spaces, such as ACES, depending on
the active OCIO configuration.

### Concave Face

Glossary term anchor. ^rst-b2dd9a527a893901

Face in which one vertex is inside a triangle formed by other vertices of the face.

See also [Convex and concave polygons ](https://en.wikipedia.org/wiki/Convex_and_concave_polygons)
on Wikipedia.

### Constraint

Glossary term anchor. ^rst-dab2ea02f5c8ca64

A way of controlling one [Object](index.md#^rst-26fee881d92e3727) with data from another.

### Convex Face

Glossary term anchor. ^rst-7fa011bd4923e93d

Face where, if lines were drawn from each vertex to every other vertex,
all lines would remain in the face. Opposite of a [Concave Face](index.md#^rst-b2dd9a527a893901).

### Coplanar

Glossary term anchor. ^rst-23600a4d2229562e

Refers to any set of elements that are all aligned to the same 2D plane in 3D space.

### Crease

Glossary term anchor. ^rst-0a5400d2af10a62a

Property of an [Edge](index.md#^rst-367c3edeca4cfda3). Used to define the sharpness of edges in [Subdivision Surface](index.md#^rst-9d0c6555f5036eac) meshes.

### Curve

Glossary term anchor. ^rst-9f34a838848ba29c

A type of object defined in terms of a line interpolated between Control Vertices.
Available types of curves include [Bézier](index.md#^rst-afcfdb177ae1810f), [NURBS](index.md#^rst-3e249c323c42a7b9) and Poly.

### Curve Segment

Glossary term anchor. ^rst-bc61be38e186230c

The part of a curve connecting two adjacent control points.

### Cyclic

Glossary term anchor. ^rst-f37cddd4ad70bbaf

Often referring to an object being circular. This term is often associated with [Curve](index.md#^rst-9f34a838848ba29c).

### Data-Block

Glossary term anchor. ^rst-8311f57dcb8a1f2c

Data-blocks are the named items in Blender that serve as the base unit of
data in a blend file, and which can be linked into other blend files. Some
examples of data-blocks are objects, materials, armatures, meshes,
node-trees, and actions.

### Data User

Glossary term anchor. ^rst-5d5dd8ca44624028

An existing Blender object, which is using its own data, or
linked data (data owned and controlled by another Blender object).

### DOF

Glossary term anchor. ^rst-b269264b02304b60

### Depth of Field

Glossary term anchor. ^rst-928a1bd64a119d91

The distance in front of and behind the subject which appears to be in focus. For any given lens setting,
there is only one distance at which a subject is precisely in focus, but focus falls off gradually on either
side of that distance, so there is a region in which the blurring is tolerable. This region is greater behind
the point of focus than it is in front, as the angle of the light rays change more rapidly;
they approach being parallel with increasing distance.

### DPI

Glossary term anchor. ^rst-01476b5f1dbd2771

### Dots Per Inch

Glossary term anchor. ^rst-41364dd7a92a3a59

A physical measurement for the number of individual dots that can be placed in a line span of one inch.

This term typically applies to printing however it is often used loosely to mean [PPI](index.md#^rst-803a302cac75e019).

See also:

- [Pixel Density support for image formats](../files/media/image_formats.md#^rst-3102f878eec45247)
- [Pixel Density support for render output](../render/output/properties/output.md#^rst-ba3c43fea6e9579d)

### Dielectric Material

Glossary term anchor. ^rst-177408208c127440

A material for real world objects that are electrical insulators such as plastics, wood, glass, etc.
Essentially this summarizes any material that is solid and non metallic.

### Diffuse Light

Glossary term anchor. ^rst-d4349b54b9290259

Even, directed light coming off a surface.
For most things, diffuse light is the main lighting we see.
Diffuse light comes from a specific direction or location and creates shading.
Surfaces facing towards the light source will be brighter,
while surfaces facing away from the light source will be darker.

### Directional Light

Glossary term anchor. ^rst-ae5a0ce4687284b7

The light that has a specific direction, but no location.
It seems to come from an infinitely far away source, like the sun.
Surfaces facing the light are illuminated more than surfaces facing away, but their location does not matter.
A directional light illuminates all objects in the scene, no matter where they are.

### Displacement Mapping

Glossary term anchor. ^rst-51e5012536088264

A method for distorting vertices based on an image or texture.
Similar to [Bump Mapping](index.md#^rst-9d3e8858380635a7), but instead operates on the mesh's actual geometry.
This relies on the mesh having enough geometry to represent details in the image.

### Display Referenced

Glossary term anchor. ^rst-bb5c8c864fe0956d

Refers to an image whose [Luminance](index.md#^rst-4cff2258f3ebd4a0) channel is limited to a certain range of values (usually 0-1).
The reason it is called display referenced is because a display cannot display an infinite range of values.
So, the term [Scene Referenced](index.md#^rst-09373082b674684f) must go through a transfer function to be converted
from one to the other.

### Double Buffer

Glossary term anchor. ^rst-c614a1e631cb1612

Technique for rendering and displaying content on the screen.
Blender uses two buffers (images) to render the interface,
the content of one buffer is displayed while rendering occurs on the other buffer.
When rendering is complete, the buffers are switched.

### Edge

Glossary term anchor. ^rst-367c3edeca4cfda3

Straight segment (line) that connects two [Vertices](index.md#^rst-eefb6ad5588e57f9), and can be part of a [Face](index.md#^rst-bf654df521f8e63c).

### Edge Loop

Glossary term anchor. ^rst-cd34a581e795cd54

Chain of [Edges](index.md#^rst-367c3edeca4cfda3) belonging to consecutive [Quads](index.md#^rst-37c7933af22f0949).
An edge loop ends at a pole or a boundary. Otherwise, it is cyclic.

### Edge Ring

Glossary term anchor. ^rst-921ddeb3452b97aa

Path of all [Edges](index.md#^rst-367c3edeca4cfda3) along a [Face Loop](index.md#^rst-660f601a7f8ef99b) that share two faces belonging to that loop.

### Elastic

Glossary term anchor. ^rst-01ad06d617b83d46

Objects that are able to spontaneously return to their original shape
after all outside forces are removed from the object.

### Elasticity

Glossary term anchor. ^rst-7d6d678f0d60fd66

The amount a material is elastic versus inelastic.

### Empty

Glossary term anchor. ^rst-8bb4efc1c45b7319

An [Object](index.md#^rst-26fee881d92e3727) without any [Vertices](index.md#^rst-e656acbb076e4eb1), [Edges](index.md#^rst-367c3edeca4cfda3) or [Faces](index.md#^rst-bf654df521f8e63c).

### Euler

Glossary term anchor. ^rst-494d7d2b51944dab

### Euler Rotation

Glossary term anchor. ^rst-7ffc3d2d8463bb51

Rotation method where rotations are applied to each of the X, Y, Z axes in a specific order.

Euler orders in Blender are most intuitive when read backwards: *XYZ Euler* is similar to rotating
around *Local Z* using the *Rotate* tool in the 3D Viewport, followed by *Local Y* and then *Local X*.

### Face

Glossary term anchor. ^rst-bf654df521f8e63c

Mesh element that defines a piece of surface. It consists of three or more [Edges](index.md#^rst-367c3edeca4cfda3).

### Face Loop

Glossary term anchor. ^rst-660f601a7f8ef99b

Chain of consecutive [Quads](index.md#^rst-37c7933af22f0949). A face loop stops at a [Triangle](index.md#^rst-f5685e444e476bb1) or [N-gon](index.md#^rst-c760deee63cd5803)
(which do not belong to the loop), or at a boundary. Otherwise, it is cyclic.

### Face Normal

Glossary term anchor. ^rst-dd0d921fce501521

The normalized vector perpendicular to the plane that a [Face](index.md#^rst-bf654df521f8e63c) lies in. Each face has its own normal.

### Fake User

Glossary term anchor. ^rst-13eb5383ef68a2e8

A special [Data User](index.md#^rst-5d5dd8ca44624028), a program construct that is
used to mark an object (e.g. material) to be saved in a blend-file,
even when no [Real User](index.md#^rst-98c1153475097ec8) is using the object.
Objects that are not used by any Data User are not included in saved blend-files.

### F-Curve

Glossary term anchor. ^rst-b33836e54ba2335d

A curve that holds the animation values of a specific property.

### Field of View

Glossary term anchor. ^rst-1d15dda485add601

The area in which objects are visible to the camera. Also see [Focal Length](index.md#^rst-2f8324549e3194d8).

### Fireflies

Glossary term anchor. ^rst-cc7bc1694e6022e8

Rendering artifacts encountered with path tracing resulting from
improbable samples that contribute very high values to pixels.

### Focal Length

Glossary term anchor. ^rst-2f8324549e3194d8

The distance required by a lens to focus collimated light.
Defines the magnification power of a lens. Also see [Field of View](index.md#^rst-1d15dda485add601).

### FK

Glossary term anchor. ^rst-bff75d88a130261f

### Forward Kinematics

Glossary term anchor. ^rst-39cc5596d572592f

The process of determining the movement of interconnected segments or bones of
a body or model in the order from the parent bones to the child bones.
Using forward kinematics on a hierarchically structured object, you can move
the upper arm then the lower arm and hand go along with the movement.
Without forward kinematics the lower arm and hand would disconnect from
upper arm and would move independently in space.

See also [Inverse Kinematics](index.md#^rst-b13fa06a87e11c5d).

### Frame Types

Glossary term anchor. ^rst-2aa17a992d4c8ec5

In video compression, a frame can be compressed by several different algorithms.
These algorithms are known as *picture types* or *frame types*
and there are three major types: **I**, **P**, and **B** frames.

**I‑frames**
The least compressible but don't require other video frames to decode.
**P‑frames**
Use data from previous frames to decompress and are more compressible than I‑frames.
**B‑frames**
Use both previous and forward frames for data reference to get the highest amount of compression.

### Gamma

Glossary term anchor. ^rst-f5f8ce73d254aa90

An operation used to adjust the brightness of an image.

See also [Gamma correction ](https://en.wikipedia.org/wiki/Gamma_correction) on Wikipedia.

### Geodesic

Glossary term anchor. ^rst-bcada5d2740ae6bc

Relating to the shortest possible path between two points on a curved surface.

### Geometric Center

Glossary term anchor. ^rst-8570240c51e33c15

The mean average of the positions of all vertices making up the object.

### Gimbal

Glossary term anchor. ^rst-964335639e741855

A pivoted support that allows the rotation of an object about a single axis.

See also [Gimbal ](https://en.wikipedia.org/wiki/Gimbal) on Wikipedia.

### Gimbal Lock

Glossary term anchor. ^rst-adba3123d0268ca5

The limitation where axes of rotation can become aligned,
losing the ability to rotate on an axis (typically associated with [Euler Rotation](index.md#^rst-7ffc3d2d8463bb51)).

- See also [Gimbal lock ](https://en.wikipedia.org/wiki/Gimbal_lock) on Wikipedia.
- See also [Gimbal lock ](https://blender.stackexchange.com/questions/469) on Stack Exchange.

### Global Illumination

Glossary term anchor. ^rst-0a9b1eea6d831ce5

A superset of [Radiosity](index.md#^rst-b6d4bc01d951515e) and ray tracing. The goal is to compute all possible light interactions
in a given scene, and thus, obtain a truly photorealistic image.
All combinations of diffuse and specular reflections and transmissions must be accounted for.
Effects such as color bleeding and caustics must be included in a global illumination simulation.

### Global Space

Glossary term anchor. ^rst-95eb2486034cb780

See [World Space](index.md#^rst-9f14099ab2eea066).

### Glossy Map

Glossary term anchor. ^rst-8c72a7e74f1ce7c1

See [Roughness Map](index.md#^rst-51b81396c1c430e9).

### Head

Glossary term anchor. ^rst-482faec66df856e3

A subcomponent of a [Bone](index.md#^rst-736466c83ee47015). The point of rotation for the bone
has X, Y, and Z coordinates measured in the [Local Space](index.md#^rst-7fc1a3e91438d2f2) of the [Armature](index.md#^rst-39e06164987ccc18) object.
Used in conjunction with the [Tail](index.md#^rst-dbe797b65eed8806) to define the local Y axis of the bone
in [Pose Mode](index.md#^rst-48f682f7a578db8f). The larger of the two ends when displayed as an [Octahedron](index.md#^rst-e5d4fe3839acfee8).

### HDRI

Glossary term anchor. ^rst-186e99a34e2c9d72

### High Dynamic Range Image

Glossary term anchor. ^rst-7670255ff7fc8407

A set of techniques that allow a far greater dynamic range of exposures than normal digital imaging techniques.
The intention is to accurately represent the wide range of intensity levels found in real scenes,
ranging from direct sunlight to the deepest shadows.

See also [HDRI ](https://en.wikipedia.org/wiki/HDRI) on Wikipedia.

### Hue

Glossary term anchor. ^rst-a1d225fdd7276a39

A shade of light out of the color spectrum.

### IOR

Glossary term anchor. ^rst-9fb0504520ef2f91

### Index of Refraction

Glossary term anchor. ^rst-f07a106346c87805

A property of transparent materials.
When a light ray travels through the same volume it follows a straight path.
However, if it passes from one transparent volume to another, it bends.
The angle by which the ray is bent can be determined by the IOR of the materials of both volumes.

### Interpolation

Glossary term anchor. ^rst-9afe58120d5209e1

The process of calculating new data between points of known value, like [Keyframes](index.md#^rst-e85a2e657b8bec14).

### IK

Glossary term anchor. ^rst-7afa7770c9ab723e

### Inverse Kinematics

Glossary term anchor. ^rst-b13fa06a87e11c5d

The process of determining the movement of interconnected segments or bones of
a body or model in the order from the child bones to the parent bones.
Using inverse kinematics on a hierarchically structured object, you can move
the hand then the upper and lower arm will automatically follow that movement.
Without inverse kinematics the hand would come off the model
and would move independently in space.

See also [Forward Kinematics](index.md#^rst-39cc5596d572592f).

### Keyframe

Glossary term anchor. ^rst-e85a2e657b8bec14

A frame in an animated sequence drawn or otherwise constructed directly by the animator.
In classical animation, when all frames were drawn by animators,
the senior artist would draw these frames, leaving the "in between" frames to an apprentice.
Now, the animator creates only the first and last frames of a simple sequence (keyframes);
the computer fills in the gap.

### Keyframing

Glossary term anchor. ^rst-1a1b87447be194ba

Inserting [Keyframes](index.md#^rst-e85a2e657b8bec14) to build an animated sequence.

### Lattice

Glossary term anchor. ^rst-8397fcb30d8d3bf7

A type of object consisting of a non-renderable three-dimensional grid of vertices.

See also [Lattice Modifier](../modeling/modifiers/deform/lattice.md).

### Light Bounces

Glossary term anchor. ^rst-3c03164056fc8d8f

Refers to the reflection or transmission of a light ray upon interaction with a material.
See also [Light Paths](../render/cycles/render_settings/light_paths.md).

### Local Space

Glossary term anchor. ^rst-7fc1a3e91438d2f2

A 3D coordinate system that originates (for Objects) at the [Object Origin](index.md#^rst-66082f6ece3280b6).
or (for Bones) at the [Head](index.md#^rst-482faec66df856e3) of the [Bone](index.md#^rst-736466c83ee47015).

Compare to [World Space](index.md#^rst-9f14099ab2eea066).

### Luminance

Glossary term anchor. ^rst-4cff2258f3ebd4a0

The intensity of light either in an image/model channel,
or emitted from a surface per square unit in a given direction.

### Manifold

Glossary term anchor. ^rst-5d2b8ff9ecb7bb92

Manifold meshes, also called 'water-tight' meshes, define a closed non-self-intersecting volume
(see also [Non-manifold](index.md#^rst-7e4ad345ea173bd9)). A manifold mesh is a mesh in which the structure of the connected
faces in a closed volume will always point the normals (and their surfaces) to the outside
or to the inside of the mesh without any overlaps. If you recalculate those normals,
they will always point at a predictable direction (to the outside or to the inside of the volume).
When working with non-closed volumes, a manifold mesh is a mesh in which
the normals will always define two different and non-consecutive surfaces.
A manifold mesh will always define an even number of non-overlapped surfaces.

### MatCap

Glossary term anchor. ^rst-dc0dba05144d06fd

Stands for "material capture", using an image to represent a complete material
including lighting and reflections.

### Matte

Glossary term anchor. ^rst-f25763ea3092ab4a

### Mask

Glossary term anchor. ^rst-b2d3b08a0603bb6d

A grayscale image used to include or exclude parts of an image.
A matte is applied as an [Alpha Channel](index.md#^rst-d714d34d3fc1b4f7),
or it is used as a mix factor when applying [Color Blend Modes](index.md#^rst-7db04645b0aabb8d).

### Mesh

Glossary term anchor. ^rst-b9903d1e2147ce02

Type of object consisting of [Vertices](index.md#^rst-eefb6ad5588e57f9), [Edges](index.md#^rst-367c3edeca4cfda3) and [Faces](index.md#^rst-bf654df521f8e63c).

### Micropolygons

Glossary term anchor. ^rst-c5c799af4a96453a

A polygon roughly the size of a pixel or smaller.

### MIP

Glossary term anchor. ^rst-939474e48d8719b2

### Mip-map

Glossary term anchor. ^rst-36ccf072c6a56009

### Mip-mapping

Glossary term anchor. ^rst-b9e5c99f91778c55

'MIP' is an acronym of the Latin phrase 'multum in parvo', meaning 'much in little'.
Mip-maps are progressively lower resolution representations of an image,
generally reduced by half squared interpolations using [Anti-Aliasing](index.md#^rst-405bd1c1aae40c90).
Mip-mapping is the process used to calculate lower resolutions of
the same image, reducing memory usage to help speed visualization, but increasing
memory usage for calculations and allocation. Mip-mapping is also a process
used to create small anti-aliased samples of an image used for texturing.
The mip-mapping calculations are made by CPUs, but modern graphic processors
can be selected for this task and are way faster.

### MIS

Glossary term anchor. ^rst-d9aa2f2501a155b4

### Multiple Importance Sampling

Glossary term anchor. ^rst-844dea0609b1b8d8

A process of estimating the direction of light rays to improve sampling quality.

See [render-cycles-reducing-noise-mis](../render/cycles/optimizations/reducing_noise.md#^rst-087788e8d4592269) and
also [Importance sampling ](https://en.wikipedia.org/wiki/Importance_sampling) on Wikipedia.

### Modifiers

Glossary term anchor. ^rst-42457eb5797ba1f9

A non-destructive operation that is applied on top of some sort of data.

### Motion Blur

Glossary term anchor. ^rst-d0c9142d1430bf2e

The phenomenon that occurs when we perceive a rapidly moving object.
The object appears to be blurred because of our persistence of vision.
Simulating motion blur makes computer animation appear more realistic.

### Multisampling

Glossary term anchor. ^rst-c0fb75ed2c825990

Rendering multiple samples per pixel, for [Anti-Aliasing](index.md#^rst-405bd1c1aae40c90).

### N-gon

Glossary term anchor. ^rst-c760deee63cd5803

A [Face](index.md#^rst-bf654df521f8e63c) that contains more than four [Vertices](index.md#^rst-eefb6ad5588e57f9).

### NDOF

Glossary term anchor. ^rst-c36257868c00be0c

### 3D Mouse

Glossary term anchor. ^rst-f5d330f87dc6f588

A general term used to describe a 3D mouse, or any input devices which support
more degrees of freedom than a conventional 2D input device, see: [hardware-ndof](../getting_started/configuration/hardware.md#^rst-48230af4a5ebd4a6).

### Nonlinear Animation

Glossary term anchor. ^rst-869a489e43c6a736

Animation technique that allows the animator to edit motions as a whole,
not just the individual keys. Nonlinear animation allows you to combine,
mix, and blend different motions to create entirely new animations.

### Non-manifold

Glossary term anchor. ^rst-7e4ad345ea173bd9

Non-Manifold meshes essentially define geometry which cannot exist in the real world.
This kind of geometry is not suitable for several types of operations,
especially those where knowing the volume (inside/outside) of the object is important
(refraction, fluids, Boolean operations, or 3D printing, to name a few).
A non-manifold mesh is a mesh in which the structure of
a non-overlapped surface (based on its connected faces) will not determine
the inside or the outside of a volume based on its normals, defining
a single surface for both sides, but ended with flipped normals.
When working with non-closed volumes, a non-manifold mesh will always
determine at least one discontinuity in the normal directions, either
by an inversion of a connected loop, or by an odd number of surfaces.
A non-manifold mesh will always define an odd number of surfaces.

There are several types of non-manifold geometry:

- Some borders and holes (edges with only a single connected face), as faces have no thickness.
- Edges and vertices not belonging to any face (wire).
- Edges connected to three or more faces (interior faces).
- Vertices belonging to faces that are not adjoining (e.g. two cones sharing the vertex at the apex).

See also: [Select Non-Manifold](../modeling/meshes/selecting/all_by_trait.md#^rst-24c74b9735570b20) tool.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/glossary/index.rst#L621).

### Normal

Glossary term anchor. ^rst-26d54bb961ac832a

The normalized vector perpendicular to a surface.

Normals can be assigned to vertices,
faces and modulated across a surface using [Normal Mapping](index.md#^rst-57154515cb9987b9).

See also [Normals ](https://en.wikipedia.org/wiki/Normal_%28geometry%29) on Wikipedia.

### Normal Mapping

Glossary term anchor. ^rst-57154515cb9987b9

Is similar to [Bump Mapping](index.md#^rst-9d3e8858380635a7), but instead of the image being a grayscale heightmap,
the colors define in which direction the normal should be shifted,
the three color channels being mapped to the three directions X, Y and Z.
This allows more detail and control over the effect.

### NURBS

Glossary term anchor. ^rst-3e249c323c42a7b9

### Non-uniform Rational Basis Spline

Glossary term anchor. ^rst-dc1f3c0bdc90a15c

A computer graphics technique for generating and representing curves and surfaces.

### Object

Glossary term anchor. ^rst-26fee881d92e3727

Container for a type (mesh, curve, surface, meta-ball, text, armature,
lattice, empty, camera, light) and basic 3D transform data ([Object Origin](index.md#^rst-66082f6ece3280b6)).

### Object Center

Glossary term anchor. ^rst-39b10eb537f24a9d

### Object Origin

Glossary term anchor. ^rst-66082f6ece3280b6

A reference point used to position, rotate, and scale an [Object](index.md#^rst-26fee881d92e3727)
and to define its [Local Space](index.md#^rst-7fc1a3e91438d2f2) coordinates.

### Octahedron

Glossary term anchor. ^rst-e5d4fe3839acfee8

An eight-sided figure commonly used to depict the [Bones](index.md#^rst-736466c83ee47015) of an [Armature](index.md#^rst-39e06164987ccc18).

### OpenGL

Glossary term anchor. ^rst-fc0c607b65be5c2e

The graphics system used by Blender (and many other graphics applications)
for rendering 3D graphics, often taking advantage of hardware acceleration.

See also [OpenGL ](https://en.wikipedia.org/wiki/OpenGL) on Wikipedia.

### Operator

Glossary term anchor. ^rst-b1885d74c7155c93

An executable action that is completed the moment they're initiated.
See [Operators](../interface/operators.md) as described in the user interface section.

### Overscan

Glossary term anchor. ^rst-3cfad128574ed168

The term used to describe the situation.
when not all of a televised image is present on a viewing screen.

See also [Overscan ](https://en.wikipedia.org/wiki/Overscan) on Wikipedia.

### Panel

Glossary term anchor. ^rst-2f91f8e89e4575de

A user interface element that contains buttons.
Panels are collapsible to hide their contents and can often be rearranged.
See [bpy.types.Panel](../interface/window_system/tabs_panels.md#^rst-901012d907e3d5bf) as described in the user interface section.

### Parent

Glossary term anchor. ^rst-5f1a210fb8f1a50a

An [Object](index.md#^rst-26fee881d92e3727) that affects its [Child](index.md#^rst-589fb299838c45c9) objects.

### Parenting

Glossary term anchor. ^rst-55dd2f78b562f529

Creating a [Parent](index.md#^rst-5f1a210fb8f1a50a)-[Child](index.md#^rst-589fb299838c45c9) relationship between two [objects](index.md#^rst-26fee881d92e3727).

### Particle System

Glossary term anchor. ^rst-984cd4985a69edd4

Technique that simulates certain kinds of fuzzy phenomena,
which are otherwise very hard to reproduce with conventional rendering techniques.
Common examples include fire, explosions, smoke, sparks, falling leaves, clouds, fog, snow, dust,
meteor tails, stars, and galaxies, or abstract visual effects like glowing trails, magic spells.
Also used for things like fur, grass or hair.

### Phong

Glossary term anchor. ^rst-f7cd971635ab1b62

Local illumination model that can produce a certain degree of realism in three-dimensional
objects by combining three elements: diffuse, specular and ambient for each considered point on a surface.
It has several assumptions -- all lights are points, only surface geometry is considered,
only local modeling of diffuse and specular, specular color is the same as light color,
ambient is a global constant.

### Pivot Point

Glossary term anchor. ^rst-9406642518b2615a

The pivot point is the point in space around which all
rotation, scaling and mirror transformations are centered.

See also the [Pivot Point](../editors/3dview/controls/pivot_point/index.md) docs.

### Pixel

Glossary term anchor. ^rst-047ef7d49259d9bd

The smallest unit of information in a 2D raster image,
representing a single color made up of red, green, and blue channels.
If the image has an [Alpha Channel](index.md#^rst-d714d34d3fc1b4f7), the pixel will contain a corresponding fourth channel.

### Point Cloud

Glossary term anchor. ^rst-96f6725ad82b1beb

A list of points in 3D space.

### Pole

Glossary term anchor. ^rst-bcc0477a2d5fcc46

[Vertex](index.md#^rst-eefb6ad5588e57f9) where three, five, or more edges meet.
A vertex connected to one, two, or four edges is not a pole.

### Pose Bone

Glossary term anchor. ^rst-a8e613ff5306bdc2

Pose-specific properties of a [Bone](index.md#^rst-736466c83ee47015), such as its location /
rotation / scale relative to the [Armature](index.md#^rst-39e06164987ccc18)'s rest pose. Its
properties are stored on the [Object](index.md#^rst-26fee881d92e3727), and thus can be different for
each user of the Armature. The Pose Bone also stores constraints.

### Pose Mode

Glossary term anchor. ^rst-48f682f7a578db8f

Used for [Posing](index.md#^rst-c792eeea659e8cb4), [Keyframing](index.md#^rst-1a1b87447be194ba), [Weight Painting](index.md#^rst-cfe17b800606292e),
[Constraining](index.md#^rst-dab2ea02f5c8ca64) and [Parenting](index.md#^rst-55dd2f78b562f529) the [Bones](index.md#^rst-736466c83ee47015) of an [Armature](index.md#^rst-39e06164987ccc18).

### Posing

Glossary term anchor. ^rst-c792eeea659e8cb4

Moving, Rotating and Scaling the [Pose Bones](index.md#^rst-a8e613ff5306bdc2) of an
[Armature](index.md#^rst-39e06164987ccc18) to achieve an aesthetically pleasing pose for a
character.

### PPI

Glossary term anchor. ^rst-803a302cac75e019

### Pixels Per Inch

Glossary term anchor. ^rst-869a17f3d8141dd1

A physical measurement for the number of individual pixels that can be placed in a line span of one inch.

This term is sometimes used interchangeably with [DPI](index.md#^rst-01476b5f1dbd2771).

**See also**
- [Pixel Density support for image formats](../files/media/image_formats.md#^rst-3102f878eec45247)
- [Pixel Density support for render output](../render/output/properties/output.md#^rst-ba3c43fea6e9579d)

### Premultiplied Alpha

Glossary term anchor. ^rst-333aa3170f032c3f

See [Alpha Channel](index.md#^rst-d714d34d3fc1b4f7).

### Primaries

Glossary term anchor. ^rst-1e65be64cdfc29cc

In color theory, primaries (often known as primary colors) are the abstract lights,
using an absolute model, that make up a [Color Space](index.md#^rst-cfa5ec2cb224adbe).

### Primitive

Glossary term anchor. ^rst-a36671d064746eb0

A basic object that can be used as a basis for modeling more complicated objects.

### Procedural Texture

Glossary term anchor. ^rst-cc3a02cecdeb398c

Computer generated (generic) textures that can be configured via different parameters.

### Projection

Glossary term anchor. ^rst-365debd3dd5783b9

In computer graphics, there are two common camera projections used.

**Perspective**
A *perspective* view is geometrically constructed by taking a scene in 3D and placing an observer
at point *O*. The 2D perspective scene is built by placing a plane (e.g. a sheet of paper)
where the 2D scene is to be rendered in front of point *O*, perpendicular to the viewing direction.
For each point *P* in the 3D scene a *PO* line is drawn, passing by *O* and *P*.
The intersection point *S* between this *PO* line and the plane is the perspective projection
of that point. By projecting all points *P* of the scene you get a perspective view.
**Orthographic**
In an *orthographic* projection,
you have a viewing direction but not a viewing point *O*. The line is then drawn
through point *P* so that it is parallel to the viewing direction. The intersection
*S* between the line and the plane is the orthographic projection of the point *P*.
By projecting all points *P* of the scene you get the orthographic view.

### Proxy

Glossary term anchor. ^rst-41a4f65842a9d425

For video editing, a proxy is a smaller version of the original file,
typically using an optimized video codec and lower resolution version (faster to load)
that stands in for the main image or video.

When proxies are built, editing functions like scrubbing and scrolling and compositing is much
faster but gives lower resolution and slightly imprecise result.

### Quad

Glossary term anchor. ^rst-37c7933af22f0949

### Quadrilateral

Glossary term anchor. ^rst-4f5ac38cf9c7eb2e

### Quadrangle

Glossary term anchor. ^rst-8ad38aa28608d3cb

[Face](index.md#^rst-bf654df521f8e63c) that contains exactly four [Vertices](index.md#^rst-eefb6ad5588e57f9).

### Quaternion

Glossary term anchor. ^rst-84e3bf87d14aad72

### Quaternion Rotation

Glossary term anchor. ^rst-810e7357cabe281f

Rotation method where rotations are defined by four values (X, Y, Z, and W).
X, Y, and Z also define an [Axis](index.md#^rst-ee595921d3f6751d), and W an angle,
but it is quite different from [Axis Angle](index.md#^rst-0b68477d17ca1306).

Quaternion values can be interpreted geometrically as defining a point on a unit
sphere in 4D space. Moving along any *great circle* of the sphere represents rotating
around a fixed axis, with one full circle matching two full rotations.

### Radiosity

Glossary term anchor. ^rst-b6d4bc01d951515e

A global lighting method
that calculates patterns of light and shadow for rendering graphics images from three-dimensional models.
One of the many different tools which can simulate diffuse lighting in Blender.

See also
[Radiosity (computer graphics) ](https://en.wikipedia.org/wiki/Radiosity_%28computer_graphics%29)
on Wikipedia.

### Random Seed

Glossary term anchor. ^rst-19aa9acc799f641a

### Seed

Glossary term anchor. ^rst-02891a3c4b9eeaf5

Blender uses pseudo random number generators, which produce numbers that appear to be random,
but given the same initial condition, they will always produce the exact same sequence of numbers.

This is a critical feature to get reproducible and/or stable effects
(otherwise e.g. your hair simulation would change every time you re-run it,
without any way to control the outcome).

The **seed** is a number that represents the initial condition of a random generator,
if you change its seed, it will produce a new sequence of pseudo-random numbers.

See also [Random seed ](https://en.wikipedia.org/wiki/Random_seed) on Wikipedia.

### Ray Tracing

Glossary term anchor. ^rst-0904c89ffc2740bf

Rendering technique that works by tracing the path taken by a ray of light through the scene,
and calculating reflection, refraction, or absorption of the ray whenever it intersects
an object in the world. More accurate than [Scanline](index.md#^rst-975a22d9592ff955), but much slower.

### Real User

Glossary term anchor. ^rst-98c1153475097ec8

A Blender object, which is a [Data User](index.md#^rst-5d5dd8ca44624028).
Opposite of [Fake User](index.md#^rst-13eb5383ef68a2e8), which is only a program construct.

### Refraction

Glossary term anchor. ^rst-9c7bbd6d432c96b9

The change in direction of a wave due to a change in velocity.
It happens when waves travel from a medium with a given [Index of Refraction](index.md#^rst-f07a106346c87805)
to a medium with another. At the boundary between the media, the wave changes direction;
its wavelength increases or decreases but frequency remains constant.

### Render

Glossary term anchor. ^rst-8232805666f61579

The process of computationally generating a 2D image from 3D geometry.

### Resource

Glossary term anchor. ^rst-3390696fc75bb00d

External files such as images, sounds, fonts and volumes files that can be packed into a blend-file.

### Rest Pose

Glossary term anchor. ^rst-7cfd04788bc89c15

The initial transformations of a bone or whole Armature. Can also be called a default pose.
Defined in Armature Edit Mode by the head, tail, and roll of each bone.
Any constraint or driver-induced transformation is NOT part of the rest pose.

### RGB

Glossary term anchor. ^rst-dc5a1c4e369b9489

A color model based on the traditional primary colors, Red/Green/Blue.
RGB colors are also directly broadcasted to most computer monitors.

### Rig

Glossary term anchor. ^rst-1f4f572ac409d7ce

A system of relationships that determine how something moves. The act of building of such a system.

### Roll

Glossary term anchor. ^rst-27f726fe3180e0a8

### Roll Angle

Glossary term anchor. ^rst-7826f7c873e02dae

The orientation of the local X and Z axes of a [Bone](index.md#^rst-736466c83ee47015).
Has no effect on the local Y axis as local Y is determined by the location of
the [Head](index.md#^rst-482faec66df856e3) and [Tail](index.md#^rst-dbe797b65eed8806).

### Rolling Shutter

Glossary term anchor. ^rst-3abf2580124e9b84

In real CMOS cameras the sensor is read out with scanlines
and hence different scanlines are sampled at a different moment in time.
This, for example, makes vertical straight lines being curved when doing a horizontal camera pan.
See also [Rolling Shutter ](https://en.wikipedia.org/wiki/Rolling_shutter) on Wikipedia.

### Roughness Map

Glossary term anchor. ^rst-51b81396c1c430e9

A grayscale texture that defines how rough or smooth the surface of a material is.
This may also be known as a [Glossy Map](index.md#^rst-8c72a7e74f1ce7c1).

### Saturation

Glossary term anchor. ^rst-2fa82789463e0b66

Also known as colorfulness, saturation is the quantity of hue in the color
(from desaturated -- a shade of gray -- to saturated -- brighter colors).

### Scanline

Glossary term anchor. ^rst-975a22d9592ff955

Rendering technique. Much faster than [Ray Tracing](index.md#^rst-0904c89ffc2740bf),
but allows fewer effects, such as reflections, refractions, motion blur and focal blur.

### Scene Referenced

Glossary term anchor. ^rst-09373082b674684f

An image whose [Luminance](index.md#^rst-4cff2258f3ebd4a0) channel is not limited.

See also [Display Referenced](index.md#^rst-bb5c8c864fe0956d).

### Blender Session

Glossary term anchor. ^rst-31d4c714ada05ae2

### Session

Glossary term anchor. ^rst-81eb0d372066d4b0

The timespan of a Blender instance. The session begins with starting an instance of Blender
and ends with closing it.

In some cases, loading a new file may be considered beginning a new
session. If so, the documentation should mention that.

### Shading

Glossary term anchor. ^rst-9899984a6b8fdc75

Process of altering the color of an object/surface in the 3D scene,
based on its angle to lights and its distance from lights to create a photorealistic effect.

### Smoothing

Glossary term anchor. ^rst-45b6abd22f65252e

Defines how [Faces](index.md#^rst-bf654df521f8e63c) are shaded. Faces can be either solid (faces are rendered flat)
or smooth (faces are smoothed by interpolating the normal on every point of the face).

### Specular Light

Glossary term anchor. ^rst-17ddcaf65409ebdc

A light which is reflected precisely, like a mirror.
Also used to refer to highlights on reflective objects.

### Straight Alpha

Glossary term anchor. ^rst-4f809640d4352647

See [Alpha Channel](index.md#^rst-d714d34d3fc1b4f7).

### SSS

Glossary term anchor. ^rst-618c874046af3eaf

### Subsurface Scattering

Glossary term anchor. ^rst-cf30243e6a824ea6

Mechanism of light transport in which light penetrates the surface of a translucent object,
is scattered by interacting with the material, and exits the surface at a different point.
All non-metallic materials are translucent to some degree. In particular, materials such as marble, skin,
and milk are extremely difficult to simulate realistically without taking subsurface scattering into account.

### Subdividing

Glossary term anchor. ^rst-812ecad9797e6dbc

Technique for adding more geometry to a mesh.
It creates new vertices on subdivided edges, new edges between subdivisions and new faces based on new edges.
If new edges cross a new vertex is created at their crossing point.

### Subdiv

Glossary term anchor. ^rst-9b92ff2bca451aa9

### Subdivision Surface

Glossary term anchor. ^rst-9d0c6555f5036eac

A method of creating smooth higher poly surfaces which can take a low polygon mesh as input.

See also
[Catmull-Clark subdivision surface ](https://en.wikipedia.org/wiki/Catmull%E2%80%93Clark_subdivision_surface)
on Wikipedia.

### Swing

Glossary term anchor. ^rst-265c0ca9a5c2daed

### Swing and Twist

Glossary term anchor. ^rst-a93b8485997b9413

Refers to decomposition of an arbitrary rotation into a sequence of two single axis rotations:
a *swing* rotation that aims a chosen axis in its final direction using the shortest possible rotation path,
followed by a *twist* rotation around that axis.

This decomposition is available through [Driver Variables](../animation/drivers/drivers_panel.md#^rst-1e34e9b63ac1928c)
and inputs of the [Transformation constraint](../animation/constraints/transform/transformation.md).
The [Damped Track constraint](../animation/constraints/tracking/damped_track.md) produces
a pure *swing* rotation.

In the [Quaternion](index.md#^rst-84e3bf87d14aad72) representation the *swing* rotation always has 0 as the X/Y/Z component
corresponding to the selected axis, while *twist* always has 0 as the other two components.

### Tail

Glossary term anchor. ^rst-dbe797b65eed8806

A subcomponent of a [Bone](index.md#^rst-736466c83ee47015). Has X, Y and Z coordinates measured in the [Local Space](index.md#^rst-7fc1a3e91438d2f2)
of the armature object. Used in conjunction with the [Head](index.md#^rst-482faec66df856e3)
to define the local Y axis of a bone in [Pose Mode](index.md#^rst-48f682f7a578db8f).
The smaller of the two ends when displayed as an [Octahedron](index.md#^rst-e5d4fe3839acfee8).

### Tangent

Glossary term anchor. ^rst-4a0aaf1ad530670d

A line that intersects a surface at exactly one point,
a tangent is perpendicular to a [Normal](index.md#^rst-dd0d921fce501521).

### Tessellation

Glossary term anchor. ^rst-e766e87b24d774b5

The tiling of a plane using one or more geometric shapes usually resulting in [Micropolygons](index.md#^rst-c5c799af4a96453a).

### Texture

Glossary term anchor. ^rst-523633ac470679d8

Specifies visual patterns on surfaces and simulates physical surface structure.

### Texture Space

Glossary term anchor. ^rst-432f370f7f1bb769

The bounding box to use when using *Generated* mapping to add a [Texture](index.md#^rst-523633ac470679d8) to an image.

### Timecode

Glossary term anchor. ^rst-cb3d3ebab746bc15

A coded signal on videotape or film giving information about the frame number and time the frame was recorded.
Timecodes are used to sync media between different recording devices, including both audio and video.

### Title Safe

Glossary term anchor. ^rst-8ebcbf26a98f90aa

Area of the screen visible on all devices.
Place text and graphics inside this area to make sure they do not get cut off.

### Topology

Glossary term anchor. ^rst-a13647197eb7cb70

The arrangement of *Vertices*, *Edges*, and *Faces* which define the shape of a mesh.
See [Vertex](index.md#^rst-eefb6ad5588e57f9), [Edge](index.md#^rst-367c3edeca4cfda3), and [Face](index.md#^rst-bf654df521f8e63c).

### Transform

Glossary term anchor. ^rst-7823b3252dd46d8d

### Transformation

Glossary term anchor. ^rst-3a6086925304d060

The combination of location, rotation, and scale.
Can be expressed in [World Space](index.md#^rst-9f14099ab2eea066) or [Local Space](index.md#^rst-7fc1a3e91438d2f2).

### Transformation Matrix

Glossary term anchor. ^rst-003544ab48d7fa44

A matrix that is used to represent the [Transformation](index.md#^rst-3a6086925304d060) of an item.

### Triangle

Glossary term anchor. ^rst-f5685e444e476bb1

[Face](index.md#^rst-bf654df521f8e63c) with exactly three [Vertices](index.md#^rst-eefb6ad5588e57f9).

### UV Map

Glossary term anchor. ^rst-41c43d8f0e1a0e27

Defines a relation between the surface of a mesh and a 2D texture.
In detail, each face of the mesh is mapped to a corresponding face on the texture.
It is possible and often common practice to map several faces of the mesh to
the same or overlapping areas of the texture.

### Value

Glossary term anchor. ^rst-41ce375af23a66e2

The brightness of the color (dark to light).

### Vertex

Glossary term anchor. ^rst-eefb6ad5588e57f9

### Vertices

Glossary term anchor. ^rst-e656acbb076e4eb1

A point in 3D space containing a location.
Vertices are the terminating points of [Edges](index.md#^rst-367c3edeca4cfda3).

### Vertex Group

Glossary term anchor. ^rst-59d86f3d99f14e54

Collection of [Vertices](index.md#^rst-eefb6ad5588e57f9).
Vertex groups are useful for limiting operations to specific areas of a mesh.

### Voxel

Glossary term anchor. ^rst-da3e71d13a500f68

A cubic 3D equivalent to the square 2D pixel.
The name is a combination of the terms "Volumetric" and "[Pixel](index.md#^rst-047ef7d49259d9bd)".
Used to store smoke and fire data from physics simulations.

### Walk Cycle

Glossary term anchor. ^rst-7ee1ccd8e0d8aaf1

In animation, a walk cycle is a character that has just the walking function animated.
Later on in the animation process, the character is placed in an environment
and the rest of the functions are animated.

### Weight Painting

Glossary term anchor. ^rst-cfe17b800606292e

Assigning [Vertices](index.md#^rst-e656acbb076e4eb1) to a [Vertex Group](index.md#^rst-59d86f3d99f14e54) with a weight of 0.0 - 1.0.

### White Point

Glossary term anchor. ^rst-359404c988a12ffe

A reference value for white light when all primaries of a color model are combined evenly.

A white point is defined by a set of [CIE illuminates ](https://en.wikipedia.org/wiki/Standard_illuminant)
which correspond to a color temperature.
For example, D65 corresponds to 6500 K light and D70 corresponds to 7000 K.

### World Space

Glossary term anchor. ^rst-9f14099ab2eea066

A 3D coordinate system that originates at a point at the origin of the world.
Compare to [Local Space](index.md#^rst-7fc1a3e91438d2f2).

### Z-buffer

Glossary term anchor. ^rst-a36ae86d116f4ee7

Raster-based storage of the distance measurement between the camera and the surface points.
Surface points which are in front of the camera have a positive Z value and
points behind have negative values. The Z-depth map can be visualized as a grayscale image.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/glossary/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/glossary/index.html)
