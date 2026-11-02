---
title: 'MDN — IDBIndex: openKeyCursor() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/openKeyCursor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24d9cfafaee08651a7f91ea3b38349d3b67449c0b01bcec218998f5ced520c50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
---

# MDN — IDBIndex: openKeyCursor() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBIndex: openCursor() method](Web-API-IDBIndex-openCursor--16c95791f8.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/openKeyCursor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/openkeycursor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/openkeycursor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBIndex.openKeyCursor`

## Reference text

*[worker availability: see upstream page]*

The **`openKeyCursor()`** method of the
[IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) interface returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and, in
a separate thread, creates a cursor over the specified key range, as arranged by this
index.

The method sets the position of the cursor to the appropriate key, based on the
specified direction.

If the key range is not specified or is null, then the range includes all the keys.

> [!NOTE]
> Cursors returned by `openKeyCursor()` do not
> make the referenced value available as [`IDBIndex.openCursor`](Web-API-IDBIndex-openCursor--16c95791f8.md) does.
> This makes obtaining a list of keys much more efficient.

## Syntax

```js-nolint
openKeyCursor()
openKeyCursor(range)
openKeyCursor(range, direction)
```

### Parameters

- `range` *[optional]*
  - : A key or [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) to use as the cursor's range. If nothing is
    passed, this will default to a key range that selects all the records in this object
    store.
- `direction` *[optional]*
  - : The cursor's [direction](Web-API-IDBCursor--e9ee0954ef.md). See [IDBCursor Constants](Web-API-IDBCursor--e9ee0954ef.md) for possible
    values.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is:

- an [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) object pointing at the first record matching the given query
- `null` if no matching records were found.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)'s transaction is inactive.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the value for the direction parameter is invalid.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the key or key range provided contains an invalid key.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) has been deleted or removed.

## Examples

In the following example we open a transaction and an object store, then get the
index `lName` from a simple contacts database. We then open a key cursor on
the index using `openKeyCursor()` — this works the same as opening a cursor
directly on an `ObjectStore` using
[IDBObjectStore.openKeyCursor](Web-API-IDBObjectStore-openKeyCursor--3bf5292407.md) except that the returned records are sorted
based on the index, not the primary key.

Finally, we iterate through each record in the index, and insert the last name and the
corresponding primary key of the referenced record into an HTML table.

```js
function displayDataByIndex() {
  tableEntry.textContent = "";
  const transaction = db.transaction(["contactsList"], "readonly");
  const objectStore = transaction.objectStore("contactsList");

  const myIndex = objectStore.index("lName");

  myIndex.openKeyCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const tableRow = document.createElement("tr");
      tableRow.appendChild(document.createElement("td")).textContent =
        cursor.key;
      tableRow.appendChild(document.createElement("td")).textContent =
        cursor.primaryKey;
      tableEntry.appendChild(tableRow);

      cursor.continue();
    } else {
      console.log("All last names displayed.");
    }
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/openKeyCursor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/openKeyCursor)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
