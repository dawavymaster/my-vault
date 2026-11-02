---
title: MDN — Launch Handler API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Launch_Handler_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f61b38c7f41a187914d18e70a95bafd5e623f2648ef080a6fa2e138b0d3816f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 580
upstream_status:
- experimental
---

# MDN — Launch Handler API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [Progressive web apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) · [launch_handler](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-launch_handler--2951073a33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Launch_Handler_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/launch_handler_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/launch_handler_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Window.launchQueue`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Launch_Handler_API)[MDN DefaultAPISidebar — Launch Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Launch_Handler_API)

The **Launch Handler API** allows developers to control how a [progressive web app](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) (PWA) is launched — for example if it uses an existing window or creates a new one, and how the app's target launch URL is handled.

## Concepts and usage

You can specify launch behavior for your app by adding the [`launch_handler`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-launch_handler--2951073a33.md) field to your web app manifest file. This has one sub-field, `client_mode`, which contains a string value specifying how the app should be launched and navigated to. For example:

```json
{
  "launch_handler": {
    "client_mode": "focus-existing"
  }
}
```

If not specified, the default `client_mode` value is `auto`. Available values are:

- `focus-existing`
  - : The most recently interacted with browsing context in a web app window is chosen to handle the launch. This will populate the target launch URL in the [targetURL](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams/targetURL) property of the [LaunchParams](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams) object passed into the [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer)'s callback function. As you'll see below, this allows you to set custom launch handing functionality for your app.
- `navigate-existing`
  - : The most recently interacted with browsing context in a web app window is navigated to the target launch URL. The target URL is still made available via [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer) to allow additional custom launch navigation handling to be implemented.
- `navigate-new`
  - : A new browsing context is created in a web app window to load the target launch URL. The target URL is still made available via [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer) to allow additional custom launch navigation handling to be implemented.
- `auto`
  - : The user agent decides what works best for the platform. For example, <code>navigate-existing</code> might make more sense on mobile, where single app instances are commonplace, whereas <code>navigate-new</code> might make more sense in a desktop context. This is the default value used if provided values are invalid.

When `focus-existing` is used, you can include code inside the [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer)'s callback function to provide custom handling of the [targetURL](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams/targetURL)

```js
window.launchQueue.setConsumer((launchParams) => {
  // Do something with launchParams.targetURL
});
```

> [!NOTE]
> [LaunchParams](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams) also has a [LaunchParams.files](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams/files) property, which returns a read-only array of [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) objects representing any files passed along with the launch navigation via the [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) method. This allows custom file handling to be implemented.

## Interfaces

- [LaunchParams](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams)
  - : Used when implementing custom launch navigation handling in a PWA. When [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer) is invoked to set up the launch navigation handling functionality, the callback function inside `setConsumer()` is passed a `LaunchParams` object instance.
- [LaunchQueue](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue)
  - : When a [progressive web app](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) (PWA) is launched with a [`launch_handler`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-launch_handler--2951073a33.md) `client_mode` value of `focus-existing`, `navigate-new`, or `navigate-existing`, `LaunchQueue` provides access to functionality that allows custom launch navigation handling to be implemented in the PWA. This functionality is controlled by the properties of the [LaunchParams](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams) object passed into the [setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer) callback function.

## Extensions to other interfaces

- [window.launchQueue](https://developer.mozilla.org/en-US/docs/Web/API/window/launchQueue)
  - : Provides access to the [LaunchQueue](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue) class, which allows custom launch navigation handling to be implemented in a [progressive web app](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) (PWA), with the handling context signified by the [`launch_handler`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-launch_handler--2951073a33.md) manifest field `client_mode` value.

## Examples

```js
if ("launchQueue" in window) {
  window.launchQueue.setConsumer((launchParams) => {
    if (launchParams.targetURL) {
      const params = new URL(launchParams.targetURL).searchParams;

      // Assuming a music player app that gets a track passed to it to be played
      const track = params.get("track");
      if (track) {
        audio.src = track;
        title.textContent = new URL(track).pathname.slice(1);
        audio.play();
      }
    }
  });
}
```

This code is included in the PWA, and executed when the app loads, upon launch. The [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer)'s callback function extracts the search param out of the [LaunchParams.targetURL](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams/targetURL) and, if it finds a `track` param, uses it to populate an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element's `src` and play the audio track that this points to.

See the [Musicr 2.0](https://mdn.github.io/dom-examples/launch-handler/) demo app for full working code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Launch_Handler_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Launch_Handler_API)

## See also

- [Launch Handler API: Control how your app is launched](https://developer.chrome.com/docs/web-platform/launch-handler/)
