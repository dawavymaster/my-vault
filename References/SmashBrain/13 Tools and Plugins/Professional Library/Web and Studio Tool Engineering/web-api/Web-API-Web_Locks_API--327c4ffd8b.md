---
title: MDN — Web Locks API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bfc1965a65ac685716d587ab046ca599b7f007b3a4963332336765c44e88da59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 790
---

# MDN — Web Locks API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [LockManager: query() method](Web-API-LockManager-query--175fdd13b3.md) · [LockManager: request() method](Web-API-LockManager-request--79c0370aca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_locks_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_locks_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.LockManager', 'api.Lock']`
- spec-urls: `https://w3c.github.io/web-locks/`

## Reference text

[MDN DefaultAPISidebar — Web Locks API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API)*[secure context required]* *[worker availability: see upstream page]*

The **Web Locks API** allows scripts running in one tab or worker to asynchronously acquire a lock, hold it while work is performed, then release it. While held, no other script executing in the same origin can acquire the same lock, which allows a web app running in multiple tabs or workers to coordinate work and the use of resources.

## Concepts and Usage

A lock is an abstract concept representing some potentially shared resource, identified by a name chosen by the web app. For example, if a web app running in multiple tabs wants to ensure that only one tab is syncing data between the network and Indexed DB, each tab could try to acquire a "my_net_db_sync" lock, but only one tab will succeed (the [leader election pattern](https://en.wikipedia.org/wiki/Leader_election).)

The API is used as follows:

1. The lock is requested.
2. Work is done while holding the lock in an asynchronous task.
3. The lock is automatically released when the task completes.

```js
navigator.locks.request("my_resource", async (lock) => {
  // The lock has been acquired.
  await do_something();
  await do_something_else();
  // Now the lock will be released.
});
```

While a lock is held, requests for the same lock from this execution context, or from other tabs/workers, will be queued. The first queued request will be granted only when the lock is released.

The API provides optional functionality that may be used as needed, including:

- returning values from the asynchronous task
- shared and exclusive lock modes
- conditional acquisition
- diagnostics to query the state of locks in an origin
- an escape hatch to protect against deadlocks

Locks are scoped to origins; the locks acquired by a tab from `https://example.com` have no effect on the locks acquired by a tab from `https://example.org:8080` as they are separate origins.

The main entry point is [navigator.locks.request()](Web-API-LockManager-request--79c0370aca.md) which requests a lock. It takes a lock name, an optional set of options, and a callback. The callback is invoked when the lock is granted. The lock is automatically released when the callback returns, so usually the callback is an _async function_, which causes the lock to be released only when the async function has completely finished.

The `request()` method itself returns a promise which resolves once the lock has been released;
within an async function, a script can `await` the call to make the asynchronous code flow linearly.
For example:

```js
await do_something_without_lock();

// Request the lock.
await navigator.locks.request("my_resource", async (lock) => {
  // The lock has been acquired.
  await do_something_with_lock();
  await do_something_else_with_lock();
  // Now the lock will be released.
});
// The lock has been released.

await do_something_else_without_lock();
```

### Options

Several options can be passed when requesting a lock:

- `mode`: The default mode is "exclusive", but "shared" can be specified. There can be only one "exclusive" holder of a lock, but multiple "shared" requests can be granted at the same time. This can be used to implement the [readers-writer pattern](https://en.wikipedia.org/wiki/Readers%E2%80%93writer_lock).
- `ifAvailable`: If specified, the lock request will fail if the lock cannot be granted immediately without waiting. The callback is invoked with `null`.
- `steal`: If specified, then any held locks with the same name will be released, and the request will be granted, preempting any queued requests for it.
- `signal`: An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) can be passed in, allowing a lock request to be aborted. This can be used to implement a timeout on requests.

### Monitoring

The [navigator.locks.query()](Web-API-LockManager-query--175fdd13b3.md) method can be used by scripts to introspect the state of the lock manager for the origin. This can be useful when debugging, for example, identifying why a lock could not be acquired. The results are a snapshot of the lock manager state, which identifies held and requested locks and some additional data (e.g., mode) about each, at the time the snapshot was taken.

### Advanced use

For more complicated cases, such as holding the lock for an arbitrary amount of time, the callback can return a promise explicitly resolved by the script:

```js
// Capture promise control functions:
const { promise, resolve, reject } = Promise.withResolvers();

// Request the lock:
navigator.locks.request(
  "my_resource",
  // Lock is acquired.
  (lock) => promise, // Now lock will be held until either resolve() or reject() is called.
);
```

### Deadlocks

A deadlock occurs when a process can no longer make progress because each part is waiting on a request that cannot be satisfied. This can occur with this API in complex use-cases, for example, if multiple locks are requested out-of-order. If tab 1 holds lock A and tab 2 holds lock B, then tab 1 attempts to also acquire lock B and tab 2 attempts to also acquire lock A, neither request can be granted. Web applications can avoid this through several strategies, such as ensuring lock requests are not nested, or are always well ordered, or have timeouts. Note that such deadlocks only affect the locks themselves and code depending on them; the browser, other tabs, and other script in the page is not affected.

## Interfaces

- [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock)
  - : Provides the name and mode of a previously requested lock, which is received in the callback to [LockManager.request()](Web-API-LockManager-request--79c0370aca.md).
- [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager)
  - : Provides methods for requesting a new [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object and querying for an existing [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object. To get an instance of [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager), call [navigator.locks](https://developer.mozilla.org/en-US/docs/Web/API/navigator/locks).

### Extensions to other interfaces

- [Navigator.locks](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/locks) *[read-only]*
  - : Returns a [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) object that provides methods for requesting a new [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object and querying for an existing [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object.
- [WorkerNavigator.locks](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/locks) *[read-only]*
  - : Returns a [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) object which provides methods for requesting a new [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object and querying for an existing [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API)
