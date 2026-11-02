---
title: 'MDN — RTCPeerConnection: RTCPeerConnection() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/RTCPeerConnection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8def7f9e6b5e8282454cf346924e0a223d32ce5a8caacdc51df22402f2ae1aad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1105
---

# MDN — RTCPeerConnection: RTCPeerConnection() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createOffer() method](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) · [RTCPeerConnection: generateCertificate() static method](Web-API-RTCPeerConnection-generateCertificate_static--002bd77b39.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/RTCPeerConnection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/rtcpeerconnection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/rtcpeerconnection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.RTCPeerConnection.RTCPeerConnection`

## Reference text

The **`RTCPeerConnection()`** constructor returns a newly-created [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), which represents a connection between the local device and a remote peer.

## Syntax

```js-nolint
new RTCPeerConnection()
new RTCPeerConnection(configuration)
```

### Parameters

- `configuration` *[optional]*
  - : An object providing options to configure the new connection:
    - `alwaysNegotiateDataChannels` *[optional]*
      - : A boolean value that, if set to `true`, specifies that the application will negotiate data channels in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) offer before creating an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md). This also negotiates the data `m=` section before any audio or video `m=` sections. The data `m=` section is also used as the "offerer-tagged" `m=` section for the BUNDLE. Defaults to `false`.

        The advantage of setting `alwaysNegotiateDataChannels` to `true` is that you don't need to create a data channel before your first [RTCPeerConnection.createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) call, or accept a second renegotiation when [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) is fired.

        > [!NOTE]
        > Once set, the value of `alwaysNegotiateDataChannels` can't be changed after the connection is created. Calling [RTCPeerConnection.setConfiguration()](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md) with a different value will throw an `InvalidModificationError`.
    - `bundlePolicy` *[optional]*
      - : Specifies how to handle negotiation of candidates when the remote peer is not compatible with the [SDP BUNDLE standard](https://datatracker.ietf.org/doc/rfc8843/). If the remote endpoint is BUNDLE-aware, all media tracks and data channels are bundled onto a single transport at the completion of negotiation, regardless of policy used, and any superfluous transports that were created initially are closed at that point.

        In technical terms, a BUNDLE lets all media flow between two peers flow across a single **5-tuple**; that is, from a single IP and port on one peer to a single IP and port on the other peer, using the same transport protocol.

        This must be one of the following string values, if not `balanced` is assumed:
        - `"balanced"`
          - : The ICE agent initially creates one [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) for each type of content added: audio, video, and data channels. If the remote endpoint is not BUNDLE-aware, then each of these DTLS transports handles all the communication for one type of data.
        - `"max-compat"`
          - : The ICE agent initially creates one [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) per media track and a separate one for data channels. If the remote endpoint is not BUNDLE-aware, everything is negotiated on these separate DTLS transports.
        - `"max-bundle"`
          - : The ICE agent initially creates only a single [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) to carry all of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s data. If the remote endpoint is not BUNDLE-aware, then only a single track will be negotiated and the rest ignored.

    - `certificates` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects of type [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate) which are used by the connection for authentication. If this property isn't specified, a set of certificates is generated automatically for each [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) instance. Although only one certificate is used by a given connection, providing certificates for multiple algorithms may improve the odds of successfully connecting in some circumstances. See [Using certificates](#using_certificates) for further information.

        > [!NOTE]
        > This configuration option cannot be changed after it is first specified; once the certificates have been set, this property is ignored in future calls to [RTCPeerConnection.setConfiguration()](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md).

    - `iceCandidatePoolSize` *[optional]*
      - : An unsigned 16-bit integer value which specifies the size of the prefetched ICE candidate pool. The default value is 0 (meaning no candidate prefetching will occur). You may find in some cases that connections can be established more quickly by allowing the ICE agent to start fetching ICE candidates before you start trying to connect, so that they're already available for inspection when [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) is called.

        > [!NOTE]
        > Changing the size of the ICE candidate pool may trigger the beginning of ICE gathering.

    - `iceServers` *[optional]*
      - : An array of objects, each describing one server which may be used by the ICE agent; these are typically STUN and/or TURN servers. If this isn't specified, the connection attempt will be made with no STUN or TURN server available, which limits the connection to local peers. Each object may have the following properties:
        - `credential` *[optional]*
          - : The credential to use when logging into the server. This is only used if the object represents a TURN server.
        - `credentialType` *[optional]* *[deprecated]* [Upstream template: Non-standard_Inline]
          - : If the object represents a TURN server, this attribute specifies what kind of `credential` is to be used when connecting. The default is `"password"`.
        - `urls`
          - : This **required** property is either a single string or an array of strings, each specifying a URL which can be used to connect to the server.
        - `username` *[optional]*
          - : If the object represents a TURN server, then this is the username to use during the authentication.

    - `iceTransportPolicy` *[optional]*
      - : A string representing the current ICE transport policy. Possible values are:
        - `"all"`
          - : All ICE candidates will be considered. This is the default value.
        - `"public"` *[deprecated]*
          - : Only ICE candidates with public IP addresses will be considered.
        - `"relay"`
          - : Only ICE candidates whose IP addresses are being relayed, such as those being passed through a TURN server, will be considered.

    - `peerIdentity` *[optional]*
      - : A string which specifies the target peer identity for the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md). If this value is set (it defaults to `null`), the `RTCPeerConnection` will not connect to a remote peer unless it can successfully authenticate with the given name.
    - `rtcpMuxPolicy` *[optional]*
      - : A string which specifies the RTCP mux policy to use when gathering ICE candidates, in order to support non-multiplexed RTCP. Possible values are:
        - `"negotiate"`
          - : Instructs the ICE agent to gather both [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) and [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) candidates. If the remote peer can multiplex RTCP, then RTCP candidates are multiplexed atop the corresponding RTP candidates. Otherwise, both the RTP and RTCP candidates are returned, separately.
        - `"require"`
          - : Tells the ICE agent to gather ICE candidates for only RTP, and to multiplex RTCP atop them. If the remote peer doesn't support RTCP multiplexing, then session negotiation fails. This is the default value.

### Return value

A newly-created [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object, configured as described by `configuration`, if specified; otherwise, configured to appropriate basic defaults.

## Using certificates

When you wish to provide your own certificates for use by an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) instead of having the `RTCPeerConnection` generate them automatically, you do so by calling the static [RTCPeerConnection.generateCertificate()](Web-API-RTCPeerConnection-generateCertificate_static--002bd77b39.md) function.

The `certificates` property's value cannot be changed once it's first specified. If it's included in the configuration passed into a call to a connection's [setConfiguration()](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md), it is ignored.

This attribute supports providing multiple certificates because even though a given DTLS connection uses only one certificate, providing multiple certificates allows support for multiple encryption algorithms. The implementation of `RTCPeerConnection` will choose which certificate to use based on the algorithms it and the remote peer support, as determined during DTLS handshake.

If you don't provide certificates, new ones are generated automatically. One obvious benefit to providing your own is identity key continuity—if you use the same certificate for subsequent calls, the remote peer can tell you're the same caller. This also avoids the cost of generating new keys.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/RTCPeerConnection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/RTCPeerConnection)

## See also

- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
- [WebRTC architecture overview](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
