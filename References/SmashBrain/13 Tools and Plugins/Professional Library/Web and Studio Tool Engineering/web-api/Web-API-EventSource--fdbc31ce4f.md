---
title: MDN — EventSource
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EventSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 080342947eb4e5be726a2214de991609e175c1aadd7b31d7d970e123eeee067e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 636
---

# MDN — EventSource

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Client-side storage](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs-Client-side_sto--1fcb527607.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [Server-sent events](Web-API-Server-sent_events--10884bcbe8.md) · [Using server-sent events](Web-API-Server-sent_events-Using_server-sent_events--3e841a1f37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventsource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventsource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.EventSource`

## Reference text

*[worker availability: see upstream page]*

The **`EventSource`** interface is web content's interface to [server-sent events](Web-API-Server-sent_events--10884bcbe8.md).

An `EventSource` instance opens a persistent connection to an [HTTP](../web-http/Web-HTTP--b32a60486b.md) server, which sends [events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) in `text/event-stream` format. The connection remains open until closed by calling [EventSource.close()](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/close).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)

Once the connection is opened, incoming messages from the server are delivered to your code in the form of events. If there is an event field in the incoming message, the triggered event is the same as the event field value. If no event field is present, then a generic [message](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event) event is fired.

Unlike [WebSockets](Web-API-WebSockets_API--04504fba31.md), server-sent events are unidirectional; that is, data messages are delivered in one direction, from the server to the client (such as a user's web browser). That makes them an excellent choice when there's no need to send data from the client to the server in message form. For example, `EventSource` is a useful approach for handling things like social media status updates, news feeds, or delivering data into a [client-side storage](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs-Client-side_sto--1fcb527607.md) mechanism like [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md) or [web storage](Web-API-Web_Storage_API--76be8558d5.md).

> [!WARNING]
> When **not used over HTTP/2**, SSE suffers from a limitation to the maximum number of open connections, which can be specially painful when opening various tabs as the limit is _per browser_ and set to a very low number (6). The issue has been marked as "Won't fix" in [Chrome](https://crbug.com/275955) and [Firefox](https://bugzil.la/906896). This limit is per browser + domain, so that means that you can open 6 SSE connections across all of the tabs to `www.example1.com` and another 6 SSE connections to `www.example2.com`. (from [Stack Overflow](https://stackoverflow.com/questions/5195452/websockets-vs-server-sent-events-eventsource/5326159)). When using HTTP/2, the maximum number of simultaneous _HTTP streams_ is negotiated between the server and the client (defaults to 100).

## Constructor

- [EventSource()](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/EventSource)
  - : Creates a new `EventSource` to handle receiving server-sent events from a specified URL, optionally in credentials mode.

## Instance properties

_This interface also inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [EventSource.readyState](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/readyState) *[read-only]*
  - : A number representing the state of the connection. Possible values are `CONNECTING` (`0`), `OPEN` (`1`), or `CLOSED` (`2`).
- [EventSource.url](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/url) *[read-only]*
  - : A string representing the URL of the source.
- [EventSource.withCredentials](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/withCredentials) *[read-only]*
  - : A boolean value indicating whether the `EventSource` object was instantiated with cross-origin ([CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)) credentials set (`true`), or not (`false`, the default).

## Instance methods

_This interface also inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [EventSource.close()](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/close)
  - : Closes the connection, if any, and sets the `readyState` attribute to `CLOSED`. If the connection is already closed, the method does nothing.

## Events

- [error](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/error_event)
  - : Fired when a connection to an event source failed to open.
- [message](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event)
  - : Fired when data is received from an event source.
- [open](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/open_event)
  - : Fired when a connection to an event source has opened.

Additionally, the event source itself may send messages with an event field, which will create ad hoc events keyed to that value.

## Examples

In this basic example, an `EventSource` is created to receive unnamed events from the server; a page with the name `sse.php` is responsible for generating the events.

```js
const evtSource = new EventSource("sse.php");
const eventList = document.querySelector("ul");

evtSource.onmessage = (e) => {
  const newElement = document.createElement("li");

  newElement.textContent = `message: ${e.data}`;
  eventList.appendChild(newElement);
};
```

Each received event causes our `EventSource` object's `onmessage` event handler to be run. It, in turn, creates a new [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element and writes the message's data into it, then appends the new element to the list element already in the document.

> [!NOTE]
> You can find a full example on GitHub — see [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events).

To listen to named events, you'll require a listener for each type of event sent.

```js
const sse = new EventSource("/api/v1/sse");

/*
 * This will listen only for events
 * similar to the following:
 *
 * event: notice
 * data: useful data
 * id: some-id
 */
sse.addEventListener("notice", (e) => {
  console.log(e.data);
});

/*
 * Similarly, this will listen for events
 * with the field `event: update`
 */
sse.addEventListener("update", (e) => {
  console.log(e.data);
});

/*
 * The event "message" is a special case, as it
 * will capture events without an event field
 * as well as events that have the specific type
 * `event: message` It will not trigger on any
 * other event type.
 */
sse.addEventListener("message", (e) => {
  console.log(e.data);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)

## See also

- [Server-sent events](Web-API-Server-sent_events--10884bcbe8.md)
- [Using server-sent events](Web-API-Server-sent_events-Using_server-sent_events--3e841a1f37.md)
