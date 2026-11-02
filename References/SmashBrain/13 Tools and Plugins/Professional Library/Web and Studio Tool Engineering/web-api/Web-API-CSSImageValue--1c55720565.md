---
title: MDN — CSSImageValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSImageValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb06de432dc1aa7712593580bec6cba3a6b61b9f241fb632eaebd0f4421d25ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 472
---

# MDN — CSSImageValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md) · [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [`background-image` CSS property](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSImageValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssimagevalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssimagevalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSImageValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSImageValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) represents values for CSS properties that take an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value, such as
[background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), or [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSImageValue)

## Instance properties

None.

## Instance methods

_Also inherits methods from its parent interface, [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)._

## Description

`CSSImageValue` can contain every kind of value the [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) data type accepts, including URL-based images specified using [url()](../web-css/Web-CSS-Reference-Values-url_function--0d0626b266.md),
[gradient](../web-css/Web-CSS-Reference-Values-gradient--e8134947df.md)s such as [linear-gradient()](../web-css/Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md), [image()](../web-css/Web-CSS-Reference-Values-image-image--1ede4ac113.md), [image-set()](../web-css/Web-CSS-Reference-Values-image-image-set--14c423eecc.md), [cross-fade()](../web-css/Web-CSS-Reference-Values-cross-fade--5da987d3ce.md), and [element()](../web-css/Web-CSS-Reference-Values-element--e256d932b9.md).

For image values that involve a URL, such as `url()` or `image()`, relative and fragment URLs are resolved the same way as in CSS.
That is, relative to the style sheet's URL, or the document's URL for inline styles.

This resolution happens during value computation rather than at parse time, which means that the value of a `CSSImageValue` depends on whether you're working with the specified value or the computed value:

- A **specified** value carries an unresolved relative URL.
  If the unresolved value is copied to an element in a different document, it resolves against the destination document's own base URL and can point to a different resource.
- A **computed** value has already been resolved to an absolute URL, so it behaves consistently no matter which document it's later applied to.
- A **fragment-only** URL value is always resolved against the current document.

Note that `CSSImageValue` objects are intentionally opaque: they don't expose any information about the image they represent.

## Examples

### Basic usage

This example sets the `background-image` of a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) using `url()`, specifying a relative URL for the file.
We then demonstrate getting the stringified computed and specified values.

Note that there is hidden logging code that is not shown, as it is not relevant to the example.

#### HTML

First we define the button element:

```html
<button>Magic Wand</button>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

We add some CSS, including a background image requesting a binary file:

```css
button {
  display: inline-block;
  min-height: 100px;
  min-width: 100px;
  background: no-repeat 5% center url("magic-wand.png") aqua;
}
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

Next we get the `<button>` element so that we can query its specified and computed styles.

```js
// get the element
const button = document.querySelector("button");
```

To get the computed value of the `background-image` we first get the element's style map.
Then we `get()` the `background-image` from the style map and stringify it.
We also print the name of the constructor to demonstrate the returned object is a `CSSImageValue`.

```js
// Get all computed styles with computedStyleMap()
const allComputedStyles = button.computedStyleMap();
const computedImageCSS = allComputedStyles.get("background-image");
log(computedImageCSS.toString());
log(computedImageCSS.constructor.name); // CSSImageValue
```

Next we get the specified value of the `background-image`.
To do this we first get the set of CSS rules associated with the `css-output` element — this is where MDN writes CSS for the playground.
We then filter the rule to find the CSS rule matched purely on its name "button" (note, this is fragile code in a real application).
Once we have the associated rule we can get the image from its style map, and log the value.

```js
// Get the specified value
const sheet = document.getElementById("css-output").sheet;
const rule = [...sheet.cssRules].find((r) => r.selectorText === "button");
const specifiedImageCSS = rule.styleMap.get("background-image");
log(specifiedImageCSS.toString());
log(specifiedImageCSS.constructor.name); // CSSImageValue
```

#### Result

The results are shown below.
Note that the computed value displayed first has a fully resolved URL, while the specified value is a relative URL.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSImageValue)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSImageValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSImageValue)

## See also

- [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md)
- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md)
