---
title: MDN — IDBDatabase
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 044a4e242c501475b187f85a770da2809000834c7e4efb7f7b7e2f0bd8b5b8ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 479
---

# MDN — IDBDatabase

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase: createObjectStore() method](Web-API-IDBDatabase-createObjectStore--779331381a.md) · [IDBDatabase: deleteObjectStore() method](Web-API-IDBDatabase-deleteObjectStore--aba60e23cd.md) · [IDBDatabase: transaction() method](Web-API-IDBDatabase-transaction--e994a09e82.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbdatabase/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbdatabase/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBDatabase`

## Reference text

*[worker availability: see upstream page]*

The **`IDBDatabase`** interface of the IndexedDB API provides a [connection to a database](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md); you can use an `IDBDatabase` object to open a [transaction](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) on your database then create, manipulate, and delete objects (data) in that database. The interface provides the only way to get and manage versions of the database.

> [!NOTE]
> Everything you do in IndexedDB always happens in the context of a [transaction](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md), representing interactions with data in the database. All objects in IndexedDB — including object stores, indexes, and cursors — are tied to a particular transaction. Thus, you cannot execute commands, access data, or open anything outside of a transaction.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase)

## Instance properties

- [IDBDatabase.name](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/name) *[read-only]*
  - : A string that contains the name of the connected database.
- [IDBDatabase.version](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/version) *[read-only]*
  - : A 64-bit integer that contains the version of the connected database. When a database is first created, this attribute is an empty string.
- [IDBDatabase.objectStoreNames](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/objectStoreNames) *[read-only]*
  - : A [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) that contains a list of the names of the [object stores](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) currently in the connected database.

## Instance methods

Inherits from: [EventTarget](Web-API-EventTarget--2559768534.md)

- [IDBDatabase.close()](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/close)
  - : Returns immediately and closes the connection to a database in a separate thread.
- [IDBDatabase.createObjectStore()](Web-API-IDBDatabase-createObjectStore--779331381a.md)
  - : Creates and returns a new object store or index.
- [IDBDatabase.deleteObjectStore()](Web-API-IDBDatabase-deleteObjectStore--aba60e23cd.md)
  - : Destroys the object store with the given name in the connected database, along with any indexes that reference it.
- [IDBDatabase.transaction()](Web-API-IDBDatabase-transaction--e994a09e82.md)
  - : Immediately returns a transaction object ([IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)) containing the [IDBTransaction.objectStore](Web-API-IDBTransaction-objectStore--c611908fae.md) method, which you can use to access your object store. Runs in a separate thread.

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [`close`](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/close_event)
  - : An event fired when the database connection is unexpectedly closed.

- [`versionchange`](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/versionchange_event)
  - : An event fired when a database structure change was requested.

The following events are available to `IDBDatabase` via event bubbling from [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md):

- `IDBTransaction` [`abort`](Web-API-IDBTransaction-abort_event--c5167a2181.md)
  - : An event fired when a transaction is aborted.
- `IDBTransaction` [`error`](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/error_event)
  - : An event fired when a request returns an error and the event bubbles up to the connection object.

## Example

In the following code snippet, we open a database asynchronously ([IDBFactory](Web-API-IDBFactory--3e45feb387.md)), handle success and error cases, and create a new object store in the case that an upgrade is needed (`IDBDatabase`). For a complete working example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
// Let us open our database
const DBOpenRequest = window.indexedDB.open("toDoList", 4);

// these two event handlers act on the IDBDatabase object,
// when the database is opened successfully, or not
DBOpenRequest.onerror = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Error loading database.";
};

DBOpenRequest.onsuccess = (event) => {
  node.appendChild(document.createElement("li")).textContent =
    "Database initialized.";

  // store the result of opening the database in the db
  // variable. This is used a lot later on
  db = DBOpenRequest.result;

  // Run the displayData() function to populate the task
  // list with all the to-do list data already in the IDB
  displayData();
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

  // Create an objectStore for this database using
  // IDBDatabase.createObjectStore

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
```

This next line opens up a transaction on the Database, then opens an object store that we can then manipulate the data inside of.

```js
const objectStore = db
  .transaction("toDoList", "readwrite")
  .objectStore("toDoList");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
