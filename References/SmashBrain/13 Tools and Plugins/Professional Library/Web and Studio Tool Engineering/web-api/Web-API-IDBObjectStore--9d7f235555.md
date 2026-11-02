---
title: MDN — IDBObjectStore
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f710c4171b672292cacdd375de62e269394cc903091c6693994849bad5cdab5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 620
---

# MDN — IDBObjectStore

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBCursorWithValue](Web-API-IDBCursorWithValue--51fd7a64f0.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore: add() method](Web-API-IDBObjectStore-add--db9a3eb96b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBObjectStore`

## Reference text

*[worker availability: see upstream page]*

The **`IDBObjectStore`** interface of the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) represents an object store in a database. Records within an object store are sorted according to their keys. This sorting enables fast insertion, look-up, and ordered retrieval.

## Instance properties

- [IDBObjectStore.indexNames](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/indexNames) *[read-only]*
  - : A list of the names of [indexes](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) on objects in this object store.
- [IDBObjectStore.keyPath](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/keyPath) *[read-only]*
  - : The [key path](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) of this object store. If this attribute is `null`, the application must provide a key for each modification operation.
- [IDBObjectStore.name](Web-API-IDBObjectStore-name--1461edae8c.md)
  - : The name of this object store.
- [IDBObjectStore.transaction](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/transaction) *[read-only]*
  - : The [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md) object to which this object store belongs.
- [IDBObjectStore.autoIncrement](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/autoIncrement) *[read-only]*
  - : The value of the auto increment flag for this object store.

## Instance methods

- [IDBObjectStore.add()](Web-API-IDBObjectStore-add--db9a3eb96b.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, creates a [structured clone](https://html.spec.whatwg.org/multipage/common-dom-interfaces.html#structured-clone) of the `value`, and stores the cloned value in the object store. This is for adding new records to an object store.
- [IDBObjectStore.clear()](Web-API-IDBObjectStore-clear--52af1283d6.md)
  - : Creates and immediately returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and clears this object store in a separate thread. This is for deleting all current records out of an object store.
- [IDBObjectStore.count()](Web-API-IDBObjectStore-count--85e08a191e.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, returns the total number of records that match the provided key or [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md). If no arguments are provided, it returns the total number of records in the store.
- [IDBObjectStore.createIndex()](Web-API-IDBObjectStore-createIndex--0fb8e22512.md)
  - : Creates a new index during a version upgrade, returning a new [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) object in the connected database.
- [IDBObjectStore.delete()](Web-API-IDBObjectStore-delete--f8edc195e5.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, deletes the store object selected by the specified key. This is for deleting individual records out of an object store.
- [IDBObjectStore.deleteIndex()](Web-API-IDBObjectStore-deleteIndex--16327aba22.md)
  - : Destroys the specified index in the connected database, used during a version upgrade.
- [IDBObjectStore.get()](Web-API-IDBObjectStore-get--affc1633a5.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, returns the store object store selected by the specified key. This is for retrieving specific records from an object store.
- [IDBObjectStore.getKey()](Web-API-IDBObjectStore-getKey--aee8e0ed7b.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, retrieves and returns the record key for the object in the object stored matching the specified parameter.
- [IDBObjectStore.getAll()](Web-API-IDBObjectStore-getAll--a13d5b2a41.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, retrieves all objects in the object store matching the specified parameter or all objects in the store if no parameters are given.
- [IDBObjectStore.getAllKeys()](Web-API-IDBObjectStore-getAllKeys--82509d9064.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, retrieves record keys for all objects in the object store matching the specified parameter or all objects in the store if no parameters are given.
- [IDBObjectStore.getAllRecords()](Web-API-IDBObjectStore-getAllRecords--6a2adaef93.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, finds all matching records in the object store (including primary keys and values) that correspond to the given key or are in range, if `key` is an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).
- [IDBObjectStore.index()](Web-API-IDBObjectStore-index--86f9e6c260.md)
  - : Opens an index from this object store after which it can, for example, be used to return a sequence of records sorted by that index using a cursor.
- [IDBObjectStore.openCursor()](Web-API-IDBObjectStore-openCursor--dc46f1f255.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, returns a new [IDBCursorWithValue](Web-API-IDBCursorWithValue--51fd7a64f0.md) object. Used for iterating through an object store by primary key with a cursor.
- [IDBObjectStore.openKeyCursor()](Web-API-IDBObjectStore-openKeyCursor--3bf5292407.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, returns a new [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md). Used for iterating through an object store with a key.
- [IDBObjectStore.put()](Web-API-IDBObjectStore-put--0d2e557681.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, creates a [structured clone](https://html.spec.whatwg.org/multipage/common-dom-interfaces.html#structured-clone) of the `value`, and stores the cloned value in the object store. This is for updating existing records in an object store when the transaction's mode is `readwrite`.

## Example

This example shows a variety of different uses of object stores, from updating the data structure with [IDBObjectStore.createIndex](Web-API-IDBObjectStore-createIndex--0fb8e22512.md) inside an `onupgradeneeded` function, to adding a new item to our object store with [IDBObjectStore.add](Web-API-IDBObjectStore-add--db9a3eb96b.md). For a full working example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
// Let us open our database
const DBOpenRequest = window.indexedDB.open("toDoList", 4);

DBOpenRequest.onsuccess = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Database initialized.";

  // store the result of opening the database in db.
  db = DBOpenRequest.result;
};

// This event handles the event whereby a new version of
// the database needs to be created Either one has not
// been created before, or a new version number has been
// submitted via the window.indexedDB.open line above
DBOpenRequest.onupgradeneeded = (event) => {
  const db = event.target.result;

  db.onerror = (event) => {
    note.appendChild(document.createElement("li")).textContent =
      "Error loading database.";
  };

  // Create an objectStore for this database

  const objectStore = db.createObjectStore("toDoList", {
    keyPath: "taskTitle",
  });

  // define what data items the objectStore will contain

  objectStore.createIndex("hours", "hours", { unique: false });
  objectStore.createIndex("minutes", "minutes", { unique: false });
  objectStore.createIndex("day", "day", { unique: false });
  objectStore.createIndex("month", "month", { unique: false });
  objectStore.createIndex("year", "year", { unique: false });

  objectStore.createIndex("notified", "notified", { unique: false });

  note.appendChild(document.createElement("li")).textContent =
    "Object store created.";
};

// Create a new item to add in to the object store
const newItem = [
  {
    taskTitle: "Walk dog",
    hours: 19,
    minutes: 30,
    day: 24,
    month: "December",
    year: 2013,
    notified: "no",
  },
];

// open a read/write db transaction, ready for adding the data
const transaction = db.transaction(["toDoList"], "readwrite");

// report on the success of the transaction completing, when everything is done
transaction.oncomplete = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Transaction completed.";
};

transaction.onerror = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Transaction not opened due to error. Duplicate items not allowed.";
};

// create an object store on the transaction
const objectStore = transaction.objectStore("toDoList");
// make a request to add our newItem object to the object store
const objectStoreRequest = objectStore.add(newItem[0]);

objectStoreRequest.onsuccess = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Request successful.";
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
