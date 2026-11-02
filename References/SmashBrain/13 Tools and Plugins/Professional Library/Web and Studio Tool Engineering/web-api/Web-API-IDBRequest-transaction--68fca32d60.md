---
title: 'MDN — IDBRequest: transaction property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/transaction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d64f0feb01019c782e1b8ddb2541c7c6d2c9b0df32614ef6f378d229e9e1478
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — IDBRequest: transaction property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBFactory: open() method](Web-API-IDBFactory-open--eb90f49e57.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/transaction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbrequest/transaction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbrequest/transaction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IDBRequest.transaction`

## Reference text

*[worker availability: see upstream page]*

The **`transaction`** read-only property of the IDBRequest
interface returns the transaction for the request, that is, the transaction the
request is being made inside.

This property can be `null` for requests not made within transactions,
such as for requests returned from [IDBFactory.open](Web-API-IDBFactory-open--eb90f49e57.md) — in this case
you're just connecting to a database, so there is no transaction to return. If a
version upgrade is needed when opening a database then during the
[upgradeneeded](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/upgradeneeded_event) event handler the
**`transaction`** property will be an
[IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md) with [mode](Web-API-IDBTransaction-mode--62319d38d4.md) equal
to `"versionchange"`, and can be used to access existing object stores and
indexes, or abort the upgrade. Following the upgrade, the
**`transaction`** property will again be `null`.

## Value

An [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md).

## Examples

The following example requests a given record title, `onsuccess` gets the
associated record from the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) (made available
as `objectStoreTitleRequest.result`), updates
one property of the record, and then puts the updated record back into the object
store in another request. The source of the requests is logged to the developer
console — both originate from the same transaction. For a full working example, see
our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app
([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
const title = "Walk dog";

// Open up a transaction as usual
const objectStore = db
  .transaction(["toDoList"], "readwrite")
  .objectStore("toDoList");

// Get the to-do list object that has this title as its title
const objectStoreTitleRequest = objectStore.get(title);

objectStoreTitleRequest.onsuccess = () => {
  // Grab the data object returned as the result
  const data = objectStoreTitleRequest.result;

  // Update the notified value in the object to "yes"
  data.notified = "yes";

  // Create another request that inserts the item back
  // into the database
  const updateTitleRequest = objectStore.put(data);

  // Log the transaction that originated this request
  console.log(
    `The transaction that originated this request is ${updateTitleRequest.transaction}`,
  );

  // When this new request succeeds, run the displayData()
  // function again to update the display
  updateTitleRequest.onsuccess = () => {
    displayData();
  };
};
```

This example shows how the **`transaction`** property can be
used during a version upgrade to access existing object stores:

```js
const openRequest = indexedDB.open("db", 2);
console.log(openRequest.transaction); // Will log "null".

openRequest.onupgradeneeded = (event) => {
  console.log(openRequest.transaction.mode); // Will log "versionchange".
  const db = openRequest.result;
  if (event.oldVersion < 1) {
    // New database, create "books" object store.
    db.createObjectStore("books");
  }
  if (event.oldVersion < 2) {
    // Upgrading from v1 database: add index on "title" to "books" store.
    const bookStore = openRequest.transaction.objectStore("books");
    bookStore.createIndex("by_title", "title");
  }
};

openRequest.onsuccess = () => {
  console.log(openRequest.transaction); // Will log "null".
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/transaction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/transaction)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
