---
title: MDN — `-webkit-transform-3d` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/-webkit-transform-3d
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39b9aaebf2623415f8580495c80aa57ce53174183ad0a90642a53c947e3f77ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — `-webkit-transform-3d` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`@supports` CSS at-rule](Web-CSS-Reference-At-rules--supports--839e2c398e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/-webkit-transform-3d) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/-webkit-transform-3d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/-webkit-transform-3d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.-webkit-transform-3d`

## Reference text

The **`-webkit-transform-3d`** Boolean [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) is a [WebKit extension](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Webkit_extensions) whose value is `true` if vendor-prefixed CSS 3D [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)s are supported.

> [!NOTE]
> While this media feature is currently [supported by most browsers](#browser_compatibility). If possible, use an [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) feature query instead.

## Syntax

`-webkit-transform-3d` is a Boolean [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) whose value is `true` if the browser supports `-webkit` prefixed CSS 3D [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)s.

### Values

- `true`
  - : The browser supports the 3D CSS transforms with the `-webkit` prefix and supports non-standard, prefixed media queries.
- `false`
  - : The 3D CSS transforms prefixed with `-webkit` are not supported by the browser.

## Examples

### Examples of media queries with -webkit-transform-3d

```css
@media (-webkit-transform-3d) {
  .foo {
    transform-style: preserve-3d;
  }
}
```

A better method for checking for browser support is using a feature query:

```css
@supports (transform-style) {
  .foo {
    transform-style: preserve-3d;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/-webkit-transform-3d)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/-webkit-transform-3d)

## See also

- [-webkit-transform-2d](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-webkit-transform-2d)
- [-webkit-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-webkit-transition)
- [-webkit-animation](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/-webkit-animation)
- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) and [using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) and [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) and [using feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md)
