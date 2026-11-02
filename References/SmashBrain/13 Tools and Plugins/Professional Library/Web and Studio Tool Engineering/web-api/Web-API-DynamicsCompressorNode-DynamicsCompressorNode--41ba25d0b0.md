---
title: 'MDN — DynamicsCompressorNode: DynamicsCompressorNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/DynamicsCompressorNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 675f1658dddd96ed3f9794ffadbf72991f2940da28aaf2793dd57ccb36a3b70f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — DynamicsCompressorNode: DynamicsCompressorNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [DynamicsCompressorNode](Web-API-DynamicsCompressorNode--dd67f82b08.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/DynamicsCompressorNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dynamicscompressornode/dynamicscompressornode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dynamicscompressornode/dynamicscompressornode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DynamicsCompressorNode.DynamicsCompressorNode`

## Reference text

The **`DynamicsCompressorNode()`** constructor creates a new [DynamicsCompressorNode](Web-API-DynamicsCompressorNode--dd67f82b08.md) object instance, which can be used to provide a compression effect that lowers the volume of the loudest parts of a signal.

Compression can help prevent clipping and distortion when multiple sounds are combined, and it is also used in music production and game audio for dynamic control, tone shaping, and creative effects.

## Syntax

```js-nolint
new DynamicsCompressorNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `options` *[optional]*
  - : Options are as follows:
    - `attack`
      - : The amount of time (in seconds) to reduce the gain by 10dB.
        Its default value is 0.003.
        This parameter is k-rate.
        Its nominal range is \[0, 1].
    - `knee`
      - : A decibel value representing the range above the threshold where the curve smoothly transitions to the "ratio" portion.
        Its default value is 30.
        This parameter is k-rate.
        Its nominal range is \[0, 40].
    - `ratio`
      - : The amount of dB change in input for a 1 dB change in output.
        Its default value is 12.
        This parameter is k-rate.
        Its nominal range is \[1, 20].
    - `release`
      - : The amount of time (in seconds) to increase the gain by 10dB. Its
        default value is 0.250.
        This parameter is k-rate.
        Its nominal range is \[0, 1].
    - `threshold`
      - : The decibel value above which the compression will start taking effect.
        Its default value is -24.
        This parameter is k-rate.
        Its nominal range is\[-100, 0].

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/DynamicsCompressorNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/DynamicsCompressorNode)
