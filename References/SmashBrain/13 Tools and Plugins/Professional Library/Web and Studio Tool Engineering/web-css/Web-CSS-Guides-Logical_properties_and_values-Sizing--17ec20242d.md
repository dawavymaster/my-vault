---
title: MDN — Logical properties for sizing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 814141039cd12c3b9249e9deb2bf4e6b3de566c2ea897064d0205d6c4551872d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 468
---

# MDN — Logical properties for sizing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`max-block-size` CSS property](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md) · [`max-height` CSS property](Web-CSS-Reference-Properties-max-height--465bc59496.md) · [`max-width` CSS property](Web-CSS-Reference-Properties-max-width--b49537626f.md) · [`min-height` CSS property](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/sizing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/sizing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

In this guide, we will explain the flow-relative mappings between physical dimension properties and logical properties used for sizing elements on our pages.

When specifying the size of an item, the [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module gives you the ability to indicate sizing as it relates to the flow of text (inline and block) rather than physical sizing which relates to the physical dimensions of horizontal and vertical (e.g., left and right). While these flow relative mappings may well become the default for many of us, in a design you may well use both physical and logical sizing. You might want some features to always relate to the physical dimensions whatever the writing mode.

## Mappings for dimensions

The table below provides mappings between logical and physical properties. These mappings assume that you are in a `horizontal-tb` writing mode, such as English or Arabic, in which case [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) would be mapped to [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size).

If you were in a vertical writing mode then [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) would be mapped to [height](Web-CSS-Reference-Properties-height--40f535d07f.md).

| Logical Property               | Physical Property         |
| ------------------------------ | ------------------------- |
| [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)     | [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)      |
| [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)      | [height](Web-CSS-Reference-Properties-height--40f535d07f.md)     |
| [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size) | [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)  |
| [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)  | [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) |
| [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size) | [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)  |
| [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)  | [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md) |

## Width and height example

The logical mappings for [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](Web-CSS-Reference-Properties-height--40f535d07f.md) are [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size), which sets the length in the inline dimension and [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size), which sets the length in the block dimension. When working in English, replacing `width` with `inline-size` and `height` with `block-size` will give the same layout.

In the live example below, the `writing-mode` is set to `horizontal-tb`. Change it to `vertical-rl` and you will see that the first example — which uses `width` and `height` — remains the same size in each dimension, despite the text becoming vertical. The second example — which uses `inline-size` and `block-size` — will follow the text direction as if the entire block has rotated.

```html live-sample___size-inline-block
<div class="container">
  <div class="physical box">I have a width of 200px and a height of 100px.</div>

  <div class="logical box">
    I have an inline-size of 200px and a block-size of 100px.
  </div>
</div>
```

```css hidden live-sample___size-inline-block
body {
  font: 1.2em / 1.5 sans-serif;
}
.container {
  display: flex;
}
.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
  margin: 10px;
}
```

```css live-sample___size-inline-block
.box {
  writing-mode: horizontal-tb;
}

.physical {
  width: 200px;
  height: 100px;
}

.logical {
  inline-size: 200px;
  block-size: 100px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing)

## Min-width and min-height example

There are also mappings for [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md) and [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) — these are [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size) and [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size). These work in the same way as the `inline-size` and `block-size` properties, but setting a minimum rather than a fixed size.

Try changing the example below to `vertical-rl`, as with the first example, to see the effect it has. I am using `min-height` in the first example and `min-block-size` in the second.

```html live-sample___size-min
<div class="container">
  <div class="physical box">
    I have a width of 200px and a min-height of 5em.
  </div>

  <div class="logical box">
    I have an inline-size of 200px and a min-block-size of 5em.
  </div>
</div>
```

```css hidden live-sample___size-min
body {
  font: 1.2em / 1.5 sans-serif;
}
.container {
  display: flex;
}
.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
  margin: 10px;
}
```

```css live-sample___size-min
.box {
  writing-mode: horizontal-tb;
}

.physical {
  width: 200px;
  min-height: 5em;
}

.logical {
  inline-size: 200px;
  min-block-size: 5em;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing)

## Max-width and max-height example

Finally you can use [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size) and [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md) as logical replacements for [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md). Try playing with the below example in the same way as before.

```html live-sample___size-max
<div class="container">
  <div class="physical box">I have a max-width of 200px.</div>

  <div class="logical box">I have a max-inline-size of 200px.</div>
</div>
```

```css hidden live-sample___size-max
body {
  font: 1.2em / 1.5 sans-serif;
}
.container {
  display: flex;
}
.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
  margin: 10px;
}
```

```css live-sample___size-max
.box {
  writing-mode: horizontal-tb;
}

.physical {
  max-width: 200px;
}

.logical {
  max-inline-size: 200px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing)

## Logical keywords for resize

The [resize](Web-CSS-Reference-Properties-resize--3ee7927915.md) property sets whether or not an item can be resized and has physical values of `horizontal` and `vertical`. The `resize` property also has logical keyword values. Using `resize: inline` allows resizing in the inline dimension and `resize: block` allow resizing in the block dimension.

The keyword value of `both` for the resize property works whether you are thinking physically or logically. It sets both dimensions at once. Try playing with the below example.

```html live-sample___size-resize
<div class="container">
  <div class="physical box">
    I have a width of 200px and a height of 100px. I can be resized
    horizontally.
  </div>

  <div class="logical box">
    I have an inline-size of 200px and a block-size of 100px. I can be resized
    in the inline direction.
  </div>
</div>
```

```css hidden live-sample___size-resize
body {
  font: 1.2em / 1.5 sans-serif;
}
.container {
  display: flex;
}
.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
  margin: 10px;
}
```

```css live-sample___size-resize
.box {
  writing-mode: horizontal-tb;
  overflow: scroll;
}

.physical {
  width: 200px;
  height: 100px;
  resize: horizontal;
}

.logical {
  inline-size: 200px;
  block-size: 100px;
  resize: inline;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Sizing)
