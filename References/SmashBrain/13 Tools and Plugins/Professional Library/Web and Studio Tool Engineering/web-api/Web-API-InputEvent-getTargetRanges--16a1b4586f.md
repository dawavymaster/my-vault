---
title: 'MDN — InputEvent: getTargetRanges() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/getTargetRanges
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 884e5bcfbe5d0baeb1cae5f21e909a80a84def03e246f27e34d171a51680d15b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — InputEvent: getTargetRanges() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: beforeinput event](Web-API-Element-beforeinput_event--12027d4ebf.md) · [InputEvent](Web-API-InputEvent--bf02e803f9.md) · [StaticRange](Web-API-StaticRange--bf584c6670.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/getTargetRanges) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/inputevent/gettargetranges/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/inputevent/gettargetranges/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.InputEvent.getTargetRanges`

## Reference text

The **`getTargetRanges()`** method of the [InputEvent](Web-API-InputEvent--bf02e803f9.md) interface returns an array of [StaticRange](Web-API-StaticRange--bf584c6670.md) objects that will be affected by a change to the DOM if the input event is not canceled.

This allows web apps to override text edit behavior before the browser modifies the DOM tree, and provides more control over input events to improve performance.

Depending on the value of `inputType` and the current editing host, the expected return value of this method varies:

<table>
  <thead>
    <tr>
      <th>inputType</th>
      <th>Editing host</th>
      <th>Response of <code>getTargetRanges()</code></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>"historyUndo"</code> or <code>"historyRedo"</code></td>
      <td>Any</td>
      <td>empty Array</td>
    </tr>
    <tr>
      <td>All remaining</td>
      <td><code>contenteditable</code></td>
      <td>
        an Array of
        [StaticRange](Web-API-StaticRange--bf584c6670.md)
        objects associated with event
      </td>
    </tr>
    <tr>
      <td>All remaining</td>
      <td>
        <a href="../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md"><code>input</code></a>
        or <a href="../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md"><code>textarea</code></a>
      </td>
      <td>
        an empty Array
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```js-nolint
getTargetRanges()
```

### Parameters

None.

### Return value

An array of [StaticRange](Web-API-StaticRange--bf584c6670.md) objects.

## Examples

### Feature Detection

The following function returns true if `beforeinput`, and thus
`getTargetRanges`, is supported.

```js
function isBeforeInputEventAvailable() {
  return (
    window.InputEvent &&
    typeof InputEvent.prototype.getTargetRanges === "function"
  );
}
```

### Basic usage

The following example selects a `contenteditable` element and utilizes the
[`beforeinput`](Web-API-Element-beforeinput_event--12027d4ebf.md)
event to log the result of `getTargetRanges()`.

```js
const editableElem = document.querySelector('[contenteditable="true"]');

editableElem.addEventListener("beforeinput", (e) => {
  const targetRanges = e.getTargetRanges();
  console.log(targetRanges);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/getTargetRanges)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/getTargetRanges)
