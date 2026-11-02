---
title: MDN — MutationRecord
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4615429b0cfcfef9bbdc7c19a6e8e329b31a609acb8ab2e81d0884be77570a34
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — MutationRecord

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationRecord: addedNodes property](Web-API-MutationRecord-addedNodes--20895135f8.md) · [MutationRecord: nextSibling property](Web-API-MutationRecord-nextSibling--8b0c652ece.md) · [MutationRecord: oldValue property](Web-API-MutationRecord-oldValue--fb0d9bbabc.md) · [MutationRecord: removedNodes property](Web-API-MutationRecord-removedNodes--b5a1e171dc.md) · [MutationRecord: target property](Web-API-MutationRecord-target--b34ad4b7ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MutationRecord`

## Reference text

The **`MutationRecord`** is a read-only interface that represents an individual DOM mutation observed by a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md). It is the object inside the array passed to the callback of a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md).

## Instance properties

- [MutationRecord.addedNodes](Web-API-MutationRecord-addedNodes--20895135f8.md) *[read-only]*
  - : The nodes added by a mutation. Will be an empty [NodeList](Web-API-NodeList--2c2c092e66.md) if no nodes were added.
- [MutationRecord.attributeName](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/attributeName) *[read-only]*
  - : The name of the changed attribute as a string, or `null`.
- [MutationRecord.attributeNamespace](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/attributeNamespace) *[read-only]*
  - : The namespace of the changed attribute as a string, or `null`.
- [MutationRecord.nextSibling](Web-API-MutationRecord-nextSibling--8b0c652ece.md) *[read-only]*
  - : The next sibling of the added or removed nodes, or `null`.
- [MutationRecord.oldValue](Web-API-MutationRecord-oldValue--fb0d9bbabc.md) *[read-only]*
  - : The value depends on the [MutationRecord.type](Web-API-MutationRecord-type--e7e2fae1cd.md):
    - For `attributes`, it is the value of the changed attribute before the change.
    - For `characterData`, it is the data of the changed node before the change.
    - For `childList`, it is `null`.
- [MutationRecord.previousSibling](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/previousSibling) *[read-only]*
  - : The previous sibling of the added or removed nodes, or `null`.
- [MutationRecord.removedNodes](Web-API-MutationRecord-removedNodes--b5a1e171dc.md) *[read-only]*
  - : The nodes removed by a mutation. Will be an empty [NodeList](Web-API-NodeList--2c2c092e66.md) if no nodes were removed.
- [MutationRecord.target](Web-API-MutationRecord-target--b34ad4b7ca.md) *[read-only]*
  - : The node the mutation affected, depending on the `MutationRecord.type`.
    - For `attributes`, it is the element whose attribute changed.
    - For `characterData`, it is the `CharacterData` node.
    - For `childList`, it is the node whose children changed.
- [MutationRecord.type](Web-API-MutationRecord-type--e7e2fae1cd.md) *[read-only]*
  - : A string representing the type of mutation: `attributes` if the mutation was an attribute mutation, `characterData` if it was a mutation to a `CharacterData` node, and `childList` if it was a mutation to the tree of nodes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord)
