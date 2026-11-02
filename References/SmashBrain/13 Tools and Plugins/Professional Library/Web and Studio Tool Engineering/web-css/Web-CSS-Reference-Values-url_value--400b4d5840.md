---
title: MDN — `<url>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/url_value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e3652e0bef68e6dfac415c1c12cd903e077f5d2376a7bcc3750d8728cb8ac4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 349
---

# MDN — `<url>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [How do you set up a local testing server?](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) · [`clip-path` CSS property](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [`mask-image` CSS property](Web-CSS-Reference-Properties-mask-image--54a17646ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/url_value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/url_value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/url_value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-values/#url-value`

## Reference text

The **`<url>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) is a pointer to a resource.

## Syntax

```plain
<url> = url()
```

### Values

The value may be an absolute or relative URL.

- [`<url()>`](Web-CSS-Reference-Values-url_function--0d0626b266.md)
  - : The `url()` function accepts a URL, which may be written as a quoted string or as an unquoted URL token.

> [!NOTE]
> The [CSS values and units module](Web-CSS-Guides-Values_and_units--907911575e.md) also introduces the `src()` function as a `<url>` value. Currently, no browser supports this feature.

## Description

The `<url>` data type, written with the [`url()`](Web-CSS-Reference-Values-url_function--0d0626b266.md) function, represents a `URL`, which is a pointer to an internal or external resource. The resource can be an image, a video, a CSS file, a font file, an SVG feature, etc. The URL may be absolute or relative.

```css
/* Relative URL */
url("styles.css")
url("assets/icon.svg")
url("../assets/image.png")

/* Absolute URL */
url("http://example.com/fonts/myFont.woff2")
url("https://example.com/images/background.jpg")

/* Data URL */
url("data:image/svg+xml,%3Csvg'%3E%3Cpath d='M10 10h60' stroke='%2300F' stroke-width='5'/%3E%3Cpath d='M10 20h60' stroke='%230F0' stroke-width='5'/%3E%3C/svg%3E")
url("data:image/png;base64,iVBORw0KGgoAAA...")
```

### External resources and CORS

The ability to import external resources via the `<url>` value is implementation-defined and often restricted for security reasons.

Depending on the CSS property on which a `<url>` referencing external resources is applied, the resource may be subject to [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) restrictions.

Some CSS properties, including [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md), [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md), as well as [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) and a few others when referring to [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) image elements, may require successful CORS validation when they cause external, cross-origin resources to be fetched in CORS mode. If CORS validation fails, the resource may be blocked and therefore not used for rendering.

Note that the `<url>` value type does not enforce CORS validation itself, but individual CSS properties do.

When opening an HTML file directly with `file://`, resources may fail because CORS rules apply locally. Modern browsers treat `file://` as a unique origin, meaning cross-file resources can get blocked. In this case, an [HTTP server](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md) may be hosted to avoid CORS errors. The security behavior of `file://` URLs also varies depending on the browser and the operating system's file permissions.

## Examples

Relative URL

```css
body {
  background-image: url("images/background.jpg");
}
```

Absolute URL

```css
body {
  background-image: url("https://example.com/images/background.jpg");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/url_value)

## See also

- [url()](Web-CSS-Reference-Values-url_function--0d0626b266.md)
