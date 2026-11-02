---
title: 'MDN — Clients: openWindow() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Clients/openWindow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29defc44ef5081d17352b7b785ab7789d8c7e3cf61c122593c400a83f665e7e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 345
---

# MDN — Clients: openWindow() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigation API](Web-API-Navigation_API--51e1e0df0f.md) · [WindowClient](Web-API-WindowClient--51b69e8d52.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Progressive web apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Clients/openWindow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clients/openwindow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clients/openwindow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Clients.openWindow`

## Reference text

*[worker availability: see upstream page]*

The **`openWindow()`** method of the [Clients](https://developer.mozilla.org/en-US/docs/Web/API/Clients)
interface creates a new top-level browsing context and loads a given URL. If the calling
script doesn't have permission to show popups, `openWindow()` will throw an
`InvalidAccessError`.

In Firefox, the method is allowed to show popups only when called as the result of a
notification click event.

In Chrome for Android, the method may instead open the URL in an existing browsing
context provided by a [standalone web app](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) previously added to the user's home screen. As of recently, this also works on
Chrome for Windows.

## Syntax

```js-nolint
openWindow(url)
```

### Parameters

- `url`
  - : A string representing the URL of the client you want to open in
    the window. Generally this value must be a URL from the same origin as the calling
    script.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [WindowClient](Web-API-WindowClient--51b69e8d52.md) object if the
URL is from the same origin as the service worker or a [null value](https://developer.mozilla.org/en-US/docs/Glossary/null) otherwise.

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The promise is rejected with this exception if none of the windows in the app's origin have [transient activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md).

## Security requirements

- At least one window in the app's origin must have [transient activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md).

## Examples

### Opening a window on a notification click

In this example a service worker creates and then shows a notification that contains an associated URL, which is under the service worker's scope. When the user clicks the notification:

- If the page at the notification's URL is already open, the service worker focuses it.
- Otherwise, the service worker opens the page in a new window.

Note that the [Client.url](https://developer.mozilla.org/en-US/docs/Web/API/Client/url) property is not updated unless a new page is actually loaded. This means that it will not be updated if the user navigates within the same page using a URL fragment, or if a [single-page app (SPA)](https://developer.mozilla.org/en-US/docs/Glossary/SPA) intercepts a navigation event (for example, using the [Navigation API](Web-API-Navigation_API--51e1e0df0f.md)) and updates the page content using client-side code. Consequently, this technique is not suitable for SPAs.

```js
// Create and show notification
if (self.Notification.permission === "granted") {
  const notificationObject = {
    body: "Click here to view your messages.",
    data: { url: `${self.location.origin}/some/path` },
  };
  self.registration.showNotification(
    "You've got messages!",
    notificationObject,
  );
}

// Handle notification click
self.addEventListener("notificationclick", (e) => {
  // Close the notification popout
  e.notification.close();
  e.waitUntil(
    // Get all the Window clients
    clients.matchAll({ type: "window" }).then((clientsArr) => {
      const windowToFocus = clientsArr.find(
        (windowClient) => windowClient.url === e.notification.data.url,
      );
      if (windowToFocus) {
        // If a Window tab matching the targeted URL already exists, focus that;
        windowToFocus.focus();
      } else {
        // Otherwise, open a new tab to the applicable URL and focus it.
        clients
          .openWindow(e.notification.data.url)
          .then((windowClient) => (windowClient ? windowClient.focus() : null));
      }
    }),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clients/openWindow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clients/openWindow)
