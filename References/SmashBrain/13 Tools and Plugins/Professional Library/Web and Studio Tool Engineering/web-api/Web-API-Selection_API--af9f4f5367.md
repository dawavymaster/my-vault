---
title: MDN — Selection API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Selection_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd026f96fd7260bda573353170ff8985ec2eeb656d942eb1efe6cafd759243f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — Selection API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: getSelection() method](Web-API-Document-getSelection--7825ddf773.md) · [Document: selectionchange event](Web-API-Document-selectionchange_event--6971dcaf48.md) · [Selection](Web-API-Selection--72c9e5cc5c.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) · [Window: getSelection() method](Web-API-Window-getSelection--952de4a51e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Selection_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://w3c.github.io/selection-api/#selection-interface`

## Reference text

[MDN DefaultAPISidebar — Selection API](https://developer.mozilla.org/en-US/docs/Web/API/Selection_API)

> [!NOTE]
> This API is _not available_ in [Web Workers](Web-API-Web_Workers_API--375311b38e.md) (not exposed via [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)).

The **Selection API** enables developers to access and manipulate the portion of a document selected by the user.

The [Window.getSelection()](Web-API-Window-getSelection--952de4a51e.md) and [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md) methods return a [Selection](Web-API-Selection--72c9e5cc5c.md) object representing the portion of the document selected by the user. A `Selection` object provides methods to:

- access the currently selected nodes
- modify the current selection, expanding or collapsing it or selecting an entirely different part of the document
- delete parts of the current selection from the DOM.

The Selection API also provides two events, both firing on [Document](Web-API-Document--50ea3a2869.md):

- the [selectstart](https://developer.mozilla.org/en-US/docs/Web/API/Node/selectstart_event) event is fired when the user starts to make a new selection
- the [selectionchange](Web-API-Document-selectionchange_event--6971dcaf48.md) event is fired when the current selection changes.

## Interfaces

- [Selection](Web-API-Selection--72c9e5cc5c.md)
  - : An interface which represents the part of the document selected by the user or the current position of the caret.
- [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md)
  - : A method returning a `Selection` object representing the current selection or current position of the caret.
- [Window.getSelection()](Web-API-Window-getSelection--952de4a51e.md)
  - : A method returning a `Selection` object representing the current selection or current position of the caret.
- [Document.selectionchange](Web-API-Document-selectionchange_event--6971dcaf48.md)
  - : An event which is fired when the current selection is changed.
- [Node.selectstart](https://developer.mozilla.org/en-US/docs/Web/API/Node/selectstart_event)
  - : An event which is fired when a user starts a new selection.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection_API)
