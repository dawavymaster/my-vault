---
title: MDN — Reading order
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Reading_order
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b420a3150a4e00e3e27682dacfcb347770497c111a07d72304344454e4f24a99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — Reading order

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`flex-direction` CSS property](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) · [`order` CSS property](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md) · [`reading-flow` CSS property](../web-css/Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md) · [`reading-order` CSS property](../web-css/Web-CSS-Reference-Properties-reading-order--df00f84389.md) · [`tabindex` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Reading_order) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/reading_order/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/reading_order/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Reading order** refers to the order in which content is accessed, for example when read out by a [screen reader](https://developer.mozilla.org/en-US/docs/Glossary/screen%20reader), or navigated to using sequential navigation methods such as tabbing through links or buttons. By default, the reading order of a webpage is defined by the document source order.

Generally, the source order should express a sensible reading order for the content, and this should also be reflected by the visual order of the content layout. However, sometimes the visual order goes out of sync with the source order. For example, you might apply different layouts to a document based on [media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) to suit various device or user requirements, or adjust tabbing order via [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md).

These updates can cause accessibility issues. For example, when a sighted screen reader user tabs through content, and the screen reader order differs from the visual order, this is bad user experience and can be inaccessible. The reading order should make sense to all users no matter how they access the content.

## Modifying reading order in CSS

An element's reading order can be modified via the [reading-flow](../web-css/Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md) property, and tweaked further by setting [reading-order](../web-css/Web-CSS-Reference-Properties-reading-order--df00f84389.md) values on child items of the element.

The following definitions are significant in understanding modified reading order:

- Reading flow container
  - : An element with a modified reading order resulting from the values set for its [reading-flow](../web-css/Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md) and [reading-order](../web-css/Web-CSS-Reference-Properties-reading-order--df00f84389.md) properties.
- Reading flow
  - : The modified reading order of a reading flow container's child elements.

## See also

- [reading-flow](../web-css/Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md)
- [reading-order](../web-css/Web-CSS-Reference-Properties-reading-order--df00f84389.md)
- [flex-direction](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
- [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md)
- [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md)
