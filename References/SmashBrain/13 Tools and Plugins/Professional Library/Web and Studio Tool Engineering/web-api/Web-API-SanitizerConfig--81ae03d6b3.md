---
title: MDN — SanitizerConfig
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SanitizerConfig
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b42cd668ea9d45f57072904fea195d997ac0ffd3af860206ad45789c67b7b9e8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1246
---

# MDN — SanitizerConfig

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Element: setHTMLUnsafe() method](Web-API-Element-setHTMLUnsafe--50ffd99126.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SanitizerConfig) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizerconfig/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizerconfig/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `['api.Sanitizer.get', 'api.Sanitizer.Sanitizer']`

## Reference text

The **`SanitizerConfig`** dictionary of the [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) specifies what elements, attributes and comments are allowed or should be removed when inserting strings of HTML into an [Element](Web-API-Element--269bf6482f.md) or [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), or when parsing an HTML string into a [Document](Web-API-Document--50ea3a2869.md).

Note that normally [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) instances are used instead of `SanitizerConfig` objects, as they are more efficient to share and modify.

## Instance properties

- `elements`
  - : An array indicating the elements to allow when sanitizing HTML, optionally also specifying their allowed or removed attributes.

    Each element can be specified by name (a string), or as an object with the following properties:
    - `name`
      - : A string containing the name of the element.
    - `namespace` *[optional]*
      - : A string containing the namespace of the element.
        The default namespace is `"http://www.w3.org/1999/xhtml"`.
    - `attributes` *[optional]*
      - : An array indicating the attributes to allow on this (allowed) element when sanitizing HTML.

        Each attribute can be specified by name (a string), or as an object with the following properties:
        - `name`
          - : A string containing the name of the attribute.
        - `namespace` *[optional]*
          - : A string containing the namespace of the attribute, which defaults to `null`.

    - `removeAttributes` *[optional]*
      - : An array indicating the attributes to remove on this (allowed) element when sanitizing HTML.

        Each attribute can be specified by name (a string), or as an object with the following properties:
        - `name`
          - : A string containing the name of the attribute.
        - `namespace` *[optional]*
          - : A string containing the namespace of the attribute, which defaults to `null`.

- `removeElements`
  - : An array indicating the elements to remove when sanitizing HTML.

    Each element can be specified by name (a string), or as an object with the following properties:
    - `name`
      - : A string containing the name of the element.
    - `namespace` *[optional]*
      - : A string containing the namespace of the element.
        The default namespace is `"http://www.w3.org/1999/xhtml"`.

- `replaceWithChildrenElements`
  - : An array indicating the elements to replace with their content when sanitizing HTML.
    This is primarily used to strip styles from text (for example, you could use this to change `<b>some text</b>` to `some text`).

    Each element can be specified by name (a string), or as an object with the following properties:
    - `name`
      - : A string containing the name of the element.
    - `namespace` *[optional]*
      - : A string containing the namespace of the element.
        The default namespace is `"http://www.w3.org/1999/xhtml"`.

- `attributes`
  - : An array indicating the attributes to allow when sanitizing HTML.

    Each attribute can be specified by name (a string), or as an object with the following properties:
    - `name`
      - : A string containing the name of the attribute.
    - `namespace` *[optional]*
      - : A string containing the namespace of the attribute, which defaults to `null`.

- `removeAttributes`
  - : An array indicating the attributes to remove from elements when sanitizing HTML.

    Each attribute can be specified by name (a string), or as an object with the following properties:
    - `name`
      - : A string containing the name of the attribute.
    - `namespace` *[optional]*
      - : A string containing the namespace of the attribute, which defaults to `null`.

- `comments`
  - : `true` if comments are allowed, and `false` if they are to be removed.
- `dataAttributes`
  - : `true` if all `data-*` attributes will be allowed (in which case `data-*` attributes must not be listed in the `attributes` array).
    If `false`, any `data-*` attributes to be allowed must be listed in the `attributes` array.

## Description

A **`SanitizerConfig`** specifies what elements, attributes and comments are allowed or should be removed when inserting strings of HTML into an [Element](Web-API-Element--269bf6482f.md) or [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), or when parsing an HTML string into a [Document](Web-API-Document--50ea3a2869.md).

An instance of this type can be passed to the [Sanitizer()](Web-API-Sanitizer-Sanitizer--245ac082dd.md) constructor to configure a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md), and is returned by [Sanitizer.get()](Web-API-Sanitizer-get--7efc9d097a.md).
It can also be passed as the `option.sanitizer` parameter when calling the [sanitization methods](Web-API-HTML_Sanitizer_API--2edf651734.md):

- [setHTML()](Web-API-Element-setHTML--1c33afa742.md) or [setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md) on [Element](Web-API-Element--269bf6482f.md).
- [setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md) or [setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md) on [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md).
- [`Document.parseHTML()`](Web-API-Document-parseHTML_static--06822ce6e5.md) or [`Document.parseHTMLUnsafe()`](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) static methods.

### Valid configuration

The configuration object structure allows for the declaration of filter options that are contradictory or redundant, such as specifying an element in both allow and remove lists, or listing an attribute in a list multiple times.
In order to avoid any ambiguity, methods that take a `SanitizerConfig` instance require that a _valid_ configuration object be passed, and will throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if an invalid configuration is used.

In a valid sanitizer configuration:

- Either the `elements` or `removeElements` array may be defined, but not both.

  > [!NOTE]
  > It is impossible to define per-element attributes if the `removeElements` array is defined, because these are added to elements in the `elements` array.

- Either the global `attributes` or `removeAttributes` array may be defined, but not both
- The `replaceWithChildrenElements` array, if defined, may not have any elements in common with `elements` or `removeElements`
- No array may contain duplicate elements or attributes
- If the global `attributes` array is defined:
  - An element may define any or none of `attributes` and `removeAttributes`
  - An element's `attributes` must not share any values in common with the global `attributes` array
  - An element's `removeAttributes` array may only contain values that are also present in the global `attributes` array.
  - If `dataAttributes` is `true` the global and element attribute arrays must not contain `data-*` attributes (since these will automatically be allowed).
- If the global `removeAttributes` array is defined:
  - An element may specify either `attributes` or `removeAttributes`, but not both
  - An element's `attributes` or `removeAttributes` array, depending on which (if either) is defined, must not share any values in common with the global `removeAttributes` array.
  - The `dataAttributes` boolean must not be defined.

The empty object `{}` is a valid configuration.

> [!NOTE]
> The conditions above are from the perspective of a web developer.
> The [validity check defined in the specification](https://html.spec.whatwg.org/multipage/dynamic-markup-insertion.html#dom-sanitizerconfig-valid) is slightly different because it is executed after canonicalization of the configuration, such as adding `removeElements` when both are missing, and adding default namespaces.

### Allow and remove configurations

One of the main implications of the previous section is that a valid configuration can specify either `elements` or `removeElements` arrays (but not both) and either the `attributes` or `removeAttributes` arrays (but not both).

A configuration that has the `elements` and/or `attributes` arrays is referred to as an [allow configuration](Web-API-HTML_Sanitizer_API--2edf651734.md), as it defines the sanitization behavior in terms of the values that are allowed to be present in the output.
A [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) is one that has either of `removeElements` and/or `removeAttributes`, and defines the behavior in terms of the values that will be removed from the output.

## Examples

### Creating an "allow" configuration

This example shows how you might create an "allow" sanitizer configuration that allows specific elements and attributes, replaces [b](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md) elements with their children, allows comments to be included in the output, and requires that `data-*` attributes are explicitly listed in the `attributes` array to be included.
The configuration object is passed to the [Sanitizer()](Web-API-Sanitizer-Sanitizer--245ac082dd.md) constructor.

```js
const sanitizer = new Sanitizer({
  elements: ["div", "p", "script"],
  attributes: ["id"],
  replaceWithChildrenElements: ["b"],
  comments: true,
  dataAttributes: false,
});
```

### Creating a "remove" configuration

This example shows how you might create a "remove" sanitizer configuration that removes both elements and attributes.

```js
const sanitizer = new Sanitizer({
  removeElements: ["span", "script"],
  removeAttributes: ["lang", "id"],
  comments: false,
});
```

### Allow element and remove attribute configuration

This example shows how you might create a "hybrid" sanitizer configuration that allows some elements and removes certain attributes.
You might similarly specify a configuration that removes elements and allows attributes.

```js
const sanitizer = new Sanitizer({
  elements: ["span", "script"],
  removeAttributes: ["lang", "id"],
});
```

Note that you having both allow and remove arrays for elements, or both allow and remove arrays for attributes is not a [valid configuration](#valid_configuration), and would result in a `TypeError`.

### Invalid configurations

This sections shows a number of invalid configurations.
These will throw a `TypeError`.

Invalid because both `elements` and `removeElements` are defined:

```js
const sanitizer1 = new Sanitizer({
  elements: ["span", "script"],
  removeElements: ["div", "b"],
});
```

Invalid because [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) is in both `elements` and `replaceWithChildrenElements`:

```js
const sanitizer2 = new Sanitizer({
  elements: ["span", "div"],
  replaceWithChildrenElements: ["span"],
});
```

Invalid because the redundant attribute `"data-test"` is defined when `dataAttributes` is true:

```js
const sanitizer3 = new Sanitizer({
  attributes: ["lang", "id", "data-test"],
  dataAttributes: true,
});
```

Invalid because it has `removeAttributes` and `dataAttributes` defined:

```js
const sanitizer4 = new Sanitizer({
  removeAttributes: ["lang", "id"],
  dataAttributes: true,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SanitizerConfig)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SanitizerConfig)
