---
title: 'MDN — ProcessingInstruction: setAttribute() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/setAttribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3ac2d2857a7b43108fd880b70f922ab0ae1b56ff10319d34818864d0001e7cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
upstream_status:
- experimental
---

# MDN — ProcessingInstruction: setAttribute() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr: localName property](Web-API-Attr-localName--6fdd4bb29d.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) · [ProcessingInstruction: toggleAttribute() method](Web-API-ProcessingInstruction-toggleAttribute--6c93a6a85e.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/setAttribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/setattribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/setattribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ProcessingInstruction.setAttribute`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/setAttribute)

The **`setAttribute()`** method of the [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) interface sets the value of an attribute on the processing instruction.
If the attribute already exists, the value is updated; otherwise, a new attribute is added with the specified name and value.

## Syntax

```js-nolint
setAttribute(qualifiedName, value)
```

### Parameters

- `qualifiedName`
  - : A string containing the qualified name of the attribute whose value is to be set.

    The format of the qualified name is `prefix:localName` or `localName`, where the parts are defined as:
    - `prefix` *[optional]*
      - : A "short alias" for the namespace, as returned by the [Attr.prefix](https://developer.mozilla.org/en-US/docs/Web/API/Attr/prefix) property.
    - `localName`
      - : The local name of the attribute, as returned by the [Attr.localName](Web-API-Attr-localName--6fdd4bb29d.md) property.

- `value`
  - : A string containing the value to assign to the attribute.

    Specified non-string values are automatically converted into strings.

    For boolean attributes, you should, by convention, set `value` to the empty string (`""`) or the attribute's name, with no leading or trailing whitespace.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the [`prefix`](#prefix) or [`localName`](#localname) is not valid:
    - The `prefix` must have at least one character, and cannot contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
    - The `localName` must have at least one character, and may not contain ASCII whitespace, `NULL`, `/`, `=` or `>` (U+0000, U+002F, U+003D, or U+003E, respectively).

## Description

**`setAttribute()`** sets the value of an attribute on the specified processing instruction.
If the attribute already exists, the value is updated; otherwise, a new attribute is added with the specified name and value.

To set the value of a Boolean attribute, such as `disabled`, you can specify any value.
It doesn't matter what value you use; if the attribute is present, its value is considered to be `true`.
By convention, we enable boolean attributes by setting their value to either the name of the attribute or the empty string (`""`).
The absence of a boolean attribute means its value is `false`; you must call [ProcessingInstruction.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/removeAttribute) to "undo" the effect of enabling a boolean attribute.

To get the current value of an attribute, use [getAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttribute); to remove an attribute, call [removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/removeAttribute).

## Examples

### Basic usage

```js
const pi = document.createProcessingInstruction("start", 'name="placeholder"');

pi.setAttribute("name", "new text");
console.log(pi);
// logs:
// <?start name="new text"?>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/setAttribute)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/setAttribute)

## See also

- [ProcessingInstruction.hasAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/hasAttribute)
- [ProcessingInstruction.hasAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/hasAttributes)
- [ProcessingInstruction.getAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttribute)
- [ProcessingInstruction.getAttributeNames()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttributeNames)
- [ProcessingInstruction.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/removeAttribute)
- [ProcessingInstruction.toggleAttribute()](Web-API-ProcessingInstruction-toggleAttribute--6c93a6a85e.md)
