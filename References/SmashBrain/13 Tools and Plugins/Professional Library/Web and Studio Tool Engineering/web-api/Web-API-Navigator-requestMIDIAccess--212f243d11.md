---
title: 'MDN — Navigator: requestMIDIAccess() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMIDIAccess
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e0a959cc4eb159c3660c5d9170bc6e6dddffd0ba742a56515d442ef6fe63a174
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 442
---

# MDN — Navigator: requestMIDIAccess() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Web MIDI API](Web-API-Web_MIDI_API--008dc6a828.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMIDIAccess) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/requestmidiaccess/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/requestmidiaccess/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.requestMIDIAccess`

## Reference text

*[secure context required]*

The **`requestMIDIAccess()`** method of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) representing a request for access to MIDI devices on a user's system.
This method is part of the [Web MIDI API](Web-API-Web_MIDI_API--008dc6a828.md), which provides a means for accessing, enumerating, and manipulating MIDI devices.

This method may prompt the user for access to MIDI devices available to their system, or it may use a previously established preference to grant or deny access.
If permission is granted then the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) resolves and a [`MIDIAccess`](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess) object is returned.

## Syntax

```js-nolint
requestMIDIAccess()
requestMIDIAccess(MIDIOptions)
```

### Parameters

- `MIDIOptions` *[optional]*
  - : An [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) representing options to pass into the method. These options are:
    - `sysex`
      - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) value that, if set to `true`, allows the ability to send and receive system exclusive (sysex) messages. The default value is `false`.
    - `software`
      - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) value that, if set to `true`, allows the system to utilize any installed software synthesizers. The default value is `false`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [`MIDIAccess`](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess) object.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the document or page is closed due to user navigation.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the underlying system raises any errors.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the feature or options are not supported by the system.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the user or system denies the application from creating a [MIDIAccess](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess) object with the requested options, or if the document is not allowed to use the feature (for example, because of a [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), or because the user previously denied a permission request).

## Security requirements

Access to the API is subject to the following constraints:

- The method must be called in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
- Access may be gated by the [`midi`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/midi) HTTP [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- The user must explicitly grant permission to use the API though a user-agent specific mechanism, or have previously granted permission.
  Note that if access is denied by a permission policy it cannot be granted by a user permission.

The permission status can be queried using the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) method [`navigator.permissions.query()`](Web-API-Permissions-query--fa5bf04421.md), passing a permission descriptor with the `midi` permission and (optional) `sysex` property:

```js
navigator.permissions.query({ name: "midi", sysex: true }).then((result) => {
  if (result.state === "granted") {
    // Access granted.
  } else if (result.state === "prompt") {
    // Using API will prompt for permission
  }
  // Permission was denied by user prompt or permission policy
});
```

## Examples

### Request MIDI access

In the following example, the `Navigator.requestMIDIAccess()` method returns the [MIDIAccess](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess) object, which gives access to information about the input and output MIDI ports.

```js
navigator.requestMIDIAccess().then((access) => {
  // Get lists of available MIDI controllers
  const inputs = access.inputs.values();
  const outputs = access.outputs.values();
  // …
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMIDIAccess)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMIDIAccess)

## See also

- [Web MIDI API](Web-API-Web_MIDI_API--008dc6a828.md)
- [Introduction to Web MIDI](https://code.tutsplus.com/introduction-to-web-midi--cms-25220t)
