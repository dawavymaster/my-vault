---
title: 'MDN — Window: localStorage property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bffe86c31ee62ca8645a3a29b2ee71b9df756433f5020ba4e6d42db99d30c285
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 463
---

# MDN — Window: localStorage property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Storage](Web-API-Storage--c74e9baa70.md) · [Storage: setItem() method](Web-API-Storage-setItem--5cd779fde2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/localstorage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/localstorage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.localStorage`

## Reference text

The **`localStorage`** read-only property of the [window](Web-API-Window--0813be973f.md) interface allows you to access a [Storage](Web-API-Storage--c74e9baa70.md) object for the [Document](Web-API-Document--50ea3a2869.md)'s [origin](../glossary/Glossary-Origin--63ebd9f4a6.md); the stored data is saved across browser sessions.

`localStorage` is similar to [sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md), except that while `localStorage` data has no expiration time, `sessionStorage` data gets cleared when the page session ends — that is, when the page is closed. (`localStorage` data for a document loaded in a "private browsing" or "incognito" session is cleared when the last "private" tab is closed.)

## Value

A [Storage](Web-API-Storage--c74e9baa70.md) object which can be used to access the current origin's local storage space.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in one of the following cases:
    - The origin is not [a valid scheme/host/port tuple](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md). This can happen if the origin uses the `file:` or `data:` schemes, for example.
    - The request violates a policy decision. For example, the user has configured the browsers to prevent the page from persisting data.

    Note that if the user blocks cookies, browsers will probably interpret this as an instruction to prevent the page from persisting data.

## Description

The keys and the values stored with `localStorage` are in the [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) string format. As with objects, integer keys are automatically converted to strings.

`localStorage` data **is specific to the protocol of the document**. In particular, for a site loaded over HTTP (e.g., `http://example.com`), `localStorage` returns a different object than `localStorage` for the corresponding site loaded over HTTPS (e.g., `https://example.com`).

For documents loaded from `file:` URLs (that is, files opened in the browser directly from the user's local filesystem, rather than being served from a web server) the requirements for `localStorage` behavior are undefined and may vary among different browsers.

In all current browsers, `localStorage` seems to return a different object for each `file:` URL. In other words, each `file:` URL seems to have its own unique local-storage area. But there are no guarantees about that behavior, so you shouldn't rely on it because, as mentioned above, the requirements for `file:` URLs remain undefined. So it's possible that browsers may change their `file:` URL handling for `localStorage` at any time. In fact some browsers _have_ changed their handling for it over time.

## Examples

The following snippet accesses the current domain's local [Storage](Web-API-Storage--c74e9baa70.md) object and adds a data item to it using [Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md), or updates the item if one already exists for that key.

```js
localStorage.setItem("myCat", "Tom");
```

The syntax for reading the `localStorage` item is as follows:

```js
const cat = localStorage.getItem("myCat");
```

The syntax for removing the `localStorage` item is as follows:

```js
localStorage.removeItem("myCat");
```

The syntax for removing all the `localStorage` items is as follows:

```js
localStorage.clear();
```

> [!NOTE]
> Please refer to the [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md) article for a full example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)

## See also

- [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)
- [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md)
