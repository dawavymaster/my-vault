---
title: MDN — IDBKeyRange
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 83b1f99e76e081ab7cdb43063b205fd2aca15955b6db7c7caf28c7861b58241b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 534
---

# MDN — IDBKeyRange

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBKeyRange: bound() static method](Web-API-IDBKeyRange-bound_static--667d5be884.md) · [IDBKeyRange: lower property](Web-API-IDBKeyRange-lower--0e97282c57.md) · [IDBKeyRange: lowerBound() static method](Web-API-IDBKeyRange-lowerBound_static--566009ab7f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbkeyrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbkeyrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBKeyRange`

## Reference text

*[worker availability: see upstream page]*

The **`IDBKeyRange`** interface of the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) represents a continuous interval over some data type that is used for keys. Records can be retrieved from [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) and [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) objects using keys or a range of keys. You can limit the range using lower and upper bounds. For example, you can iterate over all values of a key in the value range A–Z.

A key range can be a single value or a range with upper and lower bounds or endpoints. If the key range has both upper and lower bounds, then it is _bounded_; if it has no bounds, it is _unbounded_. A bounded key range can either be open (the endpoints are excluded) or closed (the endpoints are included). To retrieve all keys within a certain range, you can use the following code constructs:

| Range                       | Code                                   |
| --------------------------- | -------------------------------------- |
| All keys ≥ **x**            | `IDBKeyRange.lowerBound(x)`            |
| All keys > **x**            | `IDBKeyRange.lowerBound(x, true)`      |
| All keys ≤ **y**            | `IDBKeyRange.upperBound(y)`            |
| All keys < **y**            | `IDBKeyRange.upperBound(y, true)`      |
| All keys ≥ **x** && ≤ **y** | `IDBKeyRange.bound(x, y)`              |
| All keys > **x** &&< **y**  | `IDBKeyRange.bound(x, y, true, true)`  |
| All keys > **x** && ≤ **y** | `IDBKeyRange.bound(x, y, true, false)` |
| All keys ≥ **x** &&< **y**  | `IDBKeyRange.bound(x, y, false, true)` |
| The key = **z**             | `IDBKeyRange.only(z)`                  |

A key is in a key range if the following conditions are true:

- The lower value of the key range is one of the following:
  - `undefined`
  - Less than key value
  - Equal to key value if `lowerOpen` is `false`.

- The upper value of the key range is one of the following:
  - `undefined`
  - Greater than key value
  - Equal to key value if `upperOpen` is `false`.

## Instance properties

- [IDBKeyRange.lower](Web-API-IDBKeyRange-lower--0e97282c57.md) *[read-only]*
  - : Lower bound of the key range.
- [IDBKeyRange.upper](Web-API-IDBKeyRange-upper--ddb480b6fe.md) *[read-only]*
  - : Upper bound of the key range.
- [IDBKeyRange.lowerOpen](Web-API-IDBKeyRange-lowerOpen--6d339d1477.md) *[read-only]*
  - : Returns false if the lower-bound value is included in the key range.
- [IDBKeyRange.upperOpen](Web-API-IDBKeyRange-upperOpen--e39466993a.md) *[read-only]*
  - : Returns false if the upper-bound value is included in the key range.

## Static methods

- [IDBKeyRange.bound()](Web-API-IDBKeyRange-bound_static--667d5be884.md)
  - : Creates a new key range with upper and lower bounds.
- [IDBKeyRange.only()](Web-API-IDBKeyRange-only_static--a12d4d430a.md)
  - : Creates a new key range containing a single value.
- [IDBKeyRange.lowerBound()](Web-API-IDBKeyRange-lowerBound_static--566009ab7f.md)
  - : Creates a new key range with only a lower bound.
- [IDBKeyRange.upperBound()](Web-API-IDBKeyRange-upperBound_static--234f0e6968.md)
  - : Creates a new upper-bound key range.

## Instance methods

- [IDBKeyRange.includes()](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange/includes)
  - : Returns a boolean indicating whether a specified key is inside the key range.

## Examples

The following example illustrates how you'd use a key range. Here we declare a `keyRangeValue` as a range between values of `"A"` and `"F"`. We open a transaction (using [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)) and an object store, and open a cursor with [IDBObjectStore.openCursor](Web-API-IDBObjectStore-openCursor--dc46f1f255.md), declaring `keyRangeValue` as its optional key range value. This means that the cursor will only retrieve records with keys inside that range. This range includes the values `"A"` and `"F"`, as we haven't declared that they should be open bounds.
If we used `IDBKeyRange.bound("A", "F", true, true);`, then the range would not include `"A"` and `"F"`, only the values between them.

> [!NOTE]
> For a more complete example allowing you to experiment with key range, have a look at our [IDBKeyRange-example](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbkeyrange) repo ([view the example live too](https://mdn.github.io/dom-examples/indexeddb-examples/idbkeyrange/).)

```js
function displayData() {
  const keyRangeValue = IDBKeyRange.bound("A", "F");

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBKeyRange)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
