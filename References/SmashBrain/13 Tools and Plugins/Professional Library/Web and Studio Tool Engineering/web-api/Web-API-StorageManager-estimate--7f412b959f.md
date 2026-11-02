---
title: 'MDN — StorageManager: estimate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6874bc957759d706a9bed6de92d7a54859258f332266a7a8343d64ca885de16f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 325
---

# MDN — StorageManager: estimate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Storage](Web-API-Storage--c74e9baa70.md) · [Storage API](Web-API-Storage_API--1c1de9849d.md) · [Window: localStorage property](Web-API-Window-localStorage--1597ace4bb.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storagemanager/estimate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storagemanager/estimate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.StorageManager.estimate`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`estimate()`** method of the [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) interface asks the Storage Manager for how much storage the current [origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin_policy) takes up (`usage`), and how much space is available (`quota`).

This method operates asynchronously, so it returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the information is available. The promise's fulfillment handler is called with an object containing the usage and quota data.

## Syntax

```js-nolint
estimate()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object with the following properties:

- `quota`
  - : A numeric value in bytes which provides a conservative approximation of the total storage the user's device or computer has available for the site origin or Web app. It's possible that there's more than this amount of space available though you can't rely on that being the case.
- `usage`
  - : A numeric value in bytes approximating the amount of storage space currently being used by the site or Web app, out of the available space as indicated by `quota`. Unit is byte.
- `usageDetails` [Upstream template: Non-standard_Inline]
  - : An object containing a breakdown of `usage` by storage system. All included properties will have a `usage` greater than 0 and any storage system with 0 `usage` will be excluded from the object.

> [!NOTE]
> The returned values are not exact: between compression, deduplication, and obfuscation for security reasons, they will be imprecise.

You may find that the `quota` varies from origin to origin. This variance is based on factors such as:

- How often the user visits
- Public site popularity data
- User engagement signals like bookmarking, adding to homescreen, or accepting push notifications

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if obtaining a local storage shelf failed. For example, if the current origin is an opaque origin or if the user has disabled storage.

## Examples

In this example, we obtain the usage estimates and present the percentage of storage capacity currently used to the user.

### HTML

```html
You're currently using about <span id="percent"></span>% of your estimated
storage quota (<span id="quota"></span>).
```

### JavaScript

```js
navigator.storage.estimate().then((estimate) => {
  document.getElementById("percent").textContent = (
    (estimate.usage / estimate.quota) *
    100
  ).toFixed(2);
  document.getElementById("quota").textContent =
    `${(estimate.quota / 1024 / 1024).toFixed(2)}MB`;
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate)

## See also

- [Storage API](Web-API-Storage_API--1c1de9849d.md)
- [Storage](Web-API-Storage--c74e9baa70.md), the object returned by [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md)
- [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager)
- [navigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/navigator/storage)
