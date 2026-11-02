---
title: MDN — Houdini
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Houdini
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b22d775df1b4d8a1cd4b15e26b054d5324537b9a91709c7fc0dda2e77a388046
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — Houdini

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md) · [Worklet](../web-api/Web-API-Worklet--769d95ef3b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Houdini) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/houdini/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/houdini/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Houdini was the abbreviated name of the [CSS-TAG Houdini Task Force](https://github.com/w3c/css-houdini-drafts/wiki/), which met from 2015 to 2019, and the name of the set of low-level [CSS JavaScript APIs and proposed specifications](https://drafts.css-houdini.org/) that arose from that task force, some of which have been implemented.

The goal of the Houdini Task Force was to provide developers with the ability to create new CSS features without having to wait for web standards specifications to define them and browsers to implement them. This was achieved by proposing features to extend CSS by hooking into the styling and layout process of a browser's rendering engine. Houdini proposals gave developers access to the [CSS Object Model](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) ([CSSOM](https://developer.mozilla.org/en-US/docs/Glossary/CSSOM)), enabling developers to write code the browser can parse as CSS.

One main premise of Houdini features is to provide better performance than the equivalent JavaScript features by getting browsers to create the CSSOM directly, including layout, paint, and composite processes.

Houdini APIs include the [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md), the [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md), the [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md), and [Worklets](../web-api/Web-API-Worklet--769d95ef3b.md).

## See also

- [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)
- [CSSOM](../web-api/Web-API-CSS_Object_Model--bfdc281145.md)
- [CSS Paint API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md)
- [CSS Typed OM](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
