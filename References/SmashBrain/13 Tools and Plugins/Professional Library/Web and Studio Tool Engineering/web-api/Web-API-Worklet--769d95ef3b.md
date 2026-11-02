---
title: MDN — Worklet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Worklet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 674a8d8d43c89ab86dacaacc5f4af0f23a839256a030558e0a0dfc1e3505f1b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 402
---

# MDN — Worklet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md) · [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) · [Worklet: addModule() method](Web-API-Worklet-addModule--9b2a77f100.md) · [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Worklet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worklet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worklet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Worklet`

## Reference text

*[secure context required]*

The **`Worklet`** interface is a lightweight version of [Web Workers](Web-API-Web_Workers_API--375311b38e.md) and gives developers access to low-level parts of the rendering pipeline.

With Worklets, you can run JavaScript and [WebAssembly](../webassembly/WebAssembly--3cc64514d3.md) code to do graphics rendering or audio processing where high performance is required.

Worklets allow static import of [ECMAScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md), if supported, using [`import`](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md).
Dynamic import is disallowed by the specification — calling [`import()`](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md) will throw.

## Worklet types

Worklets are restricted to specific use cases; they cannot be used for arbitrary computations like Web Workers. The `Worklet` interface abstracts properties and methods common to all kind of worklets, and cannot be created directly. Instead, you can use one of the following classes:

<table class="no-markdown">
  <thead>
    <tr>
      <th>Name</th>
      <th>Description</th>
      <th>Location</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[AudioWorklet](Web-API-AudioWorklet--a1806abce5.md)</td>
      <td>For audio processing with custom AudioNodes.</td>
      <td>Web Audio render thread</td>
      <td>
        <a href="https://webaudio.github.io/web-audio-api/#AudioWorklet"
          >Web Audio API</a
        >
      </td>
    </tr>
    <tr>
      <td>[AnimationWorklet](https://developer.mozilla.org/en-US/docs/Web/API/AnimationWorklet)</td>
      <td>
        For creating scroll-linked and other high performance procedural
        animations.
      </td>
      <td>Compositor thread</td>
      <td>
        <a href="https://wicg.github.io/animation-worklet/"
          >CSS Animation Worklet API</a
        >
      </td>
    </tr>
    <tr>
      <td>[LayoutWorklet](https://developer.mozilla.org/en-US/docs/Web/API/LayoutWorklet)</td>
      <td>For defining the positioning and dimensions of custom elements.</td>
      <td></td>
      <td>
        <a
          href="https://drafts.css-houdini.org/css-layout-api-1/#layout-worklet"
          >CSS Layout API</a
        >
      </td>
    </tr>
    <tr>
      <td>[SharedStorageWorklet](https://developer.mozilla.org/en-US/docs/Web/API/SharedStorageWorklet)</td>
      <td>For running private operations on cross-site data, without risk of data leakage.</td>
      <td>Main thread</td>
      <td>
        <a
          href="https://wicg.github.io/shared-storage/"
          >Shared Storage API</a
        >
      </td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> Paint worklets, defined by the [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md), don't subclass `Worklet`. They are accessed through a regular `Worklet` object obtained using [CSS.paintWorklet](https://developer.mozilla.org/en-US/docs/Web/API/CSS/paintWorklet_static).

For 3D rendering with [WebGL](Web-API-WebGL_API--9deccaa3de.md), you don't use worklets. Instead, you write vertex shaders and fragment shaders using GLSL code, and those shaders will then run on the graphics card.

## Instance properties

_The Worklet interface does not define any properties._

## Instance methods

- [Worklet.addModule()](Web-API-Worklet-addModule--9b2a77f100.md)
  - : Adds the script module at the given URL to the current worklet.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worklet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worklet)

## See also

- [Houdini: Demystifying CSS](https://developer.chrome.com/docs/css-ui/houdini) on Google Developers (2016)
- [AudioWorklet :: What, Why, and How](https://www.youtube.com/watch?v=g1L4O1smMC0&t=1m33s) on YouTube (2017)
- [Enter AudioWorklet](https://developer.chrome.com/blog/audio-worklet/) on Google Developers (2017)
- [Animation Worklet - HTTP203 Advent](https://www.youtube.com/watch?v=ZPkMMShYxKU&t=0m19s) on YouTube (2017)
