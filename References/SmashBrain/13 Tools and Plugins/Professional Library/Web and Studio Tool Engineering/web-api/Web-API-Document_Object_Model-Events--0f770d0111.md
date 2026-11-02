---
title: MDN — DOM events
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Events
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69d59b73e1f00544f00cc4ee43a30cd6e78b20e2b670aa4d9980b1eff9542858
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3930
---

# MDN — DOM events

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Events) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_object_model/events/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_object_model/events/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `['https://dom.spec.whatwg.org/#events', 'https://html.spec.whatwg.org/multipage/indices.html#events-2']`

## Reference text

[MDN DefaultAPISidebar — DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Events)

[Events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) are fired to notify code of "interesting changes" that may affect code execution. These can arise from user interactions such as using a mouse or resizing a window, changes in the state of the underlying environment (e.g., low battery or media events from the operating system), and other causes.

Each event is represented by an object that is based on the [Event](Web-API-Event--dafe6b375e.md) interface, and may have additional custom fields and/or functions to provide information about what happened. The documentation for every event has a table (near the top) that includes a link to the associated event interface, and other relevant information. A full list of the different event types is given in [Event > Interfaces based on Event](Web-API-Event--dafe6b375e.md).

This topic provides an index to the main _sorts_ of events you might be interested in (animation, clipboard, workers etc.) along with the main classes that implement those sorts of events.

## Event index

<table class="standard-table">
  <tbody>
    <tr>
      <th>Event type</th>
      <th style="width: 50%">Description</th>
      <th>Documentation</th>
    </tr>
    <tr>
      <td>Animation</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Web_Animations_API--b6261b54ec.md">Web Animation API</a
          >.
        </p>
        <p>
          Used to respond to changes in animation status (e.g., when an animation
          starts or ends).
        </p>
      </td>
      <td>
        Animation events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >,
        <a href="Web-API-HTMLElement--e83df8ee38.md"
          ><code>HTMLElement</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Asynchronous data fetching</td>
      <td><p>Events related to the fetching data.</p></td>
      <td>
        Events fired on
        <a href="Web-API-AbortSignal--c81bb27051.md"
          ><code>AbortSignal</code></a
        >,
        <a href="Web-API-XMLHttpRequest--5aa22a9d3f.md"
          ><code>XMLHttpRequest</code></a
        >,
        <a href="Web-API-FileReader--1e09fbd27a.md"
          ><code>FileReader</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Clipboard</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Clipboard_API--12be9dc917.md">Clipboard API</a>.
        </p>
        <p>Used to notify when content is cut, copied, or pasted.</p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >,
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Composition</td>
      <td>
        <p>
          Events related to composition; entering text "indirectly" (rather than
          using normal keyboard presses).
        </p>
        <p>
          For example, text entered via a speech to text engine, or using
          special key combinations that modify keyboard presses to represent new
          characters in another language.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>CSS transition</td>
      <td>
        <p>
          Events related to
          <a href="../web-css/Web-CSS-Guides-Transitions--20447be368.md">CSS Transitions</a>.
        </p>
        <p>
          Provides notification events when CSS transitions start, stop, are
          canceled, etc.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-HTMLElement--e83df8ee38.md"
          ><code>HTMLElement</code></a
        >,
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Database</td>
      <td>
        <p>
          Events related to database operations: opening, closing, transactions,
          errors, etc.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-IDBDatabase--88b4cad9f3.md"
          ><code>IDBDatabase</code></a
        >,
        <a href="Web-API-IDBOpenDBRequest--e5b8e6710a.md"
          ><code>IDBOpenDBRequest</code></a
        >,
        <a href="Web-API-IDBRequest--2c47892e56.md"
          ><code>IDBRequest</code></a
        >,
        <a href="Web-API-IDBTransaction--344b88fbb7.md"
          ><code>IDBTransaction</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>DOM mutation</td>
      <td>
        <p>
          Events related to modifications to the Document Object Model (DOM)
          hierarchy and nodes.
        </p>
      </td>
      <td>
        <div class="notecard warning">
          <p>
            <strong>Warning:</strong>
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/MutationEvent">Mutation Events</a> are
            deprecated.
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver"
              >Mutation Observers</a
            >
            should be used instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td>Drag'n'drop, Wheel</td>
      <td>
        <p>
          Events related to using the
          <a href="Web-API-HTML_Drag_and_Drop_API--71be6696d2.md"
            >HTML Drag and Drop API</a
          >
          and <a href="Web-API-WheelEvent--3e0ea6b3b0.md">wheel events</a>.
        </p>
        <p>
          Drag and Wheel events are derived from mouse events. While they are
          fired when using mouse wheel or drag/drop, they may also be used with
          other appropriate hardware.
        </p>
      </td>
      <td>
        <p>
          Drag events fired on
          <a href="Web-API-Document--50ea3a2869.md"
            ><code>Document</code></a
          >
        </p>
        <p>
          Wheel events fired on
          <a href="Web-API-Element-wheel_event--4e1097ed75.md"
            ><code>Element</code></a
          >
        </p>
      </td>
    </tr>
    <tr>
      <td>Focus</td>
      <td><p>Events related to elements gaining and losing focus.</p></td>
      <td>
        Events fired on
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >,
        <a href="Web-API-Window--0813be973f.md"><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Form</td>
      <td>
        <p>Events related to forms being constructed, reset and submitted.</p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-HTMLFormElement--4e7136926f.md"
          ><code>HTMLFormElement</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Fullscreen</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Fullscreen_API--d7f5a06dc0.md">Fullscreen API</a>.
        </p>
        <p>
          Used to notify when the transitioning between full screen and windowed
          modes, and also of errors occurring during this transition.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Gamepad</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Gamepad_API--abac16851f.md">Gamepad API</a>.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Gestures</td>
      <td>
        <p>
          <a href="Web-API-Touch_events--71ec322369.md">Touch events</a> are
          recommended for implementing gestures.
        </p>
      </td>
      <td>
        <p>
          Events fired on
          <a href="Web-API-Document--50ea3a2869.md"
            ><code>Document</code></a
          >,
          <a href="Web-API-Element--269bf6482f.md"
            ><code>Element</code></a
          >.
        </p>
        <p>In addition there are a number of non-standard gesture events:</p>
        <ul>
          <li>
            Non-standard WebKit specific events on
            <a href="Web-API-Element--269bf6482f.md"
              ><code>Element</code></a
            >:
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/Element/gesturestart_event"
              ><code>gesturestart</code> event</a
            >,
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/Element/gesturechange_event"
              ><code>gesturechange</code> event</a
            >,
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/Element/gestureend_event"
              ><code>gestureend</code> event</a
            >.
          </li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>History</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-History_API--cb1219a339.md">History API</a>.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>HTML element content display management</td>
      <td>
        <p>
          Events related to changing the state of a display or textual element.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-HTMLDetailsElement--3a63f42fb5.md"
          ><code>HTMLDetailsElement</code></a
        >,
        <a href="Web-API-HTMLDialogElement--b27fec6919.md"
          ><code>HTMLDialogElement</code></a
        >,
        <a href="Web-API-HTMLSlotElement--1cfefa2487.md"
          ><code>HTMLSlotElement</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Inputs</td>
      <td>
        <p>
          Events related to HTML input elements e.g.
          [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), or
          [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-HTMLElement--e83df8ee38.md"
          ><code>HTMLElement</code></a
        >,
        <a href="Web-API-HTMLInputElement--598ee3757d.md"
          ><code>HTMLInputElement</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Keyboard</td>
      <td>
        <p>
          Events related to using a
          <a href="Web-API-KeyboardEvent--9dc542522d.md">keyboard</a>.
        </p>
        <p>Used to notify when keys are moved up, down, or just pressed.</p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Loading/unloading documents</td>
      <td><p>Events related to loading and unloading documents.</p></td>
      <td>
        <p>
          Events fired on
          <a href="Web-API-Document--50ea3a2869.md"
            ><code>Document</code></a
          >
          and
          <a href="Web-API-Window--0813be973f.md"
            ><code>Window</code></a
          >.
        </p>
      </td>
    </tr>
    <tr>
      <td>Manifests</td>
      <td>
        <p>
          Events related to installation of
          <a href="../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md">progressive web app manifests</a>.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr id="media">
      <td>Media</td>
      <td>
        <p>
          Events related to media usage (including the
          <a href="Web-API-Media_Capture_and_Streams_API--10b7810a4d.md"
            >Media Capture and Streams API</a
          >,
          <a href="Web-API-Web_Audio_API--17f4cae730.md">Web Audio API</a>,
          <a href="Web-API-Picture-in-Picture_API--962b0300bc.md"
            >Picture-in-Picture API</a
          >, etc.).
        </p>
      </td>
      <td>
        Events fired on
        <a href="https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode#events"
          ><code>ScriptProcessorNode</code></a
        >,
        <a href="Web-API-HTMLMediaElement--876a09f419.md"
          ><code>HTMLMediaElement</code></a
        >,
        <a href="Web-API-AudioTrackList--514ca408b2.md"
          ><code>AudioTrackList</code></a
        >,
        <a href="Web-API-AudioScheduledSourceNode--e6af76251f.md"
          ><code>AudioScheduledSourceNode</code></a
        >,
        <a href="Web-API-MediaRecorder--6c3ee6483f.md"
          ><code>MediaRecorder</code></a
        >,
        <a href="Web-API-MediaStream--61019d13ad.md"
          ><code>MediaStream</code></a
        >,
        <a href="Web-API-MediaStreamTrack--2bb1ac6396.md"
          ><code>MediaStreamTrack</code></a
        >,
        <a href="Web-API-VideoTrackList--b7f71f800b.md"
          ><code>VideoTrackList</code></a
        >,
        <a href="Web-API-HTMLTrackElement--37ddd98d59.md"
          ><code>HTMLTrackElement</code></a
        >,
        <a href="Web-API-OfflineAudioContext--b8fbe2c823.md"
          ><code>OfflineAudioContext</code></a
        >,
        <a href="Web-API-TextTrack--1961cb5b31.md"><code>TextTrack</code></a
        >,
        <a href="Web-API-TextTrackList--d1e432799f.md"
          ><code>TextTrackList</code></a
        >,
        <a href="../web-html/Web-HTML-Reference-Elements-audio--6720109902.md">Element/audio</a>,
        <a href="../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md">Element/video</a>.
      </td>
    </tr>
    <tr>
      <td>Messaging</td>
      <td>
        <p>
          Events related to a window receiving a message from another browsing
          context.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Mouse</td>
      <td>
        <p>
          Events related to using a
          <a href="Web-API-MouseEvent--5b838f2f0a.md">computer mouse</a>.
        </p>
        <p>
          Used to notify when the mouse is clicked, double-clicked, up and down
          events, right-click, movement in and out of an element, text
          selection, etc.
        </p>
        <p>
          Pointer events provide a hardware-agnostic alternative to mouse
          events. Drag and Wheel events are derived from mouse events.
        </p>
      </td>
      <td>
        Mouse events fired on
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >
      </td>
    </tr>
    <tr>
      <td>Network/Connection</td>
      <td><p>Events related to gaining and losing network connection.</p></td>
      <td>
        <p>
          Events fired on
          <a href="Web-API-Window--0813be973f.md"
            ><code>Window</code></a
          >.
        </p>
        <p>
          Events fired on
          <a href="Web-API-NetworkInformation--a8f1df2dfa.md"
            ><code>NetworkInformation</code></a
          >
          (<a href="Web-API-Network_Information_API--ac59281c5a.md"
            >Network Information API</a
          >).
        </p>
      </td>
    </tr>
    <tr>
      <td>Payments</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Payment_Request_API--129b808d4e.md"
            >Payment Request API</a
          >.
        </p>
      </td>
      <td>
        <p>
          Events fired on
          <a href="Web-API-PaymentRequest--9879c1710d.md"
            ><code>PaymentRequest</code></a
          >,
          <a href="Web-API-PaymentResponse--7148191c10.md"
            ><code>PaymentResponse</code></a
          >.
        </p>
      </td>
    </tr>
    <tr>
      <td>Performance</td>
      <td>
        <p>
          Events related to any performance-related spec grouped into
          <a href="Web-API-Performance_API--59b9cc3174.md"
            >Performance APIs</a
          >.
        </p>
      </td>
      <td>
        <p>
          Events fired on
          <a href="Web-API-Performance--756d1d4876.md"
            ><code>Performance</code></a
          >.
        </p>
      </td>
    </tr>
    <tr>
      <td>Pointer</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Pointer_events--0fa76f2be1.md">Pointer Events API</a>.
        </p>
        <p>
          Provides hardware-agnostic notification from pointing devices
          including Mouse, Touch, pen/stylus.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-HTMLElement--e83df8ee38.md"
          ><code>HTMLElement</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Print</td>
      <td><p>Events related to printing.</p></td>
      <td>
        Events fired on
        <a href="Web-API-Window--0813be973f.md"><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Promise rejection</td>
      <td>
        <p>
          Events sent to the global script context when any JavaScript promise
          is rejected.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Window--0813be973f.md"
          ><code>Window</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Sockets</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-WebSockets_API--04504fba31.md">WebSockets API</a>.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-WebSocket--6fd54fcb38.md"><code>WebSocket</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>SVG</td>
      <td><p>Events related to SVG images.</p></td>
      <td>
        <p>
          Events fired on
          <a href="Web-API-SVGElement--3f498e5b8b.md"
            ><code>SVGElement</code></a
          >,
          <a href="Web-API-SVGAnimationElement--167c4c221b.md"
            ><code>SVGAnimationElement</code></a
          >,
          <a href="https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement#events"
            ><code>SVGGraphicsElement</code></a
          >.
        </p>
      </td>
    </tr>
    <tr>
      <td>Text selection</td>
      <td>
        <p>
          <a href="Web-API-Selection--72c9e5cc5c.md">Selection API</a> events
          related to selecting text.
        </p>
      </td>
      <td>
        <p>
          Event (<code>selectionchange</code>) fired on
          [HTMLTextAreaElement](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md),
          [HTMLInputElement](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md).
        </p>
      </td>
    </tr>
    <tr>
      <td>Touch</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Touch_events--71ec322369.md">Touch Events API</a>.
        </p>
        <p>
          Provides notification events from interacting with a touch sensitive
          screen (i.e., using a finger or stylus). Not related to the
          <a href="https://developer.mozilla.org/en-US/docs/Web/API/Force_Touch_events#events"
            >Force Touch API</a
          >.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-Document--50ea3a2869.md"
          ><code>Document</code></a
        >,
        <a href="Web-API-Element--269bf6482f.md"
          ><code>Element</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Virtual reality</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-WebXR_Device_API--c6e2cceb99.md">WebXR Device API</a>.
        </p>
        <div class="notecard warning">
          <p>
            <strong>Warning:</strong> The
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API">WebVR API</a> (and
            associated
            <a href="https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API#window_events"
              ><code>Window</code> events</a
            >) are deprecated.
          </p>
        </div>
      </td>
      <td>
        Events fired on
        <a href="Web-API-XRSystem--a9c08ad487.md"><code>XRSystem</code></a
        >,
        <a href="Web-API-XRSession--dbffcc4638.md"><code>XRSession</code></a
        >,
        <a href="Web-API-XRReferenceSpace--b08a6e7174.md"
          ><code>XRReferenceSpace</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>RTC (real-time communication)</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-WebRTC_API--69874c4967.md">WebRTC API</a>.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-RTCDataChannel--672000652b.md"
          ><code>RTCDataChannel</code></a
        >,
        <a href="Web-API-RTCDTMFSender--08297d9797.md"
          ><code>RTCDTMFSender</code></a
        >,
        <a href="Web-API-RTCIceTransport--ffc588e933.md"
          ><code>RTCIceTransport</code></a
        >,
        <a href="Web-API-RTCPeerConnection--b0bba0765f.md"
          ><code>RTCPeerConnection</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Server-sent events</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Server-sent_events--10884bcbe8.md"
            >server sent events API</a
          >.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-EventSource--fdbc31ce4f.md"
          ><code>EventSource</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Speech</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Web_Speech_API--282725be5b.md">Web Speech API</a>.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-SpeechSynthesisUtterance--e88f02fe6f.md"
          ><code>SpeechSynthesisUtterance</code></a
        >.
      </td>
    </tr>
    <tr>
      <td>Workers</td>
      <td>
        <p>
          Events related to the
          <a href="Web-API-Web_Workers_API--375311b38e.md">Web Workers API</a>,
          <a href="Web-API-Service_Worker_API--dd1581f80f.md">Service Worker API</a
          >,
          <a href="Web-API-Broadcast_Channel_API--ab43ebaba9.md"
            >Broadcast Channel API</a
          >, and
          <a href="Web-API-Channel_Messaging_API--46f7d13a68.md"
            >Channel Messaging API</a
          >.
        </p>
        <p>
          Used to respond to new messages and message sending errors. Service
          workers can also be notified of other events, including push
          notifications, users clicking on displayed notifications, that push
          subscription has been invalidated, deletion of items from the content
          index, etc.
        </p>
      </td>
      <td>
        Events fired on
        <a href="Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md"
          ><code>ServiceWorkerGlobalScope</code></a
        >,
        <a href="Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md"
          ><code>DedicatedWorkerGlobalScope</code></a
        >,
        <a href="Web-API-SharedWorkerGlobalScope--cc1de6fd89.md"
          ><code>SharedWorkerGlobalScope</code></a
        >,
        <a href="Web-API-WorkerGlobalScope--22f2def4ea.md"
          ><code>WorkerGlobalScope</code></a
        >,
        <a href="Web-API-Worker--631c914a06.md"
          ><code>Worker</code></a
        >,
        <a href="Web-API-BroadcastChannel--d8b5b393dd.md"
          ><code>BroadcastChannel</code></a
        >,
        <a href="Web-API-MessagePort--5fbb540541.md"
          ><code>MessagePort</code></a
        >.
      </td>
    </tr>
  </tbody>
</table>

## Creating and dispatching events

In addition to the events fired by built-in interfaces, you can create and dispatch DOM events yourself. Such events are commonly called _synthetic events_, as opposed to the events fired by the browser.

### Creating custom events

Events can be created with the [`Event`](Web-API-Event--dafe6b375e.md) constructor as follows:

```js
const event = new Event("build");

// Listen for the event.
elem.addEventListener("build", (e) => {
  /* … */
});

// Dispatch the event.
elem.dispatchEvent(event);
```

This code example uses the [EventTarget.dispatchEvent()](Web-API-EventTarget-dispatchEvent--82a8fc5a77.md) method.

### Adding custom data – CustomEvent()

To add more data to the event object, the [CustomEvent](Web-API-CustomEvent--12f297fc2b.md) interface exists and the **detail** property can be used to pass custom data.
For example, the event could be created as follows:

```js
const event = new CustomEvent("build", { detail: elem.dataset.time });
```

This will then allow you to access the additional data in the event listener:

```js
function eventHandler(e) {
  console.log(`The time is: ${e.detail}`);
}
```

### Adding custom data – subclassing Event

The [`Event`](Web-API-Event--dafe6b375e.md) interface can also be subclassed. This is particularly useful for reuse, or for more complex custom data, or even adding methods to the event.

```js
class BuildEvent extends Event {
  #buildTime;

  constructor(buildTime) {
    super("build");
    this.#buildTime = buildTime;
  }

  get buildTime() {
    return this.#buildTime;
  }
}
```

This code example defines a `BuildEvent` class with a read-only property and a fixed event type.

The event could then be created as follows:

```js
const event = new BuildEvent(elem.dataset.time);
```

The additional data can then be accessed in the event listeners using the custom properties:

```js
function eventHandler(e) {
  console.log(`The time is: ${e.buildTime}`);
}
```

### Event bubbling

It is often desirable to trigger an event from a child element and have an ancestor catch it; optionally, you can include data with the event:

```html
<form>
  <textarea></textarea>
</form>
```

```js
const form = document.querySelector("form");
const textarea = document.querySelector("textarea");

// Create a new event, allow bubbling, and provide any data you want to pass to the "detail" property
const eventAwesome = new CustomEvent("awesome", {
  bubbles: true,
  detail: { text: () => textarea.value },
});

// The form element listens for the custom "awesome" event and then consoles the output of the passed text() method
form.addEventListener("awesome", (e) => console.log(e.detail.text()));

// As the user types, the textarea inside the form dispatches/triggers the event to fire, using itself as the starting point
textarea.addEventListener("input", (e) => e.target.dispatchEvent(eventAwesome));
```

### Creating and dispatching events dynamically

Elements can listen for events that haven't been created yet:

```html
<form>
  <textarea></textarea>
</form>
```

```js
const form = document.querySelector("form");
const textarea = document.querySelector("textarea");

form.addEventListener("awesome", (e) => console.log(e.detail.text()));

textarea.addEventListener("input", function () {
  // Create and dispatch/trigger an event on the fly
  // Note: Optionally, we've also leveraged the "function expression" (instead of the "arrow function expression") so "this" will represent the element
  this.dispatchEvent(
    new CustomEvent("awesome", {
      bubbles: true,
      detail: { text: () => textarea.value },
    }),
  );
});
```

## Triggering built-in events

This example demonstrates simulating a click (that is programmatically generating a click event) on a checkbox using DOM methods. [View the example in action.](https://mdn.dev/archives/media/samples/domref/dispatchEvent.html)

<!-- cSpell:ignore cancelled -->

```js
function simulateClick() {
  const event = new MouseEvent("click", {
    view: window,
    bubbles: true,
    cancelable: true,
  });
  const cb = document.getElementById("checkbox");
  const cancelled = !cb.dispatchEvent(event);

  if (cancelled) {
    // A handler called preventDefault.
    alert("cancelled");
  } else {
    // None of the handlers called preventDefault.
    alert("not cancelled");
  }
}
```

## Registering event handlers

There are two recommended approaches for registering handlers. Event handler code can be made to run when an event is triggered either by assigning it to the target element's corresponding _onevent_ property or by registering the handler as a listener for the element using the [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) method. In either case, the handler will receive an object that conforms to the [`Event` interface](Web-API-Event--dafe6b375e.md) (or a [derived interface](Web-API-Event--dafe6b375e.md)). The main difference is that multiple event handlers can be added (or removed) using the event listener methods.

> [!WARNING]
> A third approach for setting event handlers using HTML onevent attributes is not recommended! They inflate the markup and make it less readable and harder to debug. For more information, see [Inline event handlers](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md).

### Using onevent properties

By convention, JavaScript objects that fire events have corresponding "onevent" properties (named by prefixing "on" to the name of the event). These properties are called to run associated handler code when the event is fired, and may also be called directly by your own code.

To set event handler code, you can just assign it to the appropriate onevent property. Only one event handler can be assigned for every event in an element. If needed, the handler can be replaced by assigning another function to the same property.

The following example shows how to set a `greet()` function for the `click` event using the `onclick` property.

```js
const btn = document.querySelector("button");

function greet(event) {
  console.log("greet:", event);
}

btn.onclick = greet;
```

Note that an object representing the event is passed as the first argument to the event handler. This event object either implements or is derived from the [Event](Web-API-Event--dafe6b375e.md) interface.

### EventTarget.addEventListener

The most flexible way to set an event handler on an element is to use the [EventTarget.addEventListener](Web-API-EventTarget-addEventListener--62919e8c7d.md) method. This approach allows multiple listeners to be assigned to an element and enables listeners to be _removed_, if needed, using [EventTarget.removeEventListener](Web-API-EventTarget-removeEventListener--92c435a228.md).

> [!NOTE]
> The ability to add and remove event handlers allows you to, for example, have the same button performing different actions in different circumstances. In addition, in more complex programs, cleaning up old/unused event handlers can improve efficiency.

The following example shows how a `greet()` function can be set as a listener/event handler for the `click` event (you could use an anonymous function expression instead of a named function if desired). Note again that the event is passed as the first argument to the event handler.

```js
const btn = document.querySelector("button");

function greet(event) {
  console.log("greet:", event);
}

btn.addEventListener("click", greet);
```

The method can also take additional arguments/options to control aspects of how the events are captured and removed. More information can be found on the [EventTarget.addEventListener](Web-API-EventTarget-addEventListener--62919e8c7d.md) reference page.

#### Using AbortSignal

A notable event listener feature is the ability to use an abort signal to clean up multiple event handlers at the same time.

This is done by passing the same [AbortSignal](Web-API-AbortSignal--c81bb27051.md) to the [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) call for all the event handlers that you want to be able to remove together. You can then call [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) on the controller owning the `AbortSignal`, and it will remove all event handlers that were added with that signal. For example, to add an event handler that we can remove with an `AbortSignal`:

```js
const controller = new AbortController();

btn.addEventListener(
  "click",
  (event) => {
    console.log("greet:", event);
  },
  { signal: controller.signal },
); // pass an AbortSignal to this handler
```

This event handler can then be removed like this:

```js
controller.abort(); // removes any/all event handlers associated with this controller
```

### Interaction of multiple event handlers

The `onevent` IDL property (for example, `element.onclick = ...`) and the HTML `onevent` content attribute (for example, `<button onclick="...">`) both target the same single handler slot. HTML loads before JavaScript could access the same element, so usually JavaScript replaces what's specified in HTML. Handlers added with [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) are independent. Using `onevent` does not remove or replace listeners added with `addEventListener()`, and vice versa.

When an event is dispatched, listeners are called in phases. There are two phases: _capture_ and _bubble_. In the capture phase, the event starts from the highest ancestor element and moves down the DOM tree until it reaches the target. In the bubble phase, the event moves in the opposite direction. Event listeners by default listen in the bubble phase, and they can listen in the capturing phase by specifying `capture: true` with `addEventListener()`. Within a phase, listeners run in the order they were registered. The `onevent` handler is registered the first time it becomes non-null; later reassignments change only its callback, not its position in the order.

Calling [Event.stopPropagation()](https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation) prevents calling listeners on other elements later in the propagation chain. [Event.stopImmediatePropagation()](Web-API-Event-stopImmediatePropagation--18c6c61518.md) also prevents calling remaining listeners on the same element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Events)

## See also

- [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md)
