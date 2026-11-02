---
title: 'MDN — IDBIndex: getAll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd63a9805ba352e64de13f3d38c1671525ddf31974bd7f9d8106fe5a1504ffef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 447
---

# MDN — IDBIndex: getAll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/getall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/getall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBIndex.getAll`

## Reference text

The **`getAll()`** method of the [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)
interface retrieves all objects that are inside the index.

There is a performance cost associated with looking at the `value` property
of a cursor, because the object is created lazily. To use a feature
like `getAll()`, the browser has to create all the objects at once. If you
are just interested in looking at each of the keys, for instance, it is more efficient
to use a [cursor](Web-API-IDBCursor--e9ee0954ef.md). If you are trying to get an
array of all the objects in an object store, though, you should
use `getAll()`.

## Syntax

```js-nolint
getAll()
getAll(query)
getAll(query, count)
getAll(options)

```

### Parameters

The `getAll()` method can take separate parameters or a single options object containing the parameters as properties.

The parameters can include:

- `query` *[optional]*
  - : A key or an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) identifying the records to retrieve. If this value is `null` or not specified, the browser will use an unbound key range.
- `count` *[optional]*
  - : The number of records to return. If this value exceeds the number of records in the
    query, the browser will only retrieve the queried records. If it is lower than
    `0` or greater than `2^32 - 1` a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
    exception will be thrown.

If an object parameter is specified, its properties can include:

- `query` *[optional]*
  - : See the earlier [`query`](#query) definition.
- `count` *[optional]*
  - : See the earlier [`count`](#count) definition.
- `direction` *[optional]*
  - : An enumerated value specifying the direction in which the objects are traversed. Possible values are:
    - `next`
      - : The objects are traversed from the beginning, in increasing key order. This is the default value.
    - `nextunique`
      - : The objects are traversed from the beginning, in increasing key order. For every key with duplicate objects, only the object closest to the start is yielded.
    - `prev`
      - : The objects are traversed from the end, in decreasing key order.
    - `prevunique`
      - : The objects are traversed from the end, in decreasing key order. For every key with duplicate objects, only the object closest to the start is yielded.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of the values of all records matching the given query, up to the value of `count`, if `count` was supplied.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of the following types:

- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)'s transaction is inactive.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md) has been deleted or removed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the [`count`](#count) parameter is not between `0` and `2^32 - 1`, inclusive.

## Examples

```js
const myIndex = objectStore.index("index");
const getAllRequest = myIndex.getAll();
getAllRequest.onsuccess = () => {
  console.log(getAllRequest.result);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/getAll)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
