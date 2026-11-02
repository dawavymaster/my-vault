---
title: MDN — `position-area` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46d8fe8963aeac8fb5a0aff223e7986e8c23cbdf0472100aa7cabc9c147755fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2044
---

# MDN — `position-area` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md) · [Intrinsic size](../glossary/Glossary-Intrinsic_Size--27e9e83334.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-area/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-area/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.position-area`

## Reference text

The **`position-area`** [CSS](Web-CSS--2f6ea8623d.md) property enables an anchor-positioned element to be positioned relative to the edges of its associated anchor element by placing the positioned element on one or more tiles of an implicit 3x3 grid, where the anchoring element is the center cell.

`position-area` provides a convenient alternative to tethering and positioning an element relative to its anchor via [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) and the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function. The grid-based concept solves the common use-case of positioning the edges of the positioned element's containing block relative to the edges of its default anchor element.

If an element does not have a default anchor element, or is not an absolutely-positioned element, this property has no effect.

> [!NOTE]
> This property was originally named and supported in Chromium browsers as `inset-area`, with the same property values. Both property names will be supported for a short while, for backwards compatibility purposes.

## Syntax

```css
/* Default value */
position-area: none;

/* Two <position-area> keywords defining a single specific tile */
position-area: top left;
position-area: start end;
position-area: block-start center;
position-area: inline-start block-end;
position-area: x-start y-end;
position-area: center self-y-end;

/* Two <position-area> keywords spanning two tiles */
position-area: top span-left;
position-area: center span-start;
position-area: inline-start span-block-end;
position-area: y-start span-x-end;

/* Two <position-area> keywords spanning three tiles */
position-area: top span-all;
position-area: block-end span-all;
position-area: self-x-start span-all;

/* One <position-area> keyword with an implicit second <position-area> keyword  */
position-area: top; /* equiv: top span-all */
position-area: inline-start; /* equiv: inline-start span-all */
position-area: center; /* equiv: center center */
position-area: span-all; /* equiv: span-all span-all */
position-area: end; /* equiv: end end */

/* Global values */
position-area: inherit;
position-area: initial;
position-area: revert;
position-area: revert-layer;
position-area: unset;
```

### Values

The property value is two `<position-area>` keyterms, or the keyword `none`. If only one `<position-area>` keyterm is provided, the second keyterm is implied.

- [`<position-area>`](Web-CSS-Reference-Values-position-area_value--82c26edf35.md)
  - : Specifies the area of the position area grid on which to place selected positioned elements.

- `none`
  - : No position area is set.

## Description

The `position-area` property provides an alternative to the `anchor()` function for positioning elements relative to anchors. `position-area` works on the concept of a 3x3 grid of tiles, called the **position-area grid**, with the anchor element being the center tile:

[Source image: The position-area grid, as described below](https://developer.mozilla.org/shared-assets/images/diagrams/css/anchor-positioning/position-area.svg)

The grid tiles are broken up into rows and columns:

- The three rows are represented by the [physical values](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) `top`, `center`, and `bottom`. They also have [logical equivalents](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) such as `block-start`, `center`, and `block-end`, and [coordinate equivalents](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) — `y-start`, `center`, and `y-end`.
- The three columns are represented by the physical values `left`, `center`, and `right`. They also have logical equivalents such as `inline-start`, `center`, and `inline-end`, and coordinate equivalents — `x-start`, `center`, and `x-end`.

The dimensions of the center tile are defined by the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) of the anchor element, while the dimensions of the grid's outer edge are defined by the positioned element's containing block.

The [`<position-area>`](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) value is composed of one or two keywords, which define the region of the grid the positioned element should be placed inside. To be exact, the containing block of the positioned element is set to the grid area.

For example:

- You can specify a row value and a column value to place the positioned element in a single, specific grid square — for example, `top left` (logical equivalent `start start`) or `bottom center` (logical equivalent `end center`) will place the positioned element in the top-right or bottom-center square.
- You can specify a row or column value plus a `span-*` value to span two or three cells. The first value specifies the row or column to place the positioned element in, placing it initially in the center, and the other one specifies the other tiles of that row or column to span. For example:
  - `top span-left` causes the positioned element to be placed in the center of the top row, and span across the center and left tiles of that row.
  - `block-end span-inline-end` causes the positioned element to be placed in the center of the block end row, and span across the center and inline end tiles of that row.
  - `bottom span-all` and `y-end span-all` cause the positioned element to be placed in the center of the bottom row, and span across three cells, in this case the left, center, and right tiles of the bottom row.

For detailed information on anchor features, usage, and the `position-area` property, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide, specifically the section on [setting a `position-area`](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

### Adjusted default behavior

When a [`<position-area>`](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) value is set on a positioned element, some of its properties will have their default behavior adjusted to provide a good default alignment.

#### Self-alignment property `normal` value

The `normal` value of the self-alignment properties, including [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md), and [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md), behaves as either `start`, `end`, or [`anchor-center`](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md). Which value a self-alignment property defaults to depends on the positioning of the element:

- If the `position-area` value specifies the center region in an axis, the default alignment in that axis is `anchor-center`.
- Otherwise, the behavior is the opposite of the region specified by the `position-area` property. For example, if the `position-area` value specifies the start region of its axis, the default alignment in that axis is `end`.

For example, if the `writing-mode` is set to `horizontal-tb`, `position-area: top span-x-start` causes the positioned element to be placed in the center of the top row, and span across the center and start tiles of that row. In this case, the self-alignment properties will default to `align-self: end` and `justify-self: anchor-center`.

#### inset properties and values

When an anchor-positioned element is positioned using the `position-area` property, any [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) set, such as [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) or [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end), specify offsets from the position-area. Some other property values, like [`max-block-size: 100%`](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md), will also be relative to the position-area. Any inset properties set or defaulting to `auto` will behave as if their value was set to `0`.

### An aside on positioned element width

If the positioned element does not have a specific size set on it, its size will default to its [intrinsic size](../glossary/Glossary-Intrinsic_Size--27e9e83334.md), but it will also be affected by the size of the position-area grid.

If the positioned element is placed in a single top-center, bottom-center, or center-center cell, its block size will be the same as the anchor's containing block size, growing up, down, or in both directions respectively. The positioned element will align with the specified grid square but adopt the same width as the anchor element. However, it won't allow its content to overflow — its minimum `width` will be its `min-content` (as defined by the width of its longest word).

If the positioned element is placed in any other single grid square (say with `position-area: top left`) or is set to span two or more grid squares (for example using `position-area: bottom span-all`), it will align with the specified grid area but behave as if it has a [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) of `max-content` set on it. It is being sized according to its containing block size, which is the size imposed on it when it was set to `position: fixed`. It will stretch as wide as the text content, although it may also be constrained by the edge of the `<body>`.

### Using `position-area` to position popovers

When using `position-area` to position [popovers](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md), be aware that the used value of `auto` [inset](../glossary/Glossary-Inset_properties--f13a06a25a.md) and [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) properties resolves to `0` on any element that has a `position-area` value set other than `none`. This means that [the default styles for popovers](https://html.spec.whatwg.org/multipage/rendering.html#flow-content-3:~:text=%5Bpopover%5D%20%7B) will not conflict with the position you are trying to set via `position-area`.

This is not the case with the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function — see [Using `anchor()` to position popovers](Web-CSS-Reference-Values-anchor--2ea48a8528.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

## Examples

### Basic example

In this example, a positioned element is tethered and positioned relative to its associated anchor using the `position-area` property.

#### HTML

The HTML includes a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md). The `<p>` will be positioned relative to the `<div>` with CSS. We also include a style block that will be made visible. All elements are set to be directly editable via the [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute.

```html-nolint
<div class="anchor" contenteditable="true">⚓︎</div>

<p class="positionedElement" contenteditable="true">This can be edited.</p>

<style contenteditable="true">.positionedElement {
    position-area: top center;
  }
</style>
```

#### CSS

We convert the `<div>` to an anchor element with the [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) property. We then associate the absolutely-positioned `<p>` with it by setting its [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) value to the same anchor name.

We set the initial `position-area` value to `top center`. This value is set on a `p` selector, so the value has less [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) than any value added to the `<style>` block's `.positionedElement` [class selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors). As a result, you can override the initial `position-area` value by setting a `position-area` value inside the style block.

```css
.anchor {
  anchor-name: --infobox;
  background: palegoldenrod;
  font-size: 3em;
  width: fit-content;
  border: 1px solid goldenrod;
  margin: 100px auto;
}

p {
  position: absolute;
  position-anchor: --infobox;
  position-area: top center;
  margin: 0;
  background-color: darkkhaki;
  border: 1px solid darkolivegreen;
}

style {
  display: block;
  white-space: pre;
  font-family: monospace;
  background-color: #ededed;
  -webkit-user-modify: read-write-plaintext-only;
  line-height: 1.5;
  padding: 10px;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

Try changing the amount of text in the anchor-positioned element to see how it grows. Also, try changing the value of the `position-area` property to something else, like `center`.

### `position-area` value comparison

This demo creates an anchor and tethers a positioned element to it. It also provides a drop-down menu allowing you to choose various `position-area` values to apply to the positioned element, to see their effect. One of the options causes a text field to appear that enables you to enter a custom value. Finally, a checkbox is provided to turn `writing-mode: vertical-lr` on and off, allowing you to observe how `position-area` value effects differ across different writing modes.

#### HTML

In the HTML, we specify two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, one with a class of `anchor` and one with a class of `infobox`. These are intended to be the anchor element and the positioned element we will associate with it, respectively. We've included the `contenteditable` attribute on both, making them directly editable.

We've also included two forms that contain the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) and [`<input type="text">`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md) elements for setting different `position-area` values, and the [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) element for toggling the vertical [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) on and off. The code for these, along with the JavaScript, has been hidden for the sake of brevity.

```html
<div class="anchor" contenteditable>⚓︎</div>

<div class="infobox">
  <p contenteditable>You can edit this text.</p>
</div>
```

```html hidden
<form id="position-area-form">
  <div>
    <label for="position-area-select">Choose a position-area:</label>
    <select id="position-area-select" name="position-area-select">
      <optgroup label="Enter custom value">
        <option>Custom</option>
      </optgroup>
      <optgroup label="Physical, single tile">
        <option selected>top left</option>
        <option>bottom right</option>
      </optgroup>
      <optgroup label="Physical, span two">
        <option>bottom span-right</option>
        <option>left span-top</option>
      </optgroup>
      <optgroup label="Physical, span all">
        <option>top</option>
        <option>left</option>
      </optgroup>
      <optgroup label="Logical, single tile">
        <option>start center</option>
        <option>inline-start block-end</option>
      </optgroup>
      <optgroup label="Logical, span two">
        <option>start span-end</option>
        <option>center span-start</option>
        <option>inline-start span-block-end</option>
        <option>span-block-start center</option>
      </optgroup>
      <optgroup label="Logical, span all">
        <option>start span-all</option>
        <option>block-end</option>
      </optgroup>
      <optgroup label="Coordinates, single tile">
        <option>x-start center</option>
        <option>x-end y-end</option>
      </optgroup>
      <optgroup label="Coordinates, span two">
        <option>center span-y-start</option>
        <option>y-start span-x-end</option>
      </optgroup>
      <optgroup label="Coordinates, span all">
        <option>x-start span-all</option>
        <option>y-end</option>
      </optgroup>
    </select>
  </div>
  <div id="position-area-custom-container">
    <label for="position-area-custom">Enter a custom position-area:</label
    ><br />
    <input type="text" id="position-area-custom" name="position-area-custom" />
  </div>
</form>

<form id="writing-mode-form">
  <label for="writing-mode-checkbox">writing-mode: vertical-lr</label><br />
  <input
    type="checkbox"
    id="writing-mode-checkbox"
    name="writing-mode-checkbox" />
</form>
```

#### CSS

In the CSS, we first declare the `anchor` `<div>` as an anchor element by setting an anchor name on it via the [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) property.

The positioned element is associated with the anchor element by setting its anchor name as the value of the positioned element's [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property. We also give it an initial position with `position-area: top left`; this will be overridden when new values are selected from the `<select>` menu. Finally, we set its [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) to `0.8`, so that when the positioned element is given a `position-area` value that places it over the top of the anchor, you can still see the elements' position relative to one another.

```css hidden
.anchor {
  font-size: 1.8rem;
  text-align: center;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  min-width: 50px;
  min-height: 50px;
  line-height: 50px;
  border-radius: 10px;
  border: 1px solid black;
  padding: 3px;
}

html {
  height: 100%;
}

body {
  margin: 0;
  width: 100vw;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}

form {
  background: white;
  border: 1px solid black;
  padding: 5px;
  position: fixed;
}

#position-area-form {
  top: 0;
  right: 2px;
}

#position-area-form div:last-child {
  margin-top: 10px;
}

#position-area-form div :last-child {
  margin-top: 5px;
}

#writing-mode-form {
  bottom: 0;
  left: 2px;
  writing-mode: horizontal-tb;
}

#position-area-custom-container {
  display: none;
}

.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 5px 2px;
  border-radius: 5px;
  font-size: 1rem;
  box-sizing: border-box;
}
```

```css
.anchor {
  anchor-name: --my-anchor;
}

.infobox {
  position-anchor: --my-anchor;
  position: fixed;
  opacity: 0.8;
  position-area: top left;
}
```

```js hidden
const anchorContainer = document.querySelector("body");
const infobox = document.querySelector(".infobox");

const positionAreaForm = document.querySelector("#position-area-form");
const selectElem = document.querySelector("select");
const inputElemContainer = document.querySelector(
  "#position-area-custom-container",
);
const inputElem = document.querySelector("#position-area-custom");
const checkboxElem = document.querySelector("#writing-mode-checkbox");

// Stop form from submitting when enter is pressed on it
positionAreaForm.addEventListener("submit", (e) => {
  e.preventDefault();
});

// Update positioned element position-area to value selected in drop-down
selectElem.addEventListener("change", () => {
  const area = selectElem.value;

  if (area === "Custom") {
    // Show the custom value input field
    inputElemContainer.style.display = "block";
  } else {
    // Hide the custom value input field
    inputElemContainer.style.display = "none";
    // Set the position-area to the value chosen in the select box
    infobox.style.positionArea = area;
  }
});

// Update positioned element position-area to entered custom value
inputElem.addEventListener("change", () => {
  const customArea = inputElem.value;

  // Set the position-area to the value in the input box
  infobox.style.positionArea = customArea;
});

// Change writing-mode to match checkbox setting
checkboxElem.addEventListener("change", () => {
  if (checkboxElem.checked) {
    anchorContainer.style.writingMode = "vertical-lr";
  } else {
    anchorContainer.style.writingMode = "horizontal-tb";
  }
});
```

#### Result

The result is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

Try selecting new `position-area` values from the `<select>` menu to see the effect they have on the position of the infobox. Select the "Custom" value and try entering some custom `position-area` values into the text input to see their effect. Add text to the anchor and the anchor positioned elements to see how the anchor positioned element grows based on the `position-area` value. Finally, check the checkbox and then experiment with different `position-area` values to see which ones give the same result across different writing modes, and which ones give different results.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

## See also

- [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md)
- [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
- The [`anchor()`](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function
- The [`<position-area>`](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) value
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
- [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
