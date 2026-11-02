---
title: MDN — HTMLTrackElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 41a59759397dff006bb47d78954615dc6ef3294e5484c8e1751fbf49df46f3db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 499
---

# MDN — HTMLTrackElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [TextTrack: mode property](Web-API-TextTrack-mode--2c5fa15416.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltrackelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltrackelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTrackElement`

## Reference text

The **`HTMLTrackElement`** interface represents an [HTML](../glossary/Glossary-HTML--e5274ed210.md) [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element within the [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM). This element can be used as a child of either [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) to specify a text track containing information such as closed captions or subtitles.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLTrackElement.kind](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/kind)
  - : A string that reflects the [`kind`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) HTML attribute, indicating how the text track is meant to be used. Possible values are: `subtitles`, `captions`, `descriptions`, `chapters`, or `metadata`.
- [HTMLTrackElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/src)
  - : A string that reflects the [`src`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) HTML attribute, indicating the address of the text track data.
- [HTMLTrackElement.srclang](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/srclang)
  - : A string that reflects the [`srclang`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) HTML attribute, indicating the language of the text track data.
- [HTMLTrackElement.label](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/label)
  - : A string that reflects the [`label`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) HTML attribute, indicating a user-readable title for the track.
- [HTMLTrackElement.default](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/default)
  - : A boolean value reflecting the [`default`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) attribute, indicating that the track is to be enabled if the user's preferences do not indicate that another track would be more appropriate.
- [HTMLTrackElement.readyState](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/readyState) *[read-only]*
  - : Returns an `unsigned short` that show the readiness state of the track:

    | Constant  | Value | Description                                                                                                                                                                              |
    | --------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `NONE`    | 0     | Indicates that the text track's cues have not been obtained.                                                                                                                             |
    | `LOADING` | 1     | Indicates that the text track is loading and there have been no fatal errors encountered so far. Further cues might still be added to the track by the parser.                           |
    | `LOADED`  | 2     | Indicates that the text track has been loaded with no fatal errors.                                                                                                                      |
    | `ERROR`   | 3     | Indicates that the text track was enabled, but when the user agent attempted to obtain it, this failed in some way. Some or all of the cues are likely missing and will not be obtained. |

- [HTMLTrackElement.track](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/track) *[read-only]*
  - : Returns [TextTrack](Web-API-TextTrack--1961cb5b31.md) is the track element's text track data.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Events

_Inherits events from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface:

- [cuechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/cuechange_event)
  - : Sent when the underlying [TextTrack](Web-API-TextTrack--1961cb5b31.md) has changed the currently-presented cues. This event is always sent to the `TextTrack` but is _also_ sent to the `HTMLTrackElement` if one is associated with the track.
    You may also use the `oncuechange` event handler to establish a handler for this event.

## Usage notes

### Loading of the track's text resource

The WebVTT or TTML data describing the actual cues for the text track isn't loaded if the track's [mode](Web-API-TextTrack-mode--2c5fa15416.md) is initially in the `disabled` state. If you need to be able to perform any processing on the track after the `<track>` is set up, you should instead ensure that the track's `mode` is either `hidden` (if you don't want it to start out being presented to the user) or `showing` (to initially display the track). You can then change the mode as desired later.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement)

## See also

- The HTML element implementing this interface: [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md).
