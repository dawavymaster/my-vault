---
title: MDN — IDBRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a324376c84c2e35f359fd6c2ec8cc9e8b9d43d049335a2ece9e8c326aff58cad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 503
---

# MDN — IDBRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBFactory: open() method](Web-API-IDBFactory-open--eb90f49e57.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbrequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbrequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBRequest`

## Reference text

*[worker availability: see upstream page]*

The **`IDBRequest`** interface of the IndexedDB API provides access to results of asynchronous requests to databases and database objects using event handler attributes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest)

## Instance properties

_Also inherits properties from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [IDBRequest.error](Web-API-IDBRequest-error--24ddb51235.md) *[read-only]*
  - : Returns a [DOMException](Web-API-DOMException--e2b088cb9e.md) in the event of an unsuccessful request, indicating what went wrong.
- [IDBRequest.result](Web-API-IDBRequest-result--8097956fb9.md) *[read-only]*
  - : Returns the result of the request. If the request is not completed, the result is not available and an `InvalidStateError` exception is thrown.
- [IDBRequest.source](Web-API-IDBRequest-source--01591c306b.md) *[read-only]*
  - : The source of the request, such as an [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) or an [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md). If no source exists (such as when calling [IDBFactory.open](Web-API-IDBFactory-open--eb90f49e57.md)), it returns null.
- [IDBRequest.readyState](Web-API-IDBRequest-readyState--aedd8b306c.md) *[read-only]*
  - : The state of the request. Every request starts in the `pending` state. The state changes to `done` when the request completes successfully or when an error occurs.
- [IDBRequest.transaction](Web-API-IDBRequest-transaction--68fca32d60.md) *[read-only]*
  - : The transaction for the request. This property can be null for certain requests, for example those returned from [IDBFactory.open](Web-API-IDBFactory-open--eb90f49e57.md) unless an upgrade is needed. (You're just connecting to a database, so there is no transaction to return).

## Instance methods

_No methods, but inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [`error`](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/error_event)
  - : Fired when an error caused a request to fail.
- [`success`](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/success_event)
  - : Fired when an `IDBRequest` succeeds.

## Description

The results of all database read and write operations are reported using a request object of this type.

The request object does not initially contain any information about the result of the operation, but once information becomes available, an event is fired on the request, and the information becomes available through the properties of the `IDBRequest` instance.

All asynchronous operations immediately return an `IDBRequest` instance. Each request has a `readyState` that is set to the `'pending'` state; this changes to `'done'` when the request is completed or fails. When the state is set to `done`, every request returns a `result` and an `error`, and an event is fired on the request. When the state is still `pending`, any attempt to access the `result` or `error` raises an `InvalidStateError` exception.

In plain words, all asynchronous methods return a request object. If the request has been completed successfully, the result is made available through the `result` property and an event indicating success is fired at the request ([success](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/success_event)). If an error occurs while performing the operation, the exception is made available through the `error` property and an error event is fired ([error](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/error_event)).
The data in `result` depends on the operation that was called.

The interface [IDBOpenDBRequest](Web-API-IDBOpenDBRequest--e5b8e6710a.md) is derived from `IDBRequest`.

## Example

### Basic usage

In the following code snippet, we open a database asynchronously and make a request; event listeners for `error` and `success` are included to handle the success and error cases.
For a full working example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/).)

```js
let db;

// Let us open our database
const DBOpenRequest = window.indexedDB.open("toDoList", 4);

// Handle the case where there is an error opening the database
DBOpenRequest.addEventListener("error", (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Error loading database.";
});

// Handle the case where the database opens successfully
DBOpenRequest.addEventListener("success", (event) => {
  note.appendChild(document.createElement("li")).textContent =
    "Database initialized.";

  // store the result of opening the database.
  db = DBOpenRequest.result;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
