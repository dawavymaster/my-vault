---
title: MDN — `<meta name="theme-color">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 22445363db3e8fda2ff7d0c73c44a9cec83967e6b3fc07400e95715f086e9938
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — `<meta name="theme-color">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`color-scheme` CSS property](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) · [`<meta>` HTML metadata element](Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) · [`<meta name="color-scheme">` HTML attribute value](Web-HTML-Reference-Elements-meta-name-color-scheme--e4288c83ea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/theme-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/theme-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.meta.name.theme-color`

## Reference text

The **`theme-color`** value for the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of the [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element indicates a suggested color that user agents should use to customize the display of the page or of the surrounding user interface.
If specified, you define a theme color using a [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute in the `<meta>` element as a CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value.

For example, to indicate that a document should use `cornflowerblue` as a theme color, set the `<meta>` as:

```html
<meta name="theme-color" content="cornflowerblue" />
```

To set the media to which the theme color metadata applies, include the [`media`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute with a valid media query list (see the [`theme-color` media query example](#using_a_media_query_with_theme-color)).

## Usage notes

A `<meta name="theme-color">` element has the following additional attributes:

- [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md)
  - : A `<meta>` element with `name=theme-color` must have a `content` attribute that defines the theme color.
    The value of `content` attribute is as follows:
    - [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value
      - : A valid color value, such as hexadecimal, RGB, named color, etc.
- `media` *[optional]*
  - : Any valid media type or query.
    If provided, the options for the document's theme color defined in the `content` attribute are suggested to the browser when the media query matches.

## Examples

### Setting a color value

Consider the following code that uses `<meta>` to set a theme color:

```html
<meta name="theme-color" content="#4285f4" />
```

The following image shows the effect of this setting in Chrome on an Android mobile device:

[Source image: Image showing the effect of using theme-color](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color/theme-color.png)

_Image credit: from [Icons & Browser Colors](https://web.dev/articles/icons-and-browser-colors), created and shared by Google and used according to terms described in the [Creative Commons 4.0 Attribution License](https://creativecommons.org/licenses/by/4.0/)._

### Using a media query with `theme-color`

You can provide a media type or query inside the [`media`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute.
The `theme-color` will then only be set if the media condition is true.
For example:

```html
<meta
  name="theme-color"
  content="cornflowerblue"
  media="(prefers-color-scheme: light)" />
<meta
  name="theme-color"
  content="dimgray"
  media="(prefers-color-scheme: dark)" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color)

## See also

- `<meta>` `name` attribute [`color-scheme`](Web-HTML-Reference-Elements-meta-name-color-scheme--e4288c83ea.md) value
- [color-scheme](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md) CSS property
- [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query
