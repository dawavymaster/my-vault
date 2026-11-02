---
title: 'MDN — Window: crossOriginIsolated property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/crossOriginIsolated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4c3400699eba5d7c130b0b6a688c900c7ff9a0dbb4be54beb5e4c92c0cd0d08
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — Window: crossOriginIsolated property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MessagePort: postMessage() method](Web-API-MessagePort-postMessage--0762cebfde.md) · [Performance: measureUserAgentSpecificMemory() method](Web-API-Performance-measureUserAgentSpecificMemory--54ee783a02.md) · [Performance: now() method](Web-API-Performance-now--d52a9670c0.md) · [Window](Web-API-Window--0813be973f.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md) · [WorkerGlobalScope: crossOriginIsolated property](Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/crossOriginIsolated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/crossoriginisolated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/crossoriginisolated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.crossOriginIsolated`

## Reference text

The **`crossOriginIsolated`** read-only property of the [Window](Web-API-Window--0813be973f.md) interface returns a boolean value that indicates whether the document is cross-origin isolated.

A cross-origin isolated document only shares its [browsing context group](https://developer.mozilla.org/en-US/docs/Glossary/Browsing%20context) with same-origin documents in popups and navigations, and resources (both same-origin and cross-origin) that the document has opted into using via [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) (and [COEP](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) for `<iframe>`).
The relationship between a cross-origin opener of the document or any cross-origin popups that it opens are severed.
The document may also be hosted in a separate OS process alongside other documents with which it can communicate by operating on shared memory.
This mitigates the risk of side-channel attacks and cross-origin attacks referred to as [XS-Leaks](https://xsleaks.dev/).

Cross-origin isolated documents operate with fewer restrictions when using the following APIs:

- [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) can be created and sent via a [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md) or a [MessagePort.postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md) call.
- [Performance.now()](Web-API-Performance-now--d52a9670c0.md) offers better precision.
- [Performance.measureUserAgentSpecificMemory()](Web-API-Performance-measureUserAgentSpecificMemory--54ee783a02.md) can be called.

A document will be cross-origin isolated if it is returned with an HTTP response that includes the headers:

- [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) header with the directive `same-origin`.
- [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) header with the directive `require-corp` or `credentialless`.

Access to the APIs must also be allowed by the `Permissions-Policy` [cross-origin-isolated](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-cross-origin-isolat--c95fe23493.md).
Otherwise `crossOriginIsolated` property will return `false`, and the document will not be able to use the APIs listed above with reduced restrictions.

## Value

A boolean value.

## Examples

### Cross-origin isolating a document

To cross-origin isolate a document:

- Set the [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) HTTP header to `same-origin`:

  ```http
  Cross-Origin-Opener-Policy: same-origin
  ```

- Set the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) HTTP header to `require-corp` or `credentialless`:

  ```http
  Cross-Origin-Embedder-Policy: require-corp
  Cross-Origin-Embedder-Policy: credentialless
  ```

- The [cross-origin-isolated](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-cross-origin-isolat--c95fe23493.md) directive of the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header must not block access to the feature.
  Note that the default allowlist of the directive is `self`, so the permission will be granted by default to cross-origin isolated documents.

### Checking if the document is cross-origin isolated

```js
const myWorker = new Worker("worker.js");

if (window.crossOriginIsolated) {
  const buffer = new SharedArrayBuffer(16);
  myWorker.postMessage(buffer);
} else {
  const buffer = new ArrayBuffer(16);
  myWorker.postMessage(buffer);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/crossOriginIsolated)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/crossOriginIsolated)

## See also

- [WorkerGlobalScope.crossOriginIsolated](Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md)
