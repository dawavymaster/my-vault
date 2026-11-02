---
title: 'MDN — Content-Security-Policy: script-src-attr directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95153d62635388b64bafeee2c878dee19e56cae597296d1fb8ef9efaad36e2f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 297
---

# MDN — Content-Security-Policy: script-src-attr directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [XSLT: Extensible Stylesheet Language Transformations](../web-xml/Web-XML-XSLT--440addf0b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/script-src-attr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/script-src-attr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.script-src-attr`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`script-src-attr`** directive specifies valid sources for JavaScript inline event handlers.

This directive only specifies valid sources for inline script event handlers like `onclick`.
It does not apply to other JavaScript sources that can trigger script execution, such as URLs loaded directly into [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and [XSLT stylesheets](../web-xml/Web-XML-XSLT--440addf0b8.md).
(Valid sources can be specified for all JavaScript script sources using [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr), or just for `<script>` elements using [MDN CSP — script-src-elem](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr).)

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
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr) fallback</th>
      <td>
        Yes.
        If this directive is absent, the user agent will look for the [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr) directive, and if both of them are absent, fallback to <code>default-src</code> directive.
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: script-src-attr 'none';
Content-Security-Policy: script-src-attr <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No resources of this type may be loaded. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. Resources of this type may be loaded if they match any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`'unsafe-hashes'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'unsafe-inline'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'report-sample'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

`script-src-attr` can be used in conjunction with [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr), and will override that directive for checks on inline handlers:

```http
Content-Security-Policy: script-src <source>;
Content-Security-Policy: script-src-attr <source>;
```

## Examples

### Violation case

Given this CSP header:

```http
Content-Security-Policy: script-src-attr 'none'
```

…the following inline event handler is blocked and won't be loaded or executed:

```html
<button id="btn" onclick="doSomething()">Click me</button>
```

Note that generally you should replace inline event handlers with [addEventListener](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) calls:

```js
document.getElementById("btn").addEventListener("click", doSomething);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)
- [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr)
- [MDN CSP — script-src-elem](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src-attr)
