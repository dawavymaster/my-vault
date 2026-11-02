---
title: MDN — `<meta name>` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4437268348b337b714934f257cc973121d2fc1258e6eb18ce717bf7229bdf178
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 653
---

# MDN — `<meta name>` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [What's in the head? Web page metadata](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [CSS fonts](../web-css/Web-CSS-Guides-Fonts--8c2bae9eac.md) · [CSS viewport](../web-css/Web-CSS-Guides-Viewport--8cef2a578f.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.elements.meta.name`

## Reference text

The **`name`** attribute of the [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element provides metadata in name-value pairs.
When a `<meta>` element has a `name` attribute, a [`content`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/content) attribute defines the corresponding value.
The metadata is _document-level metadata_ that applies to the whole page.

For example, the following `<meta>` tag provides a `description` as metadata for a document:

```html
<meta
  name="description"
  content="The HTML reference describes all elements and attributes of HTML, including global attributes that apply to all elements." />
```

## Value

### Meta names defined in the HTML specification

The HTML specification defines the following set of standard metadata names:

- `application-name`
  - : Browsers may use this to identify the application running in the web page.
    It is different from the [title](Web-HTML-Reference-Elements-title--b784dd339b.md) element, which may contain an application (or website) name, but a `<title>` may add contextual information like a document name or a status.
    Individual pages shouldn't define their own, unique `application-name`.
    To provide translations, use multiple `<meta>` tags with the `lang` attribute for each language:

    ```html
    <meta name="application-name" content="Weather Wizard" lang="en" />
    <meta name="application-name" content="Mago del Clima" lang="es" />
    ```

- `author`
  - : The document author's name.
- [`color-scheme`](Web-HTML-Reference-Elements-meta-name-color-scheme--e4288c83ea.md)
  - : Specifies one or more color schemes with which the document is compatible.
    The browser will use this information in tandem with the user's browser or device settings to determine what colors to use for everything from background and foregrounds to form controls and scrollbars.
    The primary use for `<meta name="color-scheme">` is to indicate compatibility and order of preference for light and dark color modes.
- `description`
  - : A short and accurate summary of the content of the page usually referred to as a "meta description".
    Search engines like Google use this metadata to adjust [the appearance of a webpage in search](https://developers.google.com/search/docs/appearance/snippet#meta-descriptions) results.
- `generator`
  - : The identifier of the software that generated the page.
- `keywords`
  - : Words relevant to the page's content separated by commas.
- [`referrer`](Web-HTML-Reference-Elements-meta-name-referrer--77f503048b.md)
  - : Controls the HTTP [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header of requests sent from the document.
- [`theme-color`](Web-HTML-Reference-Elements-meta-name-theme-color--7147e235c5.md)
  - : Indicates a suggested color that user agents should use to customize the display of the page or of the surrounding user interface.
    The [`content`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/content) attribute contains a valid CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color).
    The [`media`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute with a valid media query list can be included to set the media that the theme color metadata applies to.

### Meta names defined in other specifications

- [`responsive-embedded-sizing`](Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md) *[experimental]*
  - : Opts in an embedded document to sharing its size information with the parent page. Defined in the [CSS box sizing module](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md).
- [`text-scale`](Web-HTML-Reference-Elements-meta-name-text-scale--2b60355c44.md) *[experimental]*
  - : Enables opting the page in to having the [html](Web-HTML-Reference-Elements-html--8e0215d858.md) root element's [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) scale in proportion to OS and browser-level text scale settings. Defined in the [CSS fonts module](../web-css/Web-CSS-Guides-Fonts--8c2bae9eac.md).
- [`viewport`](Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md)
  - : Gives hints about the initial size of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md). Defined in the [CSS viewport module](../web-css/Web-CSS-Guides-Viewport--8cef2a578f.md).

### Meta names defined in the WHATWG MetaExtensions wiki

The [WHATWG Wiki MetaExtensions page](https://wiki.whatwg.org/wiki/MetaExtensions) contains a large set of non-standard metadata names.
Some of the names included are used quite commonly in practice, notably the following:

- `creator`
  - : The name of the creator of the document, such as an organization or institution.
    If there are more than one, several [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) elements should be used.
- `googlebot`
  - : A synonym of `robots`, is only followed by Googlebot (the indexing crawler for Google).
- `publisher`
  - : The document publisher's name.
- [`robots`](Web-HTML-Reference-Elements-meta-name-robots--23d7c939f5.md)
  - : A comma-separated list of values defining the crawl behavior that cooperative crawlers (or "robots") should use with the page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name)

## See also

- [Metadata: the `<meta>` element](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md)
