---
title: 'MDN — CSSPseudoElement: parent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/parent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a083776fea3503ac05e28e6a161e5aa2d7ff5e2ee9e9139b6a736d924642961
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
upstream_status:
- experimental
---

# MDN — CSSPseudoElement: parent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) · [CSSPseudoElement: pseudo() method](Web-API-CSSPseudoElement-pseudo--0e02997014.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: pseudo() method](Web-API-Element-pseudo--a2a59ffdc7.md) · [`content` CSS property](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`::after` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/parent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspseudoelement/parent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspseudoelement/parent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSPseudoElement.parent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/parent)

The **`parent`** read-only property of the [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) interface returns a reference to the immediate originating element of the pseudo-element, which can be an [Element](Web-API-Element--269bf6482f.md), or a `CSSPseudoElement` in the case of a [nested pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md).

This differs from the [CSSPseudoElement.element](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/element) property, which always returns an `Element`: A reference to the ultimate originating element of the pseudo-element.

## Value

An [Element](Web-API-Element--269bf6482f.md) or a [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) representing the pseudo-element's immediate parent.

## Examples

### Basic usage

In this example, we demonstrate the difference between the `parent` and [element](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/element) properties.

#### HTML

We include a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element containing text, and an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element to log output from JavaScript.

```html live-sample___basic
<p>New York's hottest club is...</p>
<output></output>
```

#### CSS

We give the `<p>` element's [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element some [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) and set its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `list-item` so it will generate a `::marker`. We also apply some basic styles.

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
  display: list-item;
}

p::after::marker {
  content: "🔹";
}
```

#### JavaScript

In our script, we grab references to our `<p>` and `<output>` elements, and retrieve `CSSPseudoElement` objects via the `pseudo()` method representing the `<p>` element's `::after` pseudo-element, and the `::after` pseudo-element's `::marker` pseudo-element. We then log some details of the child pseudo-element to our `<output>` element. We also include some rudimentary error handling via a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) structure, to print an error message in non-supporting browsers.

```js live-sample___basic
const pElem = document.querySelector("p");
const output = document.querySelector("output");

try {
  const pseudoElem = pElem.pseudo("::after");
  const pseudoPseudoElem = pseudoElem.pseudo("::marker");
  output.textContent = `${pseudoPseudoElem.type} pseudo-element. Parent: ${pseudoPseudoElem.parent.type}. Ultimate originating element: <${pseudoPseudoElem.element.tagName.toLowerCase()}>`;
} catch (e) {
  output.textContent = `Your browser doesn't support CSSPseudoElement and/or the pseudo() method: ${e}`;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/parent)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/parent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/parent)

## See also

- [CSSPseudoElement.element](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/element)
- [CSSPseudoElement.pseudo()](Web-API-CSSPseudoElement-pseudo--0e02997014.md)
- [Element.pseudo()](Web-API-Element-pseudo--a2a59ffdc7.md)
