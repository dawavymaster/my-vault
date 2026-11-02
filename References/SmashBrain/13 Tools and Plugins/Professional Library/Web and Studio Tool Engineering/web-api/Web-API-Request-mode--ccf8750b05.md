---
title: 'MDN — Request: mode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d212e6a532c6d61b883f2e55cb9e08455727dee32d5b801fb6fc8523cd4399c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 386
---

# MDN — Request: mode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [RequestInit](Web-API-RequestInit--7425107633.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Request.mode`

## Reference text

*[worker availability: see upstream page]*

The **`mode`** read-only property of the [Request](Web-API-Request--770242b0f7.md)
interface contains the mode of the request (e.g., `cors`,
`no-cors`, `same-origin`, or `navigate`.) This is used
to determine if cross-origin requests lead to valid responses, and which properties of the response are readable.

To construct a request with a specific mode, pass the desired value as the [RequestInit](Web-API-RequestInit--7425107633.md) option to the [Request.Request()](Web-API-Request-Request--407a86aee6.md) constructor.

Note that setting particular modes, especially `no-cors`, places restrictions on the request methods and headers that may be used, and prevents JavaScript from accessing the response headers or body. See the documentation for [RequestInit](Web-API-RequestInit--7425107633.md) for more details.

## Value

One of the following values:

- `same-origin`
  - : Disallows cross-origin requests. If a request is made to another origin with this mode set, the result is an error.

- `no-cors`
  - : Disables CORS for cross-origin requests. The response is _opaque_, meaning that its headers and body are not available to JavaScript.

- `cors`
  - : If the request is cross-origin then it will use the [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) mechanism.

- `navigate`
  - : A mode for supporting navigation. The `navigate` value is intended to be used only by HTML navigation. A navigate request is created only while navigating between documents.

### Default mode

Requests can be initiated in a variety of ways, and the mode for a request depends on
the particular means by which it was initiated.

For example, when a `Request` object is created using the
[Request()](Web-API-Request-Request--407a86aee6.md) constructor, the value of the `mode` property
for that `Request` is set to `cors`.

However, for requests created other than by the [Request()](Web-API-Request-Request--407a86aee6.md)
constructor, `no-cors` is typically used as the mode; for example, for
embedded resources where the request is initiated from markup, unless the
[`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
attribute is present, the request is in most cases made using the `no-cors`
mode — that is, for the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) or [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements
(except when used with modules), or [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md),
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), or
[iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements.

## Examples

In the following snippet, we create a new request using the
[Request()](Web-API-Request-Request--407a86aee6.md) constructor (for an image file in the same directory as
the script), then save the request mode in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myMode = myRequest.mode; // returns "cors" by default
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/mode)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
