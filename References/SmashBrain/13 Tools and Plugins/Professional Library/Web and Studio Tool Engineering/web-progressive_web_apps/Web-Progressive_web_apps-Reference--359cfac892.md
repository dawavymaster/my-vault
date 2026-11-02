---
title: MDN — Progressive Web Apps reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Reference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 89ab9258b04538ad1e309ecef85349329f8d4c2782fab8aae613da3d2b638181
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 506
---

# MDN — Progressive Web Apps reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Fetch API](../web-api/Web-API-Background_Fetch_API--8e31b71782.md) · [Background Synchronization API](../web-api/Web-API-Background_Synchronization_API--84a713646e.md) · [Badging API](../web-api/Web-API-Badging_API--3ff6adefa3.md) · [Broadcast Channel API](../web-api/Web-API-Broadcast_Channel_API--ab43ebaba9.md) · [Cache](../web-api/Web-API-Cache--8ee2b05d75.md) · [Client: postMessage() method](../web-api/Web-API-Client-postMessage--35ddb7bbbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Reference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/reference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/reference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This reference describes the technologies, features, and APIs that [Progressive Web Apps](Web-Progressive_web_apps--84dda2bff7.md) (PWAs) can use to offer a great user experience.

## Web app manifest

- [Web app manifest members](Web-Progressive_web_apps-Manifest--65949041a0.md)
  - : Developers can use web app manifest members to describe a PWA, customize its appearance, and more deeply integrate it into the operating system.

## Service Worker APIs

### Communication with the app

The following APIs can be used by a service worker to communicate with its associated client PWA:

- [`Client.postMessage()`](../web-api/Web-API-Client-postMessage--35ddb7bbbd.md)
  - : Allows a service worker to send a message to its client PWA.
- [Broadcast Channel API](../web-api/Web-API-Broadcast_Channel_API--ab43ebaba9.md)
  - : Allows a service worker and its client PWA to establish a basic two-way communication channel.

### Offline operation

The following APIs can be used by a service worker to make your app work offline:

- [`Cache`](../web-api/Web-API-Cache--8ee2b05d75.md)
  - : A persistent storage mechanism for HTTP responses used to store assets that can be reused when the app is offline.
- [`Clients`](https://developer.mozilla.org/en-US/docs/Web/API/Clients)
  - : An interface used to provide access to the documents that are controlled by the service worker.
- [`FetchEvent`](../web-api/Web-API-FetchEvent--91be10df86.md)
  - : An event, dispatched in the service worker with every HTTP request made by the client PWA. The event can be used to either send the request to the server as normal and save the response for future use, or intercept the request and immediately respond with a response cached previously.

### Background operation

The following APIs can be used by a service worker to perform tasks in the background, even when your app is not running:

- [Background Synchronization API](../web-api/Web-API-Background_Synchronization_API--84a713646e.md)
  - : A way to defer tasks to run in a service worker once there is a stable network connection.
- [Web Periodic Background Synchronization API](../web-api/Web-API-Web_Periodic_Background_Synchronization_API--cad0544066.md)
  - : A way to register tasks to be run in a service worker at periodic intervals with network connectivity.
- [Background Fetch API](../web-api/Web-API-Background_Fetch_API--8e31b71782.md)
  - : A method for a service worker to manage downloads that may take a significant amount of time, such as video or audio files.

## Other web APIs

- [IndexedDB](../web-api/Web-API-IndexedDB_API--e275a22abb.md)
  - : A client-side storage API for significant amounts of structured data, including files.
- [Badging API](../web-api/Web-API-Badging_API--3ff6adefa3.md)
  - : A method of setting a badge on the application icon, providing a low-distraction notification.
- [Notifications API](../web-api/Web-API-Notifications_API--7b644fc534.md)
  - : A way to send notifications that are displayed at the operating system level.
- [Web Share API](../web-api/Web-API-Web_Share_API--45f4188d0d.md)
  - : A mechanism for sharing text, links, files, and other content to other apps selected by the user on their device.
- [Window Controls Overlay API](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md)
  - : An API for PWAs installed on desktop operating systems that enables hiding the default window title bar, enabling displaying the app over the full surface area of the app window.
