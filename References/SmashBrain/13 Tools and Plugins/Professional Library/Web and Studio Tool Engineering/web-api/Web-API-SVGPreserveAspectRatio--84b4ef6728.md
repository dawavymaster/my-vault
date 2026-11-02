---
title: MDN — SVGPreserveAspectRatio
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGPreserveAspectRatio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afc8494443de88a45ba1a7983bcc6507e3dfe2bf21c751159b5419a2b07de0e4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — SVGPreserveAspectRatio

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGPreserveAspectRatio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpreserveaspectratio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpreserveaspectratio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGPreserveAspectRatio`

## Reference text

The **`SVGPreserveAspectRatio`** interface corresponds to the [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attribute.

An `SVGPreserveAspectRatio` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

## Instance properties

- [align](https://developer.mozilla.org/en-US/docs/Web/API/SVGPreserveAspectRatio/align)
  - : The type of the alignment value as specified by one of the `SVG_PRESERVEASPECTRATIO_*` constants defined on this interface.
- [meetOrSlice](https://developer.mozilla.org/en-US/docs/Web/API/SVGPreserveAspectRatio/meetOrSlice)
  - : The type of the meet-or-slice value as specified by one of the `SVG_MEETORSLICE_*` constants defined on this interface.

## Instance methods

_The `SVGPreserveAspectRatio` interface do not provide any specific methods._

## Static properties

- `SVG_PRESERVEASPECTRATIO_UNKNOWN` (0)
  - : The enumeration was set to a value that is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_PRESERVEASPECTRATIO_NONE` (1)
  - : Corresponds to value `none` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMINYMIN` (2)
  - : Corresponds to value `xMinYMin` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMIDYMIN` (3)
  - : Corresponds to value `xMidYMin` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMAXYMIN` (4)
  - : Corresponds to value `xMaxYMin` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMINYMID` (5)
  - : Corresponds to value `xMinYMid` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMIDYMID` (6)
  - : Corresponds to value `xMidYMid` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMAXYMID` (7)
  - : Corresponds to value `xMaxYMid` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMINYMAX` (8)
  - : Corresponds to value `xMinYMax` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMIDYMAX` (9)
  - : Corresponds to value `xMidYMax` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_PRESERVEASPECTRATIO_XMAXYMAX` (10)
  - : Corresponds to value `xMaxYMax` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_MEETORSLICE_UNKNOWN` (0)
  - : The enumeration was set to a value that is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_MEETORSLICE_MEET` (1)
  - : Corresponds to value `meet` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).
- `SVG_MEETORSLICE_SLICE` (2)
  - : Corresponds to value `slice` for attribute [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPreserveAspectRatio)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPreserveAspectRatio)
