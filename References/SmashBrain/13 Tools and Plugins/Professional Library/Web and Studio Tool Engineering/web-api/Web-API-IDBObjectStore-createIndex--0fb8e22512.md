---
title: 'MDN — IDBObjectStore: createIndex() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/createIndex
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9bbb2d3915795f235396b1ad8067276acf75aaaf14e5086585bbb8cce2c37591
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 524
---

# MDN — IDBObjectStore: createIndex() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/createIndex) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/createindex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/createindex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBObjectStore.createIndex`

## Reference text

*[worker availability: see upstream page]*

The **`createIndex()`** method of the
[IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) interface creates and returns a new
[IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) object in the connected database. It creates a new
field/column defining a new data point for each database record to contain.

Bear in mind that IndexedDB indexes can contain _any_ JavaScript data type;
IndexedDB uses the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) to serialize stored objects, which allows for storage of simple
and complex objects.

Note that this method must be called only from a `VersionChange` transaction
mode callback.

## Syntax

```js-nolint
createIndex(indexName, keyPath)
createIndex(indexName, keyPath, options)
```

### Parameters

- `indexName`
  - : The name of the index to create. Note that it is possible to create an index with an empty name.
- `keyPath`
  - : The key path for the index to use. Note that it is possible to create an index with an empty `keyPath`, and also to pass in a sequence (array) as a `keyPath`.
- `options` *[optional]*
  - : An object which can include the following
    properties:
    - `unique`
      - : If `true`, the index will not allow duplicate values for a single key. Defaults to `false`.
    - `multiEntry`
      - : If `true`, the index will add an entry in the index for each array element when the `keyPath` resolves to an array.
        If `false`, it will add one single entry containing the array. Defaults to `false`.
    - `locale` [Upstream template: non-standard_inline] *[deprecated]*
      - : Allows you to specify a locale for the index.
        Any sorting operations performed on the data via key ranges will then obey sorting rules of that locale.
        You can specify its value in one of three ways:
        - `string`: A string containing a specific locale code, e.g., `en-US`, or `pl`.
        - `auto`: The platform default locale will be used (may be changed by user agent settings).
        - `null` or `undefined`: If no locale is specified, normal JavaScript sorting will be used — not locale-aware.

### Return value

An [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) object: the newly created index.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `ConstraintError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an index with the same name already exists in the object store. Index names are case-sensitive.
- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided key path is a sequence, and `multiEntry` is set to `true` in the `objectParameters` object.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The method was not called from a `versionchange` transaction mode callback, i.e., from inside an [onupgradeneeded](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/upgradeneeded_event) handler.
    - The object store has been deleted.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `keyPath` is not a [valid key path](https://w3c.github.io/IndexedDB/#valid-key-path).
- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the transaction this [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
    belongs to is not active (e.g., has been deleted or removed.) In Firefox
    previous to version 41, an `InvalidStateError` was raised in
    this case as well, which was misleading; this has now been fixed (see
    [Firefox bug 1176165](https://bugzil.la/1176165).)

## Examples

In the following example you can see
the [onupgradeneeded](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/upgradeneeded_event) handler being used to update the
database structure if a database with a higher version number is loaded.
`createIndex()` is used to create new indexes on the object store. For a
full working example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
let db;

// Let us open our database
const DBOpenRequest = window.indexedDB.open("toDoList", 4);

// Two event handlers for opening the database.
DBOpenRequest.onerror = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Error loading database.";
};

DBOpenRequest.onsuccess = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Database initialized.";

  // store the result of opening the database in the db variable.
  // This is used a lot below.
  db = request.result;

  // Run the displayData() function to populate the task list with
  // all the to-do list data already in the IDB
  displayData();
};

// This handler fires when a new database is created and indicates
// either that one has not been created before, or a new version
// was submitted with window.indexedDB.open(). (See above.)
// It is only implemented in recent browsers.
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
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/createIndex)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/createIndex)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
