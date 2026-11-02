---
title: MDN — Basic concepts of logical properties and values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d7a90153da0a65bd9b3cb12ce2e0ee26d56674bd1ea65a9e194ef26049284fa3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 662
---

# MDN — Basic concepts of logical properties and values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`align-self` CSS property](Web-CSS-Reference-Properties-align-self--da11feb303.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/basic_concepts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/basic_concepts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS logical properties and values module](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) defines flow-relative mappings for many of the [physical properties](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties) and values in CSS. This article discusses this module, and explains [flow relative values](https://developer.mozilla.org/en-US/docs/Glossary/flow%20relative%20values) and properties.

## Why are logical properties useful

CSS 2.1 and earlier had sized things according to the physical dimensions of the screen. Therefore we describe boxes as having a [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](Web-CSS-Reference-Properties-height--40f535d07f.md), position items from the `top` and `left`, assign borders, margin, and padding to the `top`, `right`, `bottom`, `left`, etc. The Logical properties and values module defines mappings for these [physical properties](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties) and values to their logical, or flow relative, counterparts — e.g., `start` and `end` as opposed to `left` and `right`/`top` and `bottom`.

These mappings are very useful for sites that get translated into languages with a different writing mode than the original layout. For example, with a CSS grid layout, if the grid container has a width applied with the [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) and [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) properties used to align the grid items, as these properties are flow relative, the `justify-self: start` aligns the item to the start on the inline dimension, and `align-self: start` does the same on the block dimension.

[Source image: A grid in a horizontal writing mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts/grid-horizontal-width-sm.png)

If the writing mode of this component is changed to `vertical-rl` using the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property, the alignment continues to work in the same way. The inline dimension will run vertically and the block dimension horizontally. The grid doesn't look the same, however, as the width assigned to the container is a horizontal measure, a measure tied to the physical and not the logical or flow relative running of the text.

[Source image: A grid in vertical writing mode.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts/grid-vertical-width-sm.png)

If instead of the `width` property, the logical property [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) is used, the component will work the same way no matter which writing mode it is displayed using.

[Source image: A grid layout in vertical writing mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts/grid-vertical-inline-size-small.png)

You can try this out in the live example below. Change `writing-mode` from `vertical-rl` to `horizontal-tb` on `.grid` to see how the different properties change the layout.

```html live-sample___intro-grid-example
<div class="grid">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
  <div>Four</div>
</div>
```

```css hidden live-sample___intro-grid-example
body {
  font: 1.2em / 1.5 sans-serif;
}

.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-auto-rows: minmax(100px, auto);
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
}

.grid > * {
  border-radius: 5px;
  border: 2px solid rgb(96 139 168 / 0.4);
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
}

.grid :nth-child(1) {
  align-self: start;
}

.grid :nth-child(2) {
  justify-self: end;
}
```

```css live-sample___intro-grid-example
.grid {
  writing-mode: vertical-rl;
  inline-size: 400px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts)

When working with a site in a writing mode other than a horizontal, top-to-bottom one, or when using writing modes for creative reasons, being able to relate to the flow of the content makes a lot of sense.

## Block and inline dimensions

A key concept of working with flow relative properties and values is the two dimensions of block and inline. CSS layout methods such as flexbox and grid layout use the concepts of `block` and `inline` rather than `right` and `left`/`top` and `bottom` when aligning items.

The `inline` dimension is the dimension along which a line of text runs in the writing mode in use. Therefore, in an English document with the text running horizontally left-to-right, or an Arabic document with the text running horizontally right-to-left, the inline dimension is _horizontal_. Switch to a vertical writing mode (e.g., a Japanese document) and the inline dimension is now _vertical_, as lines in that writing mode run vertically.

The block dimension is the other dimension, and the direction in which blocks — such as paragraphs — display one after the other. In English and Arabic, these run vertically, whereas in any vertical writing mode these run horizontally.

The below diagram shows the inline and block directions in a horizontal writing mode:

[Source image: diagram showing the inline axis running horizontally, block axis vertically.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts/mdn-horizontal.png)

This diagram shows block and inline in a vertical writing mode:

[Source image: Diagram showing the block axis running horizontally the inline axis vertically.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Basic_concepts/mdn-vertical.png)

## See also

- [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [Box alignment in flex layout](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md)
- [Understanding logical properties and values](https://www.smashingmagazine.com/2018/03/understanding-logical-properties-values/) on Smashing Magazine (2018)
