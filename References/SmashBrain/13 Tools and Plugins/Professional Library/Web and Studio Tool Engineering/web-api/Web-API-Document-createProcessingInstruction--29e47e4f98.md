---
title: 'MDN — Document: createProcessingInstruction() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createProcessingInstruction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a51dd92ab5bb4b6a0b4b457c4c0617a5f31ef796ca7beb59b8e33a6b4bf31c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — Document: createProcessingInstruction() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Node: insertBefore() method](Web-API-Node-insertBefore--2ad499840a.md) · [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createProcessingInstruction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createprocessinginstruction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createprocessinginstruction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createProcessingInstruction`

## Reference text

The **`createProcessingInstruction()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface creates a new [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) object and returns it.

## Syntax

```js-nolint
createProcessingInstruction(target, data)
```

### Parameters

- `target`
  - : A string containing the first part of the processing instruction (i.e., `<?target … ?>`)
- `data`
  - : A string containing any information the processing instruction should carry, after the target. The data can contain any character pattern, except that it can't contain `?>`, since that closes the processing instruction.

### Return value

- A [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) node.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either of the following are true:
    - The [`target`](#target) value is not a valid [XML name](https://www.w3.org/TR/xml/#dt-name); for example, it starts with a number, hyphen, or period, or contains characters other than alphanumeric characters, underscores, hyphens, or periods.
    - The _closing processing instruction sequence_ (`?>`) is included as part of the [`data`](#data) value.

## Description

The `createProcessingInstruction()` method creates a new processing instruction. The new node will usually be inserted into a document to accomplish a task with it, using a method such as [node.insertBefore](Web-API-Node-insertBefore--2ad499840a.md).

Initially, `ProcessingInstruction` nodes were only supported in XML documents, not in HTML documents. In non-supporting browsers, a processing instruction will be interpreted as a comment and represented as a [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) object in the DOM tree.

## Examples

### Basic usage

This example creates an `<xml-stylesheet>` processing instruction and adds it to the top of an example XML document.

```js
const doc = new DOMParser().parseFromString("<foo />", "application/xml");
const pi = doc.createProcessingInstruction(
  "xml-stylesheet",
  'href="mycss.css"',
);

doc.insertBefore(pi, doc.firstChild);

console.log(new XMLSerializer().serializeToString(doc));
// Displays: <?xml-stylesheet href="mycss.css" type="text/css"?><foo/>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createProcessingInstruction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createProcessingInstruction)
