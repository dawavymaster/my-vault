---
title: 'MDN — IDBDatabase: transaction() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/transaction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ff74fd25d58f38328643c946c22a791e699fa407878b1857fbbe2484e568e58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 455
---

# MDN — IDBDatabase: transaction() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/transaction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbdatabase/transaction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbdatabase/transaction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBDatabase.transaction`

## Reference text

*[worker availability: see upstream page]*

The **`transaction`** method of the [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) interface immediately returns a transaction object ([IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)) containing the [IDBTransaction.objectStore](Web-API-IDBTransaction-objectStore--c611908fae.md) method, which you can use to access your object store.

## Syntax

```js-nolint
transaction(storeNames)
transaction(storeNames, mode)
transaction(storeNames, mode, options)
```

### Parameters

- `storeNames`
  - : The names of object stores that are in the scope of the new transaction, declared as an array of strings. Specify only the object stores that you need to access.
    If you need to access only one object store, you can specify its name as a string.
    Therefore the following lines are equivalent:

    ```js
    db.transaction(["my-store-name"]);
    db.transaction("my-store-name");
    ```

    If you need to access all object stores in the database, you can use the property [IDBDatabase.objectStoreNames](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/objectStoreNames):

    ```js
    const transaction = db.transaction(db.objectStoreNames);
    ```

    Passing an empty array will throw an exception.

- `mode` *[optional]*
  - : The types of access that can be performed in the transaction.
    Transactions are opened in one of three modes:
    - `readonly`
      - : Open a transaction for reading from an object store. This is the default mode.
    - `readwrite`
      - : Open a transaction for both reading and writing from an object store.
        This should only be used if need to write into the database.
    - `readwriteflush` [Upstream template: non-standard_inline] *[experimental]*
      - : Force a transaction to flush to disk before delivering the `complete` event.
        This might be used for storing critical data that cannot be recomputed later.

- `options` *[optional]*
  - : Object defining additional options, including:
    - `durability`
      - : One of the three string-literal values below:
        - `"strict"`
          - : The user agent may consider that the transaction has successfully committed only after verifying that all outstanding changes have been successfully written to a persistent storage medium.
            This is recommended where the risk of data loss outweighs the impact of its use on performance and power (compared to `relaxed`).
        - `"relaxed"`
          - : The user agent may consider that the transaction has successfully committed as soon as all outstanding changes have been written to the operating system, without subsequent verification.
            This offers better performance than `strict`, and is recommended for ephemeral data such as caches or quickly changing records.
        - `"default"`
          - : The user agent should use its default durability behavior for the storage bucket.
            This is the default for transactions if not otherwise specified.

### Return value

An [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md) object.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [close()](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/close) method has previously been called on this [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) instance.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an object store specified in the 'storeNames' parameter has been deleted or removed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the value for the `mode` parameter is invalid.
- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the function was called with an empty list of store names.

## Examples

In this example we open a database connection, then use transaction() to open a transaction on the database.
For a complete example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
let db;

// Let us open our database
const DBOpenRequest = window.indexedDB.open("toDoList", 4);

DBOpenRequest.onsuccess = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Database initialized.";

  // store the result of opening the database in the db variable.
  // This is used a lot below
  db = DBOpenRequest.result;

  // Run the displayData() function to populate the task list with
  // all the to-do list data already in the IDB
  displayData();
};

// open a read/write db transaction, ready for adding the data
const transaction = db.transaction(["toDoList"], "readwrite");

// report on the success of opening the transaction
transaction.oncomplete = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Transaction completed: database modification finished.";
};

transaction.onerror = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Transaction not opened due to error. Duplicate items not allowed.";
};

// you would then go on to do something to this database
// via an object store
const objectStore = transaction.objectStore("toDoList");
// etc.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/transaction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/transaction)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
