---
title: 'MDN — Animation: updatePlaybackRate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/updatePlaybackRate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f8772fb8fedad6a7fbee608ee677d4e5514e6ea1f492594215874ceb1decf55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — Animation: updatePlaybackRate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: playbackRate property](Web-API-Animation-playbackRate--df62ce22f8.md) · [Animation: ready property](Web-API-Animation-ready--809700aa38.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/updatePlaybackRate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/updateplaybackrate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/updateplaybackrate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Animation.updatePlaybackRate`

## Reference text

The **`updatePlaybackRate()`** method of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)'s
[Animation](Web-API-Animation--17408d4e35.md) Interface sets the speed of an animation after first
synchronizing its playback position.

In some cases, an animation may run on a separate thread or process and will continue
updating even while long-running JavaScript delays the main thread. In such a case,
setting the [playbackRate](Web-API-Animation-playbackRate--df62ce22f8.md) on the animation
directly may cause the animation's playback position to jump since its playback
position on the main thread may have drifted from the playback position where it is
currently running.

`updatePlaybackRate()` is an asynchronous method that sets the speed of an
animation after synchronizing with its current playback position, ensuring that the
resulting change in speed does not produce a sharp jump. After calling
`updatePlaybackRate()` the animation's [playbackRate](Web-API-Animation-playbackRate--df62ce22f8.md) is _not_ immediately updated.
It will be updated once the animation's [ready](Web-API-Animation-ready--809700aa38.md) promise is resolved.

## Syntax

```js-nolint
updatePlaybackRate(playbackRate)
```

### Parameters

- `playbackRate`
  - : The new speed to set. This may be a positive number (to speed up or slow down
    the animation), a negative number (to make it play backwards), or zero (to
    effectively pause the animation).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

A speed selector component would benefit from smooth updating of
`updatePlaybackRate()`, as demonstrated below:

```js
speedSelector.addEventListener("input", (evt) => {
  cartoon.updatePlaybackRate(parseFloat(evt.target.value));
  cartoon.ready.then(() => {
    console.log(`Playback rate set to ${cartoon.playbackRate}`);
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/updatePlaybackRate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/updatePlaybackRate)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation.playbackRate](Web-API-Animation-playbackRate--df62ce22f8.md) — read back the current playback rate or set
  it in a synchronous manner.
- [Animation.reverse()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/reverse) — invert the playback rate and restart playback
  if necessary.
- [Animation](Web-API-Animation--17408d4e35.md) — contains other methods and properties you can use to
  control web page animation.
