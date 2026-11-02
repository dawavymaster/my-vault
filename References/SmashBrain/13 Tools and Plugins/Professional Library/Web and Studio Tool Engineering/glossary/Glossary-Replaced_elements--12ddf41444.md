---
title: MDN — Replaced elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Replaced_elements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 071f26d068033348274f98881208b8eb4516ed9df9a5e111566af37860c152fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — Replaced elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`content` CSS property](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Replaced_elements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/replaced_elements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/replaced_elements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In web development, **replaced elements** are HTML elements whose content are replaced by external resources or content defined outside of the document structure, and are not considered in the CSS rendering model. They are external objects whose representation is independent of the CSS formatting model.

The following can be replaced elements:

- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe)

The following are treated as replaced elements only in specific cases:

- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
- [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
- [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) (`image` input types only)

Replaced elements often have an [intrinsic dimensions](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size) and [intrinsic ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio). For example, the content of an `<img>` element is generally replaced by the image defined by its `src` attribute. That image has an intrinsic width and an intrinsic height specified in absolute units, which determines the aspect ratio.

Form controls are generally non-replaced _widgets_, except for `<input type="image">`, which is replaced with an image. Objects inserted using the CSS [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) property are _anonymous replaced elements_. They are "anonymous" because they don't exist in the HTML markup.

## See also

- [Void elements](https://developer.mozilla.org/en-US/docs/Glossary/void%20element)
- [Inline-level content](https://developer.mozilla.org/en-US/docs/Glossary/Inline-level%20content)
- [Replaced elements in CSS display specification](https://drafts.csswg.org/css-display/#replaced-element)
- [Replaced elements in HTML specification](https://html.spec.whatwg.org/multipage/rendering.html#replaced-elements)s
