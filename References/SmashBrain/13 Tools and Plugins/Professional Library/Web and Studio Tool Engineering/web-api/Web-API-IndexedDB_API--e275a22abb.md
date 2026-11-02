---
title: MDN — IndexedDB API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 334ee9fbed356b481a4587132c879e2521d68be66b4692c6208c2d929e612375
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 724
---

# MDN — IndexedDB API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md) · [IDBCursorWithValue](Web-API-IDBCursorWithValue--51fd7a64f0.md) · [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md) · [IDBFactory](Web-API-IDBFactory--3e45feb387.md) · [IDBFactory: open() method](Web-API-IDBFactory-open--eb90f49e57.md) · [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/indexeddb_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/indexeddb_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://w3c.github.io/IndexedDB/`

## Reference text

[MDN DefaultAPISidebar — IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) *[worker availability: see upstream page]*

IndexedDB is a low-level API for client-side storage of significant amounts of structured data, including files/blobs. This API uses indexes to enable high-performance searches of this data. While [Web Storage](Web-API-Web_Storage_API--76be8558d5.md) is useful for storing smaller amounts of data, it is less useful for storing larger amounts of structured data. IndexedDB provides a solution. This is the main landing page for MDN's IndexedDB coverage — here we provide links to the full API reference and usage guides, browser support details, and some explanation of key concepts.

## Key concepts and usage

IndexedDB is a transactional database system, like an SQL-based Relational Database Management System (RDBMS). However, unlike SQL-based RDBMSes, which use fixed-column tables, IndexedDB is a JavaScript-based object-oriented database. IndexedDB lets you store and retrieve objects that are indexed with a **key**; any objects supported by the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) can be stored. You need to specify the database schema, open a connection to your database, and then retrieve and update data within a series of **transactions**.

- Read more about [IndexedDB key characteristics and basic terminology](Web-API-IndexedDB_API-Basic_Terminology--bfeffe2cc1.md).
- Learn to use IndexedDB asynchronously from first principles with our [Using IndexedDB](Web-API-IndexedDB_API-Using_IndexedDB--433756151f.md) guide.
- See a complete step-by-step example in the [checking when a deadline is due](Web-API-IndexedDB_API-Checking_when_a_deadline_is_due--cf630f2e36.md) guide.

> [!NOTE]
> Like most web storage solutions, IndexedDB follows a [same-origin policy](https://www.w3.org/Security/wiki/Same_Origin_Policy). So while you can access stored data within a domain, you cannot access data across different domains.

### Synchronous and asynchronous

Operations performed using IndexedDB are done asynchronously, so as not to block applications.

### Storage limits and eviction criteria

There are a number of web technologies that store data of one kind or another on the client side (i.e., on your local disk). IndexedDB is most commonly talked about. The process by which the browser works out how much space to allocate to web data storage and what to delete when that limit is reached is not simple, and differs between browsers. [Browser storage quotas and eviction criteria](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md) attempts to explain how this works, at least in the case of Firefox.

## Interfaces

To get access to a database, call [`open()`](Web-API-IDBFactory-open--eb90f49e57.md) on the [`indexedDB`](https://developer.mozilla.org/en-US/docs/Web/API/Window/indexedDB) property of a [window](Web-API-Window--0813be973f.md) object. This method returns an [IDBRequest](Web-API-IDBRequest--2c47892e56.md) object; asynchronous operations communicate to the calling application by firing events on [IDBRequest](Web-API-IDBRequest--2c47892e56.md) objects.

### Connecting to a database

- [IDBFactory](Web-API-IDBFactory--3e45feb387.md)
  - : Provides access to a database. An object of this type is the value of the global [Window.indexedDB](https://developer.mozilla.org/en-US/docs/Web/API/Window/indexedDB) and [WorkerGlobalScope.indexedDB](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/indexedDB) properties. It is therefore the entry point for the API.
- [IDBOpenDBRequest](Web-API-IDBOpenDBRequest--e5b8e6710a.md)
  - : Represents a request to open a database.
- [IDBDatabase](Web-API-IDBDatabase--88b4cad9f3.md)
  - : Represents a connection to a database. It's the only way to get a transaction on the database.

### Retrieving and modifying data

- [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md)
  - : Represents a transaction. You create a transaction on a database, specify the scope (such as which object stores you want to access), and determine the kind of access (read only or readwrite) that you want.
- [IDBRequest](Web-API-IDBRequest--2c47892e56.md)
  - : Generic interface that handles database requests and provides access to results.
- [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md)
  - : Represents an object store that allows access to a set of data in an IndexedDB database, looked up via primary key.
- [IDBIndex](Web-API-IDBIndex--a8b8c8154a.md)
  - : Also allows access to a subset of data in an IndexedDB database, but uses an index to retrieve the record(s) rather than the primary key. This is sometimes faster than using [IDBObjectStore](Web-API-IDBObjectStore--9d7f235555.md).
- [IDBCursor](Web-API-IDBCursor--e9ee0954ef.md)
  - : Iterates over object stores and indexes.
- [IDBCursorWithValue](Web-API-IDBCursorWithValue--51fd7a64f0.md)
  - : Iterates over object stores and indexes and returns the cursor's current value.
- [IDBKeyRange](Web-API-IDBKeyRange--2e0bdbf7fb.md)
  - : Defines a key range that can be used to retrieve data from a database in a certain range.

### Custom event interfaces

This specification fires events with the following custom interface:

- [IDBVersionChangeEvent](Web-API-IDBVersionChangeEvent--b4519f9001.md)
  - : The `IDBVersionChangeEvent` interface indicates that the version of the database has changed, as the result of an [IDBOpenDBRequest.onupgradeneeded](https://developer.mozilla.org/en-US/docs/Web/API/IDBOpenDBRequest/upgradeneeded_event) event handler function.

## Examples

- [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)): The reference application for the examples in the reference docs.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)

## See also

- [Web Storage API](Web-API-Web_Storage_API--76be8558d5.md)
- [Window: localStorage property](Web-API-Window-localStorage--1597ace4bb.md)
- [Window: sessionStorage property](Web-API-Window-sessionStorage--2a5de93eb9.md)
- [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md)
