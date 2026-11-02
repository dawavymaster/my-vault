---
title: 'MDN — Content-Security-Policy: base-uri directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/base-uri
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0c3e47f252c5ef9af103865a4b740247faf08871bece076063b364231f3b5d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 225
---

# MDN — Content-Security-Policy: base-uri directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Node: baseURI property](../web-api/Web-API-Node-baseURI--386fa301b5.md) · [`<base>` HTML document base URL element](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/base-uri) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/base-uri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/base-uri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.base-uri`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) **`base-uri`** directive restricts the URLs which can be used in a document's [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) element. If this value is absent, then any URI is allowed. If this directive is absent, the user agent will use the value in the [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>2</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Document directive](https://developer.mozilla.org/en-US/docs/Glossary/Document%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/base-uri) fallback</th>
      <td>No. Not setting this allows any URL.</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: base-uri 'none';
Content-Security-Policy: base-uri <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No base URI may be set using a `<base>` element. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. A `<base>` element may set a base URI if its value matches any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`<host-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`<scheme-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'self'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

## Examples

### Meta tag configuration

```html
<meta http-equiv="Content-Security-Policy" content="base-uri 'self'" />
```

### Apache configuration

```apacheconf
<IfModule mod_headers.c>
Header set Content-Security-Policy "base-uri 'self'";
</IfModule>
```

### Nginx configuration

```nginx
add_header Content-Security-Policy "base-uri 'self';"
```

### Violation case

Since your domain isn't `example.com`, a [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) element with its `href` set to `https://example.com` will result in a CSP violation.

```html example-bad
<meta http-equiv="Content-Security-Policy" content="base-uri 'self'" />
<base href="https://example.com/" />

<!--
// Error: Refused to set the document's base URI to 'https://example.com/'
// because it violates the following Content Security Policy
// directive: "base-uri 'self'"
-->
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/base-uri)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/base-uri)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md)
- [Node.baseURI](../web-api/Web-API-Node-baseURI--386fa301b5.md)
