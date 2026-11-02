---
title: MDN — Progressive web apps
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d804860d4f5ed00ccf063619049aea229a71ea184ffb53926cd89fb8c2b8f53a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1376
---

# MDN — Progressive web apps

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Fetch API](../web-api/Web-API-Background_Fetch_API--8e31b71782.md) · [Background Synchronization API](../web-api/Web-API-Background_Synchronization_API--84a713646e.md) · [Badging API](../web-api/Web-API-Badging_API--3ff6adefa3.md) · [Broadcast Channel API](../web-api/Web-API-Broadcast_Channel_API--ab43ebaba9.md) · [Cache](../web-api/Web-API-Cache--8ee2b05d75.md) · [Client: postMessage() method](../web-api/Web-API-Client-postMessage--35ddb7bbbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

A **progressive web app** (PWA) is an app that's built using web platform technologies, but that provides a user experience like that of a platform-specific app.

Like a website, a PWA can run on multiple platforms and devices from a single codebase. Like a platform-specific app, it can be installed on the device, can operate while offline and in the background, and can integrate with the device and with other installed apps.

## Guides

The [PWA guides](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides) provide conceptual explanations of different aspects of PWAs.
They're intended to help you understand what kinds of things are possible with PWAs, and to provide enough pointers to help you understand how to achieve them.

- [What is a progressive web app?](Web-Progressive_web_apps-Guides-What_is_a_progressive_web_app--fe0cfed6c5.md)
  - : An introduction to PWAs, comparing them with traditional websites and with platform-specific apps, and outlining their main features.
- [Making PWAs installable](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md)
  - : One of the defining aspects of a PWA is that it can be installed on the device, and then appears to users as a platform-specific app, a permanent feature of their device which they can launch directly from the operating system like any other app. In this guide we'll explore what "installable" means, what a PWA needs to provide for it to be installable, and how you can customize the install experience.
- [Installing and uninstalling web apps](Web-Progressive_web_apps-Guides-Installing--4299132f6c.md)
  - : This guide covers how users can install and uninstall PWAs on their devices.
- [Offline and background operation](Web-Progressive_web_apps-Guides-Offline_and_background_operation--e19b49ff29.md)
  - : In this guide, we'll introduce a set of technologies that enable a PWA to provide a good user experience even when the device has intermittent network connectivity and to perform operations in the background, even when the main app is not running.
- [Caching](Web-Progressive_web_apps-Guides-Caching--4fbe387757.md)
  - : An overview of the APIs that enable a PWA to cache resources locally, and some common strategies used by PWAs to implement offline functionality.
- [Best practices for PWAs](Web-Progressive_web_apps-Guides-Best_practices--901f98ed83.md)
  - : PWAs should adapt to different browsers and devices, be accessible, have good performance, and integrate well with the operating system. This guide provides a list of best practices to help you make sure your PWA is as good as it can be.

## How to

The [PWA how-tos](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to) provide detailed instructions on implementing specific PWA features.

- [Create a standalone app](Web-Progressive_web_apps-How_to-Create_a_standalone_app--8591e68d16.md)
  - : Describes how to specify that a PWA should be launched in its own dedicated window when it is launched, rather than a browser tab.
- [Define your app icons](Web-Progressive_web_apps-How_to-Define_app_icons--575e88eca7.md)
  - : Describes how to define your own set of icons to be used when the PWA is installed on a device.
- [Customize your app's colors](Web-Progressive_web_apps-How_to-Customize_your_app_colors--331abb029c.md)
  - : Describes how to set background and theme colors for a PWA.
- [Display badges](Web-Progressive_web_apps-How_to-Display_badge_on_app_icon--4f28203282.md)
  - : Describes how to display a badge on the PWA's icon: for example to let the user know that they have received new messages.
- [Expose common app actions as shortcuts](Web-Progressive_web_apps-How_to-Expose_common_actions_as_shortcut--c157f9c614.md)
  - : Describes how to expose common actions for a PWA that can be launched from the operating system's app shortcut menu.
- [Share data between apps](Web-Progressive_web_apps-How_to-Share_data_between_apps--a27aa85a75.md)
  - : Describes how PWAs can share data with each other by using the operating system's app sharing mechanism.
- [Trigger installation from your PWA](Web-Progressive_web_apps-How_to-Trigger_install_prompt--4b9842011f.md)
  - : Describes how developers can provide their own UI to invite users to install their PWA.
- [Associate files with your PWA](Web-Progressive_web_apps-How_to-Associate_files_with_your_PWA--496612da6f.md)
  - : Describes how you can create an association between file types and your PWA, so that when the user clicks on the file, your PWA is launched to handle it.

## Tutorials

Build a PWA from scratch using these [PWA Tutorials](Web-Progressive_web_apps-Tutorials--eaa1291154.md), which walk through the steps from start to finish, explaining how the different features of the app are implemented along the way.

- [Creating your first PWA](Web-Progressive_web_apps-Tutorials-CycleTracker--a3f748de58.md)
  - : This novice-level tutorial walks through the creation of a PWA to track menstrual cycles. Lessons include a walkthrough of the HTML, CSS, and JavaScript required to create a fully functional web app, setting up a testing environment, and complete explanations guiding the learner through upgrading the web app into a PWA; including developing and inspecting a manifest, adding a service worker, and using the service worker to delete stale caches.
- [Deep dive into PWA](Web-Progressive_web_apps-Tutorials-js13kGames--703616acea.md)
  - : This intermediate-level tutorial walks through the creation of a PWA that lists information about games submitted to the A-Frame category in the [js13kGames 2017](https://js13kgames.com/2017/) competition. This tutorial includes all the basics for creating a PWA, with additional features, including notifications, push, and app performance.

## Reference

Our [PWA reference](Web-Progressive_web_apps-Reference--359cfac892.md) lists all features documented on MDN that you'll need to build a PWA.

### Web app manifest

- [Web app manifest members](Web-Progressive_web_apps-Manifest--65949041a0.md)
  - : Developers can use web app manifest members to describe a PWA, customize its appearance, and more deeply integrate it into the operating system.

### Service Worker APIs

#### Communication with the app

The following APIs can be used by a service worker to communicate with its associated client PWA:

- [`Client.postMessage()`](../web-api/Web-API-Client-postMessage--35ddb7bbbd.md)
  - : Allows a service worker to send a message to its client PWA.
- [Broadcast Channel API](../web-api/Web-API-Broadcast_Channel_API--ab43ebaba9.md)
  - : Allows a service worker and its client PWA to establish a basic two-way communication channel.

#### Offline operation

The following APIs can be used by a service worker to make your app work offline:

- [`Cache`](../web-api/Web-API-Cache--8ee2b05d75.md)
  - : A persistent storage mechanism for HTTP responses used to store assets that can be reused when the app is offline.
- [`Clients`](https://developer.mozilla.org/en-US/docs/Web/API/Clients)
  - : An interface used to provide access to the documents that are controlled by the service worker.
- [`FetchEvent`](../web-api/Web-API-FetchEvent--91be10df86.md)
  - : An event, dispatched in the service worker with every HTTP request made by the client PWA. The event can be used to either send the request to the server as normal and save the response for future use, or intercept the request and immediately respond with a response cached previously.

#### Background operation

The following APIs can be used by a service worker to perform tasks in the background, even when your app is not running:

- [Background Synchronization API](../web-api/Web-API-Background_Synchronization_API--84a713646e.md)
  - : A way to defer tasks to run in a service worker once there is a stable network connection.
- [Web Periodic Background Synchronization API](../web-api/Web-API-Web_Periodic_Background_Synchronization_API--cad0544066.md)
  - : A way to register tasks to be run in a service worker at periodic intervals with network connectivity.
- [Background Fetch API](../web-api/Web-API-Background_Fetch_API--8e31b71782.md)
  - : A method for a service worker to manage downloads that may take a significant amount of time, such as video or audio files.

### Other web APIs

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

## See also

- [Progressive web apps](https://web.dev/explore/progressive-web-apps) on web.dev
- [Learn PWA](https://web.dev/learn/pwa/) on web.dev
- [Progressive web apps](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/) on learn.microsoft.com (2023)
