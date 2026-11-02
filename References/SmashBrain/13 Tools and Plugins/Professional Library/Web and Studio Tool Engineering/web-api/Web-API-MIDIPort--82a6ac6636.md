---
title: MDN — MIDIPort
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af7f823d77b242ed788ff86b969e78cecc6fb2fc4167c474400caec343ddc980
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 312
---

# MDN — MIDIPort

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/midiport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/midiport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MIDIPort`

## Reference text

*[secure context required]*

The **`MIDIPort`** interface of the [Web MIDI API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20MIDI%20API) represents a MIDI input or output port.

A `MIDIPort` instance is created when a new MIDI device is connected. Therefore it has no constructor.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort)

## Instance properties

- [MIDIPort.id](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/id) *[read-only]*
  - : Returns a string containing the unique ID of the port.
- [MIDIPort.manufacturer](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/manufacturer) *[read-only]*
  - : Returns a string containing the manufacturer of the port.
- [MIDIPort.name](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/name) *[read-only]*
  - : Returns a string containing the system name of the port.
- [MIDIPort.type](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/type) *[read-only]*
  - : Returns a string containing the type of the port, one of:
    - `"input"`
      - : The `MIDIPort` is an input port.
    - `"output"`
      - : The `MIDIPort` is an output port.

- [MIDIPort.version](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/version) *[read-only]*
  - : Returns a string containing the version of the port.
- [MIDIPort.state](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/state) *[read-only]*
  - : Returns a string containing the state of the port, one of:
    - `"disconnected"`
      - : The device that this `MIDIPort` represents is disconnected from the system.
    - `"connected"`
      - : The device that this `MIDIPort` represents is currently connected.

- [MIDIPort.connection](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/connection) *[read-only]*
  - : Returns a string containing the connection state of the port, one of:
    - `"open"`
      - : The device that this `MIDIPort` represents has been opened and is available.
    - `"closed"`
      - : The device that this `MIDIPort` represents has not been opened, or has been closed.
    - `"pending"`
      - : The device that this `MIDIPort` represents has been opened but has subsequently disconnected.

## Instance methods

_This interface also inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [MIDIPort.open()](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/open)
  - : Makes the MIDI device connected to this `MIDIPort` explicitly available, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once access to the port has been successful.
- [MIDIPort.close()](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/close)
  - : Makes the MIDI device connected to this `MIDIPort` unavailable, changing the [state](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/state) from `"open"` to `"closed"`. This returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the port has been closed.

## Events

- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort/statechange_event)
  - : Called when an existing port changes its state or connection.

## Examples

### List ports and their information

The following example lists input and output ports, and displays information about them using properties of `MIDIPort`.

```js
function listInputsAndOutputs(midiAccess) {
  for (const entry of midiAccess.inputs) {
    const input = entry[1];
    console.log(
      `Input port [type:'${input.type}'] id:'${input.id}' manufacturer: '${input.manufacturer}' name: '${input.name}' version: '${input.version}'`,
    );
  }

  for (const entry of midiAccess.outputs) {
    const output = entry[1];
    console.log(
      `Output port [type:'${output.type}'] id: '${output.id}' manufacturer: '${output.manufacturer}' name: '${output.name}' version: '${output.version}'`,
    );
  }
}
```

### Add available ports to a select list

The following example takes the list of input ports and adds them to a select list, in order that a user can choose the device they want to use.

```js
inputs.forEach((port, key) => {
  const opt = document.createElement("option");
  opt.text = port.name;
  document.getElementById("port-selector").add(opt);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MIDIPort)
