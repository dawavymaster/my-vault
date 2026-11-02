---
title: MDN — Building an Internet-Connected Phone with PeerJS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Build_a_phone_with_peerjs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd7d1c8503b9c085f75ee8322afd30f2f7406fc0475d8515ddb9845d11f184c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — Building an Internet-Connected Phone with PeerJS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Express web framework (Node.js/JavaScript)](../learn_web_development/Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md) · [Building the server](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Build_the_server--368883354c.md) · [Connecting the peers](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers--82f64dde32.md) · [Answering a Call](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Answer--76aeea37c8.md) · [Creating a peer connection](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Create--b3f186fa0b.md) · [Creating a Call](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Creati--7d5b8c6d4e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Build_a_phone_with_peerjs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webrtc_api/build_a_phone_with_peerjs/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webrtc_api/build_a_phone_with_peerjs/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Build_a_phone_with_peerjs)

[MDN NextMenu — Web/API/WebRTC_API/Build_a_phone_with_peerjs/Setup](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Build_a_phone_with_peerjs)

One of WebRTC's main issues is that it is pretty complicated to use and develop with — handling the signaling service and knowing when to call the right endpoint can get confusing. But there is some good news; [PeerJS](https://peerjs.com/) is a WebRTC framework that abstracts away all of the ice and signaling logic so that you can focus on the functionality of your application. There are two parts to PeerJS, the client-side framework and the server.

In this series of articles we will create a simple phone application using PeerJS. We'll be using both the server and the client-side framework, but most of our work will be involved with handling the client-side code.

## Prerequisites

This is an intermediate level tutorial; before attempting it you should already be comfortable with:

- [Vanilla JavaScript](../web-javascript/Web-JavaScript--814772e047.md)
- [Node](https://nodejs.org/en)
- [Express](../learn_web_development/Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md)
- [HTML](../web-html/Web-HTML--861c0fcac6.md)

Before you get started, you'll want to make sure you've [installed node](https://nodejs.org/en/download) and [Yarn](https://classic.yarnpkg.com/en/docs/install) (the instructions in later articles assume Yarn, but you can feel free to use [npm](https://docs.npmjs.com/getting-started/) or another manager if you'd prefer).

> [!NOTE]
> If you learn better by following step-by-step code, we've also provided this [tutorial in code](https://github.com/SamsungInternet/WebPhone/tree/master/tutorial), which you can use instead.

### Table of contents

1. [Setup](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Setup--6d750b3c49.md)
2. [Building the server](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Build_the_server--368883354c.md)
3. [Connecting the peers](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers--82f64dde32.md)
   1. [Getting browser microphone permission](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Get_mi--7911b1488d.md)
   2. [Showing and hiding HTML](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Show_h--262eae001d.md)
   3. [Creating a peer connection](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Create--b3f186fa0b.md)
   4. [Creating a call](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Creati--7d5b8c6d4e.md)
   5. [Answering a call](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-Answer--76aeea37c8.md)
   6. [Ending a call](Web-API-WebRTC_API-Build_a_phone_with_peerjs-Connect_peers-End_a_--6e55e90a22.md)

[MDN NextMenu — Web/API/WebRTC_API/Build_a_phone_with_peerjs/Setup](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Build_a_phone_with_peerjs)
