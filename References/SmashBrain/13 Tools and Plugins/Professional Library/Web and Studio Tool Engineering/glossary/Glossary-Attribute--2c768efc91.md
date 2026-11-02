---
title: MDN — Attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Attribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9648d6adc5730226b4895356e95c78f57e23f3447fd71af86167c29414dcbc8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — Attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean attribute (HTML)](Glossary-Boolean-HTML--f99b777725.md) · [Enumerated](Glossary-Enumerated--ef6dcec200.md) · [HTML](Glossary-HTML--e5274ed210.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](../web-api/Web-API-Element-getAttribute--fb77ab1e84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Attribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/attribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/attribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **attribute** extends an [HTML](Glossary-HTML--e5274ed210.md) or [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) [element](https://developer.mozilla.org/en-US/docs/Glossary/element), changing its behavior or providing metadata.

An attribute always has the form `name="value"` (the attribute's identifier followed by its associated value). You may see attributes without an equals sign or a value. That is a shorthand for providing the empty string in HTML. However, this is not valid in XML: XML requires all attributes to have an explicit value.

A number of HTML attributes are [boolean attributes](Glossary-Boolean-HTML--f99b777725.md). These attributes' values are only controlled by the presence or absence of the attribute. See [boolean attributes](Glossary-Boolean-HTML--f99b777725.md) for more information.

## Reflection of an attribute

Attributes may be _reflected_ into a particular property of the specific interface.

This means that the value of the attribute can be read or written directly in JavaScript through a property on the corresponding interface, and vice versa.
The reflected properties offer a more natural programming approach than getting and setting attributes using the [getAttribute()](../web-api/Web-API-Element-getAttribute--fb77ab1e84.md) and [setAttribute()](../web-api/Web-API-Element-setAttribute--94bc409c95.md) methods of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface.

For more information see [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md).

## See also

- [HTML attribute reference](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md)
- [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)
- Information about HTML's [global attributes](../web-html/Web-HTML-Reference-Global_attributes--780384c16d.md)
- XML StartTag Attribute Recommendation in [W3C XML Recommendation](https://www.w3.org/TR/xml/#sec-starttags)
- Related glossary terms:
  - [Element](https://developer.mozilla.org/en-US/docs/Glossary/Element)
  - [Tag](https://developer.mozilla.org/en-US/docs/Glossary/Tag)
  - [HTML](Glossary-HTML--e5274ed210.md)
  - [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML)
  - [Boolean attributes](Glossary-Boolean-HTML--f99b777725.md)
  - [Enumerated attributes](Glossary-Enumerated--ef6dcec200.md)
