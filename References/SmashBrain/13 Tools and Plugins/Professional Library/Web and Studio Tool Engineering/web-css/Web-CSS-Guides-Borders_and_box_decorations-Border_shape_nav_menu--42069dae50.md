---
title: MDN — Creating an irregular nav menu with border-shape
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations/Border_shape_nav_menu
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb558a8536499f543ddc64c651c5e03aa1efba79e6905755eb8ab599fb0b0138
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 780
---

# MDN — Creating an irregular nav menu with border-shape

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [Positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [`border-shape` CSS property](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations/Border_shape_nav_menu) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/borders_and_box_decorations/border_shape_nav_menu/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/borders_and_box_decorations/border_shape_nav_menu/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The CSS [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) property can be applied to elements to create precisely-shaped containers such as speech bubbles, abstract tooltip designs, and more, enabling many new creative ideas to be put into production without the need for workarounds or hacks. You can learn all about the property and see basic examples in action on the property reference page.

In this guide, we show you how to use `border-shape` to create an irregular animated navigation menu with each nav item shaped like a jigsaw piece.

## Defining the nav menu markup

Our HTML is fairly typical for a navigation menu — a list of links.

```html live-sample___jigsaw-example
<ul>
  <li><a href="#">One</a></li>
  <li><a href="#">Two</a></li>
  <li><a href="#">Three</a></li>
  <li><a href="#">Four</a></li>
</ul>
```

## Setting the basic page styles

The basic page setup styles are as follows. We apply some rudimentary font styles, use [height](Web-CSS-Reference-Properties-height--40f535d07f.md) to cause the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) to fill the viewport, and use [flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) to place the nav menu in the center of the screen.

```css live-sample___jigsaw-example
* {
  box-sizing: border-box;
}

html {
  height: 100%;
  font-family: "Helvetica", "Arial";
  font-size: 1.2rem;
}

body {
  margin: 0;
  height: inherit;
  display: flex;
  justify-content: center;
  align-items: center;
}
```

## Applying the general nav styles

First, we style the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) by removing the default [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) and [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) and setting a [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of `flex` to lay out the contained [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements in a row. We then set a [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) value of `0` and apply a [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md), so that when the `<ul>` state changes, a change in the `gap` value animates smoothly.

```css live-sample___jigsaw-example
ul {
  list-style-type: none;
  padding: 0;
  display: flex;
  gap: 0;
  transition: gap 0.6s;
}
```

Next, we style the `<li>` elements. We want each nav item to be square, so we set an equal [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](Web-CSS-Reference-Properties-height--40f535d07f.md).

```css live-sample___jigsaw-example
li {
  width: 160px;
  height: 160px;
}
```

Next, we style the [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements inside the list items. We start by removing the default [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) and setting the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) to `black`. We then set a `width` and `height` of `100%` to make the `<a>` elements fill the full area of the `<li>` elements, then use [flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) to center their text horizontally and vertically.

We then set [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) and [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) properties on the links, plus a `transition` so that any property value changes are animated smoothly when the element's state changes.

```css live-sample___jigsaw-example
a {
  text-decoration: none;
  color: black;
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;

  box-shadow:
    2px 0px 2px rgb(0 0 0 / 0.5),
    inset 3px 3px 3px rgb(255 255 255 / 0.5);
  text-shadow: 1px 1px 1px rgb(0 0 0 / 0.5);
  transition: all 0.6s;
}
```

We then give each jigsaw piece a different color:

```css live-sample___jigsaw-example
li:nth-child(1) a {
  background-color: #2de1fc;
}

li:nth-child(2) a {
  background-color: #2afc98;
}

li:nth-child(3) a {
  background-color: #09e85e;
}

li:nth-child(4) a {
  background-color: #16c172;
}
```

## Handling the border shape

Now it's time to set the `border-shape` for each nav item to get the jigsaw piece look we are after. For variety, we've shaped each odd-numbered `<a>` element like a downwards-pointing jigsaw-piece, and each even-numbered `<a>` element like an upwards-pointing jigsaw-piece:

```css live-sample___jigsaw-example
li:nth-child(even) a {
  border-shape: shape(
      from 0% 0%,
      hline to 33%,
      arc by 33% 0% of 16% 20% small cw,
      hline to 100%,
      line to 100% 33%,
      arc by 0% 33% of 20% 16% small cw,
      line to 100% 100%,
      hline to 66%,
      arc by -33% 0% of 16% 20% small ccw,
      hline to 0%,
      line to 0% 66%,
      arc by 0% -33% of 20% 16% small ccw,
      close
    )
    content-box;
}

li:nth-child(odd) a {
  border-shape: shape(
      from 0% 0%,
      hline to 33%,
      arc by 33% 0% of 16% 20% small ccw,
      hline to 100%,
      line to 100% 33%,
      arc by 0% 33% of 20% 16% small cw,
      line to 100% 100%,
      hline to 66%,
      arc by -33% 0% of 16% 20% small cw,
      hline to 0%,
      line to 0% 66%,
      arc by 0% -33% of 20% 16% small ccw,
      close
    )
    content-box;
}
```

This immediately creates an issue — the notches on the jigsaw pieces that extend out from the original `<a>` area aren't filled by the `<a>` elements' background colors.

There is a solution to this problem. We've deliberately included the `content-box` `<geometry-box>` value after each `shape()` function in the previous two rules. This means the shapes will be drawn relative to the elements' content boxes, and any applied `padding` won't be set inside the shape. Instead, the padding will be placed outside the shape, causing it to get smaller and forcing the background color to fill up the notches.

The required `padding` is set like so:

```css live-sample___jigsaw-example
a {
  padding: 24px;
}
```

> [!NOTE]
> You can see what the background problem looks like by inspecting the [live example](#result) in your browser's developer tools and disabling the `padding` applied to the `<a>` elements.

The `padding` causes the jigsaw pieces to get smaller, so there are gaps between them. We want them to touch initially, so we set a large negative [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md) value on each list item to bring them together:

```css live-sample___jigsaw-example
li {
  margin-right: -47px;
}
```

A side-effect of this `margin-right` setting is that all of the `<li>` items are moved to the right, so the nav menu is no longer horizontally centered. To fix this, we use [relative positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) to move the `<ul>` back to the left:

```css live-sample___jigsaw-example
ul {
  position: relative;
  right: 23.5px;
}
```

Finally, we apply some style updates on `:hover` and `:focus` that, when combined with the `transition` properties we set earlier, produce some animated effects on interaction with the nav items. We increase the `gap` set on the `<ul>` flexbox layout when it is hovered over or focused. To handle the focus state, we use the [:has](Web-CSS-Reference-Selectors--has--96d5097472.md) pseudo-class to select the entire `<ul>` when any `<a>` inside it is focused.

```css live-sample___jigsaw-example
ul:hover,
ul:has(a:focus) {
  gap: 30px;
}
```

We then set an increased `brightness` [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md), [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale) factor, and outer `box-shadow` on the `<a>` elements themselves when they are hovered over or focused, making them appear brighter and raised up on interaction.

```css live-sample___jigsaw-example
a:hover,
a:focus {
  filter: brightness(1.2);
  scale: 1.1;
  box-shadow:
    5px 0px 10px rgb(0 0 0 / 0.5),
    inset 3px 3px 3px rgb(255 255 255 / 0.5);
}
```

## Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations/Border_shape_nav_menu)

Hover over or focus the nav items to see the animated effects. Note how naturally the different applied effects work with the `border-shape` values.

```css hidden live-sample___jigsaw-example
@supports not (border-shape: circle(50%)) {
  body::before {
    content: "Your browser does not support the 'border-shape' property.";
    font-family: sans-serif;
    background-color: wheat;
    padding: 1rem 0;
    text-align: center;

    z-index: 1;
    position: fixed;
    inset: 40% 0 auto;
  }
}
```

## See also

- [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md)
- [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) module
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
- [border-shape: the future of the non-rectangular web](https://una.im/border-shape) by Una Kravets (2026)
- [Get Ready For the Powerful CSS border-shape Property!](https://css-tricks.com/get-ready-for-the-powerful-css-border-shape-property/) on CSS Tricks (2026)
