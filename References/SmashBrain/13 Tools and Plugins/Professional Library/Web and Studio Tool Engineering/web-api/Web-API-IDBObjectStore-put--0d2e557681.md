---
title: 'MDN — IDBObjectStore: put() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/put
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 088ca0e112a2fbef1de409b6a00c13ff659a8f735e7b87802b27d2b2799cea32
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 516
---

# MDN — IDBObjectStore: put() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBCursor: primaryKey property](Web-API-IDBCursor-primaryKey--d594a72919.md) · [IDBCursor: update() method](Web-API-IDBCursor-update--e06a7fcbe5.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/put) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/put/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbobjectstore/put/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IDBObjectStore.put`

## Reference text

*[worker availability: see upstream page]*

The **`put()`** method of the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) interface updates a given record in a database, or inserts a new record if the given item does not already exist.

It returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object, and, in a separate thread, creates a [structured clone](https://html.spec.whatwg.org/multipage/common-dom-interfaces.html#structured-clone) of the value and stores the cloned value in the object store. This is for adding new records, or updating existing records in an object store when the transaction's mode is `readwrite`. If the record is successfully stored, then a success event is fired on the returned request object with the `result` set to the key for the stored record, and the `transaction` set to the transaction in which this object store is opened.

The put method is an _update or insert_ method.
See the [IDBObjectStore.add](Web-API-IDBObjectStore-add--db9a3eb96b.md) method for an _insert only_ method.

Bear in mind that if you have an [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) to the record you
want to update, updating it with [IDBCursor.update()](Web-API-IDBCursor-update--e06a7fcbe5.md) is preferable to
using `IDBObjectStore.put()`. Doing so makes it clear that an existing
record will be updated, instead of a new record being inserted.

## Syntax

```js-nolint
put(item)
put(item, key)
```

### Parameters

- `item`
  - : The item you wish to update (or insert).
- `key` *[optional]*
  - : The primary key of the record you want to update (e.g., from
    [IDBCursor.primaryKey](Web-API-IDBCursor-primaryKey--d594a72919.md)).

### Return value

An [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object on which subsequent events related to this operation are fired.

If the operation is successful, the value of the request's [result](Web-API-IDBRequest-result--8097956fb9.md) property is the key for the new or updated record.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `ReadOnlyError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the transaction associated with this operation is in read-only <a href="Web-API-IDBTransaction--344b88fbb7.md">mode</a>.
- `TransactionInactiveError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)'s transaction is inactive.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if any of the following conditions apply:
    - The object store uses [in-line keys](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) or has a [key generator](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md), and a `key` parameter was provided.
    - The object store uses out-of-line keys and has no key generator, and no `key` parameter was provided.
    - The object store uses in-line keys but no `key` generator, and the object store's [key path](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) does not yield a valid key.
    - The `key` parameter was provided but does not contain a valid key.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) has been deleted or removed.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the data being stored could not be cloned by the internal structured cloning algorithm.

## Examples

The following example requests a given record title; when that request is successful
the `onsuccess` function gets the associated record from the
[IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md) (made available
as `objectStoreTitleRequest.result`), updates
one property of the record, and then puts the updated record back into the object
store in another request with `put()`. For a full working example, see
our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app
([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

```js
const title = "Walk dog";

// Open up a transaction as usual
const objectStore = db
  .transaction(["toDoList"], "readwrite")
  .objectStore("toDoList");

// Get the to-do list object that has this title as its title
const objectStoreTitleRequest = objectStore.get(title);

objectStoreTitleRequest.onsuccess = () => {
  // Grab the data object returned as the result
  const data = objectStoreTitleRequest.result;

  // Update the notified value in the object to "yes"
  data.notified = "yes";

  // Create another request that inserts the item back into the database
  const updateTitleRequest = objectStore.put(data);

  // Log the transaction that originated this request
  console.log(
    `The transaction that originated this request is ${updateTitleRequest.transaction}`,
  );

  // When this new request succeeds, run the displayData() function again to update the display
  updateTitleRequest.onsuccess = () => {
    displayData();
  };
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/put)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/put)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
