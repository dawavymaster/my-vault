---
title: 'MDN — ElementInternals: labels property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/labels
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f66f0f8d3f8b471c88d1a1538bd7d27bdbc820a5b0996156e7f484fbdad86d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — ElementInternals: labels property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [NodeList](Web-API-NodeList--2c2c092e66.md) · [ShadowRoot: delegatesFocus property](Web-API-ShadowRoot-delegatesFocus--2359af4c5d.md) · [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [`<label>` HTML label element](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/labels) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/labels/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/labels/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.labels`

## Reference text

The **`labels`** read-only property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface returns the labels associated with the element.

## Value

A [NodeList](Web-API-NodeList--2c2c092e66.md) containing all of the label elements associated with this element.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the element does not have its `formAssociated` property set to `true`.

## Accessibility concerns

A [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) associated with a form-associated custom element is exposed to assistive technology in the same way as a label on a built-in form control.
In Chrome and Firefox it provides the accessible name for the element.

For a screen reader to reach that name, the element also has to be focusable.
A custom element is not focusable by default.
It needs a [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute, or a shadow root created with [delegatesFocus: true](Web-API-ShadowRoot-delegatesFocus--2359af4c5d.md) and a focusable element inside it.

Safari does not expose the label this way.
VoiceOver does not read a `<label>` linked to a form-associated custom element ([WebKit bug 259124](https://webkit.org/b/259124)).
An element that relies on the label association alone therefore has no accessible name in Safari.

To give the element an accessible name in every browser, set [ariaLabel](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLabel) on the element's internals as well as associating the label:

```js
class CustomCheckbox extends HTMLElement {
  static formAssociated = true;

  constructor() {
    super();
    this.internals_ = this.attachInternals();
    this.internals_.role = "checkbox";
    this.internals_.ariaLabel = "Join newsletter";
  }
}
```

> [!NOTE]
> Setting `ariaLabel` on the internals defines a _default_ semantic for the element.
> An `aria-label` attribute set on the element itself takes precedence over it, which lets a page author override the name without the component losing its own fallback.

## Examples

The following example shows a custom checkbox component with a [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element linked to it.
Printing the value of `labels` to the console returns a [NodeList](Web-API-NodeList--2c2c092e66.md) with one entry, representing this label.

```html
<form id="myForm">
  <custom-checkbox id="custom-checkbox" tabindex="0"></custom-checkbox>
  <label for="custom-checkbox">Join newsletter</label>
</form>
```

```js
class CustomCheckbox extends HTMLElement {
  static formAssociated = true;

  constructor() {
    super();
    this.internals_ = this.attachInternals();
  }

  // …
}

window.customElements.define("custom-checkbox", CustomCheckbox);

const element = document.getElementById("custom-checkbox");
console.log(element.internals_.labels); // NodeList [ label ]
```

> [!NOTE]
> A label is only included in `labels` once it has been parsed.
> Reading `labels` from [`connectedCallback()`](Web-API-Web_components-Using_custom_elements--210be53cd4.md) returns an empty `NodeList` when the associated `<label>` comes after the element in the source, because the parser has not reached it yet.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/labels)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/labels)

## See also

- [ElementInternals.ariaLabel](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLabel)
- [HTMLElement.attachInternals()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attachInternals)
- [ElementInternals.form](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/form)
