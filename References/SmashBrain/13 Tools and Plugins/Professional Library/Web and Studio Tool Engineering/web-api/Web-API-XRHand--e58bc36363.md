---
title: MDN — XRHand
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRHand
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 740a0d73b9dffe4c1cef39bb46a5b89dc9df7563b5a8c9658af339f30dffcc59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 300
---

# MDN — XRHand

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRHand) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrhand/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrhand/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRHand`

## Reference text

The **`XRHand`** interface is pair iterator (an ordered map) with the key being the hand joints and the value being an [XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace).

`XRHand` is returned by [XRInputSource.hand](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/hand).

## Instance properties

- `size` *[read-only]* *[experimental]*
  - : Returns `25`, the size of the pair iterator.

## Instance methods

The `XRHand` object is a pair iterator. It can directly be used in a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) structure. `for (const joint of myHand)` is equivalent to `for (const joint of myHand.entries())`.
However, it's not a map-like object, so you don't have the `clear()`, `delete()`, `has()`, and `set()` methods.

- `entries()` *[experimental]*
  - : Returns an iterator with the hand joints/[XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace) pairs for each element.
    See [Map.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/entries) for more details.
- `forEach()` *[experimental]*
  - : Runs a provided function once per each hand joint/[XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace) pair.
    See [Map.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/forEach) for more details.
- `get()` *[experimental]*
  - : Returns a [XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace) for a given hand joint or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if no such hand joint key is in the map.
    See [Map.prototype.get()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/get) for more details.
- `keys()` *[experimental]*
  - : Returns an iterator with all the hand joint keys.
    See [Map.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/keys) for more details.
- `values()` *[experimental]*
  - : Returns an iterator with all the [XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace) values.
    See [Map.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/values) for more details.

## Hand joints

The `XRHand` object contains the following hand joints:

[Source image: Hand](https://developer.mozilla.org/en-US/docs/Web/API/XRHand/hand.svg)

| Hand joint                         | Index |
| ---------------------------------- | ----- |
| wrist                              | 0     |
| thumb-metacarpal                   | 1     |
| thumb-phalanx-proximal             | 2     |
| thumb-phalanx-distal               | 3     |
| thumb-tip                          | 4     |
| index-finger-metacarpal            | 5     |
| index-finger-phalanx-proximal      | 6     |
| index-finger-phalanx-intermediate  | 7     |
| index-finger-phalanx-distal        | 8     |
| index-finger-tip                   | 9     |
| middle-finger-metacarpal           | 10    |
| middle-finger-phalanx-proximal     | 11    |
| middle-finger-phalanx-intermediate | 12    |
| middle-finger-phalanx-distal       | 13    |
| middle-finger-tip                  | 14    |
| ring-finger-metacarpal             | 15    |
| ring-finger-phalanx-proximal       | 16    |
| ring-finger-phalanx-intermediate   | 17    |
| ring-finger-phalanx-distal         | 18    |
| ring-finger-tip                    | 19    |
| pinky-finger-metacarpal            | 20    |
| pinky-finger-phalanx-proximal      | 21    |
| pinky-finger-phalanx-intermediate  | 22    |
| pinky-finger-phalanx-distal        | 23    |
| pinky-finger-tip                   | 24    |

## Examples

### Using `XRHand` objects

```js
const wristJoint = inputSource.hand.get("wrist");
const indexFingerTipJoint = inputSource.hand.get("index-finger-tip");

for (const [joint, jointSpace] of inputSource.hand) {
  console.log(joint);
  console.log(jointSpace);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRHand)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRHand)

## See also

- [XRInputSource.hand](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/hand)
