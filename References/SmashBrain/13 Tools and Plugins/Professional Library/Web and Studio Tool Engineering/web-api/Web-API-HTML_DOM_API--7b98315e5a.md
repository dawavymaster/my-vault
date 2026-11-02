---
title: MDN — HTML DOM API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d43fa04839bf2415e56d7c901edcbd7404544a53716a2c682d552bf4630a3f79
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1697
---

# MDN — HTML DOM API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [SVG](../glossary/Glossary-SVG--c3ad06a176.md) · [DOM scripting introduction](../learn_web_development/Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_dom_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_dom_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.HTMLElement`

## Reference text

[MDN DefaultAPISidebar — HTML DOM](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API)

The **HTML DOM API** is made up of the interfaces that define the functionality of each of the [elements](https://developer.mozilla.org/en-US/docs/Glossary/element) in [HTML](../glossary/Glossary-HTML--e5274ed210.md), as well as any supporting types and interfaces they rely upon.

The functional areas included in the HTML DOM API include:

- Access to and control of HTML elements via the [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM).
- Access to and manipulation of form data.
- Interacting with the contents of 2D images and the context of an HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), for example to draw on top of them.
- Management of media connected to the HTML media elements ([audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)).
- Dragging and dropping of content on webpages.
- Access to the browser navigation history
- Supporting and connective interfaces for other APIs such as [Web Components](Web-API-Web_components--580fd5e452.md), [Web Storage](Web-API-Web_Storage_API--76be8558d5.md), [Web Workers](Web-API-Web_Workers_API--375311b38e.md), [WebSocket](Web-API-WebSockets_API--04504fba31.md), and [Server-sent events](Web-API-Server-sent_events--10884bcbe8.md).

## HTML DOM concepts and usage

In this article, we'll focus on the parts of the HTML DOM that involve engaging with HTML elements. Discussion of other areas, such as [Drag and Drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), [WebSockets](Web-API-WebSockets_API--04504fba31.md), [Web Storage](Web-API-Web_Storage_API--76be8558d5.md), etc. can be found in the documentation for those APIs.

### Structure of an HTML document

The Document Object Model ([DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM)) is an architecture that describes the structure of a [document](Web-API-Document--50ea3a2869.md); each document is represented by an instance of the interface [Document](Web-API-Document--50ea3a2869.md). A document, in turn, consists of a hierarchical tree of **nodes**, in which a node is a fundamental record representing a single object within the document (such as an element or text node).

Nodes may be strictly organizational, providing a means for grouping other nodes together or for providing a point at which a hierarchy can be constructed; other nodes may represent visible components of a document. Each node is based on the [Node](Web-API-Node--b814dc1657.md) interface, which provides properties for getting information about the node as well as methods for creating, deleting, and organizing nodes within the DOM.

Nodes don't have any concept of including the content that is actually displayed in the document. They're empty vessels. The fundamental notion of a node that can represent visual content is introduced by the [Element](Web-API-Element--269bf6482f.md) interface. An `Element` object instance represents a single element in a document created using either HTML or an [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) vocabulary such as [SVG](../glossary/Glossary-SVG--c3ad06a176.md).

For example, consider a document with two elements, one of which has two more elements nested inside it:

[Source image: Structure of a document with elements inside a document in a window](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/dom-structure.svg)

While the [Document](Web-API-Document--50ea3a2869.md) interface is defined as part of the [DOM](Web-API-Document_Object_Model--aeb1a18583.md) specification, the HTML specification significantly enhances it to add information specific to using the DOM in the context of a web browser, as well as to using it to represent HTML documents specifically.

Among the things added to `Document` by the HTML standard are:

- Support for accessing various information provided by the [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) headers when loading the page, such as the [location](https://developer.mozilla.org/en-US/docs/Web/API/Document/location) from which the document was loaded, [cookies](Web-API-Document-cookie--d7837dab31.md), [modification date](Web-API-Document-lastModified--895e9ddca7.md), [referring site](Web-API-Document-referrer--67570b8b30.md), and so forth.
- Access to lists of elements in the document's [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) block and [body](https://developer.mozilla.org/en-US/docs/Web/API/Document/body), as well as lists of the [images](https://developer.mozilla.org/en-US/docs/Web/API/Document/images), [links](https://developer.mozilla.org/en-US/docs/Web/API/Document/links), [scripts](https://developer.mozilla.org/en-US/docs/Web/API/Document/scripts), etc. contained in the document.
- Support for interacting with the user by examining [focus](Web-API-Document-hasFocus--15352906ed.md) and by executing commands on [editable content](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md).
- Event handlers for document events defined by the HTML standard to allow access to [mouse](Web-API-MouseEvent--5b838f2f0a.md) and [keyboard](Web-API-KeyboardEvent--9dc542522d.md) events, [drag and drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), [media control](Web-API-HTMLMediaElement--876a09f419.md), and more.
- Event handlers for events that can be delivered to both elements and documents; these presently include only [copy](Web-API-Element-copy_event--b579bdcbbe.md), [cut](Web-API-Element-cut_event--3d7cac706c.md), and [paste](Web-API-Element-paste_event--3cf3d98454.md) actions.

### HTML element interfaces

The `Element` interface has been further adapted to represent HTML elements specifically by introducing the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface, which all more specific HTML element classes inherit from. This expands the `Element` class to add HTML-specific general features to the element nodes. Properties added by `HTMLElement` include for example [hidden](Web-API-HTMLElement-hidden--e05d93454f.md) and [innerText](Web-API-HTMLElement-innerText--7175173c90.md).

An [HTML](../glossary/Glossary-HTML--e5274ed210.md) document is a DOM tree in which each of the nodes is an HTML element, represented by the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface. The `HTMLElement` class, in turn, implements `Node`, so every element is also a node (but not the other way around). This way, the structural features implemented by the [Node](Web-API-Node--b814dc1657.md) interface are also available to HTML elements, allowing them to be nested within each other, created and deleted, moved around, and so forth.

The `HTMLElement` interface is generic, however, providing only the functionality common to all HTML elements such as the element's ID, its coordinates, the HTML making up the element, information about scroll position, and so forth.

In order to expand upon the functionality of the core `HTMLElement` interface to provide the features needed by a specific element, the `HTMLElement` class is subclassed to add the needed properties and methods. For example, the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element is represented by an object of type [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md). `HTMLCanvasElement` augments the `HTMLElement` type by adding properties such as [height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md) and methods like [getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) to provide canvas-specific features.

The overall inheritance for HTML element classes looks like this:

[Source image: Hierarchy of interfaces for HTML elements](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/html-dom-hierarchy.svg)

As such, an element inherits the properties and methods of all of its ancestors. For example, consider an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element, which is represented in the DOM by an object of type [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md). The element, then, includes the anchor-specific properties and methods described in that class's documentation, but also those defined by [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) and [Element](Web-API-Element--269bf6482f.md), as well as from [Node](Web-API-Node--b814dc1657.md) and, finally, [EventTarget](Web-API-EventTarget--2559768534.md).

Each level defines a key aspect of the utility of the element. From `Node`, the element inherits concepts surrounding the ability for the element to be contained by another element, and to contain other elements itself. Of special importance is what is gained by inheriting from `EventTarget`: the ability to receive and handle events such as mouse clicks, play and pause events, and so forth.

There are elements that share commonalities and thus have an additional intermediary type. For example, the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements both present audiovisual media. The corresponding types, [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) and [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md), are both based upon the common type [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), which in turn is based upon [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) and so forth. `HTMLMediaElement` defines the methods and properties held in common between audio and video elements.

These element-specific interfaces make up the majority of the HTML DOM API, and are the focus of this article. The [DOM](Web-API-Document_Object_Model--aeb1a18583.md) article provides a general introduction to the DOM and its concepts.

## HTML DOM target audience

The features exposed by the HTML DOM are among the most commonly-used APIs in a web developer's toolkit.
All but the most simple web applications will use some features of the HTML DOM.

## HTML DOM API interfaces

The majority of the interfaces that comprise the HTML DOM API map almost one-to-one to individual HTML elements, or to a small group of elements with similar functionality. In addition, the HTML DOM API includes a few interfaces and types to support the HTML element interfaces.

### HTML element interfaces

These interfaces represent specific HTML elements (or sets of related elements which have the same properties and methods associated with them).

- [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md)
- [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md)
- [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md)
- [HTMLBaseElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBaseElement)
- [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md)
- [HTMLBRElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBRElement)
- [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md)
- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
- [HTMLDataElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDataElement)
- [HTMLDataListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDataListElement)
- [HTMLDetailsElement](Web-API-HTMLDetailsElement--3a63f42fb5.md)
- [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md)
- [HTMLDirectoryElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDirectoryElement)
- [HTMLDivElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDivElement)
- [HTMLDListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDListElement)
- [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)
- [HTMLEmbedElement](Web-API-HTMLEmbedElement--60a12cd774.md)
- [HTMLFieldSetElement](Web-API-HTMLFieldSetElement--659ecf7946.md)
- [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md)
- [HTMLHRElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHRElement)
- [HTMLHeadElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHeadElement)
- [HTMLHeadingElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHeadingElement)
- [HTMLHtmlElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHtmlElement)
- [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md)
- [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [HTMLLabelElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement)
- [HTMLLegendElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLegendElement)
- [HTMLLIElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLIElement)
- [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md)
- [HTMLMapElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMapElement)
- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)
- [HTMLMenuElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMenuElement)
- [HTMLMetaElement](Web-API-HTMLMetaElement--6c3ed3fe25.md)
- [HTMLMeterElement](Web-API-HTMLMeterElement--d308255752.md)
- [HTMLModElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement)
- [HTMLObjectElement](Web-API-HTMLObjectElement--79f7c249b3.md)
- [HTMLOListElement](Web-API-HTMLOListElement--deb88a2e87.md)
- [HTMLOptGroupElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptGroupElement)
- [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md)
- [HTMLOutputElement](Web-API-HTMLOutputElement--2103df8635.md)
- [HTMLParagraphElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLParagraphElement)
- [HTMLPictureElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLPictureElement)
- [HTMLPreElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLPreElement)
- [HTMLProgressElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLProgressElement)
- [HTMLQuoteElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLQuoteElement)
- [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md)
- [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md)
- [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md)
- [HTMLSourceElement](Web-API-HTMLSourceElement--5a9cd9fa8c.md)
- [HTMLSpanElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSpanElement)
- [HTMLStyleElement](Web-API-HTMLStyleElement--5cb618ea4a.md)
- [HTMLTableCaptionElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCaptionElement)
- [HTMLTableCellElement](Web-API-HTMLTableCellElement--09459b8176.md)
- [HTMLTableColElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableColElement)
- [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md)
- [HTMLTableRowElement](Web-API-HTMLTableRowElement--cc43986cf6.md)
- [HTMLTableSectionElement](Web-API-HTMLTableSectionElement--e480624837.md)
- [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md)
- [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md)
- [HTMLTimeElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTimeElement)
- [HTMLTitleElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTitleElement)
- [HTMLTrackElement](Web-API-HTMLTrackElement--37ddd98d59.md)
- [HTMLUListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLUListElement)
- [HTMLUnknownElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLUnknownElement)
- [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)

#### Deprecated HTML Element Interfaces

- [HTMLMarqueeElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMarqueeElement) *[deprecated]*

#### Obsolete HTML Element Interfaces

- [HTMLFontElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFontElement) *[deprecated]*
- [HTMLFrameElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameElement) *[deprecated]*
- [HTMLFrameSetElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameSetElement) *[deprecated]*

### Web app and browser integration interfaces

These interfaces offer access to the browser window and document that contain the HTML, as well as to the browser's state, available plugins (if any), and various configuration options.

- [BarProp](https://developer.mozilla.org/en-US/docs/Web/API/BarProp)
- [Navigator](Web-API-Navigator--b2cd0cceb8.md)
- [Window](Web-API-Window--0813be973f.md)

#### Obsolete web app and browser integration interfaces

- [Plugin](https://developer.mozilla.org/en-US/docs/Web/API/Plugin) *[deprecated]*
- [PluginArray](https://developer.mozilla.org/en-US/docs/Web/API/PluginArray) *[deprecated]*

### Form support interfaces

These interfaces provide structure and functionality required by the elements used to create and manage forms, including the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements.

- [FormDataEvent](Web-API-FormDataEvent--0e5ff977ef.md)
- [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md)
- [HTMLOptionsCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection)
- [RadioNodeList](https://developer.mozilla.org/en-US/docs/Web/API/RadioNodeList)
- [ValidityState](Web-API-ValidityState--8e18cc259e.md)

### Canvas and image interfaces

These interfaces represent objects used by the Canvas API as well as the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element and [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) elements.

- [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient)
- [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern)
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
- [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext)
- [ImageData](Web-API-ImageData--97303801ed.md)
- [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
- [OffscreenCanvasRenderingContext2D](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md)
- [Path2D](Web-API-Path2D--a278777724.md)
- [TextMetrics](Web-API-TextMetrics--17c197bd54.md)

### Media interfaces

The media interfaces provide HTML access to the contents of the media elements: [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md).

- [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md)
- [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md)
- [MediaError](Web-API-MediaError--97da2be093.md)
- [TextTrack](Web-API-TextTrack--1961cb5b31.md)
- [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)
- [TextTrackCueList](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCueList)
- [TextTrackList](Web-API-TextTrackList--d1e432799f.md)
- [TimeRanges](Web-API-TimeRanges--cc32094c79.md)
- [TrackEvent](Web-API-TrackEvent--51c1f0e289.md)
- [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md)
- [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md)

### Drag and drop interfaces

These interfaces are used by the [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) to represent individual draggable (or dragged) items, groups of dragged or draggable items, and to handle the drag and drop process.

- [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md)
- [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md)
- [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md)
- [DragEvent](Web-API-DragEvent--80a300d580.md)

### Page history interfaces

The History API interfaces let you access information about the browser's history, as well as to shift the browser's current tab forward and backward through that history.

- [BeforeUnloadEvent](https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent)
- [HashChangeEvent](https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent)
- [History](Web-API-History--03b1b9a6f2.md)
- [Location](Web-API-Location--bc5c94c778.md)
- [PageRevealEvent](Web-API-PageRevealEvent--68e6dbef14.md)
- [PageSwapEvent](Web-API-PageSwapEvent--e1b59cf0f5.md)
- [PageTransitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent)
- [PopStateEvent](Web-API-PopStateEvent--b4d657311d.md)

### Web Components interfaces

These interfaces are used by the [Web Components API](Web-API-Web_components--580fd5e452.md) to create and manage the available [custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md).

- [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md)

### Miscellaneous and supporting interfaces

These supporting object types are used in a variety of ways in the HTML DOM API. In addition, [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md) represents the event delivered when a [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected.

- [DOMStringList](Web-API-DOMStringList--fe69e93b80.md)
- [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap)
- [ErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/ErrorEvent)
- [HTMLAllCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAllCollection)
- [MimeType](Web-API-MediaRecorder-mimeType--ee5788b2e1.md)
- [MimeTypeArray](https://developer.mozilla.org/en-US/docs/Web/API/MimeTypeArray)
- [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md)

### Interfaces belonging to other APIs

Several interfaces are technically defined in the HTML specification while actually being part of other APIs.

#### Web storage interfaces

The [Web Storage API](Web-API-Web_Storage_API--76be8558d5.md) provides the ability for websites to store data either temporarily or permanently on the user's device for later re-use.

- [Storage](Web-API-Storage--c74e9baa70.md)
- [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md)

#### Web Workers interfaces

These interfaces are used by the [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) both to establish the ability for workers to interact with an app and its content, but also to support messaging between windows or apps.

- [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md)
- [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md)
- [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel)
- [MessageEvent](Web-API-MessageEvent--5a85075934.md)
- [MessagePort](Web-API-MessagePort--5fbb540541.md)
- [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)
- [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)
- [Worker](Web-API-Worker--631c914a06.md)
- [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
- [WorkerLocation](Web-API-WorkerLocation--32008f1c6d.md)
- [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)

#### WebSocket interfaces

These interfaces, defined by the HTML specification, are used by the [WebSockets API](Web-API-WebSockets_API--04504fba31.md).

- [CloseEvent](https://developer.mozilla.org/en-US/docs/Web/API/CloseEvent)
- [WebSocket](Web-API-WebSocket--6fd54fcb38.md)

#### Server-sent events interfaces

The [EventSource](Web-API-EventSource--fdbc31ce4f.md) interface represents the source which sent or is sending [server-sent events](Web-API-Server-sent_events--10884bcbe8.md).

- [EventSource](Web-API-EventSource--fdbc31ce4f.md)

## Examples

In this example, an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element's [input](Web-API-Element-input_event--250b05ab6d.md) event is monitored in order to update the state of a "Send" button based on whether or not a given field currently has a value.

### JavaScript

```js
const nameField = document.getElementById("userName");
const sendButton = document.getElementById("sendButton");

sendButton.disabled = true;
// [note: this is disabled since it causes this article to always load with this example focused and scrolled into view]
// nameField.focus();

nameField.addEventListener("input", (event) => {
  const elem = event.target;
  const valid = elem.value.length !== 0;

  if (valid && sendButton.disabled) {
    sendButton.disabled = false;
  } else if (!valid && !sendButton.disabled) {
    sendButton.disabled = true;
  }
});
```

This code uses the [Document](Web-API-Document--50ea3a2869.md) interface's [getElementById()](Web-API-Document-getElementById--c9318a2dca.md) method to get the DOM object representing the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements whose IDs are `userName` and `sendButton`. With these, we can access the properties and methods that provide information about and grant control over these elements.

The [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) object for the "Send" button's [disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/disabled) property is set to `true`, which disables the "Send" button so it can't be clicked. In addition, the user name input field is made the active focus by calling the [focus()](Web-API-HTMLElement-focus--c4cbbd2780.md) method it inherits from [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).

Then [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) is called to add a handler for the `input` event to the user name input. This code looks at the length of the current value of the input; if it's zero, then the "Send" button is disabled if it's not already disabled. Otherwise, the code ensures that the button is enabled.

With this in place, the "Send" button is always enabled whenever the user name input field has a value, and disabled when it's empty.

### HTML

The HTML looks like this:

```html
<p>Please provide the information below. Items marked with "*" are required.</p>
<p>
  <label for="userName" required>Your name:</label>
  <input type="text" id="userName" /> (*)
</p>
<p>
  <label for="userEmail">Email:</label>
  <input type="email" id="userEmail" />
</p>
<input type="button" value="Send" id="sendButton" />
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API)

## See also

### References

- [HTML elements reference](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md)
- [HTML attribute reference](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md)
- [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) reference

### Guides

- [DOM scripting introduction](../learn_web_development/Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md)
