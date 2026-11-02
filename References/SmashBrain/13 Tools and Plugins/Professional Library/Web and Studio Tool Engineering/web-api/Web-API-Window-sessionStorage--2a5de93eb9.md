---
title: 'MDN — Window: sessionStorage property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e03c42a6722123f237f6c5a0d92c5e1d8fcec3860867cac62cc8a2b615e0964
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 395
---

# MDN — Window: sessionStorage property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Storage](Web-API-Storage--c74e9baa70.md) · [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md) · [Window: localStorage property](Web-API-Window-localStorage--1597ace4bb.md) · [Window: opener property](Web-API-Window-opener--18af04cafb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/sessionstorage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/sessionstorage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.sessionStorage`

## Reference text

The read-only **`sessionStorage`** property accesses a session [Storage](Web-API-Storage--c74e9baa70.md) object for the current [origin](../glossary/Glossary-Origin--63ebd9f4a6.md). `sessionStorage` is similar to [localStorage](Web-API-Window-localStorage--1597ace4bb.md); the difference is that while `localStorage` is partitioned by origin only, `sessionStorage` is partitioned by both origin and browser tabs (top-level browsing contexts). The data in `sessionStorage` is only kept for the duration of the page session.

- Whenever a document is loaded in a particular tab in the browser, a unique page session gets created and assigned to that particular tab. That page session is accessible only in that particular tab. The main document, and all embedded [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) (iframes), are grouped by their origin and each origin has access to its own separate storage area.
- If the page has an [opener](Web-API-Window-opener--18af04cafb.md), the `sessionStorage` is initially a copy of the opener's `sessionStorage` object. However, they are still separate and changes to one do not affect the other. To prevent the `sessionStorage` from being copied, use one of the techniques that remove `opener` (see [Window.opener](Web-API-Window-opener--18af04cafb.md)).
- A page session lasts as long as the tab or the browser is open, and survives over page reloads and restores.
- Opening a page in a new tab or window creates a new session with the value of the top-level browsing context, which differs from how session cookies work.
- Closing the tab/window ends the session and clears the data in `sessionStorage`.

## Value

A [Storage](Web-API-Storage--c74e9baa70.md) object which can be used to access the current origin's
session storage space.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in one of the following cases:
    - The origin is not [a valid scheme/host/port tuple](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md). This can happen if the origin uses the `file:` or `data:` schemes, for example.
    - The request violates a policy decision. For example, the user has configured the browsers to prevent the page from persisting data.

    Note that if the user blocks cookies, browsers will probably interpret this as an instruction to prevent the page from persisting data.

## Examples

### Basic usage

```js
// Save data to sessionStorage
sessionStorage.setItem("key", "value");

// Get saved data from sessionStorage
let data = sessionStorage.getItem("key");

// Remove saved data from sessionStorage
sessionStorage.removeItem("key");

// Remove all saved data from sessionStorage
sessionStorage.clear();
```

### Saving text between refreshes

The following example autosaves the contents of a text field, and if the browser is
refreshed, restores the text field content so that no writing is lost.

```js
// Get the text field that we're going to track
let field = document.getElementById("field");

// See if we have an autosave value
// (this will only happen if the page is accidentally refreshed)
if (sessionStorage.getItem("autosave")) {
  // Restore the contents of the text field
  field.value = sessionStorage.getItem("autosave");
}

// Listen for changes in the text field
field.addEventListener("change", () => {
  // And save the results into the session storage object
  sessionStorage.setItem("autosave", field.value);
});
```

> [!NOTE]
> Please refer to the [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md) article for a full example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage)

## See also

- [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)
- [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md)
