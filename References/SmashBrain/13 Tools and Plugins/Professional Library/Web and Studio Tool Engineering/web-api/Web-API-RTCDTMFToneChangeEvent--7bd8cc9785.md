---
title: MDN — RTCDTMFToneChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5221e41634014d9e544e84529928892cdfeeb4fa8f02c19520d1443f31ab7b87
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — RTCDTMFToneChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmftonechangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmftonechangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCDTMFToneChangeEvent`

## Reference text

The **`RTCDTMFToneChangeEvent`** interface represents events sent to indicate that [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) tones have started or finished playing. This interface is used by the [`tonechange`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent)

## Instance properties

_In addition to the properties of [Event](Web-API-Event--dafe6b375e.md), this interface offers the following:_

- [RTCDTMFToneChangeEvent.tone](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent/tone) *[read-only]*
  - : A string specifying the tone which has begun playing, or an empty string (`""`) if the previous tone has finished playing.

## Constructors

- [RTCDTMFToneChangeEvent()](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent/RTCDTMFToneChangeEvent)
  - : Returns a new `RTCDTMFToneChangeEvent`. It takes two parameters, the first being a string representing the type of the event (always `"tonechange"`); the second a dictionary containing the initial state of the properties of the event.

## Instance methods

_Supports the methods defined in [Event](Web-API-Event--dafe6b375e.md). There are no additional methods._

## Examples

This snippet is derived loosely from the full, working example you'll find in the section on [When a tone finishes playing](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md). It appends each tone to a display box as it's played, and, once all tones have been sent, re-enabled a previously-disabled "Send" button, allowing the next DTMF string to be entered.

```js
dtmfSender.addEventListener("change", (event) => {
  if (event.tone !== "") {
    dialStringBox.innerText += event.tone;
  } else {
    sendDTMFButton.disabled = false;
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- Its usual target: [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md).
