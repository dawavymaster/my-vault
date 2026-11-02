---
title: 'MDN — Document: requestStorageAccess() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccess
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3cd12bb7ba993d64f1f3610cce9f48edde3a868ffa166905c5f5f104244510bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 813
---

# MDN — Document: requestStorageAccess() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: hasStorageAccess() method](Web-API-Document-hasStorageAccess--7c4c88bfd8.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [StorageAccessHandle](Web-API-StorageAccessHandle--342280cbde.md) · [Storage Access API](Web-API-Storage_Access_API--f0efcb2aca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccess) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/requeststorageaccess/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/requeststorageaccess/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.requestStorageAccess`

## Reference text

The **`requestStorageAccess()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface allows content loaded in a third-party context (i.e., embedded in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) to request access to [third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md) and [unpartitioned state](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md).
This is relevant to user agents that, by default, block access to third-party, [unpartitioned](Web-API-Storage_Access_API--f0efcb2aca.md) cookies to improve privacy (e.g., to prevent tracking), and is part of the [Storage Access API](Web-API-Storage_Access_API--f0efcb2aca.md).

To check whether permission to access third-party cookies has already been granted, you can call [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md), specifying the feature name `"storage-access"`.

After an embed has activated `storage-access` permission via `requestStorageAccess()`, it should reload itself.
The browser will re-request the resource with third-party unpartitioned cookies included, and make them available to the embedded resource once it has loaded.

Third-party cookies are sent only with requests to the embedded resource's exact origin.
Other origins within the same site that wish to access their third-party cookies will need to _activate_ the granted storage-access permission.
The [storage access headers](Web-API-Storage_Access_API--f0efcb2aca.md) should be used for activating a granted `storage-access` permission.
Note that the headers can activate a granted permission for any embedded resource, such as credentialed images, not just code embedded in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

It is also possible to activate a granted permission for a cross-origin, same-site endpoint by calling `requestStorageAccess()` (this time without the requirement for transient activation).
However, this only works to activate permission for embedded code.
It is also less efficient than using the headers, because the resource needs to be loaded in order to activate the permission.

> [!NOTE]
> Usage of this feature may be blocked by a [storage-access](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/storage-access) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server. In addition, the document must pass additional browser-specific checks such as allowlists, blocklists, on-device classification, user settings, anti-[clickjacking](../web-security/Web-Security-Attacks-Clickjacking--bee057a65d.md) heuristics, or prompting the user for explicit permission.

## Syntax

```js-nolint
requestStorageAccess()
requestStorageAccess(types)
```

### Parameters

- `types` *[optional]*
  - : An object containing properties that control what unpartitioned state is made accessible. If not specified, the default value of the property is `false`. Available properties are as follows:
    - `all`
      - : A boolean specifying all possible unpartitioned states should be made accessible.
    - `cookies`
      - : A boolean specifying third-party cookies should be made accessible.
    - `sessionStorage`
      - : A boolean specifying [StorageAccessHandle.sessionStorage](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/sessionStorage) should be made accessible.
    - `localStorage`
      - : A boolean specifying [StorageAccessHandle.localStorage](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/localStorage) should be made accessible.
    - `indexedDB`
      - : A boolean specifying [StorageAccessHandle.indexedDB](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/indexedDB) should be made accessible.
    - `locks`
      - : A boolean specifying [StorageAccessHandle.locks](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/locks) should be made accessible.
    - `caches`
      - : A boolean specifying [StorageAccessHandle.caches](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/caches) should be made accessible.
    - `getDirectory`
      - : A boolean specifying [StorageAccessHandle.getDirectory()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/getDirectory) should be made accessible.
    - `estimate`
      - : A boolean specifying [StorageAccessHandle.estimate()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/estimate) should be made accessible.
    - `createObjectURL`
      - : A boolean specifying [StorageAccessHandle.createObjectURL()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/createObjectURL) should be made accessible.
    - `revokeObjectURL`
      - : A boolean specifying [StorageAccessHandle.revokeObjectURL()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/revokeObjectURL) should be made accessible.
    - `BroadcastChannel`
      - : A boolean specifying [StorageAccessHandle.BroadcastChannel()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/BroadcastChannel) should be made accessible.
    - `SharedWorker`
      - : A boolean specifying [StorageAccessHandle.SharedWorker()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/SharedWorker) should be made accessible.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with `undefined` if the access to third-party cookies was granted and no `types` parameter was provided, fulfills with [StorageAccessHandle](Web-API-StorageAccessHandle--342280cbde.md) if the access to unpartitioned state requested by the `types` parameter was provided, and rejects if access was denied.

`requestStorageAccess()` requests are automatically denied unless the embedded content is currently processing a user gesture such as a tap or click ([transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation)), or unless permission was already granted previously. If permission was not previously granted, they need to be run inside a user gesture-based event handler. The user gesture behavior depends on the state of the promise:

- If the promise resolves (i.e., if permission was granted), then the user gesture has not been consumed, so the script can subsequently call APIs that require a user gesture.
- If the promise rejects (i.e., permission was not granted), then the user gesture has been consumed, so the script can't do anything that requires a gesture. This is intentional protection against abuse — it prevents scripts from calling `requestStorageAccess()` in a loop until the user accepts the prompt.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The current [Document](Web-API-Document--50ea3a2869.md) is not yet active.
    - The `types` parameter is provided and all of its properties are `false`.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The document's window is not a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
    - Usage is blocked by a [storage-access](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/storage-access) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
    - The document or the top-level document has a `null` origin.
    - The embedding [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) is sandboxed, and the `allow-storage-access-by-user-activation` token is not set.
    - Usage is denied by the user agent's permission request to use the API.

## Examples

### Basic usage

```js
document.requestStorageAccess().then(
  () => {
    console.log("cookie access granted");
  },
  () => {
    console.log("cookie access denied");
  },
);

document.requestStorageAccess({ localStorage: true }).then(
  (handle) => {
    console.log("localStorage access granted");
    handle.localStorage.setItem("foo", "bar");
  },
  () => {
    console.log("localStorage access denied");
  },
);
```

> [!NOTE]
> See [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md) for a more complete example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccess)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccess)

## See also

- [Document.hasStorageAccess()](Web-API-Document-hasStorageAccess--7c4c88bfd8.md), [Document.hasUnpartitionedCookieAccess()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasUnpartitionedCookieAccess), [Document.requestStorageAccessFor()](https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccessFor)
- [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md)
- [Introducing Storage Access API](https://webkit.org/blog/8124/introducing-storage-access-api/) (WebKit blog)
