---
title: MDN — Storage
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Storage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 000cfbb0f7d07d8ebcdcc5cb00c7dad953b6728e6e55e05e77ee23a566a28833
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
---

# MDN — Storage

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [Storage: setItem() method](Web-API-Storage-setItem--5cd779fde2.md) · [Web Storage API](Web-API-Web_Storage_API--76be8558d5.md) · [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md) · [Window: localStorage property](Web-API-Window-localStorage--1597ace4bb.md) · [Window: sessionStorage property](Web-API-Window-sessionStorage--2a5de93eb9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Storage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Storage`

## Reference text

The **`Storage`** interface of the [Web Storage API](Web-API-Web_Storage_API--76be8558d5.md) provides access to a particular domain's session or local storage. It allows, for example, the addition, modification, or deletion of stored data items.

To manipulate, for instance, the session storage for a domain, a call to [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) is made; whereas for local storage the call is made to [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md).

## Instance properties

- [Storage.length](https://developer.mozilla.org/en-US/docs/Web/API/Storage/length) *[read-only]*
  - : Returns an integer representing the number of data items stored in the `Storage` object.

## Instance methods

- [Storage.key()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/key)
  - : When passed a number `n`, this method will return the name of the nth key in the storage.
- [Storage.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem)
  - : When passed a key name, will return that key's value.
- [Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md)
  - : When passed a key name and value, will add that key to the storage, or update that key's value if it already exists.
- [Storage.removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/removeItem)
  - : When passed a key name, will remove that key from the storage.
- [Storage.clear()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/clear)
  - : When invoked, will empty all keys out of the storage.

## Examples

Here we access a `Storage` object by calling `localStorage`. We first test whether the local storage contains data items using `!localStorage.getItem('bgcolor')`. If it does, we run a function called `setStyles()` that grabs the data items using [Storage.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem) and uses those values to update page styles. If it doesn't, we run another function, `populateStorage()`, which uses [Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md) to set the item values, then runs `setStyles()`.

```js
if (!localStorage.getItem("bgcolor")) {
  populateStorage();
} else {
  setStyles();
}

function populateStorage() {
  localStorage.setItem("bgcolor", document.getElementById("bgcolor").value);
  localStorage.setItem("font", document.getElementById("font").value);
  localStorage.setItem("image", document.getElementById("image").value);

  setStyles();
}

function setStyles() {
  const currentColor = localStorage.getItem("bgcolor");
  const currentFont = localStorage.getItem("font");
  const currentImage = localStorage.getItem("image");

  document.getElementById("bgcolor").value = currentColor;
  document.getElementById("font").value = currentFont;
  document.getElementById("image").value = currentImage;

  htmlElem.style.backgroundColor = `#${currentColor}`;
  pElem.style.fontFamily = currentFont;
  imgElem.setAttribute("src", currentImage);
}
```

> [!NOTE]
> To see this running as a complete working example, see our [Web Storage Demo](https://mdn.github.io/dom-examples/web-storage/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Storage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Storage)

## See also

- [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)
- [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md)
- [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md)
- [CacheStorage](Web-API-CacheStorage--e131246ef0.md)
