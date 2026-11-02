---
title: MDN — StaticRange
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StaticRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c37948b2bd9c564e10500ace82eae3d187835677badf461f3aa45cba90898050
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — StaticRange

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Range](Web-API-Range--ab92e795b9.md) · [StaticRange: StaticRange() constructor](Web-API-StaticRange-StaticRange--dc52ebc59d.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/staticrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/staticrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.StaticRange`

## Reference text

The [DOM](Web-API-Document_Object_Model--aeb1a18583.md) **`StaticRange`** interface extends [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) to provide a method to specify a range of content in the DOM whose contents don't update to reflect changes which occur within the DOM tree.

This interface offers the same set of properties and methods as `AbstractRange`.

`AbstractRange` and `StaticRange` are not available from [web workers](Web-API-Web_Workers_API--375311b38e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange)

## Constructor

- [StaticRange()](Web-API-StaticRange-StaticRange--dc52ebc59d.md)
  - : Creates a new `StaticRange` object given options specifying the default values for its properties.

## Instance properties

_Inherits properties from its parent interface, [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md)._

## Usage notes

A DOM range specifies a span of content in a document, potentially beginning inside one node (or element) and ending inside another one. Unlike a [Range](Web-API-Range--ab92e795b9.md), a `StaticRange` represents a range which is fixed in time; it does not change to try to keep the same content within it as the document changes. If any changes are made to the DOM, the actual data contained within the range specified by a `StaticRange` may change. This lets the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) avoid a lot of work that is unnecessary if the web app or site doesn't need a live-updating range.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange)

## See also

- Live updating range of content within the DOM: [Range](Web-API-Range--ab92e795b9.md)
- [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md), the abstract interface from which all ranges are derived
