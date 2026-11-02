---
title: MDN — WebRTC API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe70192802cf98557ee07783daa78d4f9fa637f23a3dd4b7a0616e62df3b0f95
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2180
---

# MDN — WebRTC API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webrtc_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webrtc_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `['https://w3c.github.io/webrtc-pc/', 'https://w3c.github.io/mediacapture-main/', 'https://w3c.github.io/mediacapture-fromelement/']`

## Reference text

[MDN DefaultAPISidebar — WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API)

**WebRTC** (Web Real-Time Communication) is a technology that enables Web applications and sites to capture and optionally stream audio and/or video media, as well as to exchange arbitrary data between browsers without requiring an intermediary. The set of standards that comprise WebRTC makes it possible to share data and perform teleconferencing peer-to-peer, without requiring that the user install plug-ins or any other third-party software.

WebRTC consists of several interrelated APIs and protocols which work together to achieve this. The documentation you'll find here will help you understand the fundamentals of WebRTC, how to set up and use both data and media connections, and more.

## WebRTC concepts and usage

WebRTC serves multiple purposes; together with the [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md), they provide powerful multimedia capabilities to the Web, including support for audio and video conferencing, file exchange, screen sharing, identity management, and interfacing with legacy telephone systems including support for sending [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) (touch-tone dialing) signals. Connections between peers can be made without requiring any special drivers or plug-ins, and can often be made without any intermediary servers.

Connections between two peers are represented by the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface. Once a connection has been established and opened using `RTCPeerConnection`, media streams ([MediaStream](Web-API-MediaStream--61019d13ad.md)s) and/or data channels ([RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)s) can be added to the connection.

Media streams can consist of any number of tracks of media information; tracks, which are represented by objects based on the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface, may contain one of a number of types of media data, including audio, video, and text (such as subtitles or even chapter names). Most streams consist of at least one audio track and likely also a video track, and can be used to send and receive both live media or stored media information (such as a streamed movie).

You can also use the connection between two peers to exchange arbitrary binary data using the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) interface. This can be used for back-channel information, metadata exchange, game status packets, file transfers, or even as a primary channel for data transfer.

### Interoperability

WebRTC is in general well supported in modern browsers, but some incompatibilities remain. The [adapter.js](https://github.com/webrtcHacks/adapter) library is a shim to insulate apps from these incompatibilities.

## WebRTC reference

Because WebRTC provides interfaces that work together to accomplish a variety of tasks, we have divided up the reference by category. Please see the sidebar for an alphabetical list.

### Connection setup and management

These interfaces, dictionaries, and types are used to set up, open, and manage WebRTC connections. Included are interfaces representing peer media connections, data channels, and interfaces used when exchanging information on the capabilities of each peer in order to select the best possible configuration for a two-way media connection.

#### Interfaces

- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
  - : Represents a WebRTC connection between the local computer and a remote peer. It is used to handle efficient streaming of data between the two peers.
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
  - : Represents a bi-directional data channel between two peers of a connection.
- [RTCDataChannelEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent)
  - : Represents events that occur while attaching a [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) to a [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md). The only event sent with this interface is [datachannel](Web-API-RTCPeerConnection-datachannel_event--19e11b55b9.md).
- [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md)
  - : Represents the parameters of a session. Each `RTCSessionDescription` consists of a description [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/type) indicating which part of the offer/answer negotiation process it describes and of the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) descriptor of the session.
- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
  - : Provides information detailing statistics for a connection or for an individual track on the connection; the report can be obtained by calling [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md).
- [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)
  - : Represents a candidate Interactive Connectivity Establishment ([ICE](../glossary/Glossary-ICE--30f30bdbea.md)) configuration for establishing an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
- [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md)
  - : Represents information about an [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transport.
- [RTCPeerConnectionIceEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceEvent)
  - : Represents events that occur in relation to ICE candidates with the target, usually an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md). Only one event is of this type: [icecandidate](Web-API-RTCPeerConnection-icecandidate_event--330cc29600.md).
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
  - : Manages the encoding and transmission of data for a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
- [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)
  - : Manages the reception and decoding of data for a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
- [RTCTrackEvent](Web-API-RTCTrackEvent--9ba1356c12.md)
  - : The interface used to represent a [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event, which indicates that an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) object was added to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object, indicating that a new incoming [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) was created and added to the `RTCPeerConnection`.
- [RTCSctpTransport](Web-API-RTCSctpTransport--9948648ca7.md)
  - : Provides information which describes a Stream Control Transmission Protocol (**[SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP)**) transport and also provides a way to access the underlying Datagram Transport Layer Security (**[DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS)**) transport over which SCTP packets for all of an [`RTCPeerConnection`](Web-API-RTCPeerConnection--b0bba0765f.md)'s data channels are sent and received.

#### Events

- [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md)
  - : The amount of data currently buffered by the data channel—as indicated by its [bufferedAmount](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md) property—has decreased to be at or below the channel's minimum buffered data size, as specified by [bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md).
- [close](Web-API-RTCDataChannel-close_event--15691a96ab.md)
  - : The data channel has completed the closing process and is now in the `closed` state. Its underlying data transport is completely closed at this point. You can be notified _before_ closing completes by watching for the `closing` event instead.
- [closing](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/closing_event)
  - : The `RTCDataChannel` has transitioned to the `closing` state, indicating that it will be closed soon. You can detect the completion of the closing process by watching for the `close` event.
- [connectionstatechange](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md)
  - : The connection's state, which can be accessed in [connectionState](Web-API-RTCPeerConnection-connectionState--538346f75f.md), has changed.
- [datachannel](Web-API-RTCPeerConnection-datachannel_event--19e11b55b9.md)
  - : A new [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) is available following the remote peer opening a new data channel. This event's type is [RTCDataChannelEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent).
- [error](Web-API-RTCDataChannel-error_event--a2139e54a0.md)
  - : An [RTCErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCErrorEvent) indicating that an error occurred on the data channel.
- [error](Web-API-RTCDtlsTransport-error_event--98dd052273.md)
  - : An [RTCErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCErrorEvent) indicating that an error occurred on the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md). This error will be either `dtls-failure` or `fingerprint-failure`.
- [gatheringstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringstatechange_event)
  - : The [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md)'s gathering state has changed.
- [icecandidate](Web-API-RTCPeerConnection-icecandidate_event--330cc29600.md)
  - : An [RTCPeerConnectionIceEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceEvent) which is sent whenever the local device has identified a new ICE candidate which needs to be added to the local peer by calling [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md).
- [icecandidateerror](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md)
  - : An [RTCPeerConnectionIceErrorEvent](Web-API-RTCPeerConnectionIceErrorEvent--121eb25b2e.md) indicating that an error has occurred while gathering ICE candidates.
- [iceconnectionstatechange](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md)
  - : Sent to an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when its ICE connection's state—found in the [iceConnectionState](Web-API-RTCPeerConnection-iceConnectionState--3e63e0e8c0.md) property—changes.
- [icegatheringstatechange](Web-API-RTCPeerConnection-icegatheringstatechange_event--bc39ecde7f.md)
  - : Sent to an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when its ICE gathering state—found in the [iceGatheringState](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) property—changes.
- [message](Web-API-RTCDataChannel-message_event--c49fe13d38.md)
  - : A message has been received on the data channel. The event is of type [MessageEvent](Web-API-MessageEvent--5a85075934.md).
- [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md)
  - : Informs the `RTCPeerConnection` that it needs to perform session negotiation by calling [createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) followed by [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md).
- [open](Web-API-RTCDataChannel-open_event--1a8744f78c.md)
  - : The underlying data transport for the `RTCDataChannel` has been successfully opened or re-opened.
- [selectedcandidatepairchange](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md)
  - : The currently-selected pair of ICE candidates has changed for the `RTCIceTransport` on which the event is fired.
- [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event)
  - : The `track` event, of type [RTCTrackEvent](Web-API-RTCTrackEvent--9ba1356c12.md) is sent to an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when a new track is added to the connection following the successful negotiation of the media's streaming.
- [signalingstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingstatechange_event)
  - : Sent to the peer connection when its [signalingState](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) has changed. This happens as a result of a call to either [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) or [setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md).
- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/statechange_event)
  - : The state of the `RTCDtlsTransport` has changed.
- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/statechange_event)
  - : The state of the `RTCIceTransport` has changed.
- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/statechange_event)
  - : The state of the `RTCSctpTransport` has changed.
- [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md)
  - : An encoded video or audio frame is ready to process using a transform stream in a worker.

#### Types

- [RTCSctpTransport.state](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/state)
  - : Indicates the state of an [RTCSctpTransport](Web-API-RTCSctpTransport--9948648ca7.md) instance.

### Identity and security

These APIs are used to manage user identity and security, in order to authenticate the user for a connection.

- [RTCIdentityProvider](https://developer.mozilla.org/en-US/docs/Web/API/RTCIdentityProvider)
  - : Enables a user agent is able to request that an identity assertion be generated or validated.
- [RTCIdentityAssertion](https://developer.mozilla.org/en-US/docs/Web/API/RTCIdentityAssertion)
  - : Represents the identity of the remote peer of the current connection. If no peer has yet been set and verified this interface returns `null`. Once set it can't be changed.
- [RTCIdentityProviderRegistrar](https://developer.mozilla.org/en-US/docs/Web/API/RTCIdentityProviderRegistrar)
  - : Registers an identity provider (idP).
- [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate)
  - : Represents a certificate that an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) uses to authenticate.

### Telephony

These interfaces and events are related to interactivity with Public-Switched Telephone Networks (PSTNs). They're primarily used to send tone dialing sounds—or packets representing those tones—across the network to the remote peer.

#### Interfaces

- [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md)
  - : Manages the encoding and transmission of Dual-Tone Multi-Frequency ([DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF)) signaling for an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
- [RTCDTMFToneChangeEvent](Web-API-RTCDTMFToneChangeEvent--7bd8cc9785.md)
  - : Used by the [tonechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event to indicate that a DTMF tone has either begun or ended. This event does not bubble (except where otherwise stated) and is not cancelable (except where otherwise stated).

#### Events

- [tonechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event)
  - : Either a new [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) tone has begun to play over the connection, or the last tone in the `RTCDTMFSender`'s [toneBuffer](Web-API-RTCDTMFSender-toneBuffer--4c858b9d0e.md) has been sent and the buffer is now empty. The event's type is [RTCDTMFToneChangeEvent](Web-API-RTCDTMFToneChangeEvent--7bd8cc9785.md).

### Encoded Transforms

These interfaces and events are used to process incoming and outgoing encoded video and audio frames using a transform stream running in a worker.

#### Interfaces

- [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md)
  - : An interface for inserting transform stream(s) running in a worker into the RTC pipeline.
- [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)
  - : The worker-side counterpart of an `RTCRtpScriptTransform` that passes options from the main thread, along with a readable stream and writeable stream that can be used to pipe encoded frames through a [TransformStream](Web-API-TransformStream--11290d7e0d.md).
- [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md)
  - : Represents an encoded video frame to be transformed in the RTC pipeline.
- [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md)
  - : Represents an encoded audio frame to be transformed in the RTC pipeline.

#### Properties

- [RTCRtpReceiver.transform](Web-API-RTCRtpReceiver-transform--71668ef32d.md)
  - : A property used to insert a transform stream into the receiver pipeline for incoming encoded video and audio frames.
- [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md)
  - : A property used to insert a transform stream into the sender pipeline for outgoing encoded video and audio frames.

#### Events

- [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md)
  - : An RTC transform is ready to run in the worker, or an encoded video or audio frame is ready to process.

## Guides

- [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)
  - : The Real-time Transport Protocol (RTP), defined in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html), is an IETF standard protocol to enable real-time connectivity for exchanging data that needs real-time priority. This article provides an overview of what RTP is and how it functions in the context of WebRTC.
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
  - : This article introduces the protocols on top of which the WebRTC API is built.
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
  - : A guide to how WebRTC connections work and how the various protocols and interfaces can be used together to build powerful communication apps.
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
  - : WebRTC lets you build peer-to-peer communication of arbitrary data, audio, or video—or any combination thereof—into a browser application. In this article, we'll look at the lifetime of a WebRTC session, from establishing the connection all the way through closing the connection when it's no longer needed.
- [Establishing a connection: The perfect negotiation pattern](Web-API-WebRTC_API-Perfect_negotiation--e69e6f9308.md)
  - : **Perfect negotiation** is a design pattern which is recommended for your signaling process to follow, which provides transparency in negotiation while allowing both sides to be either the offerer or the answerer, without significant coding needed to differentiate the two.
- [Signaling and two-way video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
  - : A tutorial and example which turns a WebSocket-based chat system created for a previous example and adds support for opening video calls among participants. The chat server's WebSocket connection is used for WebRTC signaling.
- [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md)
  - : A guide to the codecs which WebRTC requires browsers to support as well as the optional ones supported by various popular browsers. Included is a guide to help you choose the best codecs for your needs.
- [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)
  - : This guide covers how you can use a peer connection and an associated [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) to exchange arbitrary data between two peers.
- [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)
  - : WebRTC's support for interacting with gateways that link to old-school telephone systems includes support for sending DTMF tones using the [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) interface. This guide shows how to do so.
- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
  - : This guide shows how a web application can modify incoming and outgoing WebRTC encoded video and audio frames, using a [TransformStream](Web-API-TransformStream--11290d7e0d.md) running into a worker.

## Tutorials

- [Improving compatibility using WebRTC adapter.js](#interoperability)
  - : The WebRTC organization [provides on GitHub the WebRTC adapter](https://github.com/webrtc/adapter/) to work around compatibility issues in different browsers' WebRTC implementations. The adapter is a JavaScript shim which lets your code to be written to the specification so that it will "just work" in all browsers with WebRTC support.
- [A simple RTCDataChannel sample](Web-API-WebRTC_API-Simple_RTCDataChannel_sample--76cf895c2b.md)
  - : The [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) interface is a feature which lets you open a channel between two peers over which you may send and receive arbitrary data. The API is intentionally similar to the [WebSocket API](Web-API-WebSockets_API--04504fba31.md), so that the same programming model can be used for each.
- [Building an internet connected phone with Peer.js](Web-API-WebRTC_API-Build_a_phone_with_peerjs--dfbdfa52fd.md)
  - : This tutorial is a step-by-step guide on how to build a phone using Peer.js

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API)

### WebRTC-proper protocols

- [Application Layer Protocol Negotiation for Web Real-Time Communications](https://datatracker.ietf.org/doc/rfc8833/)
- [WebRTC Audio Codec and Processing Requirements](https://datatracker.ietf.org/doc/rfc7874/)
- [RTCWeb Data Channels](https://datatracker.ietf.org/doc/rfc8831/)
- [RTCWeb Data Channel Protocol](https://datatracker.ietf.org/doc/rfc8832/)
- [Web Real-Time Communication (WebRTC): Media Transport and Use of RTP](https://datatracker.ietf.org/doc/rfc8834/)
- [WebRTC Security Architecture](https://datatracker.ietf.org/doc/rfc8827/)
- [Transports for RTCWEB](https://datatracker.ietf.org/doc/rfc8835/)

### Related supporting protocols

- [Interactive Connectivity Establishment (ICE): A Protocol for Network Address Translator (NAT) Traversal for Offer/Answer Protocol](https://datatracker.ietf.org/doc/html/rfc5245)
- [Session Traversal Utilities for NAT (STUN)](https://datatracker.ietf.org/doc/html/rfc5389)
- [URI Scheme for the Session Traversal Utilities for NAT (STUN) Protocol](https://datatracker.ietf.org/doc/html/rfc7064)
- [Traversal Using Relays around NAT (TURN) Uniform Resource Identifiers](https://datatracker.ietf.org/doc/html/rfc7065)
- [An Offer/Answer Model with Session Description Protocol (SDP)](https://datatracker.ietf.org/doc/html/rfc3264)
- [Session Traversal Utilities for NAT (STUN) Extension for Third Party Authorization](https://datatracker.ietf.org/doc/rfc7635/)

## See also

- [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md)
- [MediaStreamEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamEvent)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
- [MessageEvent](Web-API-MessageEvent--5a85075934.md)
- [MediaStream](Web-API-MediaStream--61019d13ad.md)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- [Firefox multistream and renegotiation for Jitsi Videobridge](https://hacks.mozilla.org/2015/06/firefox-multistream-and-renegotiation-for-jitsi-videobridge/)
- [Peering Through the WebRTC Fog with SocketPeer](https://hacks.mozilla.org/2015/04/peering-through-the-webrtc-fog-with-socketpeer/)
- [Inside the Party Bus: Building a Web App with Multiple Live Video Streams + Interactive Graphics](https://hacks.mozilla.org/2014/04/inside-the-party-bus-building-a-web-app-with-multiple-live-video-streams-interactive-graphics/)
- [WebRTC samples](https://webrtc.github.io/samples/)
