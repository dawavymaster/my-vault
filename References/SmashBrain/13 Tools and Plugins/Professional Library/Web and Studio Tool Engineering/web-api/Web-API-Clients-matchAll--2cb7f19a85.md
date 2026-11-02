---
title: 'MDN — Clients: matchAll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Clients/matchAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ef111cffe890315149a1804472dbbebe880f672ad34a60479dfeb41521f219b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — Clients: matchAll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Clients/matchAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clients/matchall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clients/matchall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Clients.matchAll`

## Reference text

*[worker availability: see upstream page]*

The **`matchAll()`** method of the [Clients](https://developer.mozilla.org/en-US/docs/Web/API/Clients)
interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) for a list of service worker
[Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) objects. Include the `options` parameter to return all service worker
clients whose origin is the same as the associated service worker's origin. If options
are not included, the method returns only the service worker clients controlled by the
service worker.

## Syntax

```js-nolint
matchAll()
matchAll(options)
```

### Parameters

- `options` *[optional]*
  - : An options object allowing you to set options for the matching operation. Available
    options are:
    - `includeUncontrolled`
      - : A boolean value — if set to
        `true`, the matching operation will return all service worker clients
        who share the same origin as the current service worker. Otherwise, it returns
        only the service worker clients controlled by the current service worker. The
        default is `false`.
    - `type`
      - : Sets the type of clients you want matched. Available values
        are `"window"`, `"worker"`, `"sharedworker"`, and
        `"all"`. The default is `"window"`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an array of [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) objects. In
Chrome 46/Firefox 54 and later, this method returns clients in most recently focused
order, correct as per spec.

## Examples

```js
clients.matchAll(options).then((clientList) => {
  for (const client of clientList) {
    if (client.url === "index.html") {
      clients.openWindow(client);
      // or do something else involving the matching client
    }
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clients/matchAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clients/matchAll)
