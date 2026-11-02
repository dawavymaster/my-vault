---
title: "Godot 4.7 - Using Area2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/physics/using_area_2d.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/physics/using_area_2d.rst) · [Unmodified local source](../../../Source%20Files/tutorials/physics/using_area_2d.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using Area2D



## Introduction


Godot offers a number of collision objects to provide both collision detection
and response. Trying to decide which one to use for your project can be confusing.
You can avoid problems and simplify development if you understand how each of them
works and what their pros and cons are. In this tutorial, we'll look at the


**Note:** This document assumes you're familiar with Godot's various physics

          bodies. Please read [doc_physics_introduction](physics_introduction.md) first.


## What is an area?


An Area2D defines a region of 2D space. In this space you can detect other
and exiting. Areas also allow for overriding local physics properties. We'll
explore each of these functions below.


## Area properties


Areas have many properties you can use to customize their behavior.


[Source image: area2d_properties.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/physics/img/area2d_properties.webp)


The `Gravity`, `Linear Damp`, and `Angular Damp` sections
are used to configure the area's physics override behavior.
We'll look at how to use those in the *Area influence* section below.

`Monitoring` and `Monitorable` are used to enable and disable the area.

The `Audio Bus` section allows you to override audio in the area, for example to
apply an audio effect when the player moves through.

Note that Area2D extends [CollisionObject2D](../../classes/class_collisionobject2d.md), so it
also provides properties inherited from that class.
The `Collision` section of `CollisionObject2D` is where you configure the
area's collision layer(s) and mask(s).


## Overlap detection


Perhaps the most common use of Area2D nodes is for contact and overlap detection.
When you need to know that two objects have touched, but don't need physical
collision, you can use an area to notify you of the contact.

For example, let's say we're making a coin for the player to pick up. The coin is
not a solid object - the player can't stand on it or push it - we just want it
to disappear when the player touches it.

Here's the node setup for the coin:


[Source image: area2d_coin_nodes.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/physics/img/area2d_coin_nodes.webp)


To detect the overlap, we'll connect the appropriate signal on the Area2D. Which
signal to use depends on the player's node type. If the player is another area,
use `area_entered`. However, let's assume our player is a `CharacterBody2D`
(and therefore a `CollisionObject2D` type), so we'll connect the
`body_entered` signal.


**Note:** If you're not familiar with using signals, see [doc_signals](../../getting_started/step_by_step/signals.md) for

          an introduction.


```gdscript
extends Area2D

func _on_coin_body_entered(body):
    queue_free()
```


```csharp
using Godot;

public partial class Coin : Area2D
{
    private void OnCoinBodyEntered(PhysicsBody2D body)
    {
        QueueFree();
    }
}
```

Now our player can collect the coins!

Some other usage examples:

- Areas are great for bullets and other projectiles that hit and deal damage, but don't need any other physics such as bouncing.
- Use a large circular area around an enemy to define its "detect" radius. When the player is outside the area, the enemy can't "see" it.
- "Security cameras" - In a large level with multiple cameras, attach areas to each camera and activate them when the player enters.

See the [doc_your_first_2d_game](https://docs.godotengine.org/en/4.7/getting_started/first_2d_game/index.html) for an example of using Area2D in a game.


## Area influence


The second major use for area nodes is to alter physics. By default, the area
won't do this, but you can enable this with the `Space Override` property. When
areas overlap, they are processed in `Priority` order (higher priority areas are
processed first). There are four options for override:

- *Combine* - The area adds its values to what has been calculated so far.
- *Replace* - The area replaces physics properties, and lower priority areas are ignored.
- *Combine-Replace* - The area adds its gravity/damping values to whatever has been calculated so far (in priority order), ignoring any lower priority areas.
- *Replace-Combine* - The area replaces any gravity/damping calculated so far, but keeps calculating the rest of the areas.

Using these properties, you can create very complex behavior with multiple
overlapping areas.

The physics properties that can be overridden are:

- *Gravity* - Gravity's strength inside the area.
- *Gravity Direction* - This vector does not need to be normalized.
- *Linear Damp* - How quickly objects stop moving - linear velocity lost per second.
- *Angular Damp* - How quickly objects stop spinning - angular velocity lost per second.


### Point gravity


The `Gravity Point` property allows you to create an "attractor". Gravity in the
area will be calculated towards a point, given by the `Point Center` property.
Values are relative to the Area2D, so for example using `(0, 0)` will attract
objects to the center of the area.


### Examples


The example project attached below has three areas demonstrating physics
override.


[Source image: area2d_override.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/physics/img/area2d_override.gif)


You can download this project here:
[area_2d_starter.zip](https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/area_2d_starter.zip)

Related: [Physics hub](../../../Topic%20Hubs/Physics.md) · [Library index](../../../INDEX.md) · [Area2D](../../classes/class_area2d.md) · [Physics introduction](physics_introduction.md) · [CollisionObject2D](../../classes/class_collisionobject2d.md) · [Using signals](../../getting_started/step_by_step/signals.md)
