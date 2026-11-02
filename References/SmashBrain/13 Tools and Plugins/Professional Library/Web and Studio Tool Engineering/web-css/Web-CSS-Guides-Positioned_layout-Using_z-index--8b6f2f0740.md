---
title: MDN — Using z-index
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Using_z-index
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91526566b2eae2ef6a121d363a41f704c854f07715760e67e9bae6487923c368
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 307
---

# MDN — Using z-index

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md) · [Stacking without the z-index property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md) · [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Using_z-index) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/using_z-index/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/using_z-index/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The first article of this guide, [Stacking without the `z-index` property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md), explains how stacking is arranged by default. If you want to create a custom stacking order, you can use the [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) property on a [positioned](Web-CSS-Reference-Properties-position--eb23718820.md) element.

The `z-index` property can be specified with an integer value (positive, zero, or negative), which represents the position of the element along an imaginary z-axis. If you are not familiar with the term 'z-axis', imagine the page as a stack of layers, each one having a number. Layers are rendered in numerical order, with larger numbers above smaller numbers (_X_ represents an arbitrary positive integer):

| Layer        | Description                           |
| ------------ | ------------------------------------- |
| Bottom layer | Farthest from the observer            |
| Layer -X     | Layers with negative `z-index` values |
| Layer 0      | Default rendering layer               |
| Layer X      | Layers with positive `z-index` values |
| Top layer    | Closest to the observer               |

> [!NOTE]
>
> - When no `z-index` property is specified, elements are rendered on the default rendering layer (Layer 0).
> - If several elements share the same `z-index` value (i.e., they are placed on the same layer), stacking rules explained in the section [Stacking without the `z-index` property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md) apply.

## Example

In this example, the layers' stacking order is rearranged using `z-index`. The `z-index` of DIV #5 has no effect since it is not a positioned element.

### HTML

```html
<div id="abs1">
  <strong>DIV #1</strong>
  <br />position: absolute; <br />z-index: 5;
</div>

<div id="rel1">
  <strong>DIV #2</strong>
  <br />position: relative; <br />z-index: 3;
</div>

<div id="rel2">
  <strong>DIV #3</strong>
  <br />position: relative; <br />z-index: 2;
</div>

<div id="abs2">
  <strong>DIV #4</strong>
  <br />position: absolute; <br />z-index: 1;
</div>

<div id="sta1">
  <strong>DIV #5</strong>
  <br />no positioning <br />z-index: 8;
</div>
```

### CSS

```css
div {
  padding: 10px;
  opacity: 0.7;
  text-align: center;
}

strong {
  font-family: sans-serif;
}

#abs1 {
  z-index: 5;
  position: absolute;
  width: 150px;
  height: 350px;
  top: 10px;
  left: 10px;
  border: 1px dashed #990000;
  background-color: #ffdddd;
}

#rel1 {
  z-index: 3;
  height: 100px;
  position: relative;
  top: 30px;
  border: 1px dashed #669966;
  background-color: #ccffcc;
  margin: 0px 50px;
}

#rel2 {
  z-index: 2;
  height: 100px;
  position: relative;
  top: 15px;
  left: 20px;
  border: 1px dashed #669966;
  background-color: #ccffcc;
  margin: 0px 50px;
}

#abs2 {
  z-index: 1;
  position: absolute;
  width: 150px;
  height: 350px;
  top: 10px;
  right: 10px;
  border: 1px dashed #990000;
  background-color: #ffdddd;
}

#sta1 {
  z-index: 8;
  height: 70px;
  border: 1px dashed #999966;
  background-color: #ffffcc;
  margin: 0px 50px;
}
```

## Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Using_z-index)

## See also

- [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md)
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md)
- [Stacking without `z-index`](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
