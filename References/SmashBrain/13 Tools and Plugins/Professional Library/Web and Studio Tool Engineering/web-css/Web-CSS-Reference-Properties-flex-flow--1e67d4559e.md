---
title: MDN — `flex-flow` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6c02fbbc4544a38d2d3fbb6604ef7c20c0b4f1380d35a05c36aa0cb7d387c23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 324
---

# MDN — `flex-flow` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [Ordering flex items](Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md) · [`flex-direction` CSS property](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) · [`flex-wrap` CSS property](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flex-flow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flex-flow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.flex-flow`

## Reference text

The **`flex-flow`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property specifies the direction of a flex container, as well as its wrapping behavior.

[MDN InteractiveExample — CSS Demo: flex-flow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow)

```css interactive-example-choice
flex-flow: row wrap;
```

```css interactive-example-choice
flex-flow: row-reverse nowrap;
```

```css interactive-example-choice
flex-flow: row wrap balance;
```

```css interactive-example-choice
flex-flow: column wrap-reverse;
```

```css interactive-example-choice
flex-flow: column wrap;
```

```css interactive-example-choice
flex-flow: column balance wrap;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    <div>Item One</div>
    <div>Item Two</div>
    <div>Item Three</div>
    <div>Item Four</div>
    <div>Item Five</div>
    <div>Item Six</div>
    <div>Item Seven</div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 1px solid #c5c5c5;
  width: 80%;
  max-height: 300px;
  display: flex;
}

#example-element > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
  width: 60px;
  margin: 5px 10px;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
- [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md)

## Syntax

```css
/* flex-flow: <'flex-direction'> */
flex-flow: row;
flex-flow: row-reverse;
flex-flow: column;
flex-flow: column-reverse;

/* flex-flow: <'flex-wrap'> */
flex-flow: nowrap;
flex-flow: wrap;
flex-flow: wrap-reverse;
flex-flow: wrap balance;
flex-flow: balance wrap-reverse;

/* flex-flow: <'flex-direction'> and <'flex-wrap'> */
flex-flow: row nowrap;
flex-flow: column wrap;
flex-flow: column-reverse wrap-reverse;
flex-flow: row-reverse balance wrap

/* Global values */
flex-flow: inherit;
flex-flow: initial;
flex-flow: revert;
flex-flow: revert-layer;
flex-flow: unset;
```

### Values

This property is specified as a space-separated list of keywords of the following types:

- [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
  - : A keyword specifying the main axis and direction of how flex items are placed in the flex container.
- [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md)
  - : One or two keywords specifying whether flex items can wrap onto multiple lines, and, if wrapping is allowed, sets the direction that lines are stacked and whether they are balanced.

## Description

The `flex-flow` shorthand property specifies the [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) and [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md) properties, defining the direction of a flex container and its wrapping behavior. It can also define flex items to be balanced when wrapping is allowed.

For example, `column-reverse wrap` will set the main-axis to the block direction with a reversed main-start and main-end, with flex items being allowed to wrap, creating new lines if needed.

```css
.container {
  flex-flow: column-reverse wrap;
}
```

To distribute the flex items evenly across each flex line, you can include the `flex-wrap` keyword [`balance`](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md) in addition to `wrap`:

```css
.container {
  flex-flow: column-reverse wrap balance;
}
```

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow)

## Examples

### Basic usage

This example demonstrates using the `flex-flow` shorthand on a flex container so the items are laid out backwards across multiple rows.

#### HTML

We include a list of words in alphabetical order:

```html
<ul>
  <li>Alphabet</li>
  <li>Banana</li>
  <li>Crayons</li>
  <li>Dinosaurs</li>
  <li>Eggplant</li>
  <li>Foundation</li>
  <li>Ghosts</li>
  <li>Happy</li>
  <li>Igloo</li>
  <li>Janitors</li>
  <li>Kittens</li>
  <li>Lasso</li>
  <li>Magic 8-ball</li>
  <li>Nincompoop</li>
  <li>Orange</li>
  <li>Petunia</li>
  <li>Quality</li>
  <li>Rancid</li>
  <li>Shoelace</li>
  <li>Terydactyl</li>
  <li>Umbrella</li>
  <li>Valentine</li>
  <li>Westward</li>
  <li>Xylophone</li>
</ul>
```

#### CSS

We set the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) to be a flex container with the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property, define a [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), add a [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) so there is some room between flex items and flex lines, and then set the `flex-flow` to wrap the items in reverse order. Additional CSS has been hidden for brevity.

```css
ul {
  display: flex;
  width: 31em;
  gap: 1em;

  flex-flow: row-reverse wrap-reverse;
}
```

```css hidden
ul {
  list-style: none;
  border: 1px solid;
  font-family: sans-serif;
}
li {
  font-size: 1.25rem;
  padding: 5px;
  border: 1px solid;
  background-color: lightpink;
}
li:nth-of-type(even) {
  background-color: lightgreen;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-flow)

## See also

- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Ordering flex items](Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md)
