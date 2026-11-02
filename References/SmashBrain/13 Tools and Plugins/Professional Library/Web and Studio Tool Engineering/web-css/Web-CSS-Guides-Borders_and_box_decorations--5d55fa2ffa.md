---
title: MDN — CSS borders and box decorations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 700b59b16fb8d6bb062a8875f84ad292f5daf0838c5cd550259dd3be6863d019
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 355
---

# MDN — CSS borders and box decorations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Creating an irregular nav menu with border-shape](Web-CSS-Guides-Borders_and_box_decorations-Border_shape_nav_menu--42069dae50.md) · [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/borders_and_box_decorations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/borders_and_box_decorations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-borders-4/`

## Reference text

The **CSS borders and box decorations** module provides properties for adding borders, shaped corners, and box shadows to elements. This module extends borders and box decorations introduced in the [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module, adding [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) and `border-shape` properties, logical [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) properties, longhand properties for the [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property, and properties to create partial borders.

## Borders and box decorations in action

Select a `superellipse()` value from the dropdown menu to change the border shape. Use the slider to change the border radius size. Toggle the checkbox to hide and show the box shadow.

```html hidden
<p>
  <label for="corner-shape-choice"
    >Choose a <code>superellipse()</code> value:</label
  >
  <select id="corner-shape-choice">
    <option>superellipse(infinity)</option>
    <option>superellipse(5)</option>
    <option>superellipse(3)</option>
    <option>superellipse(2)</option>
    <option>superellipse(1.5)</option>
    <option>superellipse(1)</option>
    <option>superellipse(0.5)</option>
    <option>superellipse(0)</option>
    <option>superellipse(-0.5)</option>
    <option selected>superellipse(-1)</option>
    <option>superellipse(-1.5)</option>
    <option>superellipse(-2)</option>
    <option>superellipse(-3)</option>
    <option>superellipse(-5)</option>
    <option>superellipse(-infinity)</option>
  </select>
</p>
<p>
  <label for="radius">Choose a <code>border-radius</code> value:</label>
  <input
    type="range"
    step="5"
    min="0"
    max="100"
    value="30"
    id="radius"
    list="tens" />
  <datalist id="tens">
    <option value="0" label="0"></option>
    <option value="20" label="20px"></option>
    <option value="40" label="40px"></option>
    <option value="60" label="60px"></option>
    <option value="80" label="80px"></option>
    <option value="100" label="100px"></option>
  </datalist>
</p>

<p>
  <input type="checkbox" id="check" />
  <label for="check">Toggle the box-shadow</label>
</p>
<div></div>
```

```css hidden
div {
  width: 100%;
  height: 200px;
  background-color: plum;
  background-image:
    repeating-linear-gradient(transparent 0 19px, #00000022 19px 20px),
    repeating-linear-gradient(to left, transparent 0 19px, #00000022 19px 20px);
}

div {
  box-shadow: 3px 3px 5px rgb(0 0 0 / 0.5);
  border-radius: 30px;
}
body:has(input:checked) div {
  box-shadow: none;
}

@layer page-setup {
  html {
    font-family: "Helvetica", "Arial", sans-serif;
  }
  body {
    max-width: 600px;
    min-width: fit-content;
    margin: 20px auto;
  }
  div {
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: 20px;
  }
  select {
    padding: 3px 5px;
  }
  code {
    font-weight: bolder;
  }
}
```

```js hidden
const rectangle = document.querySelector("div");
const select = document.querySelector("select");
const range = document.getElementById("radius");

function setCornerShape() {
  rectangle.style.cornerShape = select.value;
  rectangle.style.borderRadius = `${range.value}px`;
  rectangle.innerHTML = `<pre>div {
  corner-shape: ${select.value};
  border-radius: ${range.value}px;
}</pre>`;
}

select.addEventListener("change", setCornerShape);
range.addEventListener("input", setCornerShape);
setCornerShape();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations)

## Reference

### Properties

- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
- [border-block-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-color)
- [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md)
- [border-block-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-color)
- [border-block-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-style)
- [border-block-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-width)
- [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)
- [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color)
- [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style)
- [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)
- [border-block-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-style)
- [border-block-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-width)
- [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md)
- [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color)
- [border-bottom-left-radius](Web-CSS-Reference-Properties-border-bottom-left-radius--8e3705b096.md)
- [border-bottom-right-radius](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md)
- [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style)
- [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)
- [border-end-end-radius](Web-CSS-Reference-Properties-border-end-end-radius--f1375da742.md)
- [border-end-start-radius](Web-CSS-Reference-Properties-border-end-start-radius--41bbb667d2.md)
- [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md)
- [border-inline-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-color)
- [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md)
- [border-inline-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-color)
- [border-inline-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-style)
- [border-inline-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-width)
- [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md)
- [border-inline-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-color)
- [border-inline-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-style)
- [border-inline-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-width)
- [border-inline-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-style)
- [border-inline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-width)
- [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md)
- [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color)
- [border-left-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-style)
- [border-left-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)
- [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md)
- [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color)
- [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style)
- [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)
- [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md)
- [border-start-end-radius](Web-CSS-Reference-Properties-border-start-end-radius--e68256a948.md)
- [border-start-start-radius](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md)
- [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md)
- [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color)
- [border-top-left-radius](Web-CSS-Reference-Properties-border-top-left-radius--83168e1540.md)
- [border-top-right-radius](Web-CSS-Reference-Properties-border-top-right-radius--6deb0ec616.md)
- [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style)
- [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [corner-block-end-shape](Web-CSS-Reference-Properties-corner-block-end-shape--fcb54a462d.md)
- [corner-block-start-shape](Web-CSS-Reference-Properties-corner-block-start-shape--9ba92a21fe.md)
- [corner-bottom-left-shape](Web-CSS-Reference-Properties-corner-bottom-left-shape--768f8885a2.md)
- [corner-bottom-right-shape](Web-CSS-Reference-Properties-corner-bottom-right-shape--45977d7bef.md)
- [corner-bottom-shape](Web-CSS-Reference-Properties-corner-bottom-shape--a53dbfb792.md)
- [corner-end-end-shape](Web-CSS-Reference-Properties-corner-end-end-shape--22a2e8d652.md)
- [corner-end-start-shape](Web-CSS-Reference-Properties-corner-end-start-shape--e676fa41bf.md)
- [corner-inline-end-shape](Web-CSS-Reference-Properties-corner-inline-end-shape--393d8864d3.md)
- [corner-inline-start-shape](Web-CSS-Reference-Properties-corner-inline-start-shape--81f1bd7da8.md)
- [corner-left-shape](Web-CSS-Reference-Properties-corner-left-shape--17e0d536fb.md)
- [corner-right-shape](Web-CSS-Reference-Properties-corner-right-shape--c08f1adde8.md)
- [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md)
- [corner-start-end-shape](Web-CSS-Reference-Properties-corner-start-end-shape--0f3597e253.md)
- [corner-start-start-shape](Web-CSS-Reference-Properties-corner-start-start-shape--e7bf9fbbcb.md)
- [corner-top-left-shape](Web-CSS-Reference-Properties-corner-top-left-shape--d4b13f8ed4.md)
- [corner-top-right-shape](Web-CSS-Reference-Properties-corner-top-right-shape--859c48d90a.md)
- [corner-top-shape](Web-CSS-Reference-Properties-corner-top-shape--ba76fa746e.md)

The CSS borders and box decorations module level 4 also introduces the `border-limit`, and `border-clip` properties, along with the `border-clip-bottom`, `border-clip-left`, `border-clip-right`, `border-clip-top` longhand properties. Currently, no browsers support these features. The module also introduces component properties for the well supported [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) and [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) properties, including `border-block-end-radius`, `border-block-start-radius`, `border-bottom-radius`, `border-inline-end-radius`, `border-inline-start-radius`, `border-right-radius`, `border-top-radius`, `box-shadow-blur`, `box-shadow-color`, `box-shadow-offset`, `box-shadow-position`, and `box-shadow-spread`. These component properties are also as yet unsupported.

### Data types

- [corner-shape-value](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md)

### Functions

- [superellipse()](Web-CSS-Reference-Values-superellipse--a21315cd8a.md)

## Guides

- [Learn CSS: the box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md)
  - : Learn how borders and other box model properties impact the CSS box model.
- [Creating an irregular nav menu with border-shape](Web-CSS-Guides-Borders_and_box_decorations-Border_shape_nav_menu--42069dae50.md)
  - : How to use the [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) property to create an irregular animated navigation menu.

## Related concepts

- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) property
- [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md) property
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) property
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) data type
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) data type
- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md) data type
- [`currentColor`](Web-CSS-Reference-Values-color_value--d48afe8bad.md) keyword

[CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module

- [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)
- [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
- [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
- [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md)
- [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
- [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand
- [background-position-x](Web-CSS-Reference-Properties-background-position-x--ecde65847d.md)
- [background-position-y](Web-CSS-Reference-Properties-background-position-y--6955cf139f.md)
- [border-image-outset](Web-CSS-Reference-Properties-border-image-outset--f90ba8993d.md)
- [border-image-repeat](Web-CSS-Reference-Properties-border-image-repeat--477e488f17.md)
- [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md)
- [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source)
- [border-image-width](Web-CSS-Reference-Properties-border-image-width--53b9629073.md)
- [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md) shorthand

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Borders_and_box_decorations)

## See also

- [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md)
- [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md)
- [`drop-shadow()`](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md) filter function
- [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md)
- Tools:
  - [Border-image generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-image_generator)
  - [Border-radius generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-radius_generator)
