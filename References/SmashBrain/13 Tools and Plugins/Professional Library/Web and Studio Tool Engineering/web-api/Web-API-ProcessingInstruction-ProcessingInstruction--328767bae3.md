---
title: 'MDN — ProcessingInstruction: ProcessingInstruction() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/ProcessingInstruction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bce08a0ed6c4c5795844bb7ecddc7616701e2ec904c7a26f9a4e00e97794c38c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — ProcessingInstruction: ProcessingInstruction() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: createProcessingInstruction() method](Web-API-Document-createProcessingInstruction--29e47e4f98.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/ProcessingInstruction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/processinginstruction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/processinginstruction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ProcessingInstruction.ProcessingInstruction`

## Reference text

The **`ProcessingInstruction()`** constructor creates a new [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) object instance.

## Syntax

```js-nolint
new ProcessingInstruction(target, data)
```

### Parameters

- `target`
  - : A string representing the type of event.
- `data`
  - : A string containing any information the processing instruction should carry, after the target. The data is up to you, but it can't contain `?>`, since that closes the processing instruction.

### Return value

Processing instructions are, as the name suggests, are instructions about how to process the document. They can include stylesheets for XML documents, placeholders for HTML documents, or other processing instructions.

A new [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) object, if used internally by the browser.

Developers cannot use the `ProcessingInstruction()` constructor directly to create a new `ProcessingInstruction` instance, and must use the [document.createProcessingInstruction()](Web-API-Document-createProcessingInstruction--29e47e4f98.md) method instead. Attempting to use the `ProcessingInstruction()` constructor directly results in an "illegal constructor" error.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either of the following are true:
    - The [`target`](#target) value is not a valid [XML name](https://www.w3.org/TR/xml/#dt-name); for example, it starts with a number, hyphen, or period, or contains characters other than alphanumeric characters, underscores, hyphens, or periods.
    - The _closing processing instruction sequence_ (`?>`) is part of the [`data`](#data) value.

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown with the message `"Illegal constructor"` when used directly.

## Examples

```js
const doc = new DOMParser().parseFromString("<foo />", "application/xml");
const pi = doc.createProcessingInstruction(
  "xml-stylesheet",
  'href="mycss.css"',
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/ProcessingInstruction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/ProcessingInstruction)

## See also

- [document.createProcessingInstruction()](Web-API-Document-createProcessingInstruction--29e47e4f98.md)
- The [DOM API](Web-API-Document_Object_Model--aeb1a18583.md)
