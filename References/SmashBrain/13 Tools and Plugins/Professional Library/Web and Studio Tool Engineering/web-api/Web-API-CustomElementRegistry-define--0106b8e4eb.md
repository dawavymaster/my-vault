---
title: 'MDN — CustomElementRegistry: define() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/define
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da39085e2696dd21ff16afbf4c166892ae1f6e87bacfeb2cfae3a5ffcd2f28d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 695
---

# MDN — CustomElementRegistry: define() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: upgrade() method](Web-API-CustomElementRegistry-upgrade--193174972a.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/define) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/define/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/define/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CustomElementRegistry.define`

## Reference text

The **`define()`** method of the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) interface adds a definition for a custom element to the custom element registry, mapping its name to the constructor which will be used to create it.

## Syntax

```js-nolint
define(name, constructor)
define(name, constructor, options)
```

### Parameters

- `name`
  - : Name for the new custom element. Must be a [valid custom element name](#valid_custom_element_names).
- `constructor`
  - : Constructor for the new custom element. It can have the following instance methods (defined on `constructor.prototype`):
    - `connectedCallback`
    - `disconnectedCallback`
    - `connectedMoveCallback`
    - `adoptedCallback`
    - `attributeChangedCallback`

    It can have the following static properties:
    - `observedAttributes`: an array of strings. Only read if `attributeChangedCallback` is defined.
    - `disabledFeatures`: an array containing the values `"internals"` and/or `"shadow"`.
    - `formAssociated`: a boolean.

    If `formAssociated` is `true`, it can additionally have the following instance methods:
    - `formAssociatedCallback`
    - `formResetCallback`
    - `formDisabledCallback`
    - `formStateRestoreCallback`

    All of these methods and properties are only retrieved once when `define()` is called. For their behavior, see [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md).

- `options` *[optional]*
  - : Object that controls how the element is defined. One option is currently supported:
    - `extends`
      - : String specifying the name of a built-in element to extend.
        Used to create a customized built-in element.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) already contains an entry with the same name or the same constructor (or is otherwise already defined).
    - The `extends` option is specified and it is a [valid custom element name](#valid_custom_element_names) (i.e., you're trying to extend a custom element).
    - The `extends` option is specified but the element it is trying to extend is an unknown element.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided [name](#name) is not a [valid custom element name](#valid_custom_element_names).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the referenced constructor is not a constructor.

## Description

The `define()` method adds a definition for a custom element to the custom element registry, mapping its name to the constructor which will be used to create it.

There are two types of custom element you can create:

- _Autonomous custom elements_ are standalone elements, that don't inherit from built-in HTML elements.
- _Customized built-in elements_ are elements that inherit from, and extend, built-in HTML elements.

To define an autonomous custom element, you should omit the `options` parameter.

To define a customized built-in element, you must pass the `options` parameter with its `extends` property set to the name of the built-in element that you are extending, and this must correspond to the interface that your custom element class definition inherits from. For example, to customize the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element, you must pass `{extends: "p"}` to `define()`, and the class definition for your element must inherit from [HTMLParagraphElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLParagraphElement).

When `define()` is called, existing HTML elements connected to an associated document, including those in shadow trees, are automatically [upgraded](Web-API-CustomElementRegistry-upgrade--193174972a.md) if they use this registry and match the definition.

### Valid custom element names

Custom element names must:

- start with an ASCII lowercase letter (a-z)
- contain a hyphen
- not contain any ASCII uppercase letters
- not contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively)
- not be any of:
  - "annotation-xml"
  - "color-profile"
  - "font-face"
  - "font-face-src"
  - "font-face-uri"
  - "font-face-format"
  - "font-face-name"
  - "missing-glyph"

## Examples

### Defining an autonomous custom element

The following class implements a minimal autonomous custom element:

```js
class MyAutonomousElement extends HTMLElement {
  constructor() {
    super();
  }
}
```

This element doesn't do anything: a real autonomous element would implement its functionality in its constructor and in the lifecycle callbacks provided by the standard.
See [Implementing a custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md) in our guide to working with custom elements.

However, the above class definition satisfies the requirements of the `define()` method, so we can define it with the following code:

```js
customElements.define("my-autonomous-element", MyAutonomousElement);
```

We could then use it in an HTML page like this:

```html
<my-autonomous-element>Element contents</my-autonomous-element>
```

### Defining a customized built-in element

The following class implements a customized built-in element:

```js
class MyCustomizedBuiltInElement extends HTMLParagraphElement {
  constructor() {
    super();
  }
}
```

This element extends the built-in [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element.

In this minimal example the element doesn't implement any customization, so it will behave just like a normal `<p>` element.
However, it does satisfy the requirements of `define()`, so we can define it like this:

```js
customElements.define(
  "my-customized-built-in-element",
  MyCustomizedBuiltInElement,
  {
    extends: "p",
  },
);
```

We could then use it in an HTML page like this:

```html
<p is="my-customized-built-in-element"></p>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/define)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/define)

## See also

- [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- [CustomElementRegistry.upgrade()](Web-API-CustomElementRegistry-upgrade--193174972a.md)
