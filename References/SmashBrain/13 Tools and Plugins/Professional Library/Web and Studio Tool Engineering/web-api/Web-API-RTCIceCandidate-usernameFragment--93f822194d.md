---
title: 'MDN — RTCIceCandidate: usernameFragment property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/usernameFragment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18b6af623599d01b8ef08f6e729e82887da6c903652b2c0642f48e3cf5c75b36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 551
---

# MDN — RTCIceCandidate: usernameFragment property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/usernameFragment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/usernamefragment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/usernamefragment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.usernameFragment`

## Reference text

The read-only **`usernameFragment`** property on the [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) interface is a string indicating the
username fragment ("ufrag") that uniquely identifies a single ICE interaction session.

This value is specified using the `usernameFragment` property in the `candidateInfo` options object that is passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
If you call the constructor with an m-line string instead of the options object, the value of `usernameFragment` is extracted from the specified candidate m-line string.

Note that 24 bits of the username fragment are required to be randomized by the browser. See [Randomization](#randomization) below for details.

## Value

A string containing the username fragment (usually referred to in
shorthand as "ufrag" or "ice-ufrag") that, along with the ICE password ("ice-pwd"),
uniquely identifies a single ongoing ICE interaction, including for any communication
with the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) server. The string may be up to 256 characters long, and
has no default value.

### Randomization

At least 24 bits of the text in the `ufrag` are required to be randomly
selected by the ICE layer at the beginning of the ICE session. The specifics for which
bits are random and what the remainder of the `ufrag` text are left up to the
browser implementation to decide. For example, a browser might choose to always use a
24-character `ufrag` in which bit 4 of each character is randomly selected
between 0 and 1. Another example: it might take a user-defined string and append three
8-bit random bytes to the end. Or perhaps every character is entirely random.

## Usage notes

ICE uses the `usernameFragment` and password to ensure message integrity.
This avoids crosstalk among multiple ongoing ICE sessions, but, more importantly, helps
secure ICE transactions (and all of WebRTC by extension) against attacks that might try
to inject themselves into an ICE exchange.

> [!NOTE]
> There is no API to obtain the ICE password, for what should be fairly obvious security reasons.

The `usernameFragment` and password both change every time an [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md) occurs.

## Examples

Although the WebRTC infrastructure will filter out obsolete candidates for you after an
ICE restart, you can do it yourself if you're trying to absolutely minimize the number
of messages going back and forth.

To do so, you can compare the value of `usernameFragment` to the current
`usernameFragment` being used for the connection after receiving the
candidate from the signaling server and before calling
[addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) to add it to the
set of possible candidates.

When the web app receives a message from the signaling server that includes a candidate
to be added to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), you can (and generally
_should_) call `addIceCandidate()`. There's not typically a need to
manually worry about filtering the candidates.

However, let's imagine that we do need to minimize traffic. The function below,
`ssNewCandidate()`, is called when a message, `signalMsg`, arrives
from the signaling server that contains an ICE candidate to be added to the
`RTCPeerConnection`. To avoid including candidates obsoleted by an ICE
restart, we can use code like this:

```js
const ssNewCandidate = (signalMsg) => {
  const candidate = new RTCIceCandidate(signalMsg.candidate);
  const receivers = pc.getReceivers();

  for (const receiver of receivers) {
    const parameters = receiver.transport.iceTransport.getRemoteParameters();

    if (parameters.usernameFragment === candidate.usernameFragment) {
      return;
    }
  }

  pc.addIceCandidate(candidate).catch(window.reportError);
};
```

This walks through the list of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) objects being used to
receive ICE data, and looks to see if the `usernameFragment` indicated in the
candidate matches any of them. If it does, `ssNewCandidate()` aborts.
Otherwise, after checking every receiver, it adds the new candidate to the connection.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/usernameFragment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/usernameFragment)
