---
title: MDN — `fetchpriority` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/fetchpriority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dbe5106785c68c1cf85cf719a79da5d4d81daed3f936ea47b974fbbc1325722b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 280
---

# MDN — `fetchpriority` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [`rel="preload"` HTML attribute value](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [`<img>` HTML image embed element](Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<link>` HTML external resource link element](Web-HTML-Reference-Elements-link--3d96bb0983.md) · [`<script>` HTML script element](Web-HTML-Reference-Elements-script--95b9671d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/fetchpriority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/fetchpriority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/fetchpriority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.img.fetchpriority', 'html.elements.link.fetchpriority', 'html.elements.script.fetchpriority']`

## Reference text

The **`fetchpriority`** attribute allows a developer to signal that fetching a particular image early in the loading process has more or less impact on user experience than a browser can reasonably infer when assigning an internal priority.
This in turn allows the browser to increase or decrease the priority, and potentially load the image earlier or later than it would otherwise.

This attribute may be applied to [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), and [script](Web-HTML-Reference-Elements-script--95b9671d49.md) elements. It also has an [SVG counterpart](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fetchpriority).

The fetch priority can be used to complement [preloading](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md), allowing a developer to boost the priority ahead of less-impactful resources that have a higher default priority.
For example, if a developer knows that a particular image significantly contributes to the website's [Largest Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) (LCP) they could add [`<link rel="preload">`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) for the image and then further boost the priority using the `fetchpriority` attribute.

Note that both the internal priority of any fetch operation, and the impact of `fetchpriority` on the priority, are entirely browser dependent.

This attribute is [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) and can have one of the following values:

- `high`
  - : Fetches the external resource at a high priority relative to other external resources.
- `low`
  - : Fetches the external resource at a low priority relative to other external resources.
- `auto`
  - : Doesn't set a preference for the fetch priority.
    It is used if no value or an invalid value is set.
    This is the default.

## Usage notes

The attribute should be used sparingly, as excessive or incorrect prioritization can degrade performance.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/fetchpriority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/fetchpriority)

## See also

- SVG [fetchpriority](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fetchpriority) attribute
