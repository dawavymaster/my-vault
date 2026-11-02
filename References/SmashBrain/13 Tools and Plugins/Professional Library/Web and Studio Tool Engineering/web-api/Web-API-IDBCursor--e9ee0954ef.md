---
title: MDN — IDBCursor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 04cdb5204cc78707fc9eb15dfdc49a10c309c8d4f597254c59fad8fa6eb3fc21
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 660
---

# MDN — IDBCursor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBCursor: advance() method](Web-API-IDBCursor-advance--4e817c741a.md) · [IDBCursor: continue() method](Web-API-IDBCursor-continue--5c0b985ebd.md) · [IDBCursor: continuePrimaryKey() method](Web-API-IDBCursor-continuePrimaryKey--bf93b04ed1.md) · [IDBCursor: delete() method](Web-API-IDBCursor-delete--20113ff1d8.md) · [IDBCursor: direction property](Web-API-IDBCursor-direction--94270e4d00.md) · [IDBCursor: key property](Web-API-IDBCursor-key--d2ff689c03.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbcursor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbcursor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBCursor`

## Reference text

*[worker availability: see upstream page]*

> [!NOTE]
> Not to be confused with [IDBCursorWithValue](Web-API-IDBCursorWithValue--51fd7a64f0.md) which is just an **`IDBCursor`** interface with an additional **`value`** property.

The **`IDBCursor`** interface of the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) represents a [cursor](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) for traversing or iterating over multiple records in a database.

The cursor has a source that indicates which index or object store it is iterating over. It has a position within the range, and moves in a direction that is increasing or decreasing in the order of record keys. The cursor enables an application to asynchronously process all the records in the cursor's range.

You can have an unlimited number of cursors at the same time. You always get the same `IDBCursor` object representing a given cursor. Operations are performed on the underlying index or object store.

## Instance properties

> [!NOTE]
> [IDBCursorWithValue](Web-API-IDBCursorWithValue--51fd7a64f0.md) is an **`IDBCursor`** interface with an additional **`value`** property.

- [IDBCursor.source](Web-API-IDBCursor-source--39afb8ddf1.md) *[read-only]*
  - : Returns the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) or [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) that the cursor is iterating. This function never returns null or throws an exception, even if the cursor is currently being iterated, has iterated past its end, or its transaction is not active.
- [IDBCursor.direction](Web-API-IDBCursor-direction--94270e4d00.md) *[read-only]*
  - : Returns the direction of traversal of the cursor.
- [IDBCursor.key](Web-API-IDBCursor-key--d2ff689c03.md) *[read-only]*
  - : Returns the key for the record at the cursor's position. If the cursor is outside its range, this is set to `undefined`. The cursor's key can be any data type.
- [IDBCursor.primaryKey](Web-API-IDBCursor-primaryKey--d594a72919.md) *[read-only]*
  - : Returns the cursor's current effective primary key. If the cursor is currently being iterated or has iterated outside its range, this is set to `undefined`. The cursor's primary key can be any data type.
- [IDBCursor.request](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor/request) *[read-only]*
  - : Returns the [IDBRequest](Web-API-IDBRequest--2c47892e56.md) that was used to obtain the cursor.

## Instance methods

- [IDBCursor.advance()](Web-API-IDBCursor-advance--4e817c741a.md)
  - : Sets the number of times a cursor should move its position forward.
- [IDBCursor.continue()](Web-API-IDBCursor-continue--5c0b985ebd.md)
  - : Advances the cursor to the next position along its direction, to the item whose key matches the optional `key` parameter.
- [IDBCursor.continuePrimaryKey()](Web-API-IDBCursor-continuePrimaryKey--bf93b04ed1.md)
  - : Sets the cursor to the given index key and primary key given as arguments.
- [IDBCursor.delete()](Web-API-IDBCursor-delete--20113ff1d8.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and, in a separate thread, deletes the record at the cursor's position, without changing the cursor's position. This can be used to delete specific records.
- [IDBCursor.update()](Web-API-IDBCursor-update--e06a7fcbe5.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and, in a separate thread, updates the value at the current position of the cursor in the object store. This can be used to update specific records.

## Constants

> [!WARNING]
> These constants are no longer available — they were removed in Gecko 25. You should use the string constants directly instead. ([Firefox bug 891944](https://bugzil.la/891944))

- `NEXT`: `"next"` : The cursor shows all records, including duplicates. It starts at the lower bound of the key range and moves upwards (monotonically increasing in the order of keys).
- `NEXTUNIQUE` : `"nextunique"` : The cursor shows all records, excluding duplicates. If multiple records exist with the same key, only the first one iterated is retrieved. It starts at the lower bound of the key range and moves upwards.
- `PREV`: `"prev"` : The cursor shows all records, including duplicates. It starts at the upper bound of the key range and moves downwards (monotonically decreasing in the order of keys).
- `PREVUNIQUE`: `"prevunique"` : The cursor shows all records, excluding duplicates. If multiple records exist with the same key, only the first one iterated is retrieved. It starts at the upper bound of the key range and moves downwards.

## Examples

In this simple fragment we create a transaction, retrieve an object store, then use a cursor to iterate through all the records in the object store. The cursor does not require us to select the data based on a key; we can just grab all of it. Also note that in each iteration of the loop, you can grab data from the current record under the cursor object using `cursor.value.foo`. For a complete working example, see our [IDBCursor example](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbcursor) ([view example live](https://mdn.github.io/dom-examples/indexeddb-examples/idbcursor/).)

```js
function displayData() {
  const transaction = db.transaction(["rushAlbumList"], "readonly");
  const objectStore = transaction.objectStore("rushAlbumList");

  objectStore.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const listItem = document.createElement("li");
      listItem.textContent = `${cursor.value.albumTitle}, ${cursor.value.year}`;
      list.appendChild(listItem);

      cursor.continue();
    } else {
      console.log("Entries all displayed.");
    }
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
