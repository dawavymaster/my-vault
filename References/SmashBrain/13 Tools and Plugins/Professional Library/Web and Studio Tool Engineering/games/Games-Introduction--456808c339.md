---
title: MDN — Introduction to game development for the Web
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Games/Introduction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3076aa7f0232053d3131c66bea4921bd53db81f21d19c2c46176ccd64b260c7b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1464
---

# MDN — Introduction to game development for the Web

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML5](../glossary/Glossary-HTML5--80aff6ae5b.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [Using the Gamepad API](../web-api/Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md) · [IndexedDB API](../web-api/Web-API-IndexedDB_API--e275a22abb.md) · [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Games/Introduction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/introduction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/introduction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The modern web has quickly become a viable platform not only for creating stunning, high quality games, but also for distributing those games. This article introduces you to the advantages of using the Web as a game platform, and the technologies that make it possible.

The range of games that can be created is on par with desktop and native OS counterparts. With modern Web technologies and a recent browser, it's entirely possible to make stunning, top-notch games for the Web. And we're not talking about simple card games or multiplayer social games that have in the olden days been done using Flash®. We're talking about 3D action shooters, RPGs, and more. Thanks to massive performance improvements in [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) just-in-time compiler technology and new APIs, you can build games that run in the browser (or on [HTML5](../glossary/Glossary-HTML5--80aff6ae5b.md)-powered devices) without making compromises.

## The HTML game platform

You can truly think of the Web as a better target platform for your game. As we like to say, "the Web is the platform." Let's take a look at the core of the Web platform:

<table class="no-markdown standard-table">
  <thead>
    <tr>
      <th scope="col">Function</th>
      <th scope="col">Technology</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Audio</strong></td>
      <td><a href="../web-api/Web-API-Web_Audio_API--17f4cae730.md">Web Audio API</a></td>
    </tr>
    <tr>
      <td><strong>Graphics</strong></td>
      <td>
        <a href="../web-api/Web-API-WebGL_API--9deccaa3de.md">WebGL</a> (<a
          href="https://www.khronos.org/opengles/"
          >OpenGL ES</a
        >
        2.0)
      </td>
    </tr>
    <tr>
      <td><strong>Input</strong></td>
      <td>
        <a href="../web-api/Web-API-Touch_events--71ec322369.md">Touch events</a>,
        <a href="../web-api/Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md"
          >Gamepad API</a
        >, device sensors, <a href="../web-api/Web-API-WebRTC_API--69874c4967.md">WebRTC</a>,
        <a href="../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md">Full Screen API</a>,
        <a href="../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md">Pointer Lock API</a>
      </td>
    </tr>
    <tr>
      <td><strong>Language</strong></td>
      <td>
        <a href="../web-javascript/Web-JavaScript--814772e047.md">JavaScript</a> (or C/C++ using
        <a href="https://github.com/emscripten-core/emscripten/wiki">Emscripten</a> to
        compile to JavaScript)
      </td>
    </tr>
    <tr>
      <td><strong>Networking</strong></td>
      <td>
        <a href="../web-api/Web-API-WebRTC_API--69874c4967.md">WebRTC</a> and/or
        <a href="../web-api/Web-API-WebSockets_API--04504fba31.md">WebSockets</a>
      </td>
    </tr>
    <tr>
      <td><strong>Storage</strong></td>
      <td>
        <a href="../web-api/Web-API-IndexedDB_API--e275a22abb.md">IndexedDB</a> or the "cloud"
      </td>
    </tr>
    <tr>
      <td><strong>Web</strong></td>
      <td>
        <a href="../web-html/Web-HTML--861c0fcac6.md">HTML</a>,
        <a href="../web-css/Web-CSS--2f6ea8623d.md">CSS</a>,
        <a href="../web-svg/Web-SVG--08f1599d21.md">SVG</a> (and much more!)
      </td>
    </tr>
  </tbody>
</table>

## The business case

As a game developer, whether you're an individual or a large game studio, you want to know why it makes sense to target the Web with your next game project. Let's look at how the Web can help you.

1. The reach of the Web is enormous; it's everywhere. Games built with HTML work on smartphones, tablets, PCs and Smart TVs.
2. Marketing and discoverability are improved. You're not limited to promoting your app on someone else's app store. Instead, you can advertise and promote your game all over the Web as well as other media, taking advantage of the Web's inherent linkability and shareability to reach new customers.
3. You have control where it matters: Payments. You don't have to hand over 30% of your revenues to someone else just because your game is in their ecosystem. Instead, charge what you want and use whatever payment processing service you like.
4. Again with more control, you can update your game whenever you want. No waiting breathlessly for approval while someone hidden within another company decides whether your critical bug fix will ship today or tomorrow.
5. Control your analytics! Instead of relying on someone else to make all the decisions about what analytics you need, you can collect your own — or choose the third party that you like the best — to gather information about your sales and your game's reach.
6. You get to manage your customer relationship more closely, in your own way. No more having customer feedback filtered through an app store's limited mechanisms. Engage with your customers the way you want to, without a middleman.
7. Your players can play your game anywhere, anytime. Because the Web is ubiquitous, your customers can check their game's status on their phones, tablets, their home laptops, their work desktops, or anything else.

## Web technologies for game developers

For the tech folks, let's dig into the APIs the Web brings to the table that cater to game developers. Here's a thorough list to give you a taste of what the Web can do for you:

- [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md)
  - : Send and receive any kind of data you want from a Web server like downloading new game levels and artwork to transmitting non-real-time game status information back and forth.
- [Full Screen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md)
  - : This simple API lets your game take over the entire screen, thereby immersing the player in action.
- [Gamepad API](../web-api/Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)
  - : If you want your users to be able to use gamepads or other game controllers to work your game, you'll need this API.
- [HTML](../web-html/Web-HTML--861c0fcac6.md) and [CSS](../web-css/Web-CSS--2f6ea8623d.md)
  - : Together, these two technologies let you build, style, and lay out your game's user interface. Part of HTML is the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element, which provides one way to do 2D graphics.
- [HTML audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
  - : The [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element lets you easily play simple sound effects and music. If your needs are more involved, check out the [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md) for real audio processing power!
- [IndexedDB](../web-api/Web-API-IndexedDB_API--e275a22abb.md)
  - : A powerful data storage API for maintaining user data on their own computer or device. A great way to save game state and other information locally so it doesn't have to be downloaded every time it's needed. Also useful to help make your game playable even when the user isn't connected to the Web (such as when they're stuck on an airplane for hours on end).
- [JavaScript](../web-javascript/Web-JavaScript--814772e047.md)
  - : JavaScript, the programming language used on the Web, is blazing fast in modern browsers and getting faster all the time. Use its power to write the code for your game, or look at using technologies like [Emscripten](https://github.com/emscripten-core/emscripten/wiki) or [Asm.js](https://en.wikipedia.org/wiki/Asm.js) to easily port your existing games.
- [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md)
  - : The Pointer Lock API lets you lock the mouse or other pointing device within your game's interface so that instead of absolute cursor positioning you receive coordinate deltas that give you more precise measurements of what the user is doing, and prevent the user from accidentally sending their input somewhere else, thereby missing important action.
- [SVG](../web-svg/Web-SVG--08f1599d21.md) (Scalable Vector Graphics)
  - : Lets you build vector graphics that scale smoothly regardless of the size or resolution of the user's display.
- [Typed Arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md)
  - : JavaScript typed arrays give you access to raw binary data from within JavaScript; this lets you manipulate GL textures, game data, or anything else, even if it's not in a native JavaScript format.
- [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md)
  - : This API for controlling the playback, synthesis, and manipulation of audio from JavaScript code lets you create awesome sound effects as well as play and manipulate music in real time.
- [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md)
  - : Lets you create high-performance, hardware-accelerated 3D (and 2D) graphics from Web content. This is a Web-supported implementation of [OpenGL ES](https://www.khronos.org/opengles/) 2.0.
- [WebRTC](../web-api/Web-API-WebRTC_API--69874c4967.md)
  - : The WebRTC (Real-Time Communications) API gives you the power to control audio and video data, including teleconferencing and transmitting other application data back and forth between two users. Want your players to be able to talk to each other while blowing up monsters? This is the API for you.
- [WebSockets](../web-api/Web-API-WebSockets_API--04504fba31.md)
  - : The WebSocket API lets you connect your app or site to a server to transmit data back and forth in real-time. Perfect for multiplayer gaming action, chat services, and so forth.
- [Web Workers](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
  - : Workers give you the ability to spawn background threads running their own JavaScript code, to take advantage of modern, multicore processors.
