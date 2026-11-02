---
title: MDN — IDBTransaction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 318a75074d229590bf51b0f14dc567044fcfe9dc20cb5040c4e06fd43a1027fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1083
---

# MDN — IDBTransaction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBDatabase: transaction() method](Web-API-IDBDatabase-transaction--e994a09e82.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbtransaction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbtransaction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBTransaction`

## Reference text

*[worker availability: see upstream page]*

The **`IDBTransaction`** interface of the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) provides a static, asynchronous transaction on a database using event handler attributes. All reading and writing of data is done within transactions. You use [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) to start transactions, `IDBTransaction` to set the mode of the transaction (e.g., is it `readonly` or `readwrite`), and you access an [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) to make a request. You can also use an `IDBTransaction` object to abort transactions.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction)

Transactions are started when the transaction is created, not when the first request is placed; for example consider this:

```js
const trans1 = db.transaction("foo", "readwrite");
const trans2 = db.transaction("foo", "readwrite");
const objectStore2 = trans2.objectStore("foo");
const objectStore1 = trans1.objectStore("foo");
objectStore2.put("2", "key");
objectStore1.put("1", "key");
```

After the code is executed the object store should contain the value "2", since `trans2` should run after `trans1`.

A transaction alternates between _active_ and _inactive_ states between event loop tasks. It's active in the task when it was created, and in each task of the requests' [`success`](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/success_event) or [`error`](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/error_event) event handlers. It's inactive in all other tasks, in which case placing requests will fail. If no new requests are placed when the transaction is active, and there are no other outstanding requests, the transaction will automatically commit.

## Transaction failures

Transactions can fail for a fixed number of reasons, all of which (except the user agent crash) will trigger an abort callback:

- Abort due to bad requests, e.g., trying to `add()` the same key twice, or `put()` with the same index key with a uniqueness constraint. This causes an error on the request, which can bubble up to an error on the transaction, which aborts the transaction. This can be prevented by using `preventDefault()` on the error event on the request.
- An explicit `abort()` call from script.
- An uncaught exception in the request's `success`/`error` handler.
- An I/O error (e.g., an actual failure to write to disk, or other OS/hardware failure).
- Quota exceeded.
- A user agent crash.

## Firefox durability guarantees

Note that as of Firefox 40, IndexedDB transactions have relaxed durability guarantees to increase performance (see [Firefox bug 1112702](https://bugzil.la/1112702).) Previously in a `readwrite` transaction, a [complete](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/complete_event) event was fired only when all data was guaranteed to have been flushed to disk. In Firefox 40+ the `complete` event is fired after the OS has been told to write the data but potentially before that data has actually been flushed to disk. The `complete` event may thus be delivered quicker than before, however, there exists a small chance that the entire transaction will be lost if the OS crashes or there is a loss of system power before the data is flushed to disk. Since such catastrophic events are rare, most consumers should not need to concern themselves further.

If you must ensure durability for some reason (e.g., you're storing critical data that cannot be recomputed later) you can force a transaction to flush to disk before delivering the `complete` event by creating a transaction using the experimental (non-standard) `readwriteflush` mode (see [IDBDatabase.transaction](Web-API-IDBDatabase-transaction--e994a09e82.md)).

## Instance properties

- [IDBTransaction.db](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/db) *[read-only]*
  - : The database connection with which this transaction is associated.
- [IDBTransaction.durability](Web-API-IDBTransaction-durability--2258db397b.md) *[read-only]*
  - : Returns the durability hint the transaction was created with.
- [IDBTransaction.error](Web-API-IDBTransaction-error--6a6c01e522.md) *[read-only]*
  - : Returns a [DOMException](Web-API-DOMException--e2b088cb9e.md) indicating the type of error that occurred when there is an unsuccessful transaction. This property is `null` if the transaction is not finished, is finished and successfully committed, or was aborted with the [IDBTransaction.abort()](Web-API-IDBTransaction-abort--a5dc066e82.md) function.
- [IDBTransaction.mode](Web-API-IDBTransaction-mode--62319d38d4.md) *[read-only]*
  - : The mode for isolating access to data in the object stores that are in the scope of the transaction. The default value is `readonly`.
- [IDBTransaction.objectStoreNames](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/objectStoreNames) *[read-only]*
  - : Returns a [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) of the names of [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) objects associated with the transaction.

## Instance methods

Inherits from: [EventTarget](Web-API-EventTarget--2559768534.md)

- [IDBTransaction.abort()](Web-API-IDBTransaction-abort--a5dc066e82.md)
  - : Rolls back all the changes to objects in the database associated with this transaction. If this transaction has been aborted or completed, this method fires an error event.
- [IDBTransaction.objectStore()](Web-API-IDBTransaction-objectStore--c611908fae.md)
  - : Returns an [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) object representing an object store that is part of the scope of this transaction.
- [IDBTransaction.commit()](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/commit)
  - : For an active transaction, commits the transaction. Note that this doesn't normally _have_ to be called — a transaction will automatically commit when all outstanding requests have been satisfied and no new requests have been made. `commit()` can be used to start the commit process without waiting for events from outstanding requests to be dispatched.

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [`abort`](Web-API-IDBTransaction-abort_event--c5167a2181.md)
  - : An event fired when the `IndexedDB` transaction is aborted.
    Also available via the `onabort` property; this event bubbles to [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md).
- [`complete`](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/complete_event)
  - : An event fired when the transaction successfully completes.
    Also available via the `oncomplete` property.
- [`error`](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/error_event)
  - : An event fired when a request returns an error and the event bubbles up to the connection object ([IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)).
    Also available via the `onerror` property.

## Mode constants

> [!WARNING]
> These constants are no longer available — they were removed in Gecko 25. You should use the string constants directly instead. ([Firefox bug 888598](https://bugzil.la/888598))

Transactions can have one of three modes:

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Constant</th>
      <th scope="col">Value</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <code>READ_ONLY</code>
      </td>
      <td>"readonly" (0 in Chrome)</td>
      <td><p>Allows data to be read but not changed.</p></td>
    </tr>
    <tr>
      <td>
        <code>READ_WRITE</code>
      </td>
      <td>"readwrite" (1 in Chrome)</td>
      <td>
        Allows reading and writing of data in existing data stores to be
        changed.
      </td>
    </tr>
    <tr>
      <td>
        <code>VERSION_CHANGE</code>
      </td>
      <td>"versionchange" (2 in Chrome)</td>
      <td>
        Allows any operation to be performed, including ones that delete and
        create object stores and indexes. Transactions of this mode cannot run
        concurrently with other transactions. Transactions in this mode are
        known as "upgrade transactions."
      </td>
    </tr>
  </tbody>
</table>

Even if these constants are now deprecated, you can still use them to provide backward compatibility if required. You should code defensively in case the object is not available anymore:

```js
const myIDBTransaction = window.IDBTransaction ||
  window.webkitIDBTransaction || { READ_WRITE: "readwrite" };
```

## Examples

In the following code snippet, we open a read/write transaction on our database and add some data to an object store. Note also the functions attached to transaction event handlers to report on the outcome of the transaction opening in the event of success or failure. For a full working example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
const note = document.getElementById("notifications");

// an instance of a db object for us to store the IDB data in
let db;

// Let us open our database
const DBOpenRequest = window.indexedDB.open("toDoList", 4);

DBOpenRequest.onsuccess = (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Database initialized.";

  // store the result of opening the database in the db
  // variable. This is used a lot below
  db = DBOpenRequest.result;

  // Add the data to the database
  addData();
};

function addData() {
  // Create a new object to insert into the IDB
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

  // open a read/write db transaction, ready to add data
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

  // create an object store on the transaction
  const objectStore = transaction.objectStore("toDoList");

  // add our newItem object to the object store
  const objectStoreRequest = objectStore.add(newItem[0]);

  objectStoreRequest.onsuccess = (event) => {
    // report the success of the request (this does not mean the item
    // has been stored successfully in the DB - for that you need transaction.oncomplete)
    note.appendChild(document.createElement("li")).textContent =
      "Request successful.";
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
