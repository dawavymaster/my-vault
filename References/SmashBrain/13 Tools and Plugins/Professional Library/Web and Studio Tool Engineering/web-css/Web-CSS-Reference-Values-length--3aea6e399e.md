---
title: MDN — `<length>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1992d9f44ec67e1e473b463f792771696343c982bd8804a63b8624601e805f16
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2807
---

# MDN — `<length>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [Window: devicePixelRatio property](../web-api/Web-API-Window-devicePixelRatio--1abff58403.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/length/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/length/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.length`

## Reference text

The **`<length>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a distance value. Lengths can be used in numerous CSS properties, such as [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md), [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), and [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md).

> [!NOTE]
> Although [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values are usable in some of the same properties that accept `<length>` values, they are not themselves `<length>` values. See [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage).

## Syntax

The `<length>` data type consists of a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) followed by one of the units listed below. As with all CSS dimensions, there is no space between the number and the unit literal. Specifying the length unit is optional if the number is `0`.

> [!NOTE]
> Some properties allow negative `<length>` values, while others do not.

### Specified vs. computed values

The [specified value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of a length (_specified length_) is represented by its quantity and unit. The [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of a length (_computed length_) is the specified length resolved to an absolute length, and its unit is not distinguished.

For some properties, such as `border-width`, `outline-width`, `column-rule-width`, and `outline-offset`, the computed `<length>` values are rounded to an integer number of [device pixels](https://developer.mozilla.org/en-US/docs/Glossary/device%20pixel) to ensure reasonable visual display:

- A non-zero value less than 1 device pixel is rounded up.
- A value greater than 1 device pixel is rounded down to the nearest whole device pixel.

For example, on a screen with a [devicePixelRatio](../web-api/Web-API-Window-devicePixelRatio--1abff58403.md) of 3, `border-width: 1.5px` computes to approximately `1.33px` (rounded down from 4.5 to 4 device pixels), and `outline-width: 0.2px` computes to approximately `0.33px` (rounded up from 0.6 to 1 device pixel).

### Relative vs. absolute lengths

The `<length>` units can be relative or absolute. Relative lengths represent a measurement in terms of some other distance. Depending on the unit, this distance can be the size of a specific character, the [line height](Web-CSS-Reference-Properties-line-height--51671039c0.md), or the size of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md). Style sheets that use relative length units can more easily scale from one output environment to another.

> [!NOTE]
> Child elements do not inherit the relative values as specified for their parent; they inherit the computed values.

## Relative length units

CSS relative length units are based on font, container, or viewport sizes.

### Relative length units based on font

Font lengths define the `<length>` value in terms of the size of a particular character or font attribute in the font currently in effect in an element or its parent.

> [!NOTE]
> These units, especially `em` and the root relative `rem`, are often used to create scalable layouts, which maintain the vertical rhythm of the page even when the user changes the font size.

- `cap`
  - : Equal to the "cap height" (nominal height of capital letters) of the element's [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md).
- `ch`
  - : Represents the width or, more precisely, the [advance measure](https://developer.mozilla.org/en-US/docs/Glossary/advance%20measure) of the glyph `0` (zero, the Unicode character U+0030) in the element's [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md).
    In cases where determining the measure of the `0` glyph is impossible or impractical, it must be assumed to be `0.5em` wide by `1em` tall.
- `em`
  - : Represents the calculated [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of the element. If used on the [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) property itself, it represents the _inherited_ font-size of the element.
- `ex`
  - : Equal to the [x-height](https://en.wikipedia.org/wiki/X-height) of the element's [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md). In fonts with the `x` letter, this is generally the height of lowercase letters in the font; `1ex ≈ 0.5em` in many fonts.
- `ic`
  - : Represents the used [advance measure](https://developer.mozilla.org/en-US/docs/Glossary/advance%20measure) of the "水" glyph (CJK water ideograph, U+6C34), found in the font used to render it.
- `lh`
  - : Equal to the computed value of the [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) property of the element on which it is used, converted to an absolute length. This unit enables length calculations based on the theoretical size of an ideal empty line. However, the size of actual line boxes may differ based on their content.

### Relative length units based on root element's font

Root element font relative length units define the `<length>` value in terms of the size of a particular character or font attribute of the [root](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:root) element:

- `rcap`
  - : Equal to the "cap height" (nominal height of capital letters) of the root element's [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md).
- `rch`
  - : Equal to the width or the [advance measure](https://developer.mozilla.org/en-US/docs/Glossary/advance%20measure) of the glyph `0` (zero, the Unicode character U+0030) in the root element's [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md).
- `rem`
  - : Represents the [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of the root element (typically [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)). When used within the root element [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), it represents its initial value. A common browser default is `16px`, but user-defined preferences may modify this.
- `rex`
  - : Equal to the x-height of the root element's [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md).
- `ric`
  - : Equal to the value of [`ic`](#ic) unit on the root element's font.
- `rlh`
  - : Equal to the value of [`lh`](#lh) unit on the root element's font. This unit enables length calculations based on the theoretical size of an ideal empty line. However, the size of actual line boxes may differ based on their content.

### Relative length units based on viewport

The **viewport-percentage length units** are based on four different viewport sizes: small, large, dynamic, and default. The allowance for the different viewport sizes is in response to browser interfaces expanding and retracting dynamically and hiding and showing the content underneath.

- **Small viewport units**
  - : When you want the smallest possible viewport in response to browser interfaces expanding dynamically, you should use the small viewport size. The small viewport size allows the content you design to fill the entire viewport when browser interfaces are expanded. Choosing this size might also possibly leave empty spaces when browser interfaces retract.

    For example, an element that is sized using viewport-percentage units based on the small viewport size, the element will fill the screen perfectly without any of its content being obscured when all the dynamic browser interfaces are shown. When those browser interfaces are hidden, however, there might be extra space visible around the element. Therefore, the small viewport-percentage units are "safer" to use in general, but might not produce the most attractive layout after a user starts interacting with the page.

    The small viewport size is represented by the `sv` prefix and results in the `sv*` viewport-percentage length units. The sizes of the small viewport-percentage units are fixed, and therefore stable, unless the viewport itself is resized.

- **Large viewport units**
  - : When you want the largest possible viewport in response to browser interfaces retracting dynamically, you should use the large viewport size. The large viewport size allows the content you design to fill the entire viewport when browser interfaces are retracting. You need to be aware that the content might get hidden when browser interfaces expand.

    For example, on mobile phones where screen real-estate is at a premium, browsers often hide part or all of the title and address bar after a user starts scrolling the page. When an element is sized using a viewport-percentage unit based on the large viewport size, the content of the element will fill the entire visible page when these browser interfaces are hidden. However, when these retractable browser interfaces are shown, they can hide the content that is sized or positioned using the _large_ viewport-percentage units.

    The large viewport unit is represented by the `lv` prefix and results in the `lv*` viewport-percentage units. The sizes of the large viewport-percentage units are fixed and therefore stable, unless the viewport itself is resized.

- **Dynamic viewport units**
  - : When you want the viewport to be automatically sized in response to browser interfaces dynamically expanding or retracting, you can use the dynamic viewport size. The dynamic viewport size allows the content you design to fit exactly within the viewport, irrespective of the presence of dynamic browser interfaces.

    The dynamic viewport unit is represented by the `dv` prefix and results in the `dv*` viewport-percentage units. The sizes of the dynamic viewport-percentage units are not stable, even when the viewport itself is unchanged.

    > [!NOTE]
    > While the dynamic viewport size can give you more control and flexibility, using viewport-percentage units based on the dynamic viewport size can cause the content to resize while a user is scrolling a page. This can lead to degradation of the user interface and cause a performance hit.

- **Default viewport units**
  - : The default viewport size is defined by the browser. The behavior of the resulting viewport-percentage unit could be equivalent to the viewport-percentage unit based on the small viewport size, the large viewport size, an intermediate size between the two, or the dynamic viewport size.

    > [!NOTE]
    > For example, a browser might implement the default viewport-percentage unit for height (`vh`) that is equivalent to the large viewport-percentage height unit (`lvh`). If so, this could obscure content on a full-page display while the browser interface is expanded. Currently, all default viewport units (`vh`, `vw`, etc.) are equivalent to their large viewport counterparts (`lvh`, `lvw`, etc.).

Viewport-percentage lengths define `<length>` values in percentage relative to the size of the initial [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md), which in turn is based on either the size of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) or the page area, i.e., the visible portion of the document. When the height or width of the initial containing block is changed, the elements that are sized based on them are scaled accordingly. There is a viewport-percentage length unit variant corresponding to each of the viewport sizes, as described below.

> [!NOTE]
> Viewport lengths are invalid in [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md) declaration blocks.

- `vh`
  - : Represents a percentage of the height of the viewport's initial [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). `1vh` is 1% of the viewport height. For example, if the viewport height is `300px`, then a value of `70vh` on a property will be `210px`.

    The respective viewport-percentage units for small, large, and dynamic viewport sizes are `svh`, `lvh`, and `dvh`. `vh` is equivalent to `lvh`, representing the viewport-percentage length unit based on the large viewport size.

- `vw`
  - : Represents a percentage of the width of the viewport's initial [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). `1vw` is 1% of the viewport width. For example, if the viewport width is `800px`, then a value of `50vw` on a property will be `400px`.

    For small, large, and dynamic viewport sizes, the respective viewport-percentage units are `svw`, `lvw`, and `dvw`.
    `vw` is equivalent to `lvw`, representing the viewport-percentage length unit based on the large viewport size.

- `vmax`
  - : Represents in percentage the largest of `vw` and `vh`.

    For small, large, and dynamic viewport sizes, the respective viewport-percentage units are `svmax`, `lvmax`, and `dvmax`.
    `vmax` is equivalent to `lvmax`, representing the viewport-percentage length unit based on the large viewport size.

- `vmin`
  - : Represents in percentage the smallest of `vw` and `vh`.

    For small, large, and dynamic viewport sizes, the respective viewport-percentage units are `svmin`, `lvmin`, and `dvmin`.
    `vmin` is equivalent to `lvmin`, representing the viewport-percentage length unit based on the large viewport size.

- `vb`
  - : Represents the percentage of the size of the initial [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md), in the direction of the root element's [block axis](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md).

    For small, large, and dynamic viewport sizes, the respective viewport-percentage units are `svb`, `lvb`, and `dvb`, respectively.
    `vb` is equivalent to `lvb`, representing the viewport-percentage length unit based on the large viewport size.

- `vi`
  - : Represents a percentage of the size of the initial [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md), in the direction of the root element's [inline axis](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md).

    For small, large, and dynamic viewport sizes, the respective viewport-percentage units are `svi`, `lvi`, and `dvi`.
    `vi` is equivalent to `lvi`, representing the viewport-percentage length unit based on the large viewport size.

### Container query length units

When applying styles to a container using container queries, you can use container query length units.
These units specify a length relative to the dimensions of a query container.
Components that use units of length relative to their container are more flexible to use in different containers without having to recalculate concrete length values.

If no eligible container is available for the query, the container query length unit defaults to the [small viewport unit](#small_viewport_units) for that axis (`sv*`).

For more information, see [Container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

- `cqw`
  - : Represents a percentage of the width of the query container. `1cqw` is 1% of the query container's width. For example, if the query container's width is `800px`, then a value of `50cqw` on a property will be `400px`.

- `cqh`
  - : Represents a percentage of the height of the query container. `1cqh` is 1% of the query container's height. For example, if the query container's height is `300px`, then a value of `10cqh` on a property will be `30px`.

- `cqi`
  - : Represents a percentage of the inline size of the query container. `1cqi` is 1% of the query container's inline size. For example, if the query container's inline size is `800px`, then a value of `50cqi` on a property will be `400px`.

- `cqb`
  - : Represents a percentage of the block size of the query container. `1cqb` is 1% of the query container's block size. For example, if the query container's block size is `300px`, then a value of `10cqb` on a property will be `30px`.

- `cqmin`
  - : Represents a percentage of the smaller value of either the query container's inline size or block size. `1cqmin` is 1% of the smaller value of either the query container's inline size or block size. For example, if the query container's inline size is `800px` and its block size is `300px`, then a value of `50cqmin` on a property will be `150px`.

- `cqmax`
  - : Represents a percentage of the larger value of either the query container's inline size or block size. `1cqmax` is 1% of the larger value of either the query container's inline size or block size. For example, if the query container's inline size is `800px` and its block size is `300px`, then a value of `50cqmax` on a property will be `400px`.

## Absolute length units

**Absolute length units** represent a physical measurement when the physical properties of the output medium are known, such as for print layout. This is done by anchoring one of the units to a **physical unit** or the **visual angle unit** and then defining the others relative to it. Physical units include `cm`, `in`, `mm`, `pc`, `pt`, `px`, and `Q`.The anchoring is done differently for low-resolution devices, such as screens, versus high-resolution devices, such as printers.

For low-dpi devices, the unit `px` represents the physical _reference pixel_; other units are defined relative to it. Thus, `1in` is defined as `96px`, which equals `72pt`. The consequence of this definition is that on such devices, dimensions described in inches (`in`), centimeters (`cm`), or millimeters (`mm`) don't necessarily match the size of the physical unit with the same name.

For high-dpi devices, inches (`in`), centimeters (`cm`), and millimeters (`mm`) are the same as their physical counterparts. Therefore, the `px` unit is defined relative to them (1/96 of `1in`).

> [!NOTE]
> Many users increase their [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent)'s default font size to make text more legible. Absolute lengths can cause accessibility problems because they are fixed and do not scale according to user settings. For this reason, prefer relative lengths (such as `em` or `rem`) when setting `font-size`.

- `px`
  - : One pixel. For screen displays, it traditionally represents one [device pixel](https://developer.mozilla.org/en-US/docs/Glossary/device%20pixel) (dot). However, for _printers_ and _high-resolution screens_, one CSS pixel implies multiple device pixels. `1px` = `1in / 96`.
- `cm`
  - : One centimeter. `1cm` = `96px / 2.54`.
- `mm`
  - : One millimeter. `1mm` = `1cm / 10`.
- `Q`
  - : One quarter of a millimeter. `1Q` = `1cm / 40`.
- `in`
  - : One inch. `1in` = `2.54cm` = `96px`.
- `pc`
  - : One pica. `1pc` = `12pt` = `1in / 6`.
- `pt`
  - : One point. `1pt` = `1in / 72`.

## Interpolation

When animated, values of the `<length>` data type are interpolated as real, floating-point numbers. The [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) happens on the calculated value. The speed of the interpolation is determined by the [easing function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) associated with the animation.

## Examples

### Comparing different length units

The following example provides you with an input field in which you can enter a `<length>` value (e.g., `300px`, `50%`, `30vw`) to set the width of a result bar that will appear below it once you've pressed the <kbd>Enter</kbd> or the <kbd>Return</kbd> key.

This allows you to compare and contrast the effects of different length units.

#### HTML

```html
<div class="outer">
  <div class="input-container">
    <label for="length">Enter width:</label>
    <input type="text" id="length" />
  </div>
  <div class="inner"></div>
</div>
<div class="results"></div>
```

#### CSS

```css
html {
  font-family: sans-serif;
  font-weight: bold;
  box-sizing: border-box;
}

.outer {
  width: 100%;
  height: 50px;
  background-color: #eeeeee;
  position: relative;
}

.inner {
  height: 50px;
  background-color: #999999;
  box-shadow:
    inset 3px 3px 5px rgb(255 255 255 / 50%),
    inset -3px -3px 5px rgb(0 0 0 / 50%);
}

.result {
  height: 20px;
  box-shadow:
    inset 3px 3px 5px rgb(255 255 255 / 50%),
    inset -3px -3px 5px rgb(0 0 0 / 50%);
  background-color: orange;
  display: flex;
  align-items: center;
  margin-top: 10px;
}

.result code {
  position: absolute;
  margin-left: 20px;
}

.results {
  margin-top: 10px;
}

.input-container {
  position: absolute;
  display: flex;
  justify-content: flex-start;
  align-items: center;
  height: 50px;
}

label {
  margin: 0 10px 0 20px;
}
```

#### JavaScript

```js
const inputDiv = document.querySelector(".inner");
const inputElem = document.querySelector("input");
const resultsDiv = document.querySelector(".results");

inputElem.addEventListener("change", () => {
  inputDiv.style.width = inputElem.value;

  const result = document.createElement("div");
  result.className = "result";
  result.style.width = inputElem.value;
  const code = document.createElement("code");
  code.textContent = `width: ${inputElem.value}`;
  result.appendChild(code);
  resultsDiv.appendChild(result);

  inputElem.value = "";
  inputElem.focus();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length)

## See also

- [Learn: Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
- [CSS values & units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- [Box Model](Web-CSS-Guides-Box_model--e33c7bade5.md)
