---
title: MDN — `<meta name="color-scheme">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/color-scheme
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66b5a9dcfba26400b0f6c6f82add606cc5fbf94b9ae0367d5809b3ebcbcaf6a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — `<meta name="color-scheme">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`color-scheme` CSS property](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) · [`<meta>` HTML metadata element](Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/color-scheme) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/color-scheme/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/color-scheme/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.meta.name.color-scheme`

## Reference text

The **`color-scheme`** value for the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of the [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element indicates a suggested color scheme that user agents should use for a page.
If specified, you define the color scheme using a [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute in the `<meta>` element with a valid CSS [color-scheme](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) value.

The theme color works at the _document level_ in the same way that the CSS [color-scheme](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) property specifies the preferred and accepted color schemes of _individual elements_.
The primary use for `<meta name="color-scheme">` is to indicate compatibility and order of preference for light and dark color modes.
For example, to indicate that a document prefers dark mode but also supports light mode:

```html
<meta name="color-scheme" content="dark light" />
```

Your styles can adapt to the current color scheme using the [prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) CSS media feature.

## Usage notes

A `<meta name="color-scheme">` element has the following additional attributes:

- [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md)
  - : A `<meta>` element with `name=color-scheme` must have a `content` attribute that defines the color scheme as a CSS [color-scheme](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) value.
    The `content` attribute may be one of the following:
    - `normal`
      - : The document is unaware of color schemes and should be rendered using the default color palette.
    - `light`, `dark`, `light dark`, `dark light`
      - : One or more color schemes supported by the document.
        Multiple color schemes indicates that the first scheme is preferred by the document, but that the second scheme is acceptable if the user prefers it.
        Specifying the same color scheme multiple times has the same effect as specifying it once.
    - `only light`
      - : Indicates that the document _only_ supports light mode, with a light background and dark foreground colors.
        `only dark` _is invalid_, because forcing a document to render in dark mode when it isn't compatible can result in unreadable content and all major browsers default to light mode if not otherwise configured.

## Examples

### Using a color-scheme keyword

The following example indicates to the browser that the page supports both light and dark themes.
Whether the light or dark color scheme is used depends on user preferences such as OS-level settings or the browser settings:

```html
<meta name="color-scheme" content="light dark" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/color-scheme)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/color-scheme)

## See also

- [color-scheme](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) CSS property
- [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query
