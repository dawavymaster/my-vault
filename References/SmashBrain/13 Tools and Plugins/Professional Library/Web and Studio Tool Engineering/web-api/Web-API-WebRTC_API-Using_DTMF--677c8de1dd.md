---
title: MDN — Using DTMF with WebRTC
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_DTMF
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5c3455683066f173e51b5b861c7c4b98a0c41274695dd4e80e609e68e056a55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1666
---

# MDN — Using DTMF with WebRTC

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStreamTrack: stop() method](Web-API-MediaStreamTrack-stop--160999bce3.md) · [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) · [RTCDTMFSender: insertDTMF() method](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) · [RTCDTMFSender: toneBuffer property](Web-API-RTCDTMFSender-toneBuffer--4c858b9d0e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_DTMF) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webrtc_api/using_dtmf/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webrtc_api/using_dtmf/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_DTMF)

In order to more fully support audio/video conferencing, [WebRTC](Web-API-WebRTC_API--69874c4967.md) supports sending [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) to the remote peer on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md). This article offers a brief high-level overview of how DTMF works over WebRTC, then provides a guide for everyday developers about how to send DTMF over an `RTCPeerConnection`. The DTMF system is often referred to as "touch tone," after an old trade name for the system.

WebRTC doesn't send DTMF codes as audio data. Instead, they're sent out-of-band, as RTP payloads. Note, however, that although it's possible to _send_ DTMF using WebRTC, there is currently no way to detect or receive _incoming_ DTMF. WebRTC currently ignores these payloads; this is because WebRTC's DTMF support is primarily intended for use with legacy telephone services that rely on DTMF tones to perform tasks such as:

- Teleconferencing systems
- Menu systems
- Voicemail systems
- Entry of credit card or other payment information
- Passcode entry

> [!NOTE]
> While the DTMF is not sent to the remote peer as audio, browsers may choose to play the corresponding tone to the local user as part of their user experience, since users are typically used to hearing their phone play the tones audibly.

## Sending DTMF on an RTCPeerConnection

A given [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) can have multiple media tracks sent or received on it. When you wish to transmit DTMF signals, you first need to decide which track to send them on, since DTMF is sent as a series of out-of-band payloads on the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) responsible for transmitting that track's data to the other peer.

[RTCPeerConnection.addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) returns the `RTCRtpSender` for the track you add, so you usually have the sender you need already. You can also find it later with [RTCPeerConnection.getSenders()](Web-API-RTCPeerConnection-getSenders--4ea4448812.md).

Read the sender's [dtmf](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md) property to get the [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) for that track. Only audio senders have one; video senders return `null`.

Call [RTCDTMFSender.insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) to enqueue tones. The `RTCRtpSender` sends them to the other peer as packets alongside the track's audio data. Since the tones ride along with the audio, the connection must be connected and sending, and the two peers must have negotiated the `audio/telephone-event` codec. Until then, [canInsertDTMF](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/canInsertDTMF) is `false` and `insertDTMF()` throws an `InvalidStateError`. Waiting for the connection state to become `connected` is usually enough.

Each time a tone starts playing out, the `RTCDTMFSender` receives a [`tonechange`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event whose [tone](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent/tone) property names that tone. This is an opportunity to update interface elements, for example. When the tone buffer is empty, indicating that all the tones have been sent, a `tonechange` event with its `tone` property set to `""` (an empty string) is delivered.

> [!NOTE]
> Older code might be using the deprecated, non-standard [RTCPeerConnection.createDTMFSender()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDTMFSender) method instead. Firefox and Safari never implemented it, and Chrome is removing it. Use [RTCRtpSender.dtmf](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md) in new code.

If you'd like to know more about how this works, read [RFC RTP: A Transport Protocol for Real-Time Applications](https://www.rfc-editor.org/rfc/rfcRTP: A Transport Protocol for Real-Time Applications.html) and [RFC RTP Payload for DTMF Digits, Telephony Tones, and Telephony Signals](https://www.rfc-editor.org/rfc/rfcRTP Payload for DTMF Digits, Telephony Tones, and Telephony Signals.html). The details of how DTMF payloads are handled on RTP are beyond the scope of this article. Instead, we'll focus on how to use DTMF within the context of an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) by studying how an example works.

## Simple example

This simple example constructs two [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)s, establishes a connection between them, then waits for the user to click a "Dial" button. When the button is clicked, a DTMF string is sent over the connection using [RTCDTMFSender.insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md). Once the tones finish transmitting, the connection is closed.

> [!NOTE]
> This example is obviously somewhat contrived, since normally the two `RTCPeerConnection` objects would exist on different devices, and signaling would be done over the network instead of it all being linked up inline as it is here.

### HTML

The HTML for this example is very basic; there are only three elements of importance:

- An [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element to play the audio received by the `RTCPeerConnection` being "called."
- A [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element to trigger creating and connecting the two `RTCPeerConnection` objects, then sending the DTMF tones.
- A [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) to receive and display log text to show status information.

```html
<p>
  This example demonstrates the use of DTMF in WebRTC. Note that this example is
  "cheating" by generating both peers in one code stream, rather than having
  each be a truly separate entity.
</p>

<audio id="audio" autoplay controls></audio><br />
<button name="dial" id="dial">Dial</button>

<div class="log"></div>
```

### JavaScript

Let's take a look at the JavaScript code next. Keep in mind that the process of establishing the connection is somewhat contrived here; you normally don't build both ends of the connection in the same document.

#### Global variables

First, we establish global variables.

```js
const dialString = "12024561111";

const dialButton = document.querySelector("#dial");
const logElement = document.querySelector(".log");
const audioElement = document.querySelector("#audio");

let callerPC;
let receiverPC;
let dtmfSender;
```

These are, in order:

- `dialString`
  - : The DTMF string the caller will send when the "Dial" button is clicked.
- `dialButton`, `logElement`, and `audioElement`
  - : The elements from the HTML section: the button that starts the call, the box we log status messages to, and the `<audio>` element that plays the audio the receiver gets.
- `callerPC` and `receiverPC`
  - : The [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) objects representing the caller and the receiver, respectively. These get created when the call starts up, in our `connectAndDial()` function, as shown in [Starting the connection process](#starting_the_connection_process).
- `dtmfSender`
  - : The [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) we send the tones on. We get it from the caller's audio sender in `connectAndDial()`.

#### Initialization

We add an event listener to the dial button so that clicking it calls the `connectAndDial()` function to begin the connection process.

```js
dialButton.addEventListener("click", connectAndDial);
```

#### Starting the connection process

When the dial button is clicked, `connectAndDial()` is called. This starts building the WebRTC connection in preparation for sending the DTMF codes.

```js
async function connectAndDial() {
  callerPC = new RTCPeerConnection();
  receiverPC = new RTCPeerConnection();

  callerPC.addEventListener("negotiationneeded", negotiate);
  callerPC.addEventListener("connectionstatechange", dialWhenConnected);

  callerPC.addEventListener("icecandidate", (event) => {
    addCandidate(receiverPC, event.candidate);
  });
  receiverPC.addEventListener("icecandidate", (event) => {
    addCandidate(callerPC, event.candidate);
  });

  receiverPC.addEventListener("track", (event) => {
    audioElement.srcObject = event.streams[0];
  });

  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    log("Got access to the microphone.");

    const [track] = stream.getAudioTracks();
    const sender = callerPC.addTrack(track, stream);

    // The track is an audio track, so the sender has a DTMF sender
    dtmfSender = sender.dtmf;
    dtmfSender.addEventListener("tonechange", handleToneChange);
  } catch (err) {
    log(`Error getting the microphone: ${err}`);
  }
}
```

First we create both `RTCPeerConnection` objects: `callerPC` for the caller and `receiverPC` for the receiver.

Then we add event listeners. The caller's [`negotiationneeded`](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event tells us to negotiate the connection, and its [`connectionstatechange`](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md) event tells us when the connection is up, which is when we dial. Each connection's [`icecandidate`](Web-API-RTCPeerConnection-icecandidate_event--330cc29600.md) event hands us a candidate to pass to the other peer. The receiver's [`track`](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event fires when the incoming audio arrives, and we attach its stream to the `<audio>` element to play it.

Finally we call [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) to get the caller's microphone, and add its audio track to the caller with [addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md). That returns the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) for the track, whose [dtmf](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md) property is the [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) we'll send tones on. We listen for its [`tonechange`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event so we get notified each time a tone plays.

Adding the track also causes the `negotiationneeded` event to fire, which starts negotiation.

#### Negotiating the connection

Because we control both ends of the call, `negotiate()` can play both parts, passing each description straight to the other connection instead of over a signaling channel.

```js
async function negotiate() {
  try {
    log("Negotiating…");
    await callerPC.setLocalDescription();
    await receiverPC.setRemoteDescription(callerPC.localDescription);
    await receiverPC.setLocalDescription();
    await callerPC.setRemoteDescription(receiverPC.localDescription);
  } catch (err) {
    log(`Error during negotiation: ${err}`);
  }
}
```

Calling [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) with no parameters creates the right description for the connection's current state — an offer for the caller, an answer for the receiver — so we don't need `createOffer()` or `createAnswer()`. The steps are:

1. The caller sets its local description, which produces an offer.
2. The receiver takes that offer as its remote description, so it knows how the caller is configured.
3. The receiver sets its own local description, which produces an answer.
4. The caller takes that answer as its remote description, so it knows how the receiver is configured.
5. If anything fails, the `catch` block logs the error.

#### Exchanging ICE candidates

Each time a connection's ICE layer comes up with a candidate, it fires an [`icecandidate`](Web-API-RTCPeerConnection-icecandidate_event--330cc29600.md) event. Normally you'd send the candidate to the other peer over your signaling channel. In this example, both peers are in the same page, so we hand the candidate directly to the other connection with [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md).

```js
async function addCandidate(pc, candidate) {
  try {
    await pc.addIceCandidate(candidate);
  } catch (err) {
    log(`Error adding candidate: ${err}`);
  }
}
```

A `null` candidate means the connection has no more candidates to offer, and acts as an end-of-candidates signal to the peer.

#### Dialing once the connection is open

We send the DTMF string as soon as the connection is established. The caller's [`connectionstatechange`](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md) event fires whenever the [connectionState](Web-API-RTCPeerConnection-connectionState--538346f75f.md) changes, so we watch for the `connected` state.

```js
function dialWhenConnected() {
  log(`Caller's connection state changed to ${callerPC.connectionState}`);

  if (callerPC.connectionState !== "connected") {
    return;
  }
  log(`Sending DTMF: "${dialString}"`);
  dtmfSender.insertDTMF(dialString, 400, 50);
}
```

Our call to [insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) specifies not only the DTMF to send (`dialString`), but also the length of each tone in milliseconds (400 ms) and the amount of time between tones (50 ms).

#### When a tone finishes playing

Each time a DTMF tone plays, a [`tonechange`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event is delivered to the `RTCDTMFSender`. The event listener for `tonechange` events is implemented as the `handleToneChange()` function.

```js
function handleToneChange(event) {
  if (event.tone !== "") {
    log(`Tone played: ${event.tone}`);
    return;
  }
  log("All tones have played. Disconnecting.");

  for (const pc of [callerPC, receiverPC]) {
    for (const sender of pc.getSenders()) {
      sender.track?.stop();
    }
    pc.close();
  }
  audioElement.pause();
  audioElement.srcObject = null;
}
```

The [`tonechange`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event is used both to indicate when an individual tone has played and when all tones have finished playing. The event's [tone](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFToneChangeEvent/tone) property is a string indicating which tone just played. If all tones have finished playing, `tone` is an empty string; when that's the case, [RTCDTMFSender.toneBuffer](Web-API-RTCDTMFSender-toneBuffer--4c858b9d0e.md) is empty.

In this example, we log to the screen which tone just played. In a more advanced application, you might update the user interface, for example, to indicate which tone is currently playing.

On the other hand, if the tone buffer is empty, our example is designed to disconnect the call. For each connection, we call [stop()](Web-API-MediaStreamTrack-stop--160999bce3.md) on each [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)'s track to stop everything we're sending, then close the connection with [close()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/close). Closing a connection also ends the tracks it was receiving.

Then we pause the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element and set its [srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) to `null`, which detaches the audio stream from it.

#### Logging

A simple `log()` function is used throughout the code to append text to a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) box for displaying status and errors to the user.

```js
function log(msg) {
  logElement.innerText += `${msg}\n`;
}
```

### Result

You can try this example here. When you click the "Dial" button, you should see a series of logging messages output; then the dialing will begin. If your browser plays the tones audibly as part of its user experience, you should hear them as they're transmitted.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_DTMF)

Once transmission of the tones is complete, the connection is closed. You can click "Dial" again to reconnect and send the tones.

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md) (a tutorial and example which explains the signaling process in more detail)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
