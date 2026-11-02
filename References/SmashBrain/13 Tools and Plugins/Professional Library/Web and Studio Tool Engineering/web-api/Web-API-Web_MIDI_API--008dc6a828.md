---
title: MDN — Web MIDI API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_MIDI_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 186f63e5bd12c45a5a25d9a6f89629e5281e0e77b8f6d116e5a0dfcf700e4d4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 353
---

# MDN — Web MIDI API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MIDIPort](Web-API-MIDIPort--82a6ac6636.md) · [Navigator: requestMIDIAccess() method](Web-API-Navigator-requestMIDIAccess--212f243d11.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Secure contexts](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_MIDI_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_midi_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_midi_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Navigator.requestMIDIAccess', 'http.headers.Permissions-Policy.midi', 'api.Permissions.permission_midi']`
- spec-urls: `https://webaudio.github.io/web-midi-api/`

## Reference text

[MDN DefaultAPISidebar — Web MIDI API](https://developer.mozilla.org/en-US/docs/Web/API/Web_MIDI_API)*[secure context required]*

The Web MIDI API connects to and interacts with Musical Instrument Digital Interface (MIDI) Devices.

The interfaces deal with the practical aspects of sending and receiving MIDI messages.
Therefore, the API can be used for musical and non-musical uses, with any MIDI device connected to your computer.

## Interfaces

- [MIDIInputMap](https://developer.mozilla.org/en-US/docs/Web/API/MIDIInputMap)
  - : Represents all of the available MIDI input ports.
- [MIDIOutputMap](https://developer.mozilla.org/en-US/docs/Web/API/MIDIOutputMap)
  - : Represents all of the available MIDI output ports.
- [MIDIAccess](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess)
  - : Provides the methods to list input and output devices, and to access an individual device.
- [MIDIPort](Web-API-MIDIPort--82a6ac6636.md)
  - : Represents an individual MIDI port.
- [MIDIInput](https://developer.mozilla.org/en-US/docs/Web/API/MIDIInput)
  - : Provides a method for dealing with MIDI messages from an input port.
- [MIDIOutput](https://developer.mozilla.org/en-US/docs/Web/API/MIDIOutput)
  - : Queues messages to the linked MIDI port. Messages can be sent immediately or after a specified delay.
- [MIDIMessageEvent](https://developer.mozilla.org/en-US/docs/Web/API/MIDIMessageEvent)
  - : The event passed to the `MIDIInput` [midimessage](https://developer.mozilla.org/en-US/docs/Web/API/MIDIInput/midimessage_event) event.
- [MIDIConnectionEvent](https://developer.mozilla.org/en-US/docs/Web/API/MIDIConnectionEvent)
  - : The event passed to the `MIDIAccess` [statechange](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess/statechange_event) and `MIDIPort` [statechange](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/statechange_event) events, when a port becomes available or unavailable.

## Security requirements

Access to the API is requested using the [navigator.requestMIDIAccess()](Web-API-Navigator-requestMIDIAccess--212f243d11.md) method.

- The method must be called in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
- Access may be gated by the [`midi`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/midi) HTTP [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- The user must explicitly grant permission to use the API through a user-agent specific mechanism, or have previously granted permission.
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

### Gaining access to the MIDI port

The [navigator.requestMIDIAccess()](Web-API-Navigator-requestMIDIAccess--212f243d11.md) method returns a promise that resolves to a [MIDIAccess](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess) object, which can then be used to access a MIDI device.
The method must be called in a secure context.

```js
let midi = null; // global MIDIAccess object
function onMIDISuccess(midiAccess) {
  console.log("MIDI ready!");
  midi = midiAccess; // store in the global (in real usage, would probably keep in an object instance)
}

function onMIDIFailure(msg) {
  console.error(`Failed to get MIDI access - ${msg}`);
}

navigator.requestMIDIAccess().then(onMIDISuccess, onMIDIFailure);
```

### Listing inputs and outputs

In this example the list of input and output ports are retrieved and printed to the console.

```js
function listInputsAndOutputs(midiAccess) {
  for (const entry of midiAccess.inputs) {
    const input = entry[1];
    console.log(
      `Input port [type:'${input.type}']` +
        ` id:'${input.id}'` +
        ` manufacturer:'${input.manufacturer}'` +
        ` name:'${input.name}'` +
        ` version:'${input.version}'`,
    );
  }

  for (const entry of midiAccess.outputs) {
    const output = entry[1];
    console.log(
      `Output port [type:'${output.type}'] id:'${output.id}' manufacturer:'${output.manufacturer}' name:'${output.name}' version:'${output.version}'`,
    );
  }
}
```

### Handling MIDI Input

This example prints all MIDI input messages to the console.

```js
function onMIDIMessage(event) {
  let str = `MIDI message received at timestamp ${event.timeStamp}[${event.data.length} bytes]: `;
  for (const character of event.data) {
    str += `0x${character.toString(16)} `;
  }
  console.log(str);
}

function startLoggingMIDIInput(midiAccess) {
  midiAccess.inputs.forEach((entry) => {
    entry.onmidimessage = onMIDIMessage;
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_MIDI_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_MIDI_API)

## See also

- [Introduction to Web MIDI](https://code.tutsplus.com/introduction-to-web-midi--cms-25220t)
- [Making Music in the Browser](https://keithmcmillen.com/blog/making-music-in-the-browser-web-midi-api/)
