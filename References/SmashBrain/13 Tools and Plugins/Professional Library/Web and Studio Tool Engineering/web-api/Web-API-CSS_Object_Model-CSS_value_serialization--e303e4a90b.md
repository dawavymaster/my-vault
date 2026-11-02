---
title: MDN — CSS value serialization
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_value_serialization
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fecc5d8466f7cc2a11523b2f0e5b2d670ef69fbf74d2dbe2e2e90a23421b7e1e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 755
---

# MDN — CSS value serialization

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleDeclaration: getPropertyValue() method](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) · [CSSStyleRule: style property](Web-API-CSSStyleRule-style--59004613b7.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [HTMLElement: style property](Web-API-HTMLElement-style--e3fa4f3b49.md) · [Window: getComputedStyle() method](Web-API-Window-getComputedStyle--102473702f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_value_serialization) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/css_value_serialization/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/css_value_serialization/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `['https://drafts.csswg.org/cssom/#serialize-a-css-value', 'https://drafts.csswg.org/css-color-4/#serialization']`

## Reference text

Some CSSOM APIs _serialize_ property values into standardized string representations based on the value's [data type](../web-css/Web-CSS-Reference-Values-Data_types--2bc94b08f9.md). For example, you might set a color using the `hsl(240 100% 50%)` syntax, but when accessed through JavaScript, the value will be returned in the equivalent `"rgb(0, 0, 255)"` syntax.

CSS data types can often be expressed in multiple syntaxes. For example, the [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type can be represented using named colors (`red`), hexadecimal notation (`#ff0000`), functional notation (`rgb(255 0 0)`), and more. These different syntaxes are exactly equivalent at every stage of [CSS value processing](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), similar to how in JavaScript, the same string can be written with single quotes or double quotes, or the same number can be written in different formats (like `16`, `16.0`, or `0x10`).

Because CSS converts all these surface representations to the same underlying value during value processing, it is often impossible to recover the original syntax from the already-parsed CSSOM. Furthermore, a _canonical_ representation is often more useful for scripts, because it allows comparisons and calculations based on how the content is presented to the user, rather than how it was originally authored.

## When and how values are serialized

Serialization happens whenever CSS property values are read as strings through JavaScript APIs, such as:

- [CSSStyleDeclaration.getPropertyValue()](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md)
- [CSSStyleDeclaration.cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText)
- Accessing properties directly on [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) objects (e.g., `element.style.backgroundColor`)

Different APIs return `CSSStyleDeclaration` objects at different stages of [value processing](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), which have slightly different serialization behaviors. For example, [Window.getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md) and [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md) returns the [resolved value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of properties, while [CSSStyleRule.style](Web-API-CSSStyleRule-style--59004613b7.md) returns _more or less_ the [declared value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md).

> [!NOTE]
> The [CSS Typed OM API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) is able to represent units and other CSS syntaxes; however, style declarations retrieved from an element are still processed and don't preserve the original syntax. For example, `CSS.cm(1).toString()` returns `"1cm"` instead of serializing to pixels, but `element.computedStyleMap().get("margin-left").toString()` returns the resolved pixel value.

Each CSS value type has an associated serialization format defined by the CSS specifications. Some common rules include:

- Keywords (like `auto`, `block`, `none`) serialize to all lowercase.
- [angle](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md): serialized to some angle unit, depending on the context (unspecified). For `element.style` and `getComputedStyle()`, this is `deg`.
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color):
  - For sRGB colors ([named-color](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md), `transparent`, [system-color](../web-css/Web-CSS-Reference-Values-system-color--bfd4e54605.md), [hex-color](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), `rgb`, `hsl`, `hwb`): serialized as legacy comma-separated syntax `rgb(R, G, B)` or `rgba(R, G, B, A)`, where all arguments are numbers. The `rgb` form is selected if the alpha is exactly `1`.
  - For `lab()`, `lch()`, `oklab()`, `oklch()`, and `color()` colors: the function form is preserved, with numeric arguments.
  - The keyword `currentColor` serializes as `currentcolor`.
- [percentage](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md): preserved as a percentage.
- [ratio](../web-css/Web-CSS-Reference-Values-ratio--554db1b43f.md): serialized to two numbers separated by `" / "`.
- [&lt;url&gt;](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md): serialized as a quoted [&lt;url&gt;](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md) (`url("...")`), with the URL resolved to an absolute URL.

Note that `<percentage>` values often get computed into absolute dimensions (like `<length>`) during value processing, so they may not appear as percentages when serialized from computed styles. For dimensions with units, such as [&lt;frequency&gt;](../web-css/Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md), [&lt;length&gt;](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md), [&lt;resolution&gt;](../web-css/Web-CSS-Reference-Values-resolution--7a1bd99706.md), and [&lt;time&gt;](../web-css/Web-CSS-Reference-Values-time--1949f1bf15.md), the serialized unit depends on the context and is not well-specified. `getComputedStyle()` and `element.style` serialize them into `Hz`, `px`, `dppx`, and `s` respectively.

When serializing the value for shorthand properties, its constituent longhand properties are serialized and combined according to the rules for that shorthand.

> [!NOTE]
> There are a lot of complex details regarding how CSS properties are serialized, especially for complex properties like `font`. They may be unspecified in the specifications or even inconsistent across browsers. You need to test and verify the behavior for your specific use case.

```html
<div>Example Element</div>
```

```css
div {
  position: absolute; /* keyword */
  rotate: 1rad; /* <angle> */
  color: hsl(240 50% 50%); /* <color> */
  background-color: hsl(120 50% 50% / 0.3); /* <color> with alpha */
  border-color: lab(10 -120 -120); /* <color> in non-sRGB space */
  margin: 2em; /* relative <length> */
  padding: 2cm; /* absolute <length> */
  font-size: calc(1em + 2px); /* complex expression */
  left: 50%; /* <percentage> */
  animation-duration: 500ms; /* <time> */
}
```

```js
const element = document.querySelector("div");
const table = document.createElement("table");
const elemStyle = getComputedStyle(element);
const ruleStyle = document.getElementById("css-output").sheet.cssRules[0].style;
const head = table.createTHead().insertRow();
["Property", "getComputedStyle()", "CSSStyleRule"].forEach((text) => {
  const th = document.createElement("th");
  th.textContent = text;
  head.appendChild(th);
});
for (const property of [
  "position",
  "rotate",
  "color",
  "background-color",
  "border-color",
  "margin",
  "padding",
  "font-size",
  "left",
  "animation-duration",
]) {
  const row = document.createElement("tr");
  const propCell = document.createElement("td");
  const valueCell = document.createElement("td");
  const ruleCell = document.createElement("td");
  propCell.textContent = property;
  valueCell.textContent = elemStyle.getPropertyValue(property);
  ruleCell.textContent = ruleStyle.getPropertyValue(property);
  row.appendChild(propCell);
  row.appendChild(valueCell);
  row.appendChild(ruleCell);
  table.appendChild(row);
}
document.body.appendChild(table);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_value_serialization)

## Examples

### Color value serialization

Colors are among the most common types affected by serialization. Regardless of whether you define a color using `hsl()`, `hwb()`, a keyword, or a modern color space, JavaScript usually returns it in [legacy `rgb()` or `rgba()` format](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md).

The following examples demonstrate how different color formats are serialized when accessed through JavaScript.

```html
<div class="example hsl">HSL Color</div>
<div class="example lab">LAB Color</div>
<div class="example named">Named Color</div>
<div class="example alpha">Transparent Color</div>
<pre id="output"></pre>
```

```css
.example {
  padding: 10px;
  margin: 5px;
  color: white;
}

.hsl {
  background-color: hsl(240 50% 50%);
}

.lab {
  background-color: lab(100% 0 0);
}

.named {
  background-color: blue;
}

.alpha {
  background-color: hsl(120 50% 50% / 0.3);
}
```

```js
const examples = document.querySelectorAll(".example");
const output = document.getElementById("output");

examples.forEach((element) => {
  const style = getComputedStyle(element);
  output.textContent += `${element.className}: ${style.getPropertyValue("background-color")}\n`;
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_value_serialization)

### Length value serialization

Lengths are another common case. Relative units (like `em`, `%`) are often resolved to absolute pixels when serialized through JavaScript APIs.

```js
element.style.marginLeft = "2em";
console.log(getComputedStyle(element).marginLeft);
// "32px" (depending on font size)
```

This normalization allows scripts to compare or calculate lengths consistently.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_value_serialization)

## See also

- [`CSSStyleDeclaration.getPropertyValue()`](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md)
- [`Window.getComputedStyle()`](Web-API-Window-getComputedStyle--102473702f.md)
- [CSS colors](../web-css/Web-CSS-Guides-Colors--d0bd84cf09.md)
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [CSS values and units](../web-css/Web-CSS-Guides-Values_and_units--907911575e.md) module
