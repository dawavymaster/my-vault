---
title: 'MDN — Element: pseudo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/pseudo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d527e1a5162aa15c8ec08146a998f2d6ec559664b5549b4584a46f0b1b6d14ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
upstream_status:
- experimental
---

# MDN — Element: pseudo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) · [CSSPseudoElement: pseudo() method](Web-API-CSSPseudoElement-pseudo--0e02997014.md) · [Element](Web-API-Element--269bf6482f.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [`content` CSS property](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`::after` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/pseudo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pseudo/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pseudo/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.pseudo`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Element/pseudo)

.

The **`pseudo()`** method of the [Element](Web-API-Element--269bf6482f.md) interface returns a [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) object representing the [CSS](../web-css/Web-CSS--2f6ea8623d.md) [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) of the specified type associated with the element.

Provided its `type` parameter contains a valid pseudo-element type, `pseudo()` will always return a `CSSPseudoElement` instance, even if that pseudo-element hasn't been generated on the calling element.

## Syntax

```js-nolint
pseudo(type)
```

### Parameters

- `type`
  - : A string representing the type of pseudo-element to return a representation of. Valid values are:
    - [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md)
    - [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md)
    - [::marker](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md)

### Return value

A [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) object instance, or `null` if `type` is not equal to a valid pseudo-element type.

## Examples

### Basic usage

In this example, we demonstrate basic usage of the `pseudo()` method.

#### HTML

We include a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element containing text, and an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element to log output from JavaScript.

```html live-sample___basic
<p>New York's hottest club is...</p>
<output></output>
```

#### CSS

We give the `<p>` element's [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element some [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) and apply some basic styles to both.

```css hidden live-sample___basic
body {
  width: 80%;
  margin: 0 auto;
}
```

```css live-sample___basic
p {
  background-color: violet;
  padding: 20px;
}

p::after {
  content: "Crease";
  background-color: cadetblue;
  padding: 20px;
}
```

#### JavaScript

In our script, we grab references to our `<p>` and `<output>` elements, and retrieve a `CSSPseudoElement` representing the `<p>` element's `::after` pseudo-element via the `pseudo()` method. We then log some details of the pseudo-element to our `<output>` element. We also include some rudimentary error handling via a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) structure, to print an error message in non-supporting browsers.

```js live-sample___basic
const pElem = document.querySelector("p");
const output = document.querySelector("output");

try {
  const pseudoElem = pElem.pseudo("::after");
  output.textContent = `${pseudoElem.type} pseudo-element. Parent: <${pseudoElem.parent.tagName.toLowerCase()}>`;
} catch (e) {
  output.textContent = `Your browser doesn't support CSSPseudoElement and/or the pseudo() method: ${e}`;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pseudo)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pseudo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pseudo)

## See also

- [CSSPseudoElement.pseudo()](Web-API-CSSPseudoElement-pseudo--0e02997014.md)
