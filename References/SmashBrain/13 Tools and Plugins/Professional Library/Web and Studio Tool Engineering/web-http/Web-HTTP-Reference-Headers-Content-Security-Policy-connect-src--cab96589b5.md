---
title: 'MDN — Content-Security-Policy: connect-src directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/connect-src
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45d7651abe3431324487532689a73de192541a1383681fa375417789ccb64322
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — Content-Security-Policy: connect-src directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventSource](../web-api/Web-API-EventSource--fdbc31ce4f.md) · [Navigator: sendBeacon() method](../web-api/Web-API-Navigator-sendBeacon--f0f9338245.md) · [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Window: fetchLater() method](../web-api/Web-API-Window-fetchLater--a7ee7fe3c7.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/connect-src) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/connect-src/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/connect-src/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.connect-src`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP)
**`connect-src`** directive restricts the URLs which can be
loaded using script interfaces. The following APIs are controlled by this directive:

- The [`ping`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute in [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements
- [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md)
- [fetchLater()](../web-api/Web-API-Window-fetchLater--a7ee7fe3c7.md) *[experimental]*
- [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md)
- [EventSource](../web-api/Web-API-EventSource--fdbc31ce4f.md)
- [Navigator.sendBeacon()](../web-api/Web-API-Navigator-sendBeacon--f0f9338245.md)

> [!NOTE]
> `connect-src 'self'` does not resolve to websocket
> schemes in all browsers, more info in this [issue](https://github.com/w3c/webappsec-csp/issues/7).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>1</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Fetch directive](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/connect-src) fallback</th>
      <td>
        Yes. If this directive is absent, the user agent will look for the
        <code>default-src</code> directive.
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: connect-src 'none';
Content-Security-Policy: connect-src <source-expression-list>;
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
Content-Security-Policy: connect-src https://example.com/
```

The following connections are blocked and won't load:

```html
<a ping="https://not-example.com" href="/">Link</a>
<script>
  const response = fetch("https://not-example.com/");

  const xhr = new XMLHttpRequest();
  xhr.open("GET", "https://not-example.com/");
  xhr.send();

  const ws = new WebSocket("wss://not-example.com/");

  const es = new EventSource("https://not-example.com/");

  navigator.sendBeacon("https://not-example.com/", {/* … */});
</script>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/connect-src)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/connect-src)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) [`ping`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)
- [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md)
- [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md)
- [EventSource](../web-api/Web-API-EventSource--fdbc31ce4f.md)
