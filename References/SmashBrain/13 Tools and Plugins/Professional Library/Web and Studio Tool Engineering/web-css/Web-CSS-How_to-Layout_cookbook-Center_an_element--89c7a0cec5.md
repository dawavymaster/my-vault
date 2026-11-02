---
title: MDN — Center an element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Center_an_element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1df7c13f8ef9a9c04e1640e66ec6ecc98a2f278d7c0b2bf811e218eb4e4d6b6a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — Center an element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [`align-items` CSS property](Web-CSS-Reference-Properties-align-items--a05351cdc5.md) · [`align-self` CSS property](Web-CSS-Reference-Properties-align-self--da11feb303.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Center_an_element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/center_an_element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/how_to/layout_cookbook/center_an_element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

In this recipe, you will see how to center one box inside another by using [flexbox](#using_flexbox) and [grid](#using_grid), centering content both horizontally and vertically.

[Source image: an element centered inside a larger box](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Center_an_element/cookbook-center.png)

## Requirements

To place an item into the center of another box horizontally and vertically.

## Recipe

Click "Play" in the code blocks below to edit the example in the MDN Playground:

```html live-sample___center-example
<div class="container">
  <div class="item">I am centered!</div>
</div>
```

```css live-sample___center-example
.item {
  border: 2px solid rgb(95 97 110);
  border-radius: 0.5em;
  padding: 20px;
  width: 10em;
}

.container {
  border: 2px solid rgb(75 70 74);
  border-radius: 0.5em;
  font: 1.2em sans-serif;

  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Center_an_element)

## Using flexbox

To center a box within another box, first turn the containing box into a [flex container](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) by setting its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `flex`. Then set [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md) to `center` for vertical centering (on the block axis) and [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) to `center` for horizontal centering (on the inline axis). And that's all it takes to center one box inside another!

### HTML

```html
<div class="container">
  <div class="item">I am centered!</div>
</div>
```

### CSS

```css
div {
  border: solid 3px;
  padding: 1em;
  max-width: 75%;
}

.item {
  border: 2px solid rgb(95 97 110);
  border-radius: 0.5em;
  padding: 20px;
  width: 10em;
}

.container {
  height: 8em;
  border: 2px solid rgb(75 70 74);
  border-radius: 0.5em;
  font: 1.2em sans-serif;

  display: flex;
  align-items: center;
  justify-content: center;
}
```

We set a height for the container to demonstrate that the inner item is indeed vertically centered within the container.

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Center_an_element)

Instead of applying `align-items: center;` on the container, you can also vertically center the inner item by setting [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) to `center` on the inner item itself.

## Using grid

Another method you can use for centering one box inside another is to first make the containing box a [grid container](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) and then set its [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md) property to `center` to center align its items on both the block and inline axes.

### HTML

```html
<div class="container">
  <div class="item">I am centered!</div>
</div>
```

### CSS

```css
div {
  border: solid 3px;
  padding: 1em;
  max-width: 75%;
}

.item {
  border: 2px solid rgb(95 97 110);
  border-radius: 0.5em;
  padding: 20px;
  width: 10em;
}

.container {
  height: 8em;
  border: 2px solid rgb(75 70 74);
  border-radius: 0.5em;
  font: 1.2em sans-serif;

  display: grid;
  place-items: center;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/How_to/Layout_cookbook/Center_an_element)

Instead of applying `place-items: center;` on the container, you can achieve the same centering by setting [place-content: center;](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md) on the container or by applying either [place-self: center](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md) or [margin: auto;](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) on the inner item itself.

## Resources on MDN

- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [CSS box alignment guide](Web-CSS-Guides-Box_alignment--002ccb327f.md)
