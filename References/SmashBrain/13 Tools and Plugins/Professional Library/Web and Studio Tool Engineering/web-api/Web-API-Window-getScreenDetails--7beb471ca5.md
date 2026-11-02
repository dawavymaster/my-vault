---
title: 'MDN — Window: getScreenDetails() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/getScreenDetails
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9390eaa2d7637dea08facce929f1962601231d8a2757b4f3bd3c38ad289dab8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
upstream_status:
- experimental
---

# MDN — Window: getScreenDetails() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) · [Window](Web-API-Window--0813be973f.md) · [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/getScreenDetails) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/getscreendetails/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/getscreendetails/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.getScreenDetails`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window/getScreenDetails)*[secure context required]*

The **`getScreenDetails()`** method of the
[Window](Web-API-Window--0813be973f.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object instance representing the details of all the screens available to the user's device.

## Syntax

```js-nolint
getScreenDetails()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object instance.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if a [window-management](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/window-management) [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) is set that blocks use of the [Window Management API](Web-API-Window_Management_API--c66f2116e7.md), or if the user has explicitly denied the browser's permission request to use the API.

## Examples

When `getScreenDetails()` is invoked, the user will be asked for permission to manage windows on all their displays (the status of this permission can be checked using [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md) to query `window-management`). Provided they grant permission, the resulting [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object contains details of all the screens available to the user's system.

The below example opens a full-size window on each available display.

```js
const screenDetails = await window.getScreenDetails();

// Open a full-size window on each screen available to the device
for (const screen of screenDetails.screens) {
  window.open(
    "https://example.com",
    "_blank",
    `left=${screen.availLeft},
    top=${screen.availTop},
    width=${screen.availWidth},
    height=${screen.availHeight}`,
  );
}
```

> [!NOTE]
> See [Multi-window learning environment](https://mdn.github.io/dom-examples/window-management-api/) for a full example (see the [source code](https://github.com/mdn/dom-examples/tree/main/window-management-api) also).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getScreenDetails)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getScreenDetails)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
