---
title: MDN — `flex-grow` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50598318d8af6104858aae052060d39fd9e3821b70306f23528750d9b448fae6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 699
---

# MDN — `flex-grow` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [Controlling ratios of flex items along the main axis](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md) · [`flex` CSS property](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flex-grow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flex-grow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.flex-grow`

## Reference text

The **`flex-grow`** [CSS](Web-CSS--2f6ea8623d.md) property sets the flex grow factor, which specifies how much of the flex container's [**positive free space**](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md), if any, should be assigned to the flex item's [main size](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md).

When the flex-container's main size is larger than the combined main sizes of its flex items, this positive free space can be distributed among the flex items, with each item's growth being their growth factor value as a proportion of the sum total of all the flex items' flex grow factors.

> [!NOTE]
> It is recommended to use the [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) shorthand with a keyword value like `auto` or `initial` instead of setting `flex-grow` on its own. The [keyword values](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) expand to reliable combinations of `flex-grow`, [flex-shrink](Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md), and [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md), which help to achieve the commonly desired flex behaviors.

[MDN InteractiveExample — CSS Demo: flex-grow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)

```css interactive-example-choice
flex-grow: 1;
```

```css interactive-example-choice
flex-grow: 2;
```

```css interactive-example-choice
flex-grow: 3;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">I grow</div>
  <div>Item Two</div>
  <div>Item Three</div>
</section>
```

```css interactive-example
.default-example {
  border: 1px solid #c5c5c5;
  width: auto;
  max-height: 300px;
  display: flex;
}

.default-example > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
  margin: 10px;
  flex-grow: 1;
  flex-shrink: 1;
  flex-basis: 0;
}
```

## Syntax

```css
/* <number> values */
flex-grow: 3;
flex-grow: 0.6;

/* Global values */
flex-grow: inherit;
flex-grow: initial;
flex-grow: revert;
flex-grow: revert-layer;
flex-grow: unset;
```

### Values

This property is specified as the following value:

- `<number>`
  - : See [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md). Negative values are invalid. Defaults to 0, which prevents the flex item from growing.

## Description

This property specifies how much of the remaining space in the flex container should be assigned to the item (the flex grow factor).

The [main size](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) is either the width or height of the item, depending on the [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) value.

The remaining space, or positive free space, is the size of the flex container minus the size of all flex items' sizes together. If all sibling items have the same flex grow factor, then all items will receive the same share of remaining space. The common practice is to set `flex-grow: 1`, but setting the flex grow factor for all the flex items to `88`, `100`, `1.2`, or any other value greater than `0` will produce the same result: the value is a ratio.

If the `flex-grow` values differ, the positive free space is distributed according to the ratio defined by the different flex grow factors. The `flex-grow` factor values of all the sibling flex items are added together. The flex container's positive free space, if any, is then divided by that total. The main size of each flex item with a `flex-grow` value greater than `0` will grow by this quotient multiplied by its own growth factor.

For example, if four `100px` flex items are in a `700px` container and the flex items have `flex-grow` factors of `0`, `1`, `2`, and `3`, respectively, the total main size of the four items is `400px`, meaning there is `300px` of positive free space to be distributed. The sum of the four grow factors (`0 + 1 + 2 + 3 = 6`) is equal to six. Therefore, each grow factor is equal to `50px` (`300px / 6`). Each flex item is given 50px of free space multiplied by its `flex-grow` factor — so `0`, `50px`, `100px`, and `150px` respectively. The total flex item sizes become `100px`, `150px`, `200px`, and `250px`, respectively.

`flex-grow` is generally used alongside the other [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) shorthand properties, [flex-shrink](Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md) and [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md). Using the `flex` shorthand property is recommended to ensure all values are set.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)

## Examples

### Setting flex item grow factor

In this example, the sum of six flex-grow factors is equal to eight, meaning each growth-factor value is `12.5%` of the remaining space.

#### HTML

```html
<h1>This is a <code>flex-grow</code> example</h1>
<p>
  A, B, C, and F have <code>flex-grow: 1</code> set. D and E have
  <code>flex-grow: 2</code> set.
</p>
<div id="content">
  <div class="box1">A</div>
  <div class="box2">B</div>
  <div class="box3">C</div>
  <div class="box4">D</div>
  <div class="box5">E</div>
  <div class="box6">F</div>
</div>
```

#### CSS

```css
#content {
  display: flex;
}

div > div {
  border: 3px solid rgb(0 0 0 / 20%);
}

.box1,
.box2,
.box3,
.box6 {
  flex-grow: 1;
}

.box4,
.box5 {
  flex-grow: 2;
  border: 3px solid rgb(0 0 0 / 20%);
}

.box1 {
  background-color: red;
}
.box2 {
  background-color: lightblue;
}
.box3 {
  background-color: yellow;
}
.box4 {
  background-color: brown;
}
.box5 {
  background-color: lightgreen;
}
.box6 {
  background-color: brown;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)

When the six flex items are distributed along the container's main axis, if the sum of the main content of those flex items is less than the size of the container's main axis, the extra space is distributed among the size flex items, with `A`, `B`, `C`, and `F`, each getting `12.5%` of the remaining space and `D` and `E` each getting `25%` of the extra space.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)

## See also

- [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) shorthand
- [Basic Concepts of Flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Controlling Ratios of flex items along the main axis](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md)
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [`flex-grow` is weird. Or is it?](https://css-tricks.com/flex-grow-is-weird/) via CSS-Tricks (2017)
