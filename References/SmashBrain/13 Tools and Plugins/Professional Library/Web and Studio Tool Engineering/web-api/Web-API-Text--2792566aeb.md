---
title: MDN — Text
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33e2672c997496ed9ec175db1e37e4d3717a691c954498a9d2da4f5a4e9fa0d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — Text

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) · [Node](Web-API-Node--b814dc1657.md) · [Text: splitText() method](Web-API-Text-splitText--698998ab38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Text`

## Reference text

The **`Text`** interface represents a text [node](Web-API-Node--b814dc1657.md) in a DOM tree.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text)

To understand what a text node is, consider the following document:

```html
<html lang="en" class="e">
  <head>
    <title>Aliens?</title>
  </head>
  <body>
    Why yes.
  </body>
</html>
```

In that document, there are five text nodes, with the following contents (all spaces are shown as `◦` and all newlines as `⏎`):

- `"⏎◦◦◦◦"` (after the `<head>` start tag, a newline followed by four spaces)
- `"Aliens?"` (the contents of the `<title>` element)
- `"⏎◦◦"` (after the `</title>` end tag, a newline followed by two spaces)
- `"⏎◦◦"` (after the `</head>` end tag, a newline followed by two spaces)
- `"⏎◦◦◦◦Why◦yes.⏎◦◦⏎"` (the contents of the `<body>` element)

Each of those text nodes is an object that has the properties and methods documented in this article.

## Constructor

- [Text()](https://developer.mozilla.org/en-US/docs/Web/API/Text/Text)
  - : Returns a new `Text` node with the parameter as its textual content.

## Instance properties

_Inherits properties from its parents, [CharacterData](Web-API-CharacterData--b062658bac.md), [Node](Web-API-Node--b814dc1657.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Text.assignedSlot](https://developer.mozilla.org/en-US/docs/Web/API/Text/assignedSlot) *[read-only]*
  - : Returns a [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) representing the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) the node is inserted in.
- [Text.wholeText](Web-API-Text-wholeText--a16225c768.md) *[read-only]*
  - : Returns a string containing the text of all `Text` nodes logically adjacent to this [Node](Web-API-Node--b814dc1657.md), concatenated in document order.

## Instance methods

_Inherits methods from its parent, [CharacterData](Web-API-CharacterData--b062658bac.md), [Node](Web-API-Node--b814dc1657.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Text.splitText](Web-API-Text-splitText--698998ab38.md)
  - : Breaks the node into two nodes at a specified offset.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text)

## See also

- [The DOM API](Web-API-Document_Object_Model--aeb1a18583.md)
