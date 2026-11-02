---
title: MDN — Tools for game development
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Games/Tools
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 026d3b7db0979d2a5121838c35709932217a17ee30a46c7e43cb45919070fc47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 952
---

# MDN — Tools for game development

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [Using the Gamepad API](../web-api/Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md) · [IndexedDB API](../web-api/Web-API-IndexedDB_API--e275a22abb.md) · [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md) · [Touch events](../web-api/Web-API-Touch_events--71ec322369.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Games/Tools) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/tools/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/tools/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

On this page, you can find links to our game development tools articles, which eventually aim to cover frameworks, compilers, and debugging tools.

- [asm.js](https://developer.mozilla.org/en-US/docs/Games/Tools/asm.js)
  - : asm.js is a very limited subset of the JavaScript language, which can be significantly optimized and run in an ahead-of-time (AOT) compiling engine for much faster performance than your typical JavaScript performance. This is, of course, great for games.
- [Emscripten](https://github.com/emscripten-core/emscripten/wiki)
  - : An LLVM to JavaScript compiler; with Emscripten, you can compile C++ and other languages that can compile to LLVM bytecode into high-performance JavaScript. This is an excellent tool for porting applications to the Web! There is a [useful Emscripten tutorial](https://github.com/emscripten-core/emscripten/wiki/Tutorial) available on the wiki.
- [Firefox Profiler](https://profiler.firefox.com/docs/#/)
  - : The Firefox Profiler lets you profile your code to help figure out where your performance issues are so that you can make your game run at top speed.
- Toolchain for developing and debugging games
  - : How does this differ from normal web app debugging? What specialist tools are available? A lot of this is going to be covered by Will in [tools](https://firefox-source-docs.mozilla.org/devtools-user/index.html), but here we should provide a kind of practical toolchain tutorial for debugging games, with links to Will's stuff:
    - Basic tools overview
    - [Shader editor](https://firefox-source-docs.mozilla.org/devtools-user/shader_editor/index.html)
    - Performance tools (still in production, estimated early 2014)

## Web Technologies

<table class="no-markdown standard-table">
  <caption>Web technologies in game development and their function</caption>
  <thead>
    <tr>
      <th scope="col"><strong>Function</strong></th>
      <th scope="col"><strong>Technology</strong></th>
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

- [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md)
  - : Send and receive any kind of data you want from a Web server like downloading new game levels and artwork to transmitting non-real-time game status information back and forth.
- [Full Screen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md)
  - : Full screen gameplay.
- [Gamepad API](../web-api/Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)
  - : Use gamepads or other game controllers.
- [HTML](../web-html/Web-HTML--861c0fcac6.md) and [CSS](../web-css/Web-CSS--2f6ea8623d.md)
  - : Build, style, and lay out your game's user interface.
- [HTML audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
  - : Easily play simple sound effects and music.
- [IndexedDB](../web-api/Web-API-IndexedDB_API--e275a22abb.md)
  - : Store user data on their own computer or device.
- [JavaScript](../web-javascript/Web-JavaScript--814772e047.md)
  - : Fast web programming language to write the code for your game.
    To easily port your existing games, use [Emscripten](https://github.com/emscripten-core/emscripten/wiki) or [Asm.js](https://en.wikipedia.org/wiki/Asm.js).
- [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md)
  - : Lock the mouse or other pointing device within your game's interface.
- [SVG](../web-svg/Web-SVG--08f1599d21.md) (Scalable Vector Graphics)
  - : Build vector graphics that scale smoothly regardless of the size or resolution of the user's display.
- [Typed Arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md)
  - : Access raw binary data from within JavaScript; manipulate GL textures, game data, or anything else.
- [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md)
  - : Control the playback, synthesis, and manipulation of audio in real time.
- [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md)
  - : Create high-performance, hardware-accelerated 3D (and 2D) graphics. [OpenGL ES](https://www.khronos.org/opengles/) 2.0.
- [WebRTC](../web-api/Web-API-WebRTC_API--69874c4967.md)
  - : Real-Time Communications to control audio and video data, including teleconferencing and transmitting other application data back and forth between two users like chat.
- [WebSockets](../web-api/Web-API-WebSockets_API--04504fba31.md)
  - : Connect your app or site to a server to transmit data back and forth in real-time. Perfect for multiplayer gaming action, chat services, and so forth.
- [Web Workers](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
  - : Spawn background threads running their own JavaScript code for multicore processors.

## Port native games to the Web

If you are a native developer (for example writing games in C++), and you are interested in how you can port your games over to the Web, you should learn more about our [Emscripten](https://emscripten.org/index.html) tool — this is an LLVM to JavaScript compiler, which takes LLVM bytecode (e.g., generated from C/C++ using Clang, or from another language) and compiles that into [asm.js](https://developer.mozilla.org/en-US/docs/Games/Tools/asm.js), which can be run on the Web.

To get started, see:

- [About Emscripten](https://emscripten.org/docs/introducing_emscripten/about_emscripten.html) for an introduction including high-level details.
- [Download and Install](https://emscripten.org/docs/getting_started/downloads.html) for installing the toolchain.
- [Emscripten Tutorial](https://emscripten.org/docs/getting_started/Tutorial.html) for a tutorial to teach you how to get started.
