---
title: 'MDN — IDBObjectStore: getAllKeys() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllKeys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc66d2c6958a41b57d64a109ba99172b574fc907855d44ec268e57f449200c02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 472
---

# MDN — IDBObjectStore: getAllKeys() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md) · [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) · [IDBObjectStore: openCursor() method](Web-API-IDBObjectStore-openCursor--dc46f1f255.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllKeys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/getallkeys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/getallkeys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBObjectStore.getAllKeys`

## Reference text

The `getAllKeys()` method of the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
interface returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object retrieves record keys for all
objects in the object store matching the specified parameter or all objects in the
store if no parameters are given.

If a value is successfully found, then a structured clone of it is created and set as
the result of the request object.

This method produces the same result for:

- a record that doesn't exist in the database
- a record that has an undefined value

To tell these situations apart, you need to call the
[openCursor()](Web-API-IDBObjectStore-openCursor--dc46f1f255.md) method with the same key. That
method provides a cursor if the record exists, and no cursor if it does not.

## Syntax

```js-nolint
getAllKeys()
getAllKeys(query)
getAllKeys(query, count)
getAllKeys(options)
```

### Parameters

The `getAllKeys()` method can take separate parameters or a single options object containing the parameters as properties.

The parameters can include:

- `query` *[optional]*
  - : A value that is or resolves to an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md). If this value is not specified, this will
    default to a key range that selects all the records in this object store.
- `count` *[optional]*
  - : Specifies the number of values to return if more than one is found. If it is lower
    than `0` or greater than `2^32 - 1` a
    [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception will be thrown.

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
      - : The objects are traversed from the beginning, in increasing key order. This will yield the same keys as `next`, because duplicate keys are not allowed in `IDBObjectStore`s.
    - `prev`
      - : The objects are traversed from the end, in decreasing key order.
    - `prevunique`
      - : The objects are traversed from the end, in decreasing key order. This will yield the same keys as `prev`, because duplicate keys are not allowed in `IDBObjectStore`s.

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of the keys for all records matching the given query, up to the value of `count`, if `count` was supplied.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)'s transaction is inactive.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the key or key range provided contains an invalid key or is null.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) has been deleted or removed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the [`count`](#count) parameter is not between `0` and `2^32 - 1`, inclusive.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllKeys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/getAllKeys)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
