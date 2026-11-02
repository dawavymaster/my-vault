---
title: MDN — IDBIndex
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71ebc358bd6365e43fd9aafd692421549ef7e70bb37660836f9187f54bbebba0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 743
---

# MDN — IDBIndex

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBIndex: count() method](Web-API-IDBIndex-count--f21e28ccca.md) · [IDBIndex: get() method](Web-API-IDBIndex-get--a2a1982e34.md) · [IDBIndex: getAll() method](Web-API-IDBIndex-getAll--20489d74df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbindex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IDBIndex`

## Reference text

*[worker availability: see upstream page]*

`IDBIndex` interface of the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) provides asynchronous access to an [index](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) in a database. An index is a kind of object store for looking up records in another object store, called the referenced object store. You use this interface to retrieve data.

You can retrieve records in an object store through the primary key or by using an index. An index lets you look up records in an object store using properties of the values in the object stores records other than the primary key

The index is a persistent key-value storage where the value part of its records is the key part of a record in the referenced object store. The records in an index are automatically populated whenever records in the referenced object store are inserted, updated, or deleted. Each record in an index can point to only one record in its referenced object store, but several indexes can reference the same object store. When the object store changes, all indexes that refers to the object store are automatically updated.

You can grab a set of keys within a range. To learn more, see [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).

## Instance properties

- [IDBIndex.isAutoLocale](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/isAutoLocale) *[read-only]* [Upstream template: non-standard_inline] *[deprecated]*
  - : Returns a boolean value indicating whether the index had a `locale` value of `auto` specified upon its creation (see the [`options`](Web-API-IDBObjectStore-createIndex--0fb8e22512.md) parameter to [`IDBObjectStore.createIndex()`](Web-API-IDBObjectStore-createIndex--0fb8e22512.md).)
- [IDBIndex.locale](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex/locale) *[read-only]* [Upstream template: non-standard_inline] *[deprecated]*
  - : Returns the locale of the index (for example `en-US`, or `pl`) if it had a `locale` value specified upon its creation (see the [`options`](Web-API-IDBObjectStore-createIndex--0fb8e22512.md) parameter to [`IDBObjectStore.createIndex()`](Web-API-IDBObjectStore-createIndex--0fb8e22512.md).)
- [IDBIndex.name](Web-API-IDBIndex-name--96de72f13a.md)
  - : The name of this index.
- [IDBIndex.objectStore](Web-API-IDBIndex-objectStore--bc3fe0e42c.md) *[read-only]*
  - : The name of the object store referenced by this index.
- [IDBIndex.keyPath](Web-API-IDBIndex-keyPath--9720bb20a4.md) *[read-only]*
  - : The [key path](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) of this index. If null, this index is not auto-populated.
- [IDBIndex.multiEntry](Web-API-IDBIndex-multiEntry--9bf7f679db.md) *[read-only]*
  - : Affects how the index behaves when the result of evaluating the index's key path yields an array. If `true`, there is one record in the index for each item in an array of keys. If `false`, then there is one record for each key that is an array.
- [IDBIndex.unique](Web-API-IDBIndex-unique--808e6536ee.md) *[read-only]*
  - : If `true`, this index does not allow duplicate values for a key.

## Instance methods

Inherits from: [EventTarget](Web-API-EventTarget--2559768534.md)

- [IDBIndex.count()](Web-API-IDBIndex-count--f21e28ccca.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, returns the number of records within a key range.
- [IDBIndex.get()](Web-API-IDBIndex-get--a2a1982e34.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, finds either the value in the referenced object store that corresponds to the given key or the first corresponding value, if `key` is an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).
- [IDBIndex.getKey()](Web-API-IDBIndex-getKey--8b6483f40f.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, finds either the given key or the primary key, if `key` is an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).
- [IDBIndex.getAll()](Web-API-IDBIndex-getAll--20489d74df.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, finds all matching values in the referenced object store that correspond to the given key or are in range, if `key` is an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).
- [IDBIndex.getAllKeys()](Web-API-IDBIndex-getAllKeys--d20f3f391c.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, finds all matching keys in the referenced object store that correspond to the given key or are in range, if `key` is an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).
- [IDBIndex.getAllRecords()](Web-API-IDBIndex-getAllRecords--b79a27f987.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, finds all matching records in the referenced object store (including index keys, primary keys, and values) that correspond to the given key or are in range, if `key` is an [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md).
- [IDBIndex.openCursor()](Web-API-IDBIndex-openCursor--16c95791f8.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, creates a [cursor](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md) over the specified key range.
- [IDBIndex.openKeyCursor()](Web-API-IDBIndex-openKeyCursor--7ac36abcd7.md)
  - : Returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object and, in a separate thread, creates a cursor over the specified key range, as arranged by this index.

## Example

In the following example we open a transaction and an object store, then get the index `lName` from a simple contacts database. We then open a basic cursor on the index using [IDBIndex.openCursor](Web-API-IDBIndex-openCursor--16c95791f8.md) — this works the same as opening a cursor directly on an `ObjectStore` using [IDBObjectStore.openCursor](Web-API-IDBObjectStore-openCursor--dc46f1f255.md) except that the returned records are sorted based on the index, not the primary key.

Finally, we iterate through each record, and insert the data into an HTML table. For a complete working example, see our [IndexedDB-examples demo repo](https://github.com/mdn/dom-examples/tree/main/indexeddb-examples/idbindex) ([View the example live](https://mdn.github.io/dom-examples/indexeddb-examples/idbindex/).)

```js
function displayDataByIndex() {
  tableEntry.textContent = "";
  const transaction = db.transaction(["contactsList"], "readonly");
  const objectStore = transaction.objectStore("contactsList");

  const myIndex = objectStore.index("lName");
  myIndex.openCursor().onsuccess = (event) => {
    const cursor = event.target.result;
    if (cursor) {
      const tableRow = document.createElement("tr");
      for (const cell of [
        cursor.value.id,
        cursor.value.lName,
        cursor.value.fName,
        cursor.value.jTitle,
        cursor.value.company,
        cursor.value.eMail,
        cursor.value.phone,
        cursor.value.age,
      ]) {
        const tableCell = document.createElement("td");
        tableCell.textContent = cell;
        tableRow.appendChild(tableCell);
      }
      tableEntry.appendChild(tableRow);

      cursor.continue();
    } else {
      console.log("Entries all displayed.");
    }
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBIndex)

## See also

- [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md)
- Starting transactions: [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
- Using transactions: [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
- Setting a range of keys: [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
- Retrieving and making changes to your data: [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
- Using cursors: [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
- Reference example: [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([View the example live](https://mdn.github.io/dom-examples/to-do-notifications/)).
