---
title: MDN — IDBRecord
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBRecord
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: efa51f338009ea059fa2975acf93f7e755775fc67999f211886e6d5ac8e728fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — IDBRecord

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBIndex: getAllRecords() method](Web-API-IDBIndex-getAllRecords--b79a27f987.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBObjectStore: getAllRecords() method](Web-API-IDBObjectStore-getAllRecords--6a2adaef93.md) · [IDBRequest](Web-API-IDBRequest--2c47892e56.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBRecord) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbrecord/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbrecord/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBRecord`

## Reference text

*[worker availability: see upstream page]*

The **`IDBRecord`** interface of the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) represents a snapshot of a single record in an [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) or [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md).

A request for records using [IDBObjectStore.getAllRecords()](Web-API-IDBObjectStore-getAllRecords--6a2adaef93.md) or [IDBIndex.getAllRecords()](Web-API-IDBIndex-getAllRecords--b79a27f987.md) returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) instance.
On success, the returned object's [result](Web-API-IDBRequest-result--8097956fb9.md) property is populated with an array of `IDBRecord` instances.

## Instance properties

- `key` *[read-only]*
  - : A value representing the record's secondary key.
    For an object store record, this will be the same as `primaryKey`.
    For an index record, it will be the record's key within the index.
- `primaryKey` *[read-only]*
  - : A value representing the record's primary key.
    This key is used to represent the record in the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md).
- `value` *[read-only]*
  - : A value representing the record's value.

## Instance methods

_None._

## Examples

### Basic usage

This example queries an [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) for up to 100 records whose keys come after `"myKey"`, with results sorted in reverse order.

The code first creates a transaction on an [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) named `db` (omitting the code to open the database), and then uses it to get an `IDBObjectStore` containing a contacts list.
It then calls `getAllRecords()` on the object store, returning an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) instance.
Event listeners are added to this request for the `success` and `error` events.
On success, the result `event.target.result` is logged (this is also available as `request.result`).
This result contains an array of `IDBRecord` instances.
Note that because this is a query on an `IDBObjectStore`, the `key` and `primaryKey` in each record have the same value.

```js
// Create a transaction on the database and use it to get the contained store
const transaction = db.transaction(["contactsList"], "readonly");
const objectStore = transaction.objectStore("contactsList");

const query = IDBKeyRange.lowerBound("myKey", true);

const request = objectStore.getAllRecords({
  query,
  count: 100,
  direction: "prev",
});

request.addEventListener("success", (event) => {
  const myRecords = event.target.result; // Array of IDBRecord instances
  console.log(myRecords);
});

request.addEventListener("error", (event) => {
  console.error("Error retrieving records:", event.target.error);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRecord)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBRecord)

## See also

- [IDBObjectStore.getAllRecords()](Web-API-IDBObjectStore-getAllRecords--6a2adaef93.md)
- [IDBIndex.getAllRecords()](Web-API-IDBIndex-getAllRecords--b79a27f987.md)
- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
