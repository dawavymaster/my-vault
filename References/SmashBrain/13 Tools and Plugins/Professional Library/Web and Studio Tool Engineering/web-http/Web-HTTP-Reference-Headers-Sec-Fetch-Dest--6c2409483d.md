---
title: MDN — Sec-Fetch-Dest header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3373165caa7bd1a97c9ceed40ed61ba29a55306c0a74aaf6c817d99d3b509e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 662
---

# MDN — Sec-Fetch-Dest header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [EventSource](../web-api/Web-API-EventSource--fdbc31ce4f.md) · [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md) · [Navigator: sendBeacon() method](../web-api/Web-API-Navigator-sendBeacon--f0f9338245.md) · [Request: destination property](../web-api/Web-API-Request-destination--0e9848a408.md) · [ServiceWorkerContainer: register() method](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-fetch-dest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-fetch-dest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Fetch-Dest`

## Reference text

The HTTP **`Sec-Fetch-Dest`** [fetch metadata request header](Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md) indicates the request's _destination_.
That is the initiator of the original fetch request, which is where (and how) the fetched data will be used.

This allows servers to determine whether to service a request based on whether it is appropriate for how it is _expected_ to be used. For example, a request with an `audio` destination should request audio data, not some other type of resource (for example, a document that includes sensitive user information).

The header is only included in requests to [potentially trustworthy URLs](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-Fetch-Dest: audio
Sec-Fetch-Dest: audioworklet
Sec-Fetch-Dest: document
Sec-Fetch-Dest: embed
Sec-Fetch-Dest: empty
Sec-Fetch-Dest: fencedframe
Sec-Fetch-Dest: font
Sec-Fetch-Dest: frame
Sec-Fetch-Dest: iframe
Sec-Fetch-Dest: image
Sec-Fetch-Dest: json
Sec-Fetch-Dest: manifest
Sec-Fetch-Dest: object
Sec-Fetch-Dest: paintworklet
Sec-Fetch-Dest: report
Sec-Fetch-Dest: script
Sec-Fetch-Dest: serviceworker
Sec-Fetch-Dest: sharedworker
Sec-Fetch-Dest: style
Sec-Fetch-Dest: text
Sec-Fetch-Dest: track
Sec-Fetch-Dest: video
Sec-Fetch-Dest: webidentity
Sec-Fetch-Dest: worker
Sec-Fetch-Dest: xslt
```

Servers should ignore this header if it contains any other value.

## Directives

> [!NOTE]
> These directives correspond to the values returned by [Request.destination](../web-api/Web-API-Request-destination--0e9848a408.md).

- `audio`
  - : The destination is audio data. This might originate from an HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) tag.
- `audioworklet`
  - : The destination is data being fetched for use by an audio worklet. This might originate from a call to [audioWorklet.addModule()](../web-api/Web-API-Worklet-addModule--9b2a77f100.md).
- `document`
  - : The destination is a document (HTML or XML), and the request is the result of a user-initiated top-level navigation (e.g., resulting from a user clicking a link).
- `embed`
  - : The destination is embedded content. This might originate from an HTML [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) tag.
- `empty`
  - : The destination is the empty string. This is used for destinations that do not have their own value. For example: [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md), [navigator.sendBeacon()](../web-api/Web-API-Navigator-sendBeacon--f0f9338245.md), [EventSource](../web-api/Web-API-EventSource--fdbc31ce4f.md), [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md), [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md), etc.
- `fencedframe` *[experimental]*
  - : The destination is a [fenced frame](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API).
- `font`
  - : The destination is a font. This might originate from CSS [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md).
- `frame`
  - : The destination is a frame. This might originate from an HTML [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) tag.
- `iframe`
  - : The destination is an iframe. This might originate from an HTML [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) tag.
- `image`
  - : The destination is an image. This might originate from an HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), SVG [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md), CSS [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), CSS [cursor](../web-css/Web-CSS-Reference-Properties-cursor--b04630c553.md), CSS [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), etc.
- `json`
  - : The destination is JSON. This might originate from a JavaScript [`import with { type: "json" }`](../web-javascript/Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md).
- `manifest`
  - : The destination is a manifest. This might originate from an HTML [\<link rel=manifest>](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/manifest).
- `object`
  - : The destination is an object. This might originate from an HTML [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) tag.
- `paintworklet`
  - : The destination is a paint worklet. This might originate from a call to [CSS.PaintWorklet.addModule()](../web-api/Web-API-Worklet-addModule--9b2a77f100.md).
- `report`
  - : The destination is a report (for example, a content security policy report).
- `script`
  - : The destination is a script. This might originate from an HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) tag or a call to [WorkerGlobalScope.importScripts()](../web-api/Web-API-WorkerGlobalScope-importScripts--a3babe0af0.md).
- `serviceworker`
  - : The destination is a service worker. This might originate from a call to [navigator.serviceWorker.register()](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md).
- `sharedworker`
  - : The destination is a shared worker. This might originate from a [SharedWorker](../web-api/Web-API-SharedWorker--7e151cc5c5.md).
- `style`
  - : The destination is a style. This might originate from an HTML [&lt;link rel=stylesheet&gt;](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), a CSS [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md), or a JavaScript [`import with { type: "css" }`](../web-javascript/Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md).
- `text`
  - : The destination is plain text. This might originate from a JavaScript [`import with { type: "text" }`](../web-javascript/Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md).
- `track`
  - : The destination is an HTML text track. This might originate from an HTML [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) tag.
- `video`
  - : The destination is video data. This might originate from an HTML [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) tag.
- `webidentity`
  - : The destination is an endpoint associated with verifying user identify. For example, it is used in the [FedCM API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md) to verify the authenticity of identity provider (IdP) endpoints, guarding against [CSRF](../glossary/Glossary-CSRF--b408b798ab.md) attacks.
- `worker`
  - : The destination is a [Worker](../web-api/Web-API-Worker--631c914a06.md).
- `xslt`
  - : The destination is an XSLT transform.

## Examples

### Using Sec-Fetch-Dest

A cross-site request generated by an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element would result in a request with the following HTTP request headers (note that the destination is `image`):

```http
Sec-Fetch-Dest: image
Sec-Fetch-Mode: no-cors
Sec-Fetch-Site: cross-site
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest)

## See also

- [Sec-Fetch-Mode](Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md), [Sec-Fetch-Site](Web-HTTP-Reference-Headers-Sec-Fetch-Site--d9cd0935b5.md), [Sec-Fetch-User](Web-HTTP-Reference-Headers-Sec-Fetch-User--a61455f342.md) fetch metadata request headers
- [Protect your resources from web attacks with Fetch Metadata](https://web.dev/articles/fetch-metadata) (web.dev)
- [Fetch Metadata Request Headers playground](https://secmetadata.appspot.com/) (secmetadata.appspot.com)
