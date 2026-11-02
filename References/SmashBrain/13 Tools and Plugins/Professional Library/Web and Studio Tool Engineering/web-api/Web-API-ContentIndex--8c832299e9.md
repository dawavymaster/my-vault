---
title: MDN — ContentIndex
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31fb7f2d4aeb77962d96b9a67f5e6cef32887ac5e4490e546efc9be7e57076c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
upstream_status:
- experimental
---

# MDN — ContentIndex

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContentIndex: add() method](Web-API-ContentIndex-add--8a469806a9.md) · [ContentIndex: getAll() method](Web-API-ContentIndex-getAll--6f101bfbb2.md) · [Content Index API](Web-API-Content_Index_API--1d1f0d81f4.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ContentIndex`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex)*[worker availability: see upstream page]*

The **`ContentIndex`** interface of the [Content Index API](Web-API-Content_Index_API--1d1f0d81f4.md) allows developers to register their offline enabled content with the browser.

## Instance properties

There are no properties of this interface.

## Instance methods

- [ContentIndex.add()](Web-API-ContentIndex-add--8a469806a9.md) *[experimental]*
  - : Registers an item with the [content index](Web-API-Content_Index_API--1d1f0d81f4.md).
- [ContentIndex.delete()](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/delete) *[experimental]*
  - : Unregisters an item from the currently indexed content.
- [ContentIndex.getAll()](Web-API-ContentIndex-getAll--6f101bfbb2.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an iterable list of content index entries.

## Examples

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

Here we're declaring an item in the correct format and creating an asynchronous function which uses the [add()](Web-API-ContentIndex-add--8a469806a9.md) method to register it with the [content index](Web-API-Content_Index_API--1d1f0d81f4.md).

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

The below example shows an asynchronous function that retrieves items within the [content index](Web-API-Content_Index_API--1d1f0d81f4.md) and iterates over each entry, building a list for the interface.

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

Below is an asynchronous function, that removes an item from the [content index](Web-API-Content_Index_API--1d1f0d81f4.md).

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex)

## See also

- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
- [Service Worker API, along with information about Cache and CacheStorage](Web-API-Service_Worker_API--dd1581f80f.md)
