---
title: 'MDN — IDBObjectStore: getAllRecords() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllRecords
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a29d638d22227d5de5b02894656594837a3c0e147299465604cfe4abd5fa6695
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
---

# MDN — IDBObjectStore: getAllRecords() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBObjectStore: getAll() method](Web-API-IDBObjectStore-getAll--a13d5b2a41.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllRecords) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/getallrecords/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/getallrecords/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBObjectStore.getAllRecords`

## Reference text

The **`getAllRecords()`** method of the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) interface retrieves all records (including primary keys and values) from the object store.

`getAllRecords()` effectively combines the functionality of [getAllKeys()](Web-API-IDBObjectStore-getAllKeys--82509d9064.md) and [getAll()](Web-API-IDBObjectStore-getAll--a13d5b2a41.md) by enumerating both primary keys and values at the same time.
This combined operation enables certain data retrieval patterns to be significantly faster than alternatives such as iteration with cursors.

## Syntax

```js-nolint
getAllRecords()
getAllRecords(options)
```

### Parameters

An options object whose properties can include:

- `query` *[optional]*
  - : A key or an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) identifying the records to retrieve. If this value is `null` or not specified, the browser will use an unbound key range.
- `count` *[optional]*
  - : The number of records to return. If this value exceeds the number of records in the query, the browser will retrieve only the queried records. If the value is less than `0` or greater than `2^32 - 1`, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception will be thrown.
- `direction` *[optional]*
  - : An enumerated value specifying the direction in which the records are traversed, which in turn defines the order in which they are returned. Possible values are:
    - `next`
      - : The records are traversed from the beginning, in increasing key order. This is the default value.
    - `nextunique`
      - : The records are traversed from the beginning, in increasing key order. This will yield the same records as `next`, because duplicate keys are not allowed in `IDBObjectStore`s.
    - `prev`
      - : The records are traversed from the end, in decreasing key order.
    - `prevunique`
      - : The records are traversed from the end, in decreasing key order. This will yield the same records as `prev`, because duplicate keys are not allowed in `IDBObjectStore`s.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is an [array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [IDBRecord](Web-API-IDBRecord--3f631c8ff1.md) instances representing all records that match the given query, up to the number specified by `count` (if provided).

Each [IDBRecord](Web-API-IDBRecord--3f631c8ff1.md) instance contains the following properties:

- `key`
  - : A value representing the record's key.
    This is identical to the `primaryKey` property.
- `primaryKey`
  - : The record's primary key.
- `value`
  - : A value representing the record's value.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of the following types:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) has been deleted or removed.
- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)'s transaction is inactive.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the [`count`](#count) parameter is not between `0` and `2^32 - 1`, inclusive.

## Examples

### Basic usage

This example queries an [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) for up to 100 records whose keys come after `"myKey"`, with results sorted in reverse order.

The code first creates a transaction on an [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) named `db` (omitting the code to open the database), and then uses it to get an `IDBObjectStore` containing a contacts list.
It then calls `getAllRecords()` on the object store, returning an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) instance.
Event listeners are added to this request for the `success` and `error` events.
On success, the result `event.target.result` is logged (this also available as `request.result`).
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllRecords)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllRecords)

## See also

- [IDBObjectStore.getAll()](Web-API-IDBObjectStore-getAll--a13d5b2a41.md), [IDBObjectStore.getAllKeys()](Web-API-IDBObjectStore-getAllKeys--82509d9064.md)
- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- [Faster IndexedDB reads with getAllRecords() example](https://microsoftedge.github.io/Demos/idb-getallrecords/) from Microsoft, 2025
