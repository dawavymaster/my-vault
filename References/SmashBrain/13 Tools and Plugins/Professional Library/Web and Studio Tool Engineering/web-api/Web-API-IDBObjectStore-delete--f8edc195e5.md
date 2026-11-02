---
title: 'MDN — IDBObjectStore: delete() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/delete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92675bffa131ba8f3fa7fb0da167616f7546f4065eac67fcca2d2c65ca7c309f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — IDBObjectStore: delete() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBCursor: delete() method](Web-API-IDBCursor-delete--20113ff1d8.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/delete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/delete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/delete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBObjectStore.delete`

## Reference text

*[worker availability: see upstream page]*

The **`delete()`** method of the
[IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) interface returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object,
and, in a separate thread, deletes the specified record or records.

Either a key or an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) can be passed, allowing one or multiple
records to be deleted from a store. To delete all records in a store, use
[IDBObjectStore.clear](Web-API-IDBObjectStore-clear--52af1283d6.md).

Bear in mind that if you are using an [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md), you can use
the [IDBCursor.delete()](Web-API-IDBCursor-delete--20113ff1d8.md) method to more efficiently delete the current
record — without having to explicitly look up the record's key.

## Syntax

```js-nolint
delete(key)
```

### Parameters

- `key`
  - : The key of the record to be deleted, or an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) to delete all
    records with keys in range.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is `undefined`.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of the following types:

- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this object store's transaction is inactive.
- `ReadOnlyError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the object store's transaction mode is read-only.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the object store has been deleted.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `key` is not a [valid key](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) or a [key range](Web-API-IDBKeyRange--2e0bdbf7fb.md).

## Examples

The following code snippet shows the `deleteItem()` function,
which is part of the To-do Notifications example app. This app stores to-do
list items using IndexedDB. You can
[see the app's complete code on GitHub](https://github.com/mdn/dom-examples/tree/main/to-do-notifications), and
[try out the app live](https://mdn.github.io/dom-examples/to-do-notifications/).

The `deleteItem()` function is called when the user clicks the
button to delete a to-do list item. The item key is set in the button's
`'data-task'` data attribute, so the function
knows which item to delete. The function opens a database transaction in
which to delete the item, supplying its key. When the transaction completes,
the function updates the app UI to report that the item was deleted.

Note that in this function `db` is a global variable
referring to an [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) object that is initialized when
the app loads.

```js
function deleteItem(event) {
  // retrieve the name of the task we want to delete
  let dataTask = event.target.getAttribute("data-task");

  // open a database transaction and delete the task, finding it by the name we retrieved above
  let transaction = db.transaction(["toDoList"], "readwrite");
  let request = transaction.objectStore("toDoList").delete(dataTask);

  // report that the data item has been deleted
  transaction.oncomplete = () => {
    // delete the parent of the button, which is the list item, so it no longer is displayed
    event.target.parentNode.parentNode.removeChild(event.target.parentNode);
    note.appendChild(document.createElement("li")).textContent =
      `Task "${dataTask}" deleted.`;
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/delete)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/delete)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
