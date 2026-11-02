---
title: 'MDN — ContentIndex: add() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/add
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98880f8af9ff9dd4fb3cab48445f763c611efd0289115baf2393d910ba0d51ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 308
upstream_status:
- experimental
---

# MDN — ContentIndex: add() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContentIndex](Web-API-ContentIndex--8c832299e9.md) · [Content Index API](Web-API-Content_Index_API--1d1f0d81f4.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/add) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindex/add/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindex/add/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ContentIndex.add`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/add)*[worker availability: see upstream page]*

The **`add()`** method of the
[ContentIndex](Web-API-ContentIndex--8c832299e9.md) interface registers an item with the [content index](Web-API-Content_Index_API--1d1f0d81f4.md).

## Syntax

```js-nolint
add(contentDescription)
```

### Parameters

- `contentDescription`
  - : An [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) containing the following data:
    - `id`
      - : A unique [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) identifier.
    - `title`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) title for the item. Used in
        user-visible lists of content.
    - `description`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) description of the item. Used
        in user-visible lists of content.
    - `url`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) containing the URL of the corresponding
        HTML document. Needs to be under the scope of the current
        [service worker](Web-API-ServiceWorker--f41532192a.md).
    - `category` *[optional]*
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) defining the
        category of content. Can be:
        - `''` An empty [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), this is the default.
        - `homepage`
        - `article`
        - `video`
        - `audio`

    - `icons` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of image
        resources, defined as an [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with the following data:
        - `src`
          - : A URL [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) of the source image.
        - `sizes` *[optional]*
          - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) representation of the image size.
        - `type` *[optional]*
          - : The [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the image.
        - `label` *[optional]*
          - : A string representing the accessible name of the icon.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This exception is thrown in the following conditions:
    - The service worker's registration is not present or the service worker does not contain a [FetchEvent](Web-API-FetchEvent--91be10df86.md).
    - One of `id`, `title`, `description` or `url` parameter are missing, not of type [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), or an empty [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).
    - The `url` parameter is not [same-origin policy](https://developer.mozilla.org/en-US/docs/Glossary/same-origin%20policy) with the [service worker](Web-API-ServiceWorker--f41532192a.md).
    - One of the items in `icons` are not an image type, or fetching one of the items in `icons` failed with a network error or decode error.

## Examples

Here we're declaring an item in the correct format and creating an asynchronous
function which uses the `add` method to register it with the
[content index](Web-API-Content_Index_API--1d1f0d81f4.md).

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

The `add` method can also be used within the
[service worker](Web-API-ServiceWorker--f41532192a.md) scope.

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

self.registration.index.add(item);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/add)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/add)

## See also

- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
- [Service Worker API, along with information about Cache and CacheStorage](Web-API-Service_Worker_API--dd1581f80f.md)
