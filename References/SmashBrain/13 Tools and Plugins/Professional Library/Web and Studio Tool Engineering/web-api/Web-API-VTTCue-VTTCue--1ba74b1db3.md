---
title: 'MDN — VTTCue: VTTCue() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/VTTCue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b12651a0ab3cb451b173e2426da3270886255d115c6c530159189c82937b8220
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — VTTCue: VTTCue() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/VTTCue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/vttcue/vttcue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/vttcue/vttcue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.VTTCue.VTTCue`

## Reference text

The **`VTTCue()`** constructor creates and returns a new
[VTTCue](Web-API-VTTCue--0e2a0fd6af.md) object.

## Syntax

```js-nolint
new VTTCue(startTime, endTime, text)
```

### Parameters

- `startTime`
  - : This is a `double` representing the initial text track cue start time.
    This is the time, given in seconds and fractions of a second, denoting the beginning
    of the range of the media data to which this cue applies. For example, if a cue is to
    be visible from 50 seconds to one minute, five and a half seconds in the media's
    playback, `startTime` will be 50.0.
- `endTime`
  - : This is a `double` representing the ending time for this text track cue.
    This is the time at which the cue should stop being presented to the user, given in
    seconds and fractions thereof. Given the example cue mentioned under
    `startTime`, the value of `endTime` would be 65.5.
- `text`
  - : A string providing the text that will be shown during the time
    span indicated by `startTime` and `endTime`.

### Return value

A new [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) object representing a cue which will be presented during
the time span given.

## Examples

```js
// Create a cue that is shown from 2 to 3 seconds and uses the given text.
let cue = new VTTCue(2, 3, "Cool text to be displayed");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/VTTCue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/VTTCue)
