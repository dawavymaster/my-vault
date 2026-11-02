---
title: 'MDN — IDBIndex: getKey() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getKey
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2374accce5f73a46f21d369a5c212bccd88bb34d83abed51034ef5ecb1b80e8f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 343
---

# MDN — IDBIndex: getKey() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBIndex: get() method](Web-API-IDBIndex-get--a2a1982e34.md) · [IDBIndex: openCursor() method](Web-API-IDBIndex-openCursor--16c95791f8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getKey) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/getkey/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/getkey/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBIndex.getKey`

## Reference text

*[worker availability: see upstream page]*

The **`getKey()`** method of the [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)
interface returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and, in a separate thread,
finds either the primary key that corresponds to the given key in this index or the
first corresponding primary key, if `key` is set to an
[IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).

If a primary key is found, it is set as the `result` of the request object.
Note that this doesn't return the whole record as [IDBIndex.get](Web-API-IDBIndex-get--a2a1982e34.md) does.

## Syntax

```js-nolint
getKey()
getKey(key)
```

### Parameters

- `key` *[optional]*
  - : A key or [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) that identifies a record to be retrieved. If
    this value is null or missing, the browser will use an unbound key range.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is the key for the first record matching the given key or key range.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)'s transaction is inactive.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the key or key range provided contains an invalid key.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) has been deleted or removed.

## Examples

In the following example we open a transaction and an object store, then get the
index `lName` from a simple contacts database. We then open a basic cursor on
the index using [IDBIndex.openCursor](Web-API-IDBIndex-openCursor--16c95791f8.md) — this works the same as opening a
cursor directly on an `ObjectStore` using
[IDBObjectStore.openCursor](Web-API-IDBObjectStore-openCursor--dc46f1f255.md) except that the returned records are sorted
based on the index, not the primary key.

`myIndex.getKey('Bungle')` is then used to retrieve the primary key of the
record with an `lName` of `Bungle`, and the result of that request
is logged to the console when its success callback returns.

Finally, we iterate through each record, and insert the data into an HTML table. For a
complete working example, see our [IndexedDB-examples demo repo](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbindex) ([View the example live](https://mdn.github.io/dom-examples/indexeddb-examples/idbindex/)).

```js
function displayDataByIndex() {
  tableEntry.textContent = "";
  const transaction = db.transaction(["contactsList"], "readonly");
  const objectStore = transaction.objectStore("contactsList");

  const myIndex = objectStore.index("lName");
  const getKeyRequest = myIndex.getKey("Bungle");
  getKeyRequest.onsuccess = () => {
    console.log(getKeyRequest.result);
  };

  myIndex.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const tableRow = document.createElement("tr");
      for (const cell of [
        cursor.value.id,
        cursor.value.lName,
        cursor.value.fName,
        cursor.value.jTitle,
        cursor.value.company,
        cursor.value.eMail,
        cursor.value.phone,
        cursor.value.age,
      ]) {
        const tableCell = document.createElement("td");
        tableCell.textContent = cell;
        tableRow.appendChild(tableCell);
      }
      tableEntry.appendChild(tableRow);

      cursor.continue();
    } else {
      console.log("Entries all displayed.");
    }
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getKey)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getKey)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
