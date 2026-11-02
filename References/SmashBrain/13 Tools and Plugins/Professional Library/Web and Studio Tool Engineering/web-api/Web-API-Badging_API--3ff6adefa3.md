---
title: MDN — Badging API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Badging_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd9270fccb00903b3bdbc5c8e9ec1ab2fe701d36820f5b7b7fab6438de4e578d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 531
---

# MDN — Badging API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Badging_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/badging_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/badging_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Navigator.setAppBadge`

## Reference text

[MDN DefaultAPISidebar — Badging API](https://developer.mozilla.org/en-US/docs/Web/API/Badging_API)*[secure context required]**[worker availability: see upstream page]*

The **Badging API** gives web developers a method of setting a badge on a document or application, to act as a notification that state has changed without displaying a more distracting notification. A common use case for this would be an application with a messaging feature displaying a badge on the app icon to show that new messages have arrived.

## Concepts and Usage

Web developers frequently update document favicons or titles in order to indicate status. The Badging API provides a more elegant way to show status, by providing a method which has meaning to the user agent and can therefore be displayed in a way that matches the rest of the UI.

### Types of badges

There are two types of badges:

- Document badges, which are typically shown in the browser tab near or on the page icon.
- App badges, which are associated with the icon of an installed web app. These may display on the app icon in the dock, shelf, or home screen depending on the device in use.

### Badge states

A badge can have one of three possible values, which are set internally:

- `nothing`
  - : Indicating that no badge is currently set. A badge can be in this state due to it being cleared by the application, or being reset by the user agent.
- `flag`
  - : Indicating that the badge is set, but has no specific data to display. A badge will be in this state if the application has set a badge, but has not passed any value to the method.
- an integer
  - : A value passed when setting the badge. This value will never be `0`, passing a value of `0` when setting a badge will cause the user agent to clear the badge by setting it to `nothing`.

### Setting badges

A badge is set with the methods `setAppBadge()` (for installed apps). If no parameters are passed to these methods then the badge value is flag. The user agent will display its notification badge, for example, a colored circle on the icon.

These methods can also be passed a parameter `contents`, which should be a number. This will then be displayed as part of the badge. User agents may change this value in some way. For example, if you pass a very large number such as 4000, the user agent may display this as 99+ in the badge. User agents may also ignore this data and display a marker instead.

### Clearing badges

Badges are cleared with the `clearAppBadge()` methods. These do not take any parameters and set the badge to the value `nothing`. Additionally, passing a value of `0` to `setAppBadge()` will set the badge to `nothing` and clear the badge.

## Interfaces

None.

### Extensions to the Navigator interface

- [Navigator.setAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/setAppBadge)
  - : Sets a badge on the icon associated with this app.
- [Navigator.clearAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clearAppBadge)
  - : Clears the badge on the icon associated with this app.

### Extensions to the WorkerNavigator interface

- [WorkerNavigator.setAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/setAppBadge)
  - : Sets a badge on the icon associated with this app.
- [WorkerNavigator.clearAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/clearAppBadge)
  - : Clears the badge on the icon associated with this app.

## Examples

To set a notification badge on the current app with a value of 12:

```js
navigator.setAppBadge(12);
```

To clear a notification badge on the current app:

```js
navigator.clearAppBadge();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Badging_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Badging_API)

## See also

- [Badging for app icons](https://developer.chrome.com/docs/capabilities/web-apis/badging-api)
- [Badging API Explainer](https://github.com/w3c/badging/blob/main/explainer.md)
