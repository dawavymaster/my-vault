---
title: MDN — <meta name="responsive-embedded-sizing">
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/responsive-embedded-sizing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f1d58d595d496e0849183b7cd9f1ab379000befd4dc553b1c69b6782f00ca20
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
upstream_status:
- experimental
---

# MDN — <meta name="responsive-embedded-sizing">

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: requestResize() method](../web-api/Web-API-Window-requestResize--cc00748f9d.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [`frame-sizing` CSS property](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) · [`<iframe>` HTML inline frame element](Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<meta>` HTML metadata element](Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/responsive-embedded-sizing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/responsive-embedded-sizing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/responsive-embedded-sizing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.meta.name.responsive-embedded-sizing`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/responsive-embedded-sizing)

The **`responsive-embedded-sizing`** value for the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of a [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element opts in a document embedded in an [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md) to sharing its size information with the parent document. The frame can then be sized relative to its contained document's layout size using the [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property.

## Description

For security and privacy reasons, [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md) elements do not by default expose any information to the parent document about the size of the content in the document they are embedding.

To enable responsive sizing of [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md) elements based on their content, the `<meta name="responsive-embedded-sizing">` tag can be included in an embedded document to opt it in to sharing its size information with the parent document.

The [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property can then be set on the `<iframe>` to cause it to adopt the same horizontal or vertical size as the embedded document's actual content size (termed the **internal layout intrinsic size** in the spec, but abbreviated to "layout size" in our documentation). This allows `<iframe>` content to fit seamlessly into the embedding element and avoid unnecessary scrollbars.

To resize the `<iframe>` dynamically as the embedded document changes layout size, you can call the [Window.requestResize()](../web-api/Web-API-Window-requestResize--cc00748f9d.md) method from the embedded document to make it report an updated size.

## Examples

See the [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) and [Window.requestResize()](../web-api/Web-API-Window-requestResize--cc00748f9d.md) pages for complete examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/responsive-embedded-sizing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/responsive-embedded-sizing)

## See also

- [Window.requestResize()](../web-api/Web-API-Window-requestResize--cc00748f9d.md)
- [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
