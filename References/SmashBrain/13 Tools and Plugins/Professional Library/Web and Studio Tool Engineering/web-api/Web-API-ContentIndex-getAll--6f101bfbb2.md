---
title: 'MDN — ContentIndex: getAll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/getAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 146cb297a5ba135613d598c78227e8b9feb1d6ef261e5d39f8fd2a8fcc41f20a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
upstream_status:
- experimental
---

# MDN — ContentIndex: getAll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContentIndex](Web-API-ContentIndex--8c832299e9.md) · [Content Index API](Web-API-Content_Index_API--1d1f0d81f4.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/getAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindex/getall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindex/getall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ContentIndex.getAll`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/getAll)*[worker availability: see upstream page]*

The **`getAll()`** method of the
[ContentIndex](Web-API-ContentIndex--8c832299e9.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with
an iterable list of content index entries.

## Syntax

```js-nolint
getAll()
```

### Parameters

None.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
`contentDescription` items.

- `contentDescription`
  - : Each item returned is an [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) containing the following data:
    - `id`
      - : A unique [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) identifier.
    - `title`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) title of the item.
        Used in user-visible lists of content.
    - `description`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) description of the item.
        Used in user-visible lists of content.
    - `url`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) containing the URL of the corresponding HTML document.
        Needs to be under the scope of the current [service worker](Web-API-ServiceWorker--f41532192a.md).
    - `category` *[optional]*
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) defining the category of content.
        Can be:
        - `''` An empty [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), this is the default.
        - `homepage`
        - `article`
        - `video`
        - `audio`

    - `icons` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of image resources, defined as an [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with the following data:
        - `src`
          - : A URL [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) of the source image.
        - `sizes` *[optional]*
          - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) representation of the image size.
        - `type` *[optional]*
          - : The [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the image.
        - `label` *[optional]*
          - : A string representing the accessible name of the icon.

### Exceptions

No exceptions are thrown. If there are no items in the Content Index, an empty
[Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) is returned.

## Examples

The below example shows an asynchronous function that retrieves items within the
[content index](Web-API-Content_Index_API--1d1f0d81f4.md) and iterates over each entry, building
a list for the interface.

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/getAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/getAll)

## See also

- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
- [Service Worker API, along with information about Cache and CacheStorage](Web-API-Service_Worker_API--dd1581f80f.md)
