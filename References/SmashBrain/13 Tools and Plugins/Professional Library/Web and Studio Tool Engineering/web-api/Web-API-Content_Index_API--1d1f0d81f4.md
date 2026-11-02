---
title: MDN — Content Index API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Content_Index_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1fa85a5b72a1cd7cc4b1d40c79c24efd3ccdf6be26422978ed7b335ecd1786c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 510
upstream_status:
- experimental
---

# MDN — Content Index API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContentIndex](Web-API-ContentIndex--8c832299e9.md) · [ContentIndex: add() method](Web-API-ContentIndex-add--8a469806a9.md) · [ContentIndexEvent](Web-API-ContentIndexEvent--405a72a3f6.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Content_Index_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/content_index_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/content_index_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.ContentIndex', 'api.ServiceWorkerRegistration.index']`
- spec-urls: `https://wicg.github.io/content-index/spec/`

## Reference text

[MDN DefaultAPISidebar — Content Index API](https://developer.mozilla.org/en-US/docs/Web/API/Content_Index_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Content_Index_API)*[worker availability: see upstream page]*

The **Content Index API** allows developers to register their offline enabled content with the browser.

## Concepts and usage

As it stands, offline web content is not easily discoverable by users. Content indexing allows developers to tell the browser about their specific offline content. This allows users to discover and view what is available, while giving developers the ability to add and manage this content. Examples could be a news website prefetching the latest articles in the background, or a content streaming app registering downloaded content.

The Content Index API is an extension to [service workers](Web-API-Service_Worker_API--dd1581f80f.md), which allows developers to add URLs and metadata of already cached pages, under the scope of the current service worker. The browser can then use these entries to display offline reading to a user. As a developer you can also display these entries within your application.

Indexed entries do not automatically expire. It's good practice to present an interface for clearing out entries, or periodically remove older entries.

> [!NOTE]
> The API supports indexing URLs corresponding to HTML documents. A URL for a cached media file, for example, can't be indexed directly. Instead, you need to provide a URL for a page that displays media, and which works offline.

## Interfaces

- [ContentIndex](Web-API-ContentIndex--8c832299e9.md) *[experimental]*
  - : Provides functionality to register content available offline.
- [ContentIndexEvent](Web-API-ContentIndexEvent--405a72a3f6.md) *[experimental]*
  - : Defines the object used to represent the [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) event.

### Extensions to other interfaces

The following additions to the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) have been specified in the Content Index API spec to provide an entry point for using content indexing.

- [ServiceWorkerRegistration.index](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/index) *[read-only]* *[experimental]*
  - : Returns a reference to the [ContentIndex](Web-API-ContentIndex--8c832299e9.md) interface for indexing cached pages.
- [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) event *[experimental]*
  - : Fired when content is removed by the user agent.

## Examples

All the following examples assume a service worker has been registered. For more information see the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md).

### Feature detection and interface access

Here we get a reference to the [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md), then check for the `index` property, which gives us access to the content index interface.

```js
// reference registration
const registration = await navigator.serviceWorker.ready;

// feature detection
if ("index" in registration) {
  // Content Index API functionality
  const contentIndex = registration.index;
}
```

### Adding to the content index

Here we're declaring an item in the correct format and creating an asynchronous function which uses the [add()](Web-API-ContentIndex-add--8a469806a9.md) method to register it with the content index.

```js
// our content
const item = {
  id: "post-1",
  url: "/posts/amet.html",
  title: "Amet consectetur adipisicing",
  description:
    "Repellat et quia iste possimus ducimus aliquid a aut eaque nostrum.",
  icons: [
    {
      src: "/media/dark.png",
      sizes: "128x128",
      type: "image/png",
    },
  ],
  category: "article",
};

// our asynchronous function to add indexed content
async function registerContent(data) {
  const registration = await navigator.serviceWorker.ready;

  // feature detect Content Index
  if (!registration.index) {
    return;
  }

  // register content
  try {
    await registration.index.add(data);
  } catch (e) {
    console.log("Failed to register content: ", e.message);
  }
}
```

### Retrieving items within the current index

The below example shows an asynchronous function that retrieves items within the content index and iterates over each entry, building a list for the interface.

```js
async function createReadingList() {
  // access our service worker registration
  const registration = await navigator.serviceWorker.ready;

  // get our index entries
  const entries = await registration.index.getAll();

  // create a containing element
  const readingListElem = document.createElement("div");

  // test for entries
  if (entries.length === 0) {
    // if there are no entries, display a message
    const message = document.createElement("p");
    message.innerText =
      "You currently have no articles saved for offline reading.";

    readingListElem.append(message);
  } else {
    // if entries are present, display in a list of links to the content
    const listElem = document.createElement("ul");

    for (const entry of entries) {
      const listItem = document.createElement("li");

      const anchorElem = document.createElement("a");
      anchorElem.innerText = entry.title;
      anchorElem.setAttribute("href", entry.url);

      listElem.append(listItem);
    }

    readingListElem.append(listElem);
  }
}
```

### Unregistering indexed content

Below is an asynchronous function, that removes an item from the content index.

```js
async function unregisterContent(article) {
  // reference registration
  const registration = await navigator.serviceWorker.ready;

  // feature detect Content Index
  if (!registration.index) return;

  // unregister content from index
  await registration.index.delete(article.id);
}
```

All the above methods are available within the scope of the [service worker](Web-API-ServiceWorker--f41532192a.md). They are accessible from the [WorkerGlobalScope.self](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/self) property:

```js
// service worker script

self.registration.index.add(item);

self.registration.index.delete(item.id);

const contentIndexItems = self.registration.index.getAll();
```

### The contentdelete event

When an item is removed from the user agent interface, a `contentdelete` event is received by the service worker.

```js
self.addEventListener("contentdelete", (event) => {
  console.log(event.id);

  // logs content index id, which can then be used to determine what content to delete from your cache
});
```

The [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) event is only fired when the deletion happens due to interaction with the browser's built-in user interface. It is not fired when the [ContentIndex.delete()](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/delete) method is called.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Content_Index_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Content_Index_API)

## See also

- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
- [Service Worker API, along with information about Cache and CacheStorage](Web-API-Service_Worker_API--dd1581f80f.md)
