---
title: MDN — Sanitizer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c34f3b7a877a675aa04b8ae5d37156400af715474c0e3a85a55cf06600969107
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 786
---

# MDN — Sanitizer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Element: setHTMLUnsafe() method](Web-API-Element-setHTMLUnsafe--50ffd99126.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Sanitizer`

## Reference text

The **`Sanitizer`** interface of the [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) defines a configuration object that specifies what elements, attributes and comments are allowed or should be removed when inserting strings of HTML into an [Element](Web-API-Element--269bf6482f.md) or [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), or when parsing an HTML string into a [Document](Web-API-Document--50ea3a2869.md).

## Constructors

- [Sanitizer()](Web-API-Sanitizer-Sanitizer--245ac082dd.md)
  - : Creates and returns a `Sanitizer` object, optionally with custom sanitization behavior defined in a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md).

## Instance methods

- [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md)
  - : Sets an element as allowed by the sanitizer, optionally with an array of attributes that are allowed or disallowed.
- [Sanitizer.get()](Web-API-Sanitizer-get--7efc9d097a.md)
  - : Returns the current `Sanitizer` configuration as a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) dictionary instance.
- [Sanitizer.removeElement()](Web-API-Sanitizer-removeElement--29869d2f7a.md)
  - : Sets an element to be removed by the sanitizer.
- [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md)
  - : Updates the sanitizer configuration so that it will remove any XSS-unsafe HTML.
- [Sanitizer.replaceElementWithChildren()](Web-API-Sanitizer-replaceElementWithChildren--c62f5d3bb9.md)
  - : Sets an element to be replaced by its child HTML elements.
- [Sanitizer.allowAttribute()](Web-API-Sanitizer-allowAttribute--67c8164209.md)
  - : Sets an attribute as allowed on any element.
- [Sanitizer.removeAttribute()](Web-API-Sanitizer-removeAttribute--71a7f7aca6.md)
  - : Sets an attribute to be removed from any element.
- [Sanitizer.setComments()](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setComments)
  - : Sets whether comments will be allowed or removed by the sanitizer.
- [Sanitizer.setDataAttributes()](Web-API-Sanitizer-setDataAttributes--73209e66e0.md)
  - : Sets whether data attributes on elements will be allowed or removed by the sanitizer.

## Description

A `Sanitizer` is a reusable configuration object that specifies what elements, attributes and comments are allowed or should be removed when inserting strings of HTML into an [Element](Web-API-Element--269bf6482f.md) or [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), or when parsing an HTML string into a [Document](Web-API-Document--50ea3a2869.md).
It can be used with the following [sanitization methods](Web-API-HTML_Sanitizer_API--2edf651734.md):

- Safe methods: [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md), [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md), and [`Document.parseHTML()`](Web-API-Document-parseHTML_static--06822ce6e5.md).
- Unsafe methods: [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md), [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md), and [`Document.parseHTMLUnsafe()`](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md).

A `Sanitizer` instance can be constructed from a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), and is effectively a wrapper around that object. A `Sanitizer` and a `SanitizerConfig` can be used with the same methods, but if you're using the same configuration multiple times, it's expected to be more efficient to use a `Sanitizer` and modify it when you need to.
If no `SanitizerConfig` is passed to the constructor, the sanitizer is created with the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md), which removes XSS-unsafe elements and attributes, along with other elements and attributes that can potentially be used in other attacks, such as clickjacking and spoofing.

Note that any `Sanitizer` can be made XSS-safe by calling [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md), but other potentially dangerous elements and attributes — which are removed by the default configuration — may still be present.

### Using `Sanitizer` with the sanitization methods

The default `Sanitizer` configuration is automatically used if no `Sanitizer` is passed to [Element.setHTML](Web-API-Element-setHTML--1c33afa742.md) or the other safe sanitization methods.
This is a reasonable default as it restricts the attack surface while still allowing the majority of use cases.

If a custom sanitizer is passed to these methods, any XSS-unsafe elements and attributes allowed by the sanitizer would also be removed.
Note that although this removes the same elements as [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md), the passed `Sanitizer` is not actually changed by the operation: it would be "unsafe" if used in an unsafe method.

The unsafe sanitization methods perform no sanitization by default.
However, as noted, you can call [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md) to remove any XSS-unsafe elements (if you want to use the default configuration, you should use the safe methods).

## Examples

For more examples see the [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) and the individual methods.
Below we show a few examples of how you might create different sanitizer configurations.

### Creating a default sanitizer

The default sanitizer is constructed as shown below.

```js
const sanitizer = new Sanitizer();
```

The XSS-safe [sanitization methods](Web-API-HTML_Sanitizer_API--2edf651734.md) create the same sanitizer automatically if no options are passed.

### Creating an empty sanitizer

To create an empty sanitizer, pass an empty object to the constructor.
The resulting sanitizer configuration is a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) with empty arrays.

```js
const sanitizer = new Sanitizer({});
console.log(sanitizer.get());
/*
{
  "comments": true,
  "removeAttributes": [],
  "removeElements": []
}
*/
```

### Creating an "allow" sanitizer

This example shows how you might create an "allow sanitizer": a sanitizer that allows only a subset of attributes and elements.

The code first uses the [Sanitizer()](Web-API-Sanitizer-Sanitizer--245ac082dd.md) constructor to create a `Sanitizer`, specifying a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that allows the element `<div>`, `<p>` and `<script>`.

The example then uses `allowElement()` to further allow `<span>` elements, `allowAttribute()` to allow the `id` attribute on any element, and `replaceElementWithChildren()` method to set that any `<b>` elements should be replaced by their inner content (this is a kind of "allow" in that you are explicitly specifying some entities to keep).
Lastly we specify that comments should be retained.

```js
const sanitizer = new Sanitizer({ elements: ["div", "p", "script"] });
sanitizer.allowElement("span");
sanitizer.allowAttribute("id");
sanitizer.replaceElementWithChildren("b");
sanitizer.setComments(true);
```

### Creating a "remove" sanitizer

This example shows how you might create a "remove sanitizer", specifying items to remove from the input.

The code first uses the [Sanitizer()](Web-API-Sanitizer-Sanitizer--245ac082dd.md) constructor to create a `Sanitizer`, specifying a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that removes the element `<span>` and `<script>`.
We then use `removeElement()` to add `<h6>` to the array of elements to be removed, and `removeAttribute()` to remove `lang` from the attributes list. We also remove comments.

```js
const sanitizer = new Sanitizer({ removeElements: ["span", "script"] });
sanitizer.removeElement("h6");
sanitizer.removeAttribute("lang");
sanitizer.setComments(false);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer)
