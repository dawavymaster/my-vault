---
title: MDN — XLink
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/XLink
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 554a5d1a93219abde407e8b1bb4bce403b38a6c13f14393d25c309ab287ec45a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — XLink

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: getAttributeNS() method](../web-api/Web-API-Element-getAttributeNS--a7e44bd6f7.md) · [MathML](../web-mathml/Web-MathML--414559e9bd.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/XLink) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/xlink/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/xlink/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

XLink is a W3C standard which is used to describe links between XML and XML or other documents. Some its behaviors are left to the implementation to determine how to handle.

Simple XLinks are "supported" in Firefox (at least in SVG and MathML), though they do not work as links if one loads a plain XML document with XLinks and attempts to click on the relevant points in the XML tree.

For those who may have found XLink 1.0 cumbersome for regular links, XLink 1.1 drops the need to specify `xlink:type="simple"` for simple links.

XLink is used in [SVG](../web-svg/Web-SVG--08f1599d21.md), [MathML](../web-mathml/Web-MathML--414559e9bd.md), and other important standards.

## See also

- [XLink 1.1](https://www.w3.org/TR/xlink/)
- [XML](https://developer.mozilla.org/en-US/docs/Web/XML)
- [Code snippets:getAttributeNS](../web-api/Web-API-Element-getAttributeNS--a7e44bd6f7.md) - a wrapper for dealing with some browsers not supporting this DOM method
