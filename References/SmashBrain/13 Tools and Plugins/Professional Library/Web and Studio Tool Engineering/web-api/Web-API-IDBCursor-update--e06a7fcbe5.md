---
title: 'MDN — IDBCursor: update() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor/update
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9590ff93d12c7fe7e984983c9808da339e58b5dbe3233d4c20ce0edaa3c1baea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 429
---

# MDN — IDBCursor: update() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBCursor: delete() method](Web-API-IDBCursor-delete--20113ff1d8.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex: openCursor() method](Web-API-IDBIndex-openCursor--16c95791f8.md) · [IDBIndex: openKeyCursor() method](Web-API-IDBIndex-openKeyCursor--7ac36abcd7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor/update) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbcursor/update/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbcursor/update/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBCursor.update`

## Reference text

*[worker availability: see upstream page]*

The **`update()`** method of the [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
interface returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and, in a separate thread,
updates the value at the current position of the cursor in the object store. If the
cursor points to a record that has just been deleted, a new record is created.

Be aware that you can't call `update()` (or
[IDBCursor.delete()](Web-API-IDBCursor-delete--20113ff1d8.md)) on cursors obtained from
[IDBIndex.openKeyCursor()](Web-API-IDBIndex-openKeyCursor--7ac36abcd7.md). For such needs, you have to use
[IDBIndex.openCursor()](Web-API-IDBIndex-openCursor--16c95791f8.md) instead.

## Syntax

```js-nolint
update(value)
```

### Parameters

- `value`
  - : The new value to be stored at the current position.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is the key for the updated record.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this IDBCursor's transaction is inactive.
- `ReadOnlyError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the transaction mode is read-only.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the cursor was created using [IDBindex.openKeyCursor](Web-API-IDBIndex-openKeyCursor--7ac36abcd7.md), is currently being iterated, or has iterated past its end.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the underlying object store uses in-line keys and the property in the value at the object store's key path does not match the key in this
    cursor's position.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the data being stored could not be cloned by the internal structured
    cloning algorithm.

## Examples

In this simple fragment we create a transaction, retrieve an object store, then use a
cursor to iterate through all the records in the object store. If the
`albumTitle` of the current cursor is "A farewell to kings", we update year
the album was released using `const request = cursor.update();`.

Note that you cannot change primary keys using `cursor.update()`, hence us
not changing the album title; this would ruin the integrity of the data. In such a
situation, you would have to delete the record altogether and then add a new one using
[IDBObjectStore.add](Web-API-IDBObjectStore-add--db9a3eb96b.md). Note also that you can't directly put
`cursor.value` into an update call, hence the below example using an
intermediary `updateData` variable.

The cursor does not require us to select the data based
on a key; we can just grab all of it. Also note that in each iteration of the loop,
you can grab data from the current record under the cursor object using `cursor.value.foo`. For a complete working example, see our [IDBCursor example](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbcursor) ([View the example live](https://mdn.github.io/dom-examples/indexeddb-examples/idbcursor/)).

```js
function updateResult() {
  list.textContent = "";
  const transaction = db.transaction(["rushAlbumList"], "readwrite");
  const objectStore = transaction.objectStore("rushAlbumList");

  objectStore.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      if (cursor.value.albumTitle === "A farewell to kings") {
        const updateData = cursor.value;

        updateData.year = 2050;
        const request = cursor.update(updateData);
        request.onsuccess = () => {
          console.log("A better album year?");
        };
      }

      const listItem = document.createElement("li");
      listItem.textContent = `${cursor.value.albumTitle}, ${cursor.value.year}`;
      list.appendChild(listItem);
      cursor.continue();
    } else {
      console.log("Entries displayed.");
    }
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor/update)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBCursor/update)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
