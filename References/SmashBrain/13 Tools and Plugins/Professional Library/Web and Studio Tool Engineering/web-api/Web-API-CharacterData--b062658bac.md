---
title: MDN — CharacterData
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CharacterData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17d714cefc747f367b8bbeec7c2ec77382fcb6506c7763f3b65e623fbbb53c02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — CharacterData

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData: after() method](Web-API-CharacterData-after--dba6ecd435.md) · [CharacterData: before() method](Web-API-CharacterData-before--49dc8a7366.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Element](Web-API-Element--269bf6482f.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/characterdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/characterdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CharacterData`

## Reference text

The **`CharacterData`** abstract interface represents a [Node](Web-API-Node--b814dc1657.md) object that contains characters. This is an abstract interface, meaning there aren't any objects of type `CharacterData`: it is implemented by other interfaces like [Text](Web-API-Text--2792566aeb.md), [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), or [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md), which aren't abstract.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData)

## Instance properties

_This interface also inherits properties from its parents, [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [CharacterData.data](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/data)
  - : A string representing the textual data contained in this object.
- [CharacterData.length](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/length) *[read-only]*
  - : Returns a number representing the size of the string contained in the object.
- [CharacterData.nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/nextElementSibling) *[read-only]*
  - : Returns the first [Element](Web-API-Element--269bf6482f.md) that _follows_ this node, and is a sibling.
- [CharacterData.previousElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/previousElementSibling) *[read-only]*
  - : Returns the first [Element](Web-API-Element--269bf6482f.md) that _precedes_ this node, and is a sibling.

## Instance methods

_This interface also inherits methods from its parents, [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [CharacterData.after()](Web-API-CharacterData-after--dba6ecd435.md)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the
    `CharacterData`'s parent, just after the `CharacterData` object.
- [CharacterData.appendData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/appendData)
  - : Appends the given string to the `CharacterData.data` string; when this method returns, `data` contains the concatenated string.
- [CharacterData.before()](Web-API-CharacterData-before--49dc8a7366.md)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the
    `CharacterData`'s parent, just before the `CharacterData` object.
- [CharacterData.deleteData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/deleteData)
  - : Removes the specified number of characters, starting at the specified offset, from the `CharacterData.data` string; when this method returns, `data` contains the shortened string.
- [CharacterData.insertData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/insertData)
  - : Inserts the specified characters, at the specified offset, in the `CharacterData.data` string; when this method returns, `data` contains the modified string.
- [CharacterData.remove()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/remove)
  - : Removes the object from its parent children list.
- [CharacterData.replaceData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/replaceData)
  - : Replaces the specified number of characters, starting at the specified offset, with the specified string; when this method returns, `data` contains the modified string.
- [CharacterData.replaceWith()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/replaceWith)
  - : Replaces the characters in the children list of its parent with a set of [Node](Web-API-Node--b814dc1657.md) objects or strings.
- [CharacterData.substringData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/substringData)
  - : Returns a string containing the part of `CharacterData.data` of the specified length and starting at the specified offset.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData)

## See also

- [The DOM overview page](Web-API-Document_Object_Model--aeb1a18583.md).
- The concrete interfaces implemented it: [Text](Web-API-Text--2792566aeb.md), [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md), and [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment).
