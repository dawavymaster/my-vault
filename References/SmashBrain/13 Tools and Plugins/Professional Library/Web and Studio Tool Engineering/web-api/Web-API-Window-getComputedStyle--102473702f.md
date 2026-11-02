---
title: 'MDN — Window: getComputedStyle() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e42447c25845c8d949720b28e5d652c4c3e21b4f0630ab78f6f57105fe4b206b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 676
---

# MDN — Window: getComputedStyle() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleDeclaration: getPropertyValue() method](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) · [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: computedStyleMap() method](Web-API-Element-computedStyleMap--6c8e23d983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/getcomputedstyle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/getcomputedstyle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.getComputedStyle`

## Reference text

The **`Window.getComputedStyle()`** method returns a live read-only [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object containing the [resolved values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of all CSS properties of an element, after applying active stylesheets and resolving any computation those values may contain.

## Syntax

```js-nolint
getComputedStyle(element)
getComputedStyle(element, pseudoElt)
```

### Parameters

- `element`
  - : The [Element](Web-API-Element--269bf6482f.md) for which to get the computed style.
- `pseudoElt` *[optional]*
  - : A string specifying the pseudo-element to match.
    Omitted (or `null`) for real elements.

### Return value

A _live_ [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object, which updates automatically when the element's styles change.

> [!NOTE]
> Earlier versions of the specification returned a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) (from which [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) is derived).
> See the [browser compatibility](#browser_compatibility) table for browser support information.

> [!WARNING]
> Returned values are sometimes deliberately inaccurate.
> To avoid the "CSS History Leak" security issue, browsers may lie about the computed styles for a visited link, returning values as if the user never visited the linked URL.
> See [Plugging the CSS history leak](https://blog.mozilla.org/security/2010/03/31/plugging-the-css-history-leak/) and [Privacy-related changes coming to CSS `:visited`](https://hacks.mozilla.org/2010/03/privacy-related-changes-coming-to-css-vistited/) for examples of how this is implemented.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : If the passed object is not an [Element](Web-API-Element--269bf6482f.md) or the `pseudoElt` is not a valid pseudo-element selector or is [::part()](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md) or [::slotted()](../web-css/Web-CSS-Reference-Selectors--slotted--f44f75f69b.md).

    > [!NOTE]
    > Valid pseudo-element selector refers to syntactic validity, e.g., `::unsupported` is considered valid, even though the pseudo-element itself is not supported.

## Description

The method returns a live read-only [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object containing the [resolved values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of all CSS properties of an element, after applying active stylesheets and resolving any computation those values may contain.

The returned object can be used to inspect the element's styles — including those set inline, using a `<style>` element, or via an external stylesheet.
Since the object is read-only, you can't use it to set an element's styles.
However, because it is "live", if you update the element styles using another API (such as [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md)), the returned object will be updated with the corresponding resolved value.

The distinction that the object contains [resolved values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) is important.
For most properties, in particular those that don't depend on layout, such as `display`, `font-size`, or `line-height`, the resolved value is the computed value.
For properties that depend on layout, the used value may differ slightly from the computed value, and this is what is returned as the resolved value.
For an animating property value, it will be the computed value at the current point in the animation.

The returned object has dash-named and corresponding [camel-case](../glossary/Glossary-Camel_case--68838eb0f0.md) named properties for **all** [CSS properties](../web-css/Web-CSS-Reference-Properties--f760a64d3d.md) supported by the browser, including both [shorthand](../web-css/Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) and longhand properties.

Shorthand CSS properties of the element are expanded to their corresponding long-form properties.
For example, an element with style `"border-top: 1px solid black"` would be represented in the returned object by properties with the names [border-top](../web-css/Web-CSS-Reference-Properties-border-top--07fd6388c7.md) and `borderTop`, and the corresponding longhand properties [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color) and `borderTopColor`, [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style) and `borderTopStyle`, and [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width) and `borderTopWidth`.

Note that the returned object is the same type as the object returned from the element's [style](Web-API-HTMLElement-style--e3fa4f3b49.md) property.
However, the `element.style` object can also be used to **set** styles on that element, and returns just the inline styles or those set via JavaScript.

### Color values

For compatibility reasons, serialized color values specified using the traditional sRGB color space are expressed as [rgb()](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) colors if the alpha channel value is exactly `1`, and `rgba()` colors otherwise.
The legacy syntax with commas is used, with commas as separators (for example `rgb(255, 0, 0)`).

For other [color spaces](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) the values are serialized using the corresponding functional expressions: [lab()](../web-css/Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md), [lch()](../web-css/Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md) [oklab()](../web-css/Web-CSS-Reference-Values-color_value-oklab--b89e3584e5.md), [oklch()](../web-css/Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md), [color()](../web-css/Web-CSS-Reference-Values-color_value-color--0937e8fd34.md).

## Examples

### Retrieving resolved styles

In this example, we style a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element, then retrieve those styles using `getComputedStyle()`, and print them into the text content of the `<p>`.

#### HTML

```html
<p>Hello</p>
```

#### CSS

```css
p {
  width: 400px;
  margin: 0 auto;
  padding: 20px;
  font: 2rem/2 sans-serif;
  text-align: center;
  background: purple;
  color: white;
}
```

#### JavaScript

```js
const para = document.querySelector("p");
const compStyles = window.getComputedStyle(para);
para.textContent =
  `My computed font-size is ${compStyles.getPropertyValue("font-size")},\n` +
  `and my computed line-height is ${compStyles.getPropertyValue(
    "line-height",
  )}.`;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle)

### Use with pseudo-elements

`getComputedStyle()` can pull style info from [pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), such as `::after`, `::before`, `::marker`, or `::line-marker`.

```html
<h3>Generated content</h3>
```

```css
h3::after {
  content: " rocks!";
}
```

```js
const h3 = document.querySelector("h3");
const result = getComputedStyle(h3, "::after").content;

console.log("the generated content is: ", result); // returns ' rocks!'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle)

## See also

- [window.getDefaultComputedStyle()](https://developer.mozilla.org/en-US/docs/Web/API/window/getDefaultComputedStyle)
- [getPropertyValue()](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md)
- [Element.computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md)
- [Resolved value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
