---
title: 'MDN — MutationObserver: takeRecords() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/takeRecords
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10ed405413cf68fb260e1cdb69e9591fe9aa109e870893325e4dca35c1549f9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — MutationObserver: takeRecords() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/takeRecords) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationobserver/takerecords/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationobserver/takerecords/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MutationObserver.takeRecords`

## Reference text

The [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) method
**`takeRecords()`** returns a list of all matching DOM changes
that have been detected but not yet processed by the observer's callback function,
leaving the mutation queue empty.

The most common use case for this is to
immediately fetch all pending mutation records immediately prior to disconnecting the
observer, so that any pending mutations can be processed when shutting down the
observer.

## Syntax

```js-nolint
takeRecords()
```

### Parameters

None.

### Return value

An array of [MutationRecord](Web-API-MutationRecord--3267265c84.md) objects, each describing one change applied to
the observed portion of the document's DOM tree.

> [!NOTE]
> The queue of mutations which have occurred, but not been
> delivered to the observer's callback is left empty after calling
> `takeRecords()`.

## Examples

In this example, we demonstrate how to handle any undelivered
[MutationRecord](Web-API-MutationRecord--3267265c84.md)s by calling `takeRecords()` just before
disconnecting the observer.

```js
const targetNode = document.querySelector("#someElement");
const observerOptions = {
  childList: true,
  attributes: true,
};

const observer = new MutationObserver(callback);
observer.observe(targetNode, observerOptions);

/* later, when it's time to stop observing… */

/* handle any still-pending mutations */

let mutations = observer.takeRecords();

observer.disconnect();

if (mutations.length > 0) {
  callback(mutations);
}
```

The code fetches any unprocessed mutation records, then invokes the
callback with the records so that they can be processed. This is done immediately prior
to calling [disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/disconnect) to stop observing
the DOM.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/takeRecords)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/takeRecords)
