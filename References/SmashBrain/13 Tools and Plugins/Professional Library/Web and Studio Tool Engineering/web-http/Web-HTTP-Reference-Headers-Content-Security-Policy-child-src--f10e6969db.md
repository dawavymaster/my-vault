---
title: 'MDN — Content-Security-Policy: child-src directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/child-src
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c94f25bd5adbcb4250a7c624c31aaa68038461dcac18cc38e306d0beb541acf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — Content-Security-Policy: child-src directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ServiceWorker](../web-api/Web-API-ServiceWorker--f41532192a.md) · [SharedWorker](../web-api/Web-API-SharedWorker--7e151cc5c5.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [Worker](../web-api/Web-API-Worker--631c914a06.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/child-src) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/child-src/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/child-src/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.child-src`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP)
**`child-src`** directive defines the valid sources for [web workers](../web-api/Web-API-Web_Workers_API--375311b38e.md) and nested browsing
contexts loaded using elements such as [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) and
[iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md). For workers, non-compliant requests are treated as fatal
network errors by the user agent.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>2</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Fetch directive](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/child-src) fallback</th>
      <td>
        Yes. If this directive is absent, the user agent will look for the
        <code>default-src</code> directive.
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: child-src 'none';
Content-Security-Policy: child-src <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No resources of this type may be loaded. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. Resources of this type may be loaded if they match any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`<host-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`<scheme-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'self'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

## Examples

### Violation cases

Given this CSP header:

```http
Content-Security-Policy: child-src https://example.com/
```

This [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) and worker are blocked and won't load:

```html
<iframe src="https://not-example.com"></iframe>

<script>
  const blockedWorker = new Worker("data:text/javascript,…");
</script>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/child-src)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/child-src)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) and [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
- [Worker](../web-api/Web-API-Worker--631c914a06.md), [SharedWorker](../web-api/Web-API-SharedWorker--7e151cc5c5.md), [ServiceWorker](../web-api/Web-API-ServiceWorker--f41532192a.md)
