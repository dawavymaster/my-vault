---
title: 'MDN — IDBDatabase: createObjectStore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/createObjectStore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bdccdce8469d3cb9bbb14b96773fa807b0a7a8eb21556e7491f8d7cae4884932
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — IDBDatabase: createObjectStore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/createObjectStore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbdatabase/createobjectstore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbdatabase/createobjectstore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBDatabase.createObjectStore`

## Reference text

*[worker availability: see upstream page]*

The **`createObjectStore()`** method of the
[IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) interface creates and returns a new [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md).

The method takes the name of the store as well as a parameter object that lets you
define important optional properties. You can use the property to uniquely identify
individual objects in the store. As the property is an identifier, it should be unique
to every object, and every object should have that property.

This method can be called _only_ within a [`versionchange`](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/versionchange_event)
transaction.

## Syntax

```js-nolint
createObjectStore(name)
createObjectStore(name, options)
```

### Parameters

- `name`
  - : The name of the new object store to be created. Note that it is possible to create
    an object store with an empty name.
- `options` *[optional]*
  - : An options object whose attributes are optional parameters to the method. It
    includes the following properties:
    - `keyPath` *[optional]*
      - : The [key path](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md)
        to be used by the new object store. If empty or not specified, the
        object store is created without a key path and uses
        [out-of-line keys](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md).
        You can also pass in an array as a `keyPath`.
    - `autoIncrement` *[optional]*
      - : If `true`, the object store has a [key generator](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md).
        Defaults to <code>false</code>.

### Return value

A new [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md).

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) with a `name` of
one of the following types:

- `ConstraintError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an object store with the given name (based on a case-sensitive comparison)
    already exists in the connected database.
- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `autoIncrement` is set to true and `keyPath` is
    either an empty string or an array.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the method was not called from a
    `versionchange` transaction callback.
- `SyntaxError`
  - : Thrown if the `keyPath` option contains an invalid key path.
- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if a request is made on a source database that does not exist
    (for example, when the database has been deleted or removed), or if the associated upgrade transaction has completed or is processing a request.

## Examples

```js
// Let us open our database
const request = window.indexedDB.open("toDoList", 4);

// This handler is called when a new version of the database
// is created, either when one has not been created before
// or when a new version number is submitted by calling
// window.indexedDB.open().
// This handler is only supported in recent browsers.
request.onupgradeneeded = (event) => {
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
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/createObjectStore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/createObjectStore)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
