---
title: 'MDN — IDBFactory: deleteDatabase() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBFactory/deleteDatabase
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91beed868e594952bb8447656e9f6bf02f813dabcdd7340068edd332608d925f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 437
---

# MDN — IDBFactory: deleteDatabase() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBDatabase: deleteObjectStore() method](Web-API-IDBDatabase-deleteObjectStore--aba60e23cd.md) · [IDBFactory](Web-API-IDBFactory--3e45feb387.md) · [IDBFactory: open() method](Web-API-IDBFactory-open--eb90f49e57.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBFactory/deleteDatabase) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbfactory/deletedatabase/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbfactory/deletedatabase/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBFactory.deleteDatabase`

## Reference text

*[worker availability: see upstream page]*

The **`deleteDatabase()`** method of the [IDBFactory](Web-API-IDBFactory--3e45feb387.md) interface requests the deletion of a database. The method returns an [IDBOpenDBRequest](Web-API-IDBOpenDBRequest--e5b8e6710a.md) object immediately, and performs the deletion operation asynchronously.

## Syntax

```js-nolint
deleteDatabase(name)
// Non-standard
deleteDatabase(name, options)
```

### Parameters

- `name`
  - : The name of the database you want to delete. Note that attempting to delete a
    database that doesn't exist does not throw an exception, in contrast to
    [IDBDatabase.deleteObjectStore()](Web-API-IDBDatabase-deleteObjectStore--aba60e23cd.md), which does throw an exception if the
    named object store does not exist.
- `options` *[optional]* [Upstream template: Non-standard_Inline]
  - : In Gecko, since [version 26](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/26), you can include
    a non-standard optional storage parameter that specifies whether you want to delete a
    `permanent` (the default value) indexedDB, or an indexedDB in
    `temporary` storage (a.k.a. shared pool.)

### Return value

An [IDBOpenDBRequest](Web-API-IDBOpenDBRequest--e5b8e6710a.md) on which subsequent events related to this request are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is `undefined`.

## Description

If the database is successfully deleted, then a `success` event is fired on the request object returned from `deleteDatabase()`, with its `result` set to `undefined`. If an error occurs during deletion, an `error` event is fired on the request object returned from this method.

When `deleteDatabase()` is called, any other open connections to this particular database are sent a [`versionchange`](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/versionchange_event) event, allowing them to close so that the deletion can proceed.

If a connection is not closed in response to the `versionchange` event, the deletion is blocked: the request's `success` event does not fire, and a [`blocked`](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/blocked_event) event is fired on the request instead. The deletion stays pending until every connection to the database is closed. In the meantime, connections that are still open keep working as normal: they can still run transactions until they are closed. Any later [open()](Web-API-IDBFactory-open--eb90f49e57.md) or `deleteDatabase()` request for the same database is queued behind the pending deletion, and only proceeds once the deletion has completed.

## Examples

### Basic usage

```js
const dbDeleteRequest = indexedDB.deleteDatabase("toDoList");

dbDeleteRequest.onerror = (event) => {
  console.error("Error deleting database.");
};

dbDeleteRequest.onsuccess = (event) => {
  console.log("Database deleted successfully");

  console.log(dbDeleteRequest.result); // undefined
};
```

### Handling a blocked deletion

Imagine two browser tabs sharing access to the same database. The first tab requests deletion, but the second does not respond by closing the database. A `blocked` event fires on the request in the first tab. In this case, you may show the user a warning asking them to close the other tabs.

```js
const dbDeleteRequest = indexedDB.deleteDatabase("toDoList");

dbDeleteRequest.onblocked = (event) => {
  console.warn(
    "Deletion is blocked: close other tabs that have this app open to continue.",
  );
};

dbDeleteRequest.onsuccess = (event) => {
  console.log("Database deleted successfully");
};
```

Usually, you should just handle it automatically by calling [IDBDatabase.close()](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/close) from inside the `versionchange` event handler in the second tab:

```js
// db is an open connection (e.g. from a previous indexedDB.open() success)
db.addEventListener("versionchange", () => {
  db.close();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBFactory/deleteDatabase)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBFactory/deleteDatabase)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
