---
title: MDN — `<meta http-equiv>` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/http-equiv
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6dc811a7a36c4efeb03d431969451ea1905a61ec866d65039ba9367e3d47b10f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 743
---

# MDN — `<meta http-equiv>` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What's in the head? Web page metadata](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md) · [Window: load event](../web-api/Web-API-Window-load_event--2e859ee927.md) · [Window: pageshow event](../web-api/Web-API-Window-pageshow_event--99eb0c8d97.md) · [Operable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md) · [Understandable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Understandable--a99c2fe71c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/http-equiv) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/http-equiv/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/http-equiv/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.elements.meta.http-equiv`

## Reference text

The **`http-equiv`** attribute of the [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element allows you to provide processing instructions for the browser as if the response that returned the document included certain HTTP headers.
The metadata is _document-level metadata_ that applies to the whole page.

When a `<meta>` element has an `http-equiv` attribute, a [`content`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/content) attribute defines the corresponding `http-equiv` value.
For example, the following `<meta>` tag tells the browser to refresh the page after 5 minutes:

```html
<meta http-equiv="Refresh" content="300" />
```

## Value

Only a subset of the HTTP headers are supported as `http-equiv` values.
These include:

- `content-language` *[deprecated]*
  - : Sets a default language for the document used by assistive technologies or styling by the browser.
    Similar to the [Content-Language](../web-http/Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md) HTTP header.
    Use the [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute instead.
- `content-type`
  - : Declares the document's [media type (MIME type)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) and character encoding.
    The `content` attribute must be `"text/html; charset=utf-8"` if specified.
    This is equivalent to a `<meta>` element with the [`charset`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute specified and carries the same restriction on placement within the document.
    Can only be used in documents served with a `text/html` media type — not in documents served with an XML (`application/xml` or `application/xhtml+xml`) type.
    See the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) HTTP header.
- `content-security-policy`
  - : Allows page authors to define a content security policy (CSP) for the current page, typically to specify allowed origins and script endpoints to guard against cross-site scripting attacks.
    See the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) HTTP header.
- `default-style`
  - : Sets the name of the default [CSS style sheet](../web-css/Web-CSS--2f6ea8623d.md) set.
- `refresh`
  - : Equivalent to the [Refresh](../web-http/Web-HTTP-Reference-Headers-Refresh--855dbf7483.md) HTTP header.
    This instruction specifies:
    - The number of seconds until the page should be reloaded if the `content` attribute is a non-negative integer.
    - The number of seconds until the page should redirect to another URL if the `content` attribute is a non-negative integer followed by `;url=` and a valid URL.

    The timer starts when the page is _completely loaded_, which is after the [load](../web-api/Web-API-Window-load_event--2e859ee927.md) and [pageshow](../web-api/Web-API-Window-pageshow_event--99eb0c8d97.md) events have both fired.
    See [Accessibility concerns](#accessibility_concerns) for more information.

- `set-cookie` *[deprecated]*
  - : Sets a cookie for the document.
    Browsers now ignore this pragma; use the [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) HTTP response header or [`document.cookie`](../web-api/Web-API-Document-cookie--d7837dab31.md) instead.
- `x-ua-compatible` *[deprecated]*
  - : Used by legacy versions of the now-retired [Microsoft Internet Explorer](https://developer.mozilla.org/en-US/docs/Glossary/Microsoft%20Internet%20Explorer) so that it more closely followed specified behavior.
    If specified, the `content` attribute must have the value `"IE=edge"`.
    User agents now ignore this pragma.
    The name derives from the `X-UA-Compatible` HTTP header.

> [!WARNING]
> Some browsers process additional headers that are not listed above.
> Since unrecognized headers or invalid values are ignored, this can lead to inconsistent behavior across browser implementations.
> In particular, **Do not set other security headers** using `<meta http-equiv=`, as this can lead to a false sense of security!

## Accessibility concerns

Pages set with a `http-equiv="Refresh"` value run the risk of having the refresh interval being too short.
People navigating with the aid of assistive technology such as a screen reader may be unable to read through and understand the page's content before being automatically redirected.
Abrupt, unannounced page updates may also be disorienting for people experiencing low vision conditions.

- [MDN Understanding WCAG, Guideline 2.2 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [MDN Understanding WCAG, Guideline 3.2 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Understandable--a99c2fe71c.md)
- [Understanding Success Criterion 2.2.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-required-behaviors.html)
- [Understanding Success Criterion 2.2.4 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-postponed.html)
- [Understanding Success Criterion 3.2.5 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior-no-extreme-changes-context.html)

## Examples

### Disable unsafe inline code and only allow HTTPS resources

This HTML `<meta>` element sets the default CSP to only allow resource loading (images, fonts, scripts, etc.) over HTTPS.
Because the `unsafe-inline` and `unsafe-eval` directives are not set, inline scripts will be blocked:

```html
<meta http-equiv="Content-Security-Policy" content="default-src https:" />
```

The same restrictions can be applied using the HTTP [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) header:

```http
Content-Security-Policy: default-src https:
```

### Setting a page redirect

The following example uses `http-equiv="refresh"` to direct the browser to perform a redirect.
The `content="3;url=https://www.mozilla.org"` attribute will redirect page to `https://www.mozilla.org` after 3 seconds:

```html
<meta http-equiv="refresh" content="3;url=https://www.mozilla.org" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/http-equiv)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/http-equiv)

## See also

- [`<meta name="referrer">`](Web-HTML-Reference-Elements-meta-name-referrer--77f503048b.md)
- [Metadata: the `<meta>` element](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md)
- [Preventing attacks using `<meta>`](https://almanac.httparchive.org/en/2022/security#preventing-attacks-using-meta) httparchive.org (2022)
