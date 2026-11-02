---
title: MDN — Network Information API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Network_Information_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8dcd6dcf4256d47912135742626f2930d2dd96f00b0a6544348b4bb9af1e5108
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — Network Information API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Navigator: onLine property](Web-API-Navigator-onLine--f81220a58e.md) · [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Network_Information_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/network_information_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/network_information_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.NetworkInformation`
- spec-urls: `https://wicg.github.io/netinfo/`

## Reference text

[MDN DefaultAPISidebar — Network Information API](https://developer.mozilla.org/en-US/docs/Web/API/Network_Information_API) *[worker availability: see upstream page]*

The **Network Information API** provides information about the system's connection in terms of general connection type (e.g., 'wifi, 'cellular', etc.).
This can be used to select high definition content or low definition content based on the user's connection.

The interface consists of a single [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) object, an instance of which is returned by the [Navigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/connection) property or the [WorkerNavigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/connection) property.

## Interfaces

- [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md)
  - : Provides information about the connection a device is using to communicate with the network and provides a means for scripts to be notified if the connection type changes. The `NetworkInformation` interface cannot be instantiated. It is instead accessed through the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface or the [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) interface.

### Extensions to other interfaces

- [Navigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/connection) *[read-only]*
  - : Returns a [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) object containing information about the network connection of a device.
- [WorkerNavigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/connection) *[read-only]*
  - : Provides a [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) object containing information about the network connection of a device.

## Examples

### Detect connection changes

This example watches for changes to the user's connection.

```js
let type = navigator.connection.effectiveType;

function updateConnectionStatus() {
  console.log(
    `Connection type changed from ${type} to ${navigator.connection.effectiveType}`,
  );
  type = navigator.connection.effectiveType;
}

navigator.connection.addEventListener("change", updateConnectionStatus);
```

### Preload large resources

The connection object is useful for deciding whether to preload resources that take large amounts of bandwidth or memory. This example would be called soon after page load to check for a connection type where preloading a video may not be desirable. If a cellular connection is found, then the `preloadVideo` flag is set to `false`. For simplicity and clarity, this example only tests for one connection type. A real-world use case would likely use a switch statement or some other method to check all of the possible values of [NetworkInformation.type](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/type). Regardless of the `type` value you can get an estimate of connection speed through the [NetworkInformation.effectiveType](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/effectiveType) property.

```js
let preloadVideo = true;
const connection = navigator.connection;
if (connection) {
  if (connection.effectiveType === "slow-2g") {
    preloadVideo = false;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Network_Information_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Network_Information_API)

## See also

- [Online and offline events](Web-API-Navigator-onLine--f81220a58e.md)
