---
title: 'MDN — Presentation: receiver property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Presentation/receiver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e40455fcad07e31cb38aeb374a91aa458655a7eb8472c33fd4c694c4d5a4755e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
upstream_status:
- experimental
---

# MDN — Presentation: receiver property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Presentation/receiver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/presentation/receiver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/presentation/receiver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Presentation.receiver`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Presentation/receiver)*[secure context required]*

The **read-only** [Presentation](https://developer.mozilla.org/en-US/docs/Web/API/Presentation) attribute
`receiver`, which is only available in browser contexts which are
**receiving** a presentation, returns the
[PresentationReceiver](https://developer.mozilla.org/en-US/docs/Web/API/PresentationReceiver) object which can be used to access and communicate
with the browser context which controls the presentation. This property is always
`null` when accessed from outside a browser context which is receiving a
presentation.

## Value

If the code is running in a context which is receiving a presentation, the returned
value is a [PresentationReceiver](https://developer.mozilla.org/en-US/docs/Web/API/PresentationReceiver) which can then be used to communicate
with the context which is the source of the presentation.

If the current context is not receiving a presentation, `receiver` is
`null`.

## Examples

### Determining whether or not the context is receiving a presentation

You can easily determine whether or not the context is the receiver for a presentation
by checking the value of `navigator.presentation.receiver`. If it's a non-null value, then
the context is indeed receiving a presentation. If it's `null`, there's no
incoming presentation.

```js
footer.textContent = navigator.presentation.receiver
  ? "Receiving presentation"
  : "(idle)";
```

### Accessing the connection list

This example uses `receiver` to access the list of incoming connections and
to build and display a list of those connections' ID strings.

```js
const listElem = document.getElementById("connection-view");

navigator.presentation.receiver.connectionList.then((connections) => {
  connections.forEach((connection) => {
    listElem.appendChild(document.createElement("li")).textContent =
      connection.id;
  });
});
```

After getting access to the output list element in the variable
`connectionView`, `navigator.presentation.receiver` is used to get a
reference to the [PresentationReceiver](https://developer.mozilla.org/en-US/docs/Web/API/PresentationReceiver) object for this context, and its
[connectionList](https://developer.mozilla.org/en-US/docs/Web/API/PresentationReceiver/connectionList) is used to get a
[Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will be called when the list is available.

The promise handler receives as its input parameter an array of the incoming
connections. We iterate over these using [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md),
appending a new item to the `connectionView` list element for each
connection.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Presentation/receiver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Presentation/receiver)

## See also

- Presentation API
- [Presentation](https://developer.mozilla.org/en-US/docs/Web/API/Presentation)
- [PresentationReceiver](https://developer.mozilla.org/en-US/docs/Web/API/PresentationReceiver)
