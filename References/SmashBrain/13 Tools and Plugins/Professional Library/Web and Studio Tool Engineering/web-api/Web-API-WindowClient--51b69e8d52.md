---
title: MDN — WindowClient
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WindowClient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26eae7c127b30ecd52021322409da6b5565a3c24de174c5a681d34d33a160147
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — WindowClient

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) · [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/windowclient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/windowclient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WindowClient`

## Reference text

*[worker availability: see upstream page]*

The `WindowClient` interface of the [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md) represents the scope of a service worker client that is a document in a browsing context, controlled by an active worker. The service worker client independently selects and uses a service worker for its own loading and sub-resources.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient)

## Instance methods

_`WindowClient` inherits methods from its parent interface, [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client)._

- [WindowClient.focus()](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focus)
  - : Gives user input focus to the current client.
- [WindowClient.navigate()](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/navigate)
  - : Loads a specified URL into a controlled client page.

## Instance properties

_`WindowClient` inherits properties from its parent interface, [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client)._

- [WindowClient.ancestorOrigins](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/ancestorOrigins) *[read-only]* *[experimental]*
  - : An array of strings that indicates the ancestor origins of the browsing context represented by this `WindowClient` in reverse order.
- [WindowClient.focused](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focused) *[read-only]*
  - : A boolean that indicates whether the current client has focus.
- [WindowClient.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/visibilityState) *[read-only]*
  - : Indicates the visibility of the current client. This value can be one of `"hidden"` or `"visible"`.

## Example

```js
self.addEventListener("notificationclick", (event) => {
  console.log("On notification click: ", event.notification.tag);
  event.notification.close();

  // This looks to see if the current is already open and
  // focuses if it is
  event.waitUntil(
    clients
      .matchAll({
        type: "window",
      })
      .then((clientList) => {
        for (const client of clientList) {
          if (client.url === "/" && "focus" in client) {
            client.focus();
            break;
          }
        }
        if (clients.openWindow) return clients.openWindow("/");
      }),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md)
