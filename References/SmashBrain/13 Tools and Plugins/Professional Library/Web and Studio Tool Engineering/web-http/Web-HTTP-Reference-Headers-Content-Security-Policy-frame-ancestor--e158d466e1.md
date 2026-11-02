---
title: 'MDN — Content-Security-Policy: frame-ancestors directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ef5d5e0a08acaf62c8522d77c3ffa162e73f91566356f65903d7d0d1cad5cc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — Content-Security-Policy: frame-ancestors directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<object>` HTML external object element](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [X-Frame-Options header](Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/frame-ancestors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/frame-ancestors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.frame-ancestors`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`frame-ancestors`** directive specifies valid parents that may embed a page using [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), or [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md).

Setting this directive to `'none'` is similar to [X-Frame-Options: deny](Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md) (which is also supported in older browsers).

> [!NOTE]
> **`frame-ancestors`** allows you to specify what parent source may embed a page.
> This differs from **`frame-src`**, which allows you to specify where iframes in a page may be loaded from.

> [!NOTE]
> The **`frame-ancestors`** directive [checks each ancestor](https://w3c.github.io/webappsec-csp/#frame-ancestors-and-frame-options). If any ancestor doesn't match, the load is canceled. Therefore all ancestors should be allowed by the **`frame-ancestors`** directive of leaf frames when using nested frames.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>2</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Navigation directive](https://developer.mozilla.org/en-US/docs/Glossary/Navigation%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors) fallback</th>
      <td>No. Not setting this allows anything.</td>
    </tr>
    <tr>
      <th colspan="2" scope="row">
        This directive is not supported in the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
        element.
      </th>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: frame-ancestors 'none';
Content-Security-Policy: frame-ancestors <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : This resource may not be embedded. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. This resource may be embedded if the embedder matches any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`<host-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`<scheme-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'self'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> [!NOTE]
> The `frame-ancestors` directive's syntax is similar to the source list syntax accepted by other directives (e.g., [MDN CSP — child-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors)), but it does not fall back to the `default-src` setting. A policy that declares `default-src 'none'` still allows the resource to be embedded by anyone.

## Examples

```http
Content-Security-Policy: frame-ancestors 'none';

Content-Security-Policy: frame-ancestors 'self' https://www.example.org;

Content-Security-Policy: frame-ancestors 'self' https://example.org https://example.com https://store.example.com;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [X-Frame-Options](Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md)
- [MDN CSP — frame-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors) CSP
