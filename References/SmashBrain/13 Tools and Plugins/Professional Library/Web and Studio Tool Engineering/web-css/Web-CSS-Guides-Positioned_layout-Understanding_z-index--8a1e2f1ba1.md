---
title: MDN — Understanding z-index
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Understanding_z-index
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e25441e08af2020f3310a431b94f97f9569145f8350ba6cc29b585ad41a4a1b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 880
---

# MDN — Understanding z-index

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md) · [Stacking without the z-index property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md) · [Using z-index](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Understanding_z-index) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/understanding_z-index/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/understanding_z-index/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

In the most basic cases, when text, images, and other elements are arranged on the page without overlapping, [HTML](../web-html/Web-HTML--861c0fcac6.md) pages can be considered two-dimensional. In such cases, there is a single rendering flow, and all elements are aware of the space taken by others. CSS isn't that simple — CSS positioning, transformation, containment, and other features can cause elements to overlap. In this guide, we introduce the [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) property, which lets you place elements in front or behind other elements in the same [stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md).

## Layers on the z-axis

The elements rendered on a page are comprised of a series of boxes. Each box has a position in three dimensions. In addition to their inline and block positions, boxes lie along a third dimension known as the _z-axis_. Controlling an element's z-axis position becomes especially relevant when element boxes overlap visually. Several property values can cause elements to overlap. The [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) property provides you a way to control how they overlap!

By default, element boxes are rendered on Layer 0. The `z-index` property allows you to position elements on different layers along the z-axis, in addition to the default rendering layer. Each element's position along the imaginary z-axis (z-index value) is expressed as an integer (positive, negative, or zero) and controls the stacking order during rendering. Greater numbers mean elements are closer to the observer.

If you are not familiar with the term 'z-axis', imagine the page as a stack of layers, each with an assigned number. Layers are rendered in numerical order, with larger numbers appearing on top of smaller numbers (_X_ in the table below represents an arbitrary positive integer):

| Layer        | Description                           |
| ------------ | ------------------------------------- |
| Bottom layer | Farthest from the observer            |
| Layer -X     | Layers with negative `z-index` values |
| Layer 0      | Default rendering layer               |
| Layer X      | Layers with positive `z-index` values |
| Top layer    | Closest to the observer               |

## Elements in normal flow

By default, when no `z-index` property is specified, elements are rendered on the default rendering layer (Layer 0).

Consider the following three elements:

```html live-sample___example1 live-sample___example2 live-sample___example3
<div id="div1">#1</div>
<div id="div2">#2</div>
<div id="div3">#3</div>
```

Without any positioning properties applied, these elements flow normally in document order, one after another, without overlapping.

```css live-sample___example1 live-sample___example2 live-sample___example3 live-sample___example4
div {
  height: 100px;
  width: 100px;
  outline: 1px dotted;
  line-height: 100px;
  font-size: 40px;
  text-align: center;
  font-family: "Helvetica", "Arial", sans-serif;
}

#div1 {
  background-color: lightpink;
}

#div2 {
  background-color: lightyellow;
}

#div3 {
  background-color: lightgreen;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Understanding_z-index)

## Default layering behavior

To stack the elements, we can [position](Web-CSS-Reference-Properties-position--eb23718820.md) them.
If we use absolute positioning to place them in (almost) the same spot, the default stacking order follows the source order: the first element in the HTML appears at the bottom layer and the last element appears at the top layer.

```css live-sample___example2 live-sample___example3 live-sample___example4
div {
  position: absolute;
}

#div1 {
  top: 0;
  left: 0;
}

#div2 {
  top: 10px;
  left: 10px;
}

#div3 {
  top: 20px;
  left: 20px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Understanding_z-index)

## Rearranging layers

We can use the CSS [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) property to position each element along the z-axis, effectively rearranging the stacking order.

By adding `z-index` values, we change the default layer order:

```css live-sample___example3 live-sample___example4
#div1 {
  z-index: 5;
}

#div2 {
  z-index: -9;
}

#div3 {
  z-index: 0;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Understanding_z-index)

The element with the lowest `z-index` value appears on the bottom layer. The element with the highest `z-index` value appears on the top layer. In this example, `-9` is the lowest value, so `#div2` is behind all the others. The first element in the source order, `#div1`, has the greatest value, so it appears on top of all the others.

## Impact of stacking contexts

Using `z-index` may appear fairly straightforward at first: a single property assigned a single integer number with a seemingly understandable behavior. When `z-index` is applied to complex hierarchies of HTML elements, many find the resulting behavior hard to understand or predict.

If the elements are not siblings, the stacking behavior can become more complicated because each element may belong to a different [stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md). This is shown in the example below.

```html live-sample___example4
<section>
  <div id="div1">#1</div>
  <div id="div2">#2</div>
</section>
<div id="div3">#3</div>
```

```css live-sample___example4
section {
  position: absolute;
  z-index: 2;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Understanding_z-index)

Even though the `z-index` value of `#div3` (`0`) is greater than that of `#div2` (`-9`), `#div2` appears above `#div3` because `#div1` and `#div2` are nested in a separate stacking context created by `<section>`. The `<section>` element and `#div3` are siblings, and since the `<section>` element's z-index is greater than that of `#div3` (`2` versus `0`), `#div3` is placed behind `<section>` and all of `<section>`'s contents. For more in-depth details about the topic, see our [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) guide.

## Conclusion

As we've seen in this guide, `z-index` provides a way to control how elements stack along z-axis. You learned how the integer values of the `z-index` property can be used to alter the stacking order. However, as demonstrated in the last example, stacking orders can be complicated. Stacking orders follow a series of complex stacking rules to ensure that all browsers stack the same content in the same manner providing consistency and predictability. It's important to understand the [features that create stacking contexts](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) and how [nested stacking contexts](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) affect layer order.

## See also

- [Stacking without the `z-index` property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md)
- [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md)
- [Using `z-index`](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md)
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
