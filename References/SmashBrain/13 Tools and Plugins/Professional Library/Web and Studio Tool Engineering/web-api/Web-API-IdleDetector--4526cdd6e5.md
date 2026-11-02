---
title: MDN — IdleDetector
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3ef1cdd91b821faaa86e5c12d8629776b53c77ec93a8cd128b9a5126a757043
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
upstream_status:
- experimental
---

# MDN — IdleDetector

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Idle Detection API](Web-API-Idle_Detection_API--17d3636959.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledetector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledetector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IdleDetector`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector)*[worker availability: see upstream page]*

The **`IdleDetector`** interface of the [Idle Detection API](Web-API-Idle_Detection_API--17d3636959.md) provides methods and events for detecting user activity on a device or screen.

This interface requires a secure context.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector)

## Constructor

- [IdleDetector()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/IdleDetector) *[experimental]*
  - : Creates a new `IdleDetector` object.

## Instance properties

- [IdleDetector.userState](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/userState) *[read-only]* *[experimental]*
  - : Returns a string indicating whether the users has interacted with either the screen or the device within the threshold provided to `start()`, one of `"active"` or `"idle"`. This attribute returns `null` before `start()` is called.
- [IdleDetector.screenState](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/screenState) *[read-only]* *[experimental]*
  - : Returns a string indicating whether the screen is locked, one of `"locked"` or `"unlocked"`. This attribute returns `null` before `start()` is called.

## Events

- [change](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/change_event) *[experimental]*
  - : Called when the value of `userState` or `screenState` has changed.

## Static methods

- [IdleDetector.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/requestPermission_static) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the user has chosen
    whether to grant the origin access to their idle state. Resolves with
    `"granted"` on acceptance and `"denied"` on refusal.

## Instance methods

- [IdleDetector.start()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/start) *[experimental]*
  - : Returns a `Promise` that resolves when the detector starts listening for
    changes in the user's idle state. `userState` and `screenState` are given
    initial values. This method takes an optional `options` object with the `threshold` in
    milliseconds where inactivity should be reported and `signal` for an
    `AbortSignal` to abort the idle detector.

## Examples

The following example shows creating a detector and logging changes to the
user's idle state. A button is used to get the necessary user activation before
requesting permission.

```js
const controller = new AbortController();
const signal = controller.signal;

startButton.addEventListener("click", async () => {
  if ((await IdleDetector.requestPermission()) !== "granted") {
    console.error("Idle detection permission denied.");
    return;
  }

  try {
    const idleDetector = new IdleDetector();
    idleDetector.addEventListener("change", () => {
      const userState = idleDetector.userState;
      const screenState = idleDetector.screenState;
      console.log(`Idle change: ${userState}, ${screenState}.`);
    });

    await idleDetector.start({
      threshold: 60_000,
      signal,
    });
    console.log("IdleDetector is active.");
  } catch (err) {
    // Deal with initialization errors like permission denied,
    // running outside of top-level frame, etc.
    console.error(err.name, err.message);
  }
});

stopButton.addEventListener("click", () => {
  controller.abort();
  console.log("IdleDetector is stopped.");
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector)
