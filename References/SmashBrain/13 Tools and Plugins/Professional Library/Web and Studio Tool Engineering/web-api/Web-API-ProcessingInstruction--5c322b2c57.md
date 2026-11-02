---
title: MDN — ProcessingInstruction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef00dabc21c8badbdd325c11ca188a0d723fafcd0a0115f14d3d6be845b89a1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 713
---

# MDN — ProcessingInstruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [Document: createProcessingInstruction() method](Web-API-Document-createProcessingInstruction--29e47e4f98.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [EventTarget](Web-API-EventTarget--2559768534.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/processinginstruction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ProcessingInstruction`

## Reference text

The **`ProcessingInstruction`** interface represents a [processing instruction](https://www.w3.org/TR/xml/#sec-pi) — a [Node](Web-API-Node--b814dc1657.md) that embeds an instruction targeting a specific application, which can be ignored by any application that doesn't recognize the instruction.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction)

## Constructor

- [ProcessingInstruction.ProcessingInstruction()](Web-API-ProcessingInstruction-ProcessingInstruction--328767bae3.md)
  - : Creates a new ProcessingInstruction object instance.

    Developers cannot use the `ProcessingInstruction()` constructor directly to create a new `ProcessingInstruction` instance; doing so results in an "illegal constructor" error. Instead, use the [document.createProcessingInstruction()](Web-API-Document-createProcessingInstruction--29e47e4f98.md) method.

## Instance properties

_This interface also inherits properties from its parent interfaces, [CharacterData](Web-API-CharacterData--b062658bac.md), [Node](Web-API-Node--b814dc1657.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [ProcessingInstruction.sheet](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/sheet) *[read-only]*
  - : Returns the associated [StyleSheet](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet) object, if any; or `null` if none.

- [ProcessingInstruction.target](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/target) *[read-only]*
  - : A name identifying the application to which the instruction is targeted.

## Instance methods

_This interface also inherits methods from its parent interfaces, [CharacterData](Web-API-CharacterData--b062658bac.md), [Node](Web-API-Node--b814dc1657.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [ProcessingInstruction.getAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttribute) *[experimental]*
  - : Retrieves the value of the named attribute from the current node and returns it as a string.
- [ProcessingInstruction.getAttributeNames()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttributeNames) *[experimental]*
  - : Returns an array of attribute names from the current node.
- [ProcessingInstruction.hasAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/hasAttribute) *[experimental]*
  - : Returns a boolean value indicating if the element has the specified attribute or not.
- [ProcessingInstruction.hasAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/hasAttributes) *[experimental]*
  - : Returns a boolean value indicating if the element has one or more HTML attributes present.
- [ProcessingInstruction.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/removeAttribute) *[experimental]*
  - : Removes the named attribute from the current node.
- [ProcessingInstruction.setAttribute()](Web-API-ProcessingInstruction-setAttribute--4a85cc5b1e.md) *[experimental]*
  - : Sets the named attribute of the current node to a new value.
- [ProcessingInstruction.toggleAttribute()](Web-API-ProcessingInstruction-toggleAttribute--6c93a6a85e.md) *[experimental]*
  - : Toggles a boolean attribute, removing it if it is present and adding it if it is not present, on the specified element.

These methods provide easier access to the [data](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/data) string attributes.

## Description

Processing instructions, as the name suggests, specify how to process a document. They can include stylesheets for XML documents, placeholders for HTML documents, or other processing instructions.

Processing instructions are [Nodes](Web-API-Node--b814dc1657.md) rather than [Elements](Web-API-Element--269bf6482f.md). They don't have children or cause nesting (as demonstrated in our [Patching example](#usage_with_template_for_patching), and therefore don't change the shape of the [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md).

Initially, `ProcessingInstruction` nodes were only supported in XML documents, not HTML documents. In non-supporting browsers, processing instructions will be interpreted as comments and represented as [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) objects in the DOM tree.

When written in documents directly, rather than created by [document.createProcessingInstruction()](Web-API-Document-createProcessingInstruction--29e47e4f98.md), they begin and end with `<?` and `?>` delimiters, and contain a `target` and optional `data` attributes. For example:

```xml
<?my-target name="my-name"?>
```

When written in HTML, processing instructions can be provided with or without the trailing `?`, and the browser will add it if not supplied when parsing the DOM. Both `<?my-target?>` and `<?my-target>` are therefore valid. XML is stricter and requires the trailing `?`.

HTML also has [more restrictions on the `target` name](https://html.spec.whatwg.org/multipage/parsing.html#processing-instruction-target-state) in the HTML parser for backwards compatibility. Effectively, it must match `[A-Za-z_][-_A-Za-z0-9]*` or it is processed as a comment.

Although the syntax is identical to that of processing instructions, the [XML declaration](../web-xml/Web-XML-Guides-XML_introduction--8f22d218c4.md) (`<?xml version="1.0"?>`) is not considered to be a processing instruction and is not added to the DOM.

User-defined processing instructions cannot begin with `"xml"`, as `xml`-prefixed processing-instruction target names are reserved by the XML specification for particular, standard uses (for example, `<?xml-stylesheet ?>`).

For backwards compatibility, if the target is `xml` or `xml-stylesheet`, the processing instruction is parsed as a comment in an HTML document. This applies whether it is included in the original HTML or inserted using a method such as [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md).

## Examples

### Basic usage

This example shows a processing instruction with a `target` of `display` and `data` of `table-view`.

```xml
<?display table-view?>
```

### Reserved XML target example

```xml
<?xml-stylesheet href="styles.css"?>
```

This example shows a processing instruction with a target of `xml-stylesheet` and `data` of `href="styles.css"`.

### Usage with `<template for>` patching

This example uses the `<?start>` and `<?end>` processing instructions as placeholders and later on fills in the contents using `<template for>`. Both exclude the optional trailing `?`.

```html-nolint
<body>
  <div>
    <?start name="placeholder">
    Loading...
    <?end>
  </div>
  ...
  <template for="placeholder">
    Lorem Ipsum...
  </template>
  ...
</body>
```

This example also demonstrates the lack of processing instruction children and nesting. The `<?start>` and `<?end>` processing instructions, although linked in terms of `<template for>`, are not linked in terms of the DOM and do not cause the `Loading...` content in between to be a child (as demonstrated by the lack of indentation).

### Using methods as opposed to the `data` attribute

This example creates a processing instruction using the `createProcessingInstruction()` method. It then logs the processing instruction's data (accessed via its [CharacterData.data](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/data) property) and then its two attributes individually (accessed via its [ProcessingInstruction.getAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/getAttribute) method).

```js
const pi = document.createProcessingInstruction(
  "my-target",
  "my-data1='value1' my-data2='value2'",
);

console.log(pi.data);
console.log(pi.getAttribute("my-data1"));
console.log(pi.getAttribute("my-data2"));
// logs
// my-data1='value1' my-data2='value2'
// value1
// value2
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction)

## See also

- [document.createProcessingInstruction()](Web-API-Document-createProcessingInstruction--29e47e4f98.md)
- The [DOM API](Web-API-Document_Object_Model--aeb1a18583.md)
