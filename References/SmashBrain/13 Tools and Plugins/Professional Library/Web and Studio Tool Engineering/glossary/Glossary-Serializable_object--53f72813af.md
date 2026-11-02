---
title: MDN — Serializable object
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Serializable_object
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 236c33c8a91e32477c0f451c92f6fb0ecb3955820b46e2beff92ac4938766d1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — Serializable object

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [DedicatedWorkerGlobalScope: postMessage() method](../web-api/Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [The structured clone algorithm](../web-api/Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Window: structuredClone() method](../web-api/Web-API-Window-structuredClone--2aa816b89e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Serializable_object) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/serializable_object/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/serializable_object/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Serializable objects** are objects that can be serialized and later deserialized in any JavaScript environment ("realm").
This allows them to, for example, be stored on disk and later restored, or cloned with [structuredClone()](../web-api/Web-API-Window-structuredClone--2aa816b89e.md), or shared between workers using [DedicatedWorkerGlobalScope.postMessage()](../web-api/Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md).

The serialization may not include all the properties and other aspects of the original object.
For example, a serialization of a [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) must include the `name` and `message` properties, but whether it includes other properties is implementation dependent.
As a result, a deserialized object may not be an identical clone/copy of the original object.
The new deserialized object will however be a [deep copy](https://developer.mozilla.org/en-US/docs/Glossary/deep%20copy), so any properties that were serialized from the original object and then deserialized into the new object will share no references with the original object.

In some cases when serializing and deserializing an object, it makes sense to transfer some resources rather than creating a copy.
Objects that can be transferred are called [Transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Supported objects

All primitive values are serializable.
Not all objects are serializable objects.
The objects that can be serialized are listed in: [The structured clone algorithm > Supported types](../web-api/Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)

> [!NOTE]
> Serializable objects are marked up in [Web IDL files](https://github.com/w3c/webref/tree/main/ed/idl) with the attribute `[Serializable]`.
