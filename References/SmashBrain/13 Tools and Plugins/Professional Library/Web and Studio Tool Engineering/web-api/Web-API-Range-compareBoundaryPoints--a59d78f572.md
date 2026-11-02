---
title: 'MDN — Range: compareBoundaryPoints() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range/compareBoundaryPoints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e232a72d589a44258d0f1ff08fb25ea41782d6000b6565bbe7c293c5a6644de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 271
---

# MDN — Range: compareBoundaryPoints() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Range](Web-API-Range--ab92e795b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range/compareBoundaryPoints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/compareboundarypoints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/compareboundarypoints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Range.compareBoundaryPoints`

## Reference text

The **`compareBoundaryPoints()`** method of the [Range](Web-API-Range--ab92e795b9.md) interface compares the boundary points of the [Range](Web-API-Range--ab92e795b9.md) with those of another range.

## Syntax

```js-nolint
compareBoundaryPoints(how, otherRange)
```

### Parameters

- `how`
  - : A constant describing the comparison method:
    - `Range.END_TO_END` compares the end boundary-point of this `Range` to the end boundary-point of `otherRange`.
    - `Range.END_TO_START` compares the start boundary-point of this `Range` to the end boundary-point of `otherRange`.
    - `Range.START_TO_END` compares the end boundary-point of this `Range` to the start boundary-point of `otherRange`.
    - `Range.START_TO_START` compares the start boundary-point of this `Range` to the start boundary-point of `otherRange`.
- `otherRange`
  - : A [Range](Web-API-Range--ab92e795b9.md) to compare boundary points with the range.

### Return value

A number.

- `-1` if the specified boundary-point of this `Range` is before the specified boundary-point of `otherRange`.
- `0` if the specified boundary-point of this `Range` is the same as the specified boundary-point of `otherRange`.
- `1` if the specified boundary-point of this `Range` is after the specified boundary-point of `otherRange`.

This API is consistent with the general convention that, when comparing A to B, a negative number means A comes before B and vice versa (see for example [Array.prototype.sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/sort)). The ranges are compared in the direction of `this` to `other`, the same as [String.prototype.localeCompare()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/localeCompare). However, the boundary points are specified in the reverse order for the `how` parameter: `END_TO_START` compares the _start_ of `this` to the _end_ of `other`.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the value of the `how` parameter is invalid.

## Examples

Below, we create two ranges on the same text node and compare their different boundary points.

```js
const text = new Text("0123456789");

const thisRange = new Range();
thisRange.setStart(text, 1);
thisRange.setEnd(text, 6);

const otherRange = new Range();
otherRange.setStart(text, 1);
otherRange.setEnd(text, 4);

// The ranges look like this:
// thisRange start   v---------v thisRange end
//                  0 1 2 3 4 5 6 7 8 9
// otherRange start  ^-----^ otherRange end

// this start is *same as* other start
thisRange.compareBoundaryPoints(Range.START_TO_START, otherRange); // 0

// this end is *after* other start
thisRange.compareBoundaryPoints(Range.START_TO_END, otherRange); // 1

// this start is *after* other end
thisRange.compareBoundaryPoints(Range.END_TO_START, otherRange); // -1

// this end is *after* other end
thisRange.compareBoundaryPoints(Range.END_TO_END, otherRange); // 1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/compareBoundaryPoints)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/compareBoundaryPoints)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)
