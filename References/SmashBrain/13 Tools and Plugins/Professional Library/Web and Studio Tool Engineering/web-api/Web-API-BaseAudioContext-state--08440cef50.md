---
title: 'MDN — BaseAudioContext: state property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d8ce66654ca0c6bd0f1e81e1a716574412c54637b8e7dbc4d5f435063384b8d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 518
---

# MDN — BaseAudioContext: state property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext: close() method](Web-API-AudioContext-close--2b2cafe6b1.md) · [AudioContext: suspend() method](Web-API-AudioContext-suspend--42f2c84772.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.BaseAudioContext.state`

## Reference text

The `state` read-only property of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)
interface returns the current state of the `AudioContext`.

## Value

A string. Possible values are:

- `closed`
  - : The audio context has been closed (with the
    [AudioContext.close()](Web-API-AudioContext-close--2b2cafe6b1.md) method.)
- `interrupted`
  - : The audio context has been interrupted by an occurrence outside the control of the web app.
- `running`
  - : The audio context is running normally.
- `suspended`
  - : The audio context has been suspended (with the
    [AudioContext.suspend()](Web-API-AudioContext-suspend--42f2c84772.md) method.)

## Description

The `state` property of an audio context is used to expose its current operational state. This is normally done by querying the `state` inside a [statechange](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/statechange_event) event handler so that changes in state can be responded to appropriately.

The `running` and `closed` values are self-explanatory — they indicate that the audio context is either running normally, or closed (via the [AudioContext.close()](Web-API-AudioContext-close--2b2cafe6b1.md) method).

The `interrupted` and `suspended` states both represent a "paused" state that can later be resumed, but they differ in terms of what they signify:

- The `suspended` state indicates that the audio context was paused in response to a user action inside the web app, by running the [AudioContext.suspend()](Web-API-AudioContext-suspend--42f2c84772.md) method inside a `click` (or similar) event handler. In this case, the context would be unpaused by running the [AudioContext.resume()](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume) method.
- The `interrupted` state indicates that the audio context was paused in response to an interruption outside the control of the web app. In this case, the browser decides when to pause and unpause the app. The web app can then handle the `interrupted` state appropriately, for example by pausing an audio stream to avoid wasting resources while an app is not being used.

Interruptions that may trigger the `interrupted` state can include:

- A conferencing or phone app on the same system requiring exclusive access to the device's audio hardware.
- The user closing their laptop.
- API features designed to initiate or respond to audio interruptions.

> [!NOTE]
> How the `interrupted` state is triggered may vary between browsers.

Note also the potential for transitions between the `interrupted` and `suspended` states:

- If `suspend()` is called on an audio context during an interruption (`state` is `interrupted`), the state will transition to `suspended` immediately.
- If `resume()` is called on a `suspended` audio context during an interruption, the state will transition to `interrupted` immediately.
- If an interruption happens while the audio context is `suspended`, the context will not transition to `interrupted`. This transition won't happen unless `resume()` is called on the context (as outlined by the previous point). This choice was made to avoid exposing too much device information to web pages - for example, logging every time the laptop is closed could be a privacy issue.

## Examples

### Handling state changes

The following snippet is taken from our [AudioContext states demo](https://github.com/mdn/webaudio-examples) ([see it running live](https://mdn.github.io/webaudio-examples/audiocontext-states/).) The [onstatechange](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/statechange_event) handler is used to log the
current state to the console every time it changes.

```js
audioCtx.onstatechange = () => {
  console.log(audioCtx.state);
};
```

### Resuming interrupted play states in iOS Safari

In iOS Safari, when a user leaves the page (e.g., switches tabs, minimizes the browser, or
turns off the screen)
the audio context's state changes to "interrupted" and needs to be resumed. For example:

```js
function play() {
  if (audioCtx.state === "interrupted") {
    audioCtx.resume().then(() => play());
    return;
  }
  // rest of the play() function
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
