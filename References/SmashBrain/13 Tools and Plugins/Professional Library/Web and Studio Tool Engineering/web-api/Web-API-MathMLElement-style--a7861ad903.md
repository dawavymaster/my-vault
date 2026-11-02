---
title: 'MDN — MathMLElement: style property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa0b59c8fd5dc48a05b483147650fd63bc57dd872d6e9ae63ef4df4686593dd4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 444
---

# MDN — MathMLElement: style property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleDeclaration: setProperty() method](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) · [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) · [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md) · [HTMLElement: style property](Web-API-HTMLElement-style--e3fa4f3b49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlelement/style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlelement/style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MathMLElement.style`

## Reference text

The read-only **`style`** property of the [MathMLElement](Web-API-MathMLElement--ec053b97fe.md) interface returns the _inline_ [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) of an element in the form of a live [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.
This object can be used to get and set the inline styles of an element.

## Value

A live [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.

> [!NOTE]
> Earlier versions of the specification returned a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) (from which [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) is derived).
> See the [browser compatibility](#browser_compatibility) table for browser support information.

Although the `style` property itself is read-only in the sense that you can't replace the `CSSStyleProperties` object, you can still assign to the `style` property directly, which is equivalent to assigning to its [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText) property. You can also modify the `CSSStyleProperties` object using the [setProperty()](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) and [removeProperty()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/removeProperty) methods.

## Description

The values of the inline styles set in the element's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute are reflected by corresponding properties of the returned [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.

> [!NOTE]
> [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) has dash-named and corresponding [camel-case](../glossary/Glossary-Camel_case--68838eb0f0.md) named properties for **all** [CSS properties](../web-css/Web-CSS-Reference-Properties--f760a64d3d.md) supported by the browser (not just those with inline styles).
> Properties that don't have a corresponding inline style are set to `""`.

Shorthand CSS properties of the element are expanded to their corresponding long-form properties.
For example, an element with style `"border-top: 1px solid black"` would be represented in the returned object by properties with the names [border-top](../web-css/Web-CSS-Reference-Properties-border-top--07fd6388c7.md) and `borderTop`, and the corresponding longhand properties [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color) and `borderTopColor`, [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style) and `borderTopStyle`, and [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width) and `borderTopWidth`.

The `style` property is read-only, meaning it is not possible to assign a [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object to it.
Nevertheless, it is possible to set an inline style by assigning a _string_ directly to the property.
In this case the string can be read from [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText).
Using `style` in this manner will completely overwrite all inline styles on the element.

To add specific styles to an element without altering other style values, it is generally preferable to set individual properties on the [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.
For example, you can write `element.style.backgroundColor = "red"`.
A style declaration is reset by setting it to `null` or an empty string, e.g., `element.style.color = null`.

The `style` property has the same priority in the CSS cascade as an inline style declaration set via the `style` attribute.

## Examples

### Enumerating style information

This example demonstrates how we can enumerate the dash-named properties of [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md).

#### HTML

```html
<math>
  <mrow>
    <mi>f</mi>
    <mo stretchy="false">(</mo>
    <mi class="parameter" style="color: red; border-bottom: 1px solid">x</mi>
    <mo stretchy="false">)</mo>
    <mo>=</mo>
    <mi>x</mi>
  </mrow>
</math>
<pre id="log"></pre>
```

```css hidden
#log {
  height: 80px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

The following code iterates the enumerable properties of the `CSSStyleProperties` and logs the result.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const element = document.querySelector(".parameter");
const elementStyle = element.style;

// Loop through all the element's styles using `for...in`
for (const prop in elementStyle) {
  // Check the property belongs to the CSSStyleProperties instance
  // Ensure the property is a numeric index (indicating a dash-named/inline style)
  if (
    Object.hasOwn(elementStyle, prop) &&
    !Number.isNaN(Number.parseInt(prop, 10))
  ) {
    log(
      `${
        elementStyle[prop]
      } = '${elementStyle.getPropertyValue(elementStyle[prop])}'`,
    );
  }
}
```

#### Results

The result is shown below.
Note that only the element's longhand CSS properties are enumerated values (the inline shorthand property is not enumerated).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/style)

## See also

- [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md)
- [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md)
- [SVGElement.style](Web-API-SVGElement-style--22a561b6a9.md)
- [MathMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/attributeStyleMap)
