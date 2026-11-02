---
title: MDN — TimeRanges
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b2b1b7308466d97aa3c65e7082a1beed38f78432841b909255bed7b3f7dbec2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — TimeRanges

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/timeranges/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/timeranges/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TimeRanges`

## Reference text

When loading a media resource for use by an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, the **`TimeRanges`** interface is used for representing the time ranges of the media resource that have been buffered, the time ranges that have been played, and the time ranges that are seekable.

A `TimeRanges` object includes one or more ranges of time, each specified by a starting time offset and an ending time offset. You reference each time range by using the `start()` and `end()` methods, passing the index number of the time range you want to retrieve.

## Normalized TimeRanges objects

Several members of [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) objects return a **normalized TimeRanges object** — which [the spec describes](https://html.spec.whatwg.org/multipage/media.html#normalised-timeranges-object) as having the following characteristics:

_The ranges in such an object are ordered, don't overlap, and don't touch (adjacent ranges are folded into one bigger range). A range can be empty (referencing just a single moment in time)._

## Instance properties

- [TimeRanges.length](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges/length) *[read-only]*
  - : Returns an `unsigned long` representing the number of time ranges represented by the time range object.

## Instance methods

- [TimeRanges.start()](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges/start)
  - : Returns the time for the start of the range with the specified index.
- [TimeRanges.end()](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges/end)
  - : Returns the time for the end of the specified range.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges)
