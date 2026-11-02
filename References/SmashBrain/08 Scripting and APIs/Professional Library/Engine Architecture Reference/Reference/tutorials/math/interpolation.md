---
title: "Godot 4.7 - Interpolation"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "math"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/math/interpolation.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/math/interpolation.rst) · [Unmodified local source](../../../Source%20Files/tutorials/math/interpolation.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Interpolation


Interpolation is a common operation in graphics programming, which is used to
blend or transition between two values. Interpolation can also be used to smooth
movement, rotation, etc. It's good to become familiar with it in order to expand
your horizons as a game developer.

The basic idea is that you want to transition from A to B. A value `t`, represents the states in-between.

For example, if `t` is 0, then the state is A. If `t` is 1, then the state is B. Anything in-between is an *interpolation*.

Between two real (floating-point) numbers, an interpolation can be described as:


```text
interpolation = A * (1 - t) + B * t
```

And often simplified to:


```text
interpolation = A + (B - A) * t
```

The name of this type of interpolation, which transforms a value into another at *constant speed* is *"linear"*. So, when you hear about *Linear Interpolation*, you know they are referring to this formula.

There are other types of interpolations, which will not be covered here. A recommended read afterwards is the [Bezier](beziers_and_curves.md) page.


## Vector interpolation


Vector types ([Vector2](../../classes/class_vector2.md) and [Vector3](../../classes/class_vector3.md)) can also be interpolated, they come with handy functions to do it

For cubic interpolation, there are also [Vector2.cubic_interpolate()](../../classes/class_vector2.md) and [Vector3.cubic_interpolate()](../../classes/class_vector3.md), which do a [Bezier](beziers_and_curves.md) style interpolation.

Here is example pseudo-code for going from point A to B using interpolation:


```gdscript
var t = 0.0

func _physics_process(delta):
    t += delta * 0.4

    $Sprite2D.position = $A.position.lerp($B.position, t)
```


```csharp
private float _t = 0.0f;

public override void _PhysicsProcess(double delta)
{
    _t += (float)delta * 0.4f;

    Marker2D a = GetNode<Marker2D>("A");
    Marker2D b = GetNode<Marker2D>("B");
    Sprite2D sprite = GetNode<Sprite2D>("Sprite2D");

    sprite.Position = a.Position.Lerp(b.Position, _t);
}
```

It will produce the following motion:


[Source image: interpolation_vector.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/math/img/interpolation_vector.gif)



## Transform interpolation


It is also possible to interpolate whole transforms (make sure they have either uniform scale or, at least, the same non-uniform scale).
For this, the function [Transform3D.interpolate_with()](../../classes/class_transform3d.md) can be used.

Here is an example of transforming a monkey from Position1 to Position2:


[Source image: interpolation_positions.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/math/img/interpolation_positions.png)


Using the following pseudocode:


```gdscript
var t = 0.0

func _physics_process(delta):
    t += delta

    $Monkey.transform = $Position1.transform.interpolate_with($Position2.transform, t)
```


```csharp
private float _t = 0.0f;

public override void _PhysicsProcess(double delta)
{
    _t += (float)delta;

    Marker3D p1 = GetNode<Marker3D>("Position1");
    Marker3D p2 = GetNode<Marker3D>("Position2");
    CSGMesh3D monkey = GetNode<CSGMesh3D>("Monkey");

    monkey.Transform = p1.Transform.InterpolateWith(p2.Transform, _t);
}
```

And again, it will produce the following motion:


[Source image: interpolation_monkey.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/math/img/interpolation_monkey.gif)




## Smoothing motion


Interpolation can be used to smoothly follow a moving target value, such as a
position or a rotation. Each frame, `lerp()` moves the current value towards
the target value by a fixed percentage of the remaining difference between the values.
The current value will smoothly move towards the target, slowing down as it gets
closer. Here is an example of a circle following the mouse using interpolation smoothing:


```gdscript
const FOLLOW_SPEED = 4.0

func _physics_process(delta):
    var mouse_pos = get_local_mouse_position()

    $Sprite2D.position = $Sprite2D.position.lerp(mouse_pos, delta * FOLLOW_SPEED)
```


```csharp
private const float FollowSpeed = 4.0f;

public override void _PhysicsProcess(double delta)
{
    Vector2 mousePos = GetLocalMousePosition();

    Sprite2D sprite = GetNode<Sprite2D>("Sprite2D");

    sprite.Position = sprite.Position.Lerp(mousePos, (float)delta * FollowSpeed);
}
```

Here is how it looks:


[Source image: interpolation_follow.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/math/img/interpolation_follow.gif)


This is useful for smoothing camera movement, for allies following the player
(ensuring they stay within a certain range), and for many other common game patterns.


**Note:** 

    Despite using `delta`, the formula used above is framerate-dependent, because
    the `weight` parameter of `lerp()` represents a *percentage* of the remaining
    difference in values, not an *absolute amount to change*. In `_physics_process()`,
    this is usually fine because physics is expected to maintain a constant framerate,
    and therefore `delta` is expected to remain constant.

    For a framerate-independent version of interpolation smoothing that can also
    be used in `process()`, use the following formula instead:


```gdscript
const FOLLOW_SPEED = 4.0

func _process(delta):
    var mouse_pos = get_local_mouse_position()
    var weight = 1 - exp(-FOLLOW_SPEED * delta)
    $Sprite2D.position = $Sprite2D.position.lerp(mouse_pos, weight)
```


```csharp
private const float FollowSpeed = 4.0f;

public override void _Process(double delta)
{
    Vector2 mousePos = GetLocalMousePosition();

    Sprite2D sprite = GetNode<Sprite2D>("Sprite2D");
    float weight = 1f - Mathf.Exp(-FollowSpeed * (float)delta);
    sprite.Position = sprite.Position.Lerp(mousePos, weight);
}
```

    Deriving this formula is beyond the scope of this page. For an explanation,
    see [Improved Lerp Smoothing](https://www.gamedeveloper.com/programming/improved-lerp-smoothing-)
    or watch [Lerp smoothing is broken](https://www.youtube.com/watch?v=LSNQuFEDOyQ).

Related: [Math hub](../../../Topic%20Hubs/Math.md) · [Library index](../../../INDEX.md) · [Beziers, curves and paths](beziers_and_curves.md) · [Vector2](../../classes/class_vector2.md) · [Vector3](../../classes/class_vector3.md) · [Transform3D](../../classes/class_transform3d.md)
