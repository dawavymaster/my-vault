---
title: 'MDN — IDBKeyRange: lowerBound() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange/lowerBound_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42120ac0768e4bf70f28140605bbe30a917d5e54db918a2b619893895bddcef6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — IDBKeyRange: lowerBound() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBObjectStore: openCursor() method](Web-API-IDBObjectStore-openCursor--dc46f1f255.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange/lowerBound_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbkeyrange/lowerbound_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbkeyrange/lowerbound_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.IDBKeyRange.lowerBound_static`

## Reference text

*[worker availability: see upstream page]*

The **`lowerBound()`** static method of the
[IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) interface creates a new key range with only a lower bound.
By default, it includes the lower endpoint value and is closed.

## Syntax

```js-nolint
IDBKeyRange.lowerBound(lower)
IDBKeyRange.lowerBound(lower, open)
```

### Parameters

- `lower`
  - : Specifies the lower bound of the new key range.
- `open` *[optional]*
  - : Indicates whether the lower bound excludes the endpoint value. The default is
    false.

### Return value

[IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md): The newly created key range.

### Exceptions

- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the key associated with the `lower` parameter is not a valid key.

## Examples

The following example illustrates how you'd use a lower bound key range. Here we
declare `keyRangeValue = IDBKeyRange.lowerBound("F", false);` — a range that
includes the value "F" and everything after it. We open a transaction (using
[IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)) and an object store, and open a Cursor with
[IDBObjectStore.openCursor](Web-API-IDBObjectStore-openCursor--dc46f1f255.md), declaring `keyRangeValue` as its
optional key range value. This means that the cursor will only retrieve the record with
the key value "F" and all that come after it. If we used
`IDBKeyRange.lowerBound("F", true);`, then the range would not include "F";
only the values after it.

> [!NOTE]
> For a more complete example allowing you to experiment with
> key range, have a look at our [IDBKeyRange-example](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbkeyrange) repo
> ([view the example live too](https://mdn.github.io/dom-examples/indexeddb-examples/idbkeyrange/).)

```js
function displayData() {
  const keyRangeValue = IDBKeyRange.lowerBound("F");

  const transaction = db.transaction(["fThings"], "readonly");
  const objectStore = transaction.objectStore("fThings");

  objectStore.openCursor(keyRangeValue).onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const listItem = document.createElement("li");
      listItem.textContent = `${cursor.value.fThing}, ${cursor.value.fRating}`;
      list.appendChild(listItem);

      cursor.continue();
    } else {
      console.log("Entries all displayed.");
    }
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange/lowerBound_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange/lowerBound_static)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
