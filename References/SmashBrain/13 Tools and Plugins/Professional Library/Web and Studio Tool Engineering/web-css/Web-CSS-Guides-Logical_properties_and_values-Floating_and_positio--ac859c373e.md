---
title: MDN — Logical properties for floating and positioning
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Floating_and_positioning
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6818ee2ab0d447d1ec409eaa11110d993cc7b510e27ab394e5cf28bb53fdc358
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 583
---

# MDN — Logical properties for floating and positioning

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [`bottom` CSS property](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) · [`clear` CSS property](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md) · [`float` CSS property](Web-CSS-Reference-Properties-float--aff2662e61.md) · [`left` CSS property](Web-CSS-Reference-Properties-left--07d3f9e195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Floating_and_positioning) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/floating_and_positioning/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/floating_and_positioning/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module contains logical mappings for the physical values of [float](Web-CSS-Reference-Properties-float--aff2662e61.md) and [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md), and also for the positioning properties used with [positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md). This guide takes a look at how to use these.

## Mapped properties and values

The table below details the [logical properties](https://developer.mozilla.org/en-US/docs/Glossary/logical%20properties) and values discussed in this guide along with their [physical properties](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties) and values mappings. They assume a horizontal [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), with a left-to-right direction.

| Logical property or value          | Physical property or value       |
| ---------------------------------- | -------------------------------- |
| [float](Web-CSS-Reference-Properties-float--aff2662e61.md): inline-start | [float](Web-CSS-Reference-Properties-float--aff2662e61.md): left       |
| [float](Web-CSS-Reference-Properties-float--aff2662e61.md): inline-end   | [float](Web-CSS-Reference-Properties-float--aff2662e61.md): right      |
| [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md): inline-start | [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md): left       |
| [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md): inline-end   | [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md): right      |
| [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)  | [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)              |
| [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)    | [right](Web-CSS-Reference-Properties-right--3a0610df33.md)             |
| [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)   | [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md)               |
| [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)     | [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)            |
| [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md): start   | [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md): left  |
| [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md): end     | [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md): right |

In addition to these mapped properties, there are some additional shorthand properties made possible by being able to address block and inline dimensions. These have no mapping to physical properties, aside from the [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) property.

| Logical property            | Purpose                                                                         |
| --------------------------- | ------------------------------------------------------------------------------- |
| [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) | Sets both of the above inset values for the inline dimension simultaneously.    |
| [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)  | Sets both of the above inset values for the block dimension simultaneously.     |
| [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)        | Sets all four inset values simultaneously with physical mapping of multi-value. |

## Float and clear example

The physical values used with the [float](Web-CSS-Reference-Properties-float--aff2662e61.md) and [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md) properties are `left`, `right` and `both`. The CSS logical properties and values module defines the values `inline-start` and `inline-end` as mappings for `left` and `right`.

In the example below, the first box is floated with `float: left`, and the second with `float: inline-start`.
If you apply `direction: rtl` to the `.inner` selector, the left-floated box always stays on the left, whereas the `inline-start`-floated item follows the `direction` of the text.
You can combine this with `writing-mode: vertical-rl` to see the difference of block layout in combination with `direction` values.

```html live-sample___float
<div class="container">
  <div class="inner">
    <div class="physical box"></div>
    Turnip greens yarrow ricebean rutabaga endive cauliflower sea lettuce
    kohlrabi amaranth water spinach avocado daikon napa cabbage asparagus winter
    purslane kale.
  </div>
  <div class="inner">
    <div class="logical box"></div>
    Turnip greens yarrow ricebean rutabaga endive cauliflower sea lettuce
    kohlrabi amaranth water spinach avocado daikon napa cabbage asparagus winter
    purslane kale.
  </div>
</div>
```

```css hidden live-sample___float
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
  width: 100px;
  height: 100px;
}
```

```css live-sample___float
.inner {
  /* direction: rtl; */
  /* writing-mode: vertical-rl; */
}

.physical {
  float: left;
}

.logical {
  float: inline-start;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Floating_and_positioning)

## Example: Inset properties for positioned layout

CSS positioning generally allows us to position an element in a manner relative to its containing block — we essentially inset the item relative to where it would fall based on normal flow. To position an element relative to the viewport, use the physical properties [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), [right](Web-CSS-Reference-Properties-right--3a0610df33.md), [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) and [left](Web-CSS-Reference-Properties-left--07d3f9e195.md). When you want the positioning to relate to the flow of text in your writing mode, use [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end), [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start) and [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end) instead.

These properties take a length or a percentage as a value, and relate to the user's screen dimensions.

In the below example, the `inset-block-start` and `inset-inline-end` properties are used to position the blue box using absolute positioning inside the area with the gray dotted border, which has `position: relative`. Change the `writing-mode` property to `vertical-rl`, or add `direction: rtl`, and see how the flow relative box stays with the text direction.

```html live-sample___positioning-inset
<div class="container">
  <div class="inner">
    <div class="physical box"></div>
  </div>
  <div class="inner">
    <div class="logical box"></div>
  </div>
</div>
```

```css hidden live-sample___positioning-inset
.container {
  display: flex;
}

.inner {
  width: 200px;
  height: 200px;
  position: relative;
  border: 2px dotted grey;
}

.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
  width: 100px;
  height: 100px;
}
```

```css live-sample___positioning-inset
.inner {
  writing-mode: horizontal-tb;
}

.physical {
  position: absolute;
  top: 20px;
  right: 0;
}

.logical {
  position: absolute;
  inset-block-start: 20px;
  inset-inline-end: 0;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Floating_and_positioning)

## New two- and four-value shorthands

As with other properties in the module, we have shorthand properties which give the ability to set two or four values at once.

- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) — sets all four sides together with physical mapping.
- [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) — sets both logical inline insets.
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) — sets both logical block insets.

## Example: Logical values for text-align

The [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md) property has logical values that relate to text direction — rather than using `left` and `right` you can use `start` and `end`. In the below example, `text-align: right` is set in the first block and `text-align: end` in the second.

If you change the value of `direction` to `rtl`, you will see that the alignment stays to the right for the first block, but goes to the logical end on the left in the second.

```html live-sample___text-align
<div class="container">
  <div class="inner physical">Aligned text</div>
  <div class="inner logical">Aligned text</div>
</div>
```

```css hidden live-sample___text-align
body {
  font: 1.2em / 1.5 sans-serif;
}

.container {
  display: flex;
}

.inner {
  width: 200px;
  border: 2px dotted grey;
  padding: 10px;
}
```

```css live-sample___text-align
.inner {
  direction: ltr;
}

.physical {
  text-align: right;
}

.logical {
  text-align: end;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Floating_and_positioning)

This works more consistently when using box alignment that uses start and end rather than physical directions for alignment.
