---
title: 'MDN — Content-Security-Policy: script-src-elem directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 89fd3cd113f08518364ebfa08fea1c99029c4219bf4d28e526199f3a9f9675b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — Content-Security-Policy: script-src-elem directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy: script-src directive](Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) · [XSLT: Extensible Stylesheet Language Transformations](../web-xml/Web-XML-XSLT--440addf0b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/script-src-elem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/script-src-elem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.script-src-elem`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`script-src-elem`** directive specifies valid sources for JavaScript [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.

This directive only specifies valid sources in `<script>` elements (both script requests and blocks).
It does not apply to other JavaScript sources that can trigger script execution, such as inline script event handlers (`onclick`), script execution methods [gated on the "unsafe-eval" check](Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md), and [XSLT stylesheets](../web-xml/Web-XML-XSLT--440addf0b8.md).
(Valid sources can be specified for all JavaScript script sources using [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem), or just for inline script handlers using [MDN CSP — script-src-attr](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem).)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>3</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Fetch directive](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem) fallback</th>
      <td>
        Yes.
        If this directive is absent, the user agent will look for the [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem) directive, and if both of them are absent, fall back to <code>default-src</code> directive.
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: script-src-elem 'none';
Content-Security-Policy: script-src-elem <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No resources of this type may be loaded. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. Resources of this type may be loaded if they match any of the given source expressions. For this directive, any of the source expression values listed in [Fetch directive syntax](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) are applicable, with the exception of [`'unsafe-hashes'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md).

`script-src-elem` can be used in conjunction with [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem):

```http
Content-Security-Policy: script-src <source>;
Content-Security-Policy: script-src-elem <source>;
```

## Examples

### Violation case

Given this CSP header:

```http
Content-Security-Policy: script-src-elem https://example.com/
```

…the following script is blocked and won't be loaded or executed:

```html
<script src="https://not-example.com/js/library.js"></script>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)
- [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem)
- [MDN CSP — script-src-attr](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-elem)
