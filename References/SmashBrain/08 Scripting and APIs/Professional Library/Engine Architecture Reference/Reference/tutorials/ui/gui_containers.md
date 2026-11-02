---
title: "Godot 4.7 - Using Containers"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/ui/gui_containers.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/gui_containers.rst) · [Unmodified local source](../../../Source%20Files/tutorials/ui/gui_containers.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using Containers


different aspect ratios for basic multiple resolution handling in GUIs.

For more complex user interfaces, they can become difficult to use.

This is often the case of games, such as RPGs, online chats, tycoons or simulations. Another
common case where more advanced layout features may be required is in-game tools (or simply just tools).

All these situations require a more capable OS-like user interface, with advanced layout and formatting.
For that, [Containers](../../classes/class_container.md) are more useful.


## Container layout


Containers provide a huge amount of layout power (as an example, the Godot editor user interface is entirely done using them):


[Source image: godot_containers.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/godot_containers.png)


When a [Container](../../classes/class_container.md)-derived node is used, all children [Control](../../classes/class_control.md) nodes give up their
own positioning ability. This means the *Container* will control their positioning and any attempt to manually alter these
nodes will be either ignored or invalidated the next time their parent is resized.

Likewise, when a *Container* derived node is resized, all its children will be re-positioned according to it,
with a behavior based on the type of container used:


[Source image: container_example.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/container_example.gif)


Example of *HBoxContainer* resizing children buttons.

The real strength of containers is that they can be nested (as nodes), allowing the creation of very complex layouts that resize effortlessly.


## Sizing options


When adding a node to a container, the way the container treats each child depends mainly on their *container sizing options*. These options
can be found by inspecting the layout of any *Control* that is a child of a *Container*.


[Source image: container_sizing_options.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/container_sizing_options.webp)


Sizing options are independent for vertical and horizontal sizing and not all containers make use of them (but most do):

* **Fill**: Ensures the control *fills* the designated area within the container. No matter if
  a control *expands* or not (see below), it will only *fill* the designated area when this is toggled on (it is by default).
* **Expand**: Attempts to use as much space as possible in the parent container (in each axis).
  Controls that don't expand will be pushed away by those that do. Between expanding controls, the
  amount of space they take from each other is determined by the *Stretch Ratio* (see below).
  This option is only available when the parent Container is of the right type, for example the *HBoxContainer* has this option
  for horizontal sizing.
* **Shrink Begin** When expanding, try to remain at the left or top of the expanded
  area.
* **Shrink Center** When expanding, try to remain at the center of the expanded
  area.
* **Shrink End** When expanding, try to remain at the right or bottom of the expanded
  area.
* **Stretch Ratio**: The ratio of how much expanded controls take up the available space in relation to each
  other. A control with "2", will take up twice as much available space as one with "1".

Experimenting with these flags and different containers is recommended to get a better grasp on how they work.


## Container types


Godot provides several container types out of the box as they serve different purposes:


### Box Containers


Arranges child controls vertically or horizontally (via [HBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_hboxcontainer.html) and
(as in, vertical for a horizontal container), it just expands the children.


[Source image: containers_box.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_box.png)


These containers make use of the *Stretch Ratio* property for children with the *Expand* flag set.


### Grid Container


Arranges child controls in a grid layout (via [GridContainer](https://docs.godotengine.org/en/4.7/classes/class_gridcontainer.html), amount
of columns must be specified). Uses both the vertical and horizontal expand flags.


[Source image: containers_grid.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_grid.png)



### Margin Container


Child controls are expanded towards the bounds of this control (via
depending on the theme configuration.


[Source image: containers_margin.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_margin.png)


Again, keep in mind that the margins are a *Theme* value, so they need to be edited from the
constants overrides section of each control:


[Source image: containers_margin_constants.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_margin_constants.png)



### Tab Container


Allows you to place several child controls stacked on top of each other (via


[Source image: containers_tab.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_tab.png)


Changing the *current* one is done via tabs located at the top of the container, via clicking:


[Source image: containers_tab_click.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_tab_click.gif)


The titles are generated from the node names by default (although they can be overridden via *TabContainer* API).

Settings such as tab placement and *StyleBox* can be modified in the *TabContainer* theme overrides.


### Split Container


Arranges child controls vertically or horizontally and creates grabbers between them
(via [HSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_hsplitcontainer.html) and [VSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_vsplitcontainer.html)).
Respects both horizontal and vertical expand flags, as well as *Stretch Ratio*.


[Source image: containers_split.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_split.png)


The grabbers can be dragged around to change the size relation between the children:


[Source image: containers_split_drag.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_split_drag.gif)




### PanelContainer


A container that draws a *StyleBox*, then expands children to cover its whole area
(via [PanelContainer](https://docs.godotengine.org/en/4.7/classes/class_panelcontainer.html), respecting the *StyleBox* margins).
It respects both the horizontal and vertical sizing options.


[Source image: containers_panel.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_panel.png)


This container is useful as a top-level control, or just to add custom backgrounds to sections of a layout.


### FoldableContainer


A container that can be expanded/collapsed
(via [FoldableContainer](../../classes/class_foldablecontainer.md)).
Child controls are hidden when it is collapsed.


### ScrollContainer


Accepts a single child node. If the child node is bigger than the container, scrollbars will be added
to allow panning the node around (via [ScrollContainer](../../classes/class_scrollcontainer.md)). Both
vertical and horizontal size options are respected, and the behavior can be turned on or off
per axis in the properties.


[Source image: containers_scroll.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_scroll.png)


Mouse wheel and touch drag (when touch is available) are also valid ways to pan the child control around.


[Source image: containers_center_pan.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_center_pan.gif)


As in the example above, one of the most common ways to use this container is together with a *VBoxContainer* as child.


### AspectRatioContainer


A container type that arranges its child controls in a way that preserves their proportions
automatically when the container is resized.
(via [AspectRatioContainer](../../classes/class_aspectratiocontainer.md)).
It has multiple stretch modes, providing options for adjusting the child controls' sizes concerning the container:
"fill," "width control height," "height control width," and "cover."


[Source image: containers_aspectratio.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_aspectratio.webp)


It is useful when you have a container that needs to be dynamic and responsive to different screen sizes,
and you want the child elements to scale proportionally without losing their intended shapes.


[Source image: containers_aspectratio_drag.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_aspectratio_drag.webp)



### FlowContainer


FlowContainer is a container that arranges its child controls either horizontally or vertically
(via [HFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_hflowcontainer.html) and via [VFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_vflowcontainer.html)).
When the available space runs out, it wraps the children to the next line or column, similar to how text wraps in a book.



[Source image: containers_hflow.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_hflow.webp)


It is useful for creating flexible layouts where the child controls adjust automatically to the available space without overlapping.


[Source image: containers_hflow_drag.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_hflow_drag.webp)



### CenterContainer


CenterContainer is a container that automatically keeps all of its child controls centered within it at their minimum size.
It ensures that the child controls are always aligned to the center, making it easier to create centered layouts without manual positioning
(via [CenterContainer](https://docs.godotengine.org/en/4.7/classes/class_centercontainer.html)).


[Source image: containers_center.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_center.webp)



[Source image: containers_center_drag.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/containers_center_drag.webp)



### SubViewportContainer


This is a special control that will only accept a single *Viewport* node as child, and it will display
it as if it was an image (via [SubViewportContainer](../../classes/class_subviewportcontainer.md)).


## Creating custom Containers


It is possible to create a custom container using a script.
Here is an example of a container that fits children to its size:


```gdscript
extends Container

func _notification(what):
    if what == NOTIFICATION_SORT_CHILDREN:
        # Must re-sort the children
        for c in get_children():
            # Fit to own size
            fit_child_in_rect(c, Rect2(Vector2(), size))

func set_some_setting():
    # Some setting changed, ask for children re-sort.
    queue_sort()
```


```csharp
using Godot;

public partial class CustomContainer : Container
{
    public override void _Notification(int what)
    {
        if (what == NotificationSortChildren)
        {
            // Must re-sort the children
            foreach (Control c in GetChildren())
            {
                // Fit to own size
                FitChildInRect(c, new Rect2(new Vector2(), Size));
            }
        }
    }

    public void SetSomeSetting()
    {
        // Some setting changed, ask for children re-sort.
        QueueSort();
    }
}
```

Related: [UI hub](../../../Topic%20Hubs/UI.md) · [Library index](../../../INDEX.md) · [Size and anchors](size_and_anchors.md) · [Container](../../classes/class_container.md) · [Control](../../classes/class_control.md) · [MarginContainer](../../classes/class_margincontainer.md) · [TabContainer](../../classes/class_tabcontainer.md) · [FoldableContainer](../../classes/class_foldablecontainer.md) · [ScrollContainer](../../classes/class_scrollcontainer.md) · [AspectRatioContainer](../../classes/class_aspectratiocontainer.md) · [SubViewportContainer](../../classes/class_subviewportcontainer.md)
