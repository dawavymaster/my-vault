---
title: MDN — StorageEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 807d60d5c18798ffef48e28ebcab12914015689978f762d83e44fd735a367cdb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — StorageEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Storage](Web-API-Storage--c74e9baa70.md) · [Window: storage event](Web-API-Window-storage_event--fba021f5d4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storageevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storageevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.StorageEvent`

## Reference text

The **`StorageEvent`** interface is implemented by the [storage](Web-API-Window-storage_event--fba021f5d4.md) event, which is
sent to a window
when a storage area the window has access to is changed within the context of another document.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent)

## Constructor

- [StorageEvent()](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/StorageEvent)
  - : Returns a newly constructed `StorageEvent` object.

## Instance properties

_In addition to the properties listed below, this interface inherits the properties of its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

- [key](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/key) *[read-only]*
  - : Returns a string with the key for the storage item that was changed.
    The `key` attribute is `null` when the change is caused by the storage `clear()` method.
- [newValue](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/newValue) *[read-only]*
  - : Returns a string with the new value of the storage item that was changed.
    This value is `null` when the change has been invoked by storage `clear()` method,
    or the storage item has been removed from the storage.
- [oldValue](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/oldValue) *[read-only]*
  - : Returns a string with the original value of the storage item that was changed.
    This value is `null` when the storage item has been newly added
    and therefore doesn't have any previous value.
- [storageArea](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/storageArea) *[read-only]*
  - : Returns a [Storage](Web-API-Storage--c74e9baa70.md) object that represents the storage object that was affected.
- [url](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/url) *[read-only]*
  - : Returns string with the URL of the document whose storage changed.

## Instance methods

_In addition to the methods listed below, this interface inherits the methods of its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

- [initStorageEvent()](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/initStorageEvent) *[deprecated]*
  - : Initializes the event in a manner analogous to the similarly-named [initEvent()](https://developer.mozilla.org/en-US/docs/Web/API/Event/initEvent) method in the DOM Events interfaces. Use the constructor instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent)

## See also

- [Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Storage%20API)
