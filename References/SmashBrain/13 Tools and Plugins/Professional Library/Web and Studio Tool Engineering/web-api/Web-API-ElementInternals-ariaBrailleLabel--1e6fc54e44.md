---
title: 'MDN — ElementInternals: ariaBrailleLabel property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleLabel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f174193d0c401d05d5bcc25df40d5b566c061c846ffdcce38b1b5508043a0bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — ElementInternals: ariaBrailleLabel property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaBrailleRoleDescription property](Web-API-ElementInternals-ariaBrailleRoleDescription--e797e1a047.md) · [ARIA: aria-braillelabel attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleLabel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariabraillelabel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariabraillelabel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaBrailleLabel`

## Reference text

The **`ariaBrailleLabel`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-braillelabel`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md) attribute, which defines the ARIA braille label of the element.

This element label may be used by assistive technologies that can present content in braille, but should only be set if a braille-specific label would improve the user experience.
The [`aria-braillelabel`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md) contains additional information about when the property should be set.

## Value

A string that is intended to be converted into braille.

## Examples

This example shows how to get and set the `ariaBrailleLabel` property.

Assuming we have defined a custom element called `<star-rating>`, in which the element internal's braille label is set to be the value of the element's `aria-braillelabel` attribute:

```js
class StarRating extends HTMLElement {
  constructor() {
    super();
    this._internals = this.attachInternals();
    this._internals.ariaRole = "slider";
    this._internals.ariaBrailleLabel = this.ariaBrailleLabel;
  }

  // …
}

customElements.define("star-rating", StarRating);
```

And we include the custom element with label text "3 out of 5 stars" and an `aria-braillelabel` attribute with a value of `"3"`.
This allows a braille display to show "slider 3" in braille rather than the more verbose "slider gra 3 out of 5 stars".

```html
<star-rating id="rate" aria-braillelabel="3">3 out of 5 stars</star-rating>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logInternals = document.querySelector("#log");
function log(text) {
  logInternals.innerText = `${logInternals.innerText}${text}\n`;
  logInternals.scrollTop = logInternals.scrollHeight;
}
```

The code uses the `ariaBrailleLabel` property to get and set the braille label.

```js
const el = document.querySelector("star-rating");
log(el._internals.ariaBrailleLabel);
el._internals.ariaBrailleLabel += "*";
log(el._internals.ariaBrailleLabel);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleLabel)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleLabel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleLabel)

## See also

- [ElementInternals.ariaBrailleRoleDescription](Web-API-ElementInternals-ariaBrailleRoleDescription--e797e1a047.md)
