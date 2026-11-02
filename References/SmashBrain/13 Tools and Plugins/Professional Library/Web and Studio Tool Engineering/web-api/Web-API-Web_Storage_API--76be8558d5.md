---
title: MDN — Web Storage API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3447ecc50fed4cac0f00e1670ab229d15efb45617551b90eaa3e111597b4c337
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 916
---

# MDN — Web Storage API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [Storage](Web-API-Storage--c74e9baa70.md) · [Storage: setItem() method](Web-API-Storage-setItem--5cd779fde2.md) · [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_storage_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_storage_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Window.localStorage', 'api.Window.sessionStorage']`

## Reference text

[MDN DefaultAPISidebar — Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API)

The **Web Storage API** provides mechanisms by which browsers can store key/value pairs, in a much more intuitive fashion than using [cookies](https://developer.mozilla.org/en-US/docs/Glossary/cookie).

## Concepts and usage

The two mechanisms within Web Storage are as follows:

- `sessionStorage` is partitioned by browser tabs and by [origin](../glossary/Glossary-Origin--63ebd9f4a6.md). The main document, and all embedded [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) (iframes), are grouped by their origin and each origin has access to its own separate storage area. Closing the browser tab destroys all `sessionStorage` data associated with that tab.
- `localStorage` is partitioned by [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) only. All documents with the same origin have access to the same `localStorage` area, and it persists even when the browser is closed and reopened.

These mechanisms are available via the [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) and [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md) properties. Accessing one of these will return an instance of a [Storage](Web-API-Storage--c74e9baa70.md) object, through which data items can be set, retrieved and removed. A different storage object is used for the `sessionStorage` and `localStorage` for each origin — they function and are controlled separately.

To learn about the amount of storage available using the APIs, and what happens when storage limits are exceeded, see [Storage quotas and eviction criteria](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).

Both `sessionStorage` and `localStorage` in Web Storage are synchronous in nature. This means that when data is set, retrieved, or removed from these storage mechanisms, the operations are performed synchronously, blocking the execution of other JavaScript code until the operation is completed. This synchronous behavior can potentially affect the performance of the web application, especially if there is a large amount of data being stored or retrieved.

Developers should be cautious when performing operations on `sessionStorage` or `localStorage` that involve a significant amount of data or computationally intensive tasks. It is important to optimize code and minimize synchronous operations to prevent blocking the user interface and causing delays in the application's responsiveness.

Asynchronous alternatives, such as [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md), may be more suitable for scenarios where performance is a concern or when dealing with larger datasets. These alternatives allow for non-blocking operations, enabling smoother user experiences and better performance in web applications.

> [!NOTE]
> Access to Web Storage from third-party IFrames is denied if the user has [disabled third-party cookies](https://support.mozilla.org/en-US/kb/third-party-cookies-firefox-tracking-protection).

## Determining storage access by a third party

Each origin has its own storage — this is true for both web storage and [shared storage](https://developer.mozilla.org/en-US/docs/Web/API/Shared_Storage_API). However, access of third-party (i.e., embedded) code to shared storage depends on its [browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md). The context in which a third-party code from another origin runs determines the storage access of the third-party code.

[Source image: A box diagram showing a top-level browsing context called publisher.com, with third-party content embedded in it](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/embedded-content.png)

Third-party code can be added to another site by injecting it with a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element or by setting the source of an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) to a site that contains third-party code. The method used for integrating third-party code determines the browsing context of the code.

- If your third-party code is added to another site with a `<script>` element, your code will be executed in the browsing context of the embedder. Therefore, when you call [Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md) or [SharedStorage.set()](https://developer.mozilla.org/en-US/docs/Web/API/SharedStorage/set), the key/value pair will be written to the embedder's storage. From the browser's perspective, there is no difference between first-party code and third-party code when a `<script>` tag is used.
- When your third-party code is added to another site within an `<iframe>`, the code inside the `<iframe>` will be executed with the origin of the `<iframe>`'s browsing context. If the code inside the `<iframe>` calls [Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md), data will be written into the local or session storage of the `<iframe>`'s origin. If the `<iframe>` code calls [SharedStorage.set()](https://developer.mozilla.org/en-US/docs/Web/API/SharedStorage/set), the data will be written into the shared storage of the `<iframe>`'s origin.

## Web Storage interfaces

- [Storage](Web-API-Storage--c74e9baa70.md)
  - : Allows you to set, retrieve and remove data for a specific domain and storage type (session or local).
- [Window](Web-API-Window--0813be973f.md)
  - : The Web Storage API extends the [Window](Web-API-Window--0813be973f.md) object with two new properties — [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) and [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md) — which provide access to the current domain's session and local [Storage](Web-API-Storage--c74e9baa70.md) objects respectively, and a [storage](Web-API-Window-storage_event--fba021f5d4.md) event handler that fires when a storage area changes (e.g., a new item is stored).
- [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md)
  - : The `storage` event is fired on a document's `Window` object when a storage area changes.

## Examples

To illustrate some typical web storage usage, we have created an example, imaginatively called [Web Storage Demo](https://github.com/mdn/dom-examples/tree/main/web-storage). The [landing page](https://mdn.github.io/dom-examples/web-storage/) provides controls that can be used to customize the color, font and decorative image. When you choose different options, the page is instantly updated; in addition your choices are stored in `localStorage`, so that when you leave the page then load it again later on your choices are remembered.

In addition, we have provided an [event output page](https://mdn.github.io/dom-examples/web-storage/event.html) — if you load this page in another tab, then make changes to your choices in the landing page, you'll see the updated storage information outputted as the [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md) is fired.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API)

## Private Browsing / Incognito modes

Private windows, incognito mode, and similarly named privacy browsing options, don't store data like history and cookies. In private mode, `localStorage` is treated like `sessionStorage`. The storage APIs are still available and fully functional, but all data stored in the private window is deleted when the browser or browser tab is closed.

## See also

- [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)
- [Browser storage quotas and eviction criteria](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md)
