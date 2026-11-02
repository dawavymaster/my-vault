---
title: 'MDN — Notification: requestPermission() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notification/requestPermission_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: affec29e17a4c2f768038f8ba5364beb0a9559259fe775d4df0a1583b789ead8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — Notification: requestPermission() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notification/requestPermission_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/requestpermission_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/requestpermission_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Notification.requestPermission_static`

## Reference text

*[secure context required]*

The **`requestPermission()`** static method of the [Notification](Web-API-Notification--31b1e1b100.md) interface requests permission from the user for the current origin to display notifications.

The method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a string indicating whether permission was granted or denied.

## Syntax

```js-nolint
Notification.requestPermission()

// Deprecated syntax using a callback
Notification.requestPermission(callback)
```

### Parameters

- `callback` *[optional]* *[deprecated]*
  - : An optional callback function that is called with the permission value.
    Deprecated in favor of the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) return value.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a string with the permission picked by the user.
Possible values for this string are:

- `granted`
  - : The user has explicitly granted permission for the current origin to display system notifications.
- `denied`
  - : The user has explicitly denied permission for the current origin to display system notifications.
- `default`
  - : The user decision is unknown; in this case the application will act as if permission was `denied`.

The deprecated version of the method returns `undefined`.

## Examples

Assume this basic HTML:

```html
<button>Notify me!</button>
```

It's possible to send a notification as follows — here we present a fairly verbose and complete set of code you could use if you wanted to first check whether notifications are supported, then check if permission has been granted for the current origin to send notifications, then request permission if required, before then sending a notification.

Note that the request should be made in response to user interaction: below, the method is called in the click event handler.

```js
document.querySelector("button").addEventListener("click", notifyMe);

function notifyMe() {
  if (!("Notification" in window)) {
    // Check if the browser supports notifications
    alert("This browser does not support desktop notification");
  } else if (Notification.permission === "granted") {
    // Check whether notification permissions have already been granted;
    // if so, create a notification
    const notification = new Notification("Hi there!");
    // …
  } else if (Notification.permission !== "denied") {
    // We need to ask the user for permission
    Notification.requestPermission().then((permission) => {
      // If the user accepts, let's create a notification
      if (permission === "granted") {
        const notification = new Notification("Hi there!");
        // …
      }
    });
  }

  // At last, if the user has denied notifications, and you
  // want to be respectful there is no need to bother them anymore.
}
```

We no longer show a live sample on this page, as Chrome and Firefox no longer allow notification permissions to be requested from cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s, with other browsers to follow. To see an example in action, check out our [To-do list example](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) (also see [the app running live](https://mdn.github.io/dom-examples/to-do-notifications/)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/requestPermission_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/requestPermission_static)

## See also

- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
