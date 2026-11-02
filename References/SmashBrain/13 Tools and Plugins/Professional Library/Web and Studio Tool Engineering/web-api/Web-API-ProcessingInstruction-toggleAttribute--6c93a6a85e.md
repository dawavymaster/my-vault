---
title: 'MDN — ProcessingInstruction: toggleAttribute() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/toggleAttribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08633ef1b5c5708acb5a52fb7ae2530f57806d13ae57df1da7579968d52a97c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
upstream_status:
- experimental
---

# MDN — ProcessingInstruction: toggleAttribute() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) · [ProcessingInstruction: setAttribute() method](Web-API-ProcessingInstruction-setAttribute--4a85cc5b1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/toggleAttribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/toggleattribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/toggleattribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ProcessingInstruction.toggleAttribute`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/toggleAttribute)

The **`toggleAttribute()`** method of the [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) interface toggles a boolean attribute on the given processing instruction, removing it if present and adding it if not present.

## Syntax

```js-nolint
toggleAttribute(name)
toggleAttribute(name, force)
```

### Parameters

- `name`
  - : A string specifying the name of the attribute to be toggled.
- `force` *[optional]*
  - : A boolean value that has the following effects:
    - If not specified at all, the attribute is removed if it is present and added if it is not present.
    - If set to `true`, the attribute is added if it is not present, but it isn't removed if it is present.
    - If set to `false`, the attribute is removed if it is present, but it isn't added if it is not present.

### Return value

`true` if the attribute is present after the `toggleAttribute()` operation completes, and `false` if not.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified attribute `name` contains one or more characters that are not valid in attribute names.
    The `name` must have at least one character, and may not contain ASCII whitespace, `NULL`, `/`, `=` or `>` (U+0000, U+002F, U+003D, or U+003E, respectively).

## Examples

### Basic usage

```js
const pi = document.createProcessingInstruction("start", 'name=""');

pi.toggleAttribute("name");
pi.toggleAttribute("surname");
console.log(pi);
// logs:
// <?start surname=""?>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/toggleAttribute)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/toggleAttribute)

## See also

- [ProcessingInstruction.hasAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/hasAttribute)
- [ProcessingInstruction.hasAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/hasAttributes)
- [ProcessingInstruction.getAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttribute)
- [ProcessingInstruction.getAttributeNames()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttributeNames)
- [ProcessingInstruction.setAttribute()](Web-API-ProcessingInstruction-setAttribute--4a85cc5b1e.md)
- [ProcessingInstruction.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/removeAttribute)
