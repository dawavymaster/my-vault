---
title: MDN — Document
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38c8b3336059e8bfba75e1b1bd05f704b159ffcc3e113708bb3daa588646155e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2291
---

# MDN — Document

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [DOMQuad](Web-API-DOMQuad--348fa29369.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Document`

## Reference text

The **`Document`** interface represents any web page loaded in the browser and serves as an entry point into the web page's content, which is the [DOM tree](Web-API-Document_Object_Model--aeb1a18583.md).

The DOM tree includes elements such as [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) and [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), among [many others](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md). It provides functionality globally to the document, like how to obtain the page's URL and create new elements in the document.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document)

The `Document` interface describes the common properties and methods for any kind of document. Depending on the document's type (e.g., [HTML](../web-html/Web-HTML--861c0fcac6.md), [XML](https://developer.mozilla.org/en-US/docs/Web/XML), SVG, …), a larger API is available: HTML documents, served with the `"text/html"` content type, also implement the [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument) interface, whereas XML and SVG documents implement the [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument) interface.

## Constructor

- [Document()](https://developer.mozilla.org/en-US/docs/Web/API/Document/Document)
  - : Creates a new `Document` object.

## Instance properties

_This interface also inherits from the [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md) interfaces._

- [Document.activeElement](Web-API-Document-activeElement--321982e57d.md) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) that currently has focus.
- [Document.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeViewTransition) *[read-only]*
  - : Returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) instance representing the [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) currently active on the document, or `null` if there is no active view transition.
- [Document.adoptedStyleSheets](Web-API-Document-adoptedStyleSheets--5d47095134.md)
  - : Add an array of constructed stylesheets to be used by the document.
    These stylesheets may also be shared with shadow DOM subtrees of the same document.
- [Document.body](https://developer.mozilla.org/en-US/docs/Web/API/Document/body)
  - : Returns the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) or [frameset](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frameset) node of the current document.
- [Document.characterSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet) *[read-only]*
  - : Returns the character set being used by the document.
- [Document.childElementCount](https://developer.mozilla.org/en-US/docs/Web/API/Document/childElementCount) *[read-only]*
  - : Returns the number of child elements of the current document.
- [Document.children](https://developer.mozilla.org/en-US/docs/Web/API/Document/children) *[read-only]*
  - : Returns the child elements of the current document.
- [Document.compatMode](https://developer.mozilla.org/en-US/docs/Web/API/Document/compatMode) *[read-only]*
  - : Indicates whether the document is rendered in _quirks_ or _strict_ mode.
- [Document.contentType](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) *[read-only]*
  - : Returns the Content-Type from the MIME Header of the current document.
- [Document.currentScript](https://developer.mozilla.org/en-US/docs/Web/API/Document/currentScript) *[read-only]*
  - : Returns the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element whose script is currently being processed and [isn't a JavaScript module](https://github.com/whatwg/html/issues/997).
- [Document.customElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/Document/customElementRegistry) *[read-only]*
  - : The [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object associated with this document, or `null` if one has not been set.
- [Document.doctype](https://developer.mozilla.org/en-US/docs/Web/API/Document/doctype) *[read-only]*
  - : Returns the Document Type Definition (DTD) of the current document.
- [Document.documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) that is a direct child of the document. For HTML documents, this is normally the [HTMLHtmlElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHtmlElement) object representing the document's [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element.
- [Document.documentURI](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentURI) *[read-only]*
  - : Returns the document location as a string.
- [Document.embeds](https://developer.mozilla.org/en-US/docs/Web/API/Document/embeds) *[read-only]*
  - : Returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of the embedded [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) elements in the document.
- [Document.featurePolicy](https://developer.mozilla.org/en-US/docs/Web/API/Document/featurePolicy) *[experimental]* *[read-only]* [Upstream template: non-standard_inline]
  - : Returns the [FeaturePolicy](https://developer.mozilla.org/en-US/docs/Web/API/FeaturePolicy) interface with the feature policies applied to the document.
- [Document.firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Document/firstElementChild) *[read-only]*
  - : Returns the first child element of the current document.
- [Document.fonts](https://developer.mozilla.org/en-US/docs/Web/API/Document/fonts) *[read-only]*
  - : Returns the [FontFaceSet](Web-API-FontFaceSet--82dc585964.md) interface of the current document.
- [Document.forms](Web-API-Document-forms--e5a5a790e6.md) *[read-only]*
  - : Returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) elements in the document.
- [Document.fragmentDirective](https://developer.mozilla.org/en-US/docs/Web/API/Document/fragmentDirective) *[read-only]*
  - : Returns the [FragmentDirective](https://developer.mozilla.org/en-US/docs/Web/API/FragmentDirective) for the current document.
- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md) *[read-only]*
  - : The element that's currently in fullscreen mode for this document.
- [Document.head](https://developer.mozilla.org/en-US/docs/Web/API/Document/head) *[read-only]*
  - : Returns the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) element of the current document.
- [Document.hidden](https://developer.mozilla.org/en-US/docs/Web/API/Document/hidden) *[read-only]*
  - : Returns a Boolean value indicating if the page is considered hidden or not.
- [Document.images](https://developer.mozilla.org/en-US/docs/Web/API/Document/images) *[read-only]*
  - : Returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of the images in the document.
- [Document.implementation](https://developer.mozilla.org/en-US/docs/Web/API/Document/implementation) *[read-only]*
  - : Returns the DOM implementation associated with the current document.
- [Document.lastElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Document/lastElementChild) *[read-only]*
  - : Returns the last child element of the current document.
- [Document.links](https://developer.mozilla.org/en-US/docs/Web/API/Document/links) *[read-only]*
  - : Returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of the hyperlinks in the document.
- [Document.pictureInPictureElement](Web-API-Document-pictureInPictureElement--fc138334cf.md) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) currently being presented in picture-in-picture mode in this document.
- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled) *[read-only]*
  - : Returns true if the picture-in-picture feature is enabled.
- [Document.plugins](https://developer.mozilla.org/en-US/docs/Web/API/Document/plugins) *[read-only]*
  - : Returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of the available plugins.
- [Document.pointerLockElement](Web-API-Document-pointerLockElement--9683cefd80.md) *[read-only]*
  - : Returns the element set as the target for mouse events while the pointer is locked. `null` if lock is pending, pointer is unlocked, or if the target is in another document.
- [Document.prerendering](Web-API-Document-prerendering--f409d059ab.md) *[read-only]* *[experimental]*
  - : Returns a boolean that indicates whether the document is currently in the process of prerendering, as initiated via the [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md).
- [Document.scripts](https://developer.mozilla.org/en-US/docs/Web/API/Document/scripts) *[read-only]*
  - : Returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements in the document.
- [Document.scrollingElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollingElement) *[read-only]*
  - : Returns a reference to the [Element](Web-API-Element--269bf6482f.md) that scrolls the document.
- [Document.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets) *[read-only]*
  - : Returns a [StyleSheetList](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheetList) of [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) objects for stylesheets explicitly linked into, or embedded in a document.
- [Document.timeline](https://developer.mozilla.org/en-US/docs/Web/API/Document/timeline) *[read-only]*
  - : Returns timeline as a special instance of [DocumentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline) that is automatically created on page load.
- [Document.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilityState) *[read-only]*
  - : Returns a `string` denoting the visibility state of the document. Possible values are `visible`, `hidden`, and `unloaded`.

### Extensions for HTMLDocument

_The `Document` interface for HTML documents inherits from the [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument) interface or is extended for such documents._

- [Document.cookie](Web-API-Document-cookie--d7837dab31.md)
  - : Returns a semicolon-separated list of the cookies for that document or sets a single cookie.
- [Document.defaultView](https://developer.mozilla.org/en-US/docs/Web/API/Document/defaultView) *[read-only]*
  - : Returns a reference to the window object.
- [Document.designMode](https://developer.mozilla.org/en-US/docs/Web/API/Document/designMode)
  - : Gets/sets the ability to edit the whole document.
- [Document.dir](https://developer.mozilla.org/en-US/docs/Web/API/Document/dir)
  - : Gets/sets directionality (rtl/ltr) of the document.
- [Document.fullscreenEnabled](Web-API-Document-fullscreenEnabled--b261e985c1.md) *[read-only]*
  - : Indicates whether fullscreen mode is available.
- [Document.lastModified](Web-API-Document-lastModified--895e9ddca7.md) *[read-only]*
  - : Returns the date on which the document was last modified.
- [Document.location](https://developer.mozilla.org/en-US/docs/Web/API/Document/location) *[read-only]*
  - : Returns the URI of the current document.
- [Document.readyState](https://developer.mozilla.org/en-US/docs/Web/API/Document/readyState) *[read-only]*
  - : Returns loading status of the document.
- [Document.referrer](Web-API-Document-referrer--67570b8b30.md) *[read-only]*
  - : Returns the URI of the page that linked to this page.
- [Document.title](https://developer.mozilla.org/en-US/docs/Web/API/Document/title)
  - : Sets or gets the title of the current document.
- [Document.URL](https://developer.mozilla.org/en-US/docs/Web/API/Document/URL) *[read-only]*
  - : Returns the document location as a string.
- Named properties
  - : Some elements in the document are also exposed as properties:
    - For each [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), and [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element, its `name` (if non-empty) is exposed.
      For example, if the document contains `<form name="my_form">`, then `document["my_form"]` (and its equivalent `document.my_form`) returns a reference to that element.
    - For each [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element, its `id` (if non-empty) is exposed.
    - For each [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element with non-empty `name`, its `id` (if non-empty) is exposed.

    If a property corresponds to a single element, that element is directly returned. If that single element is an iframe, then its [contentWindow](Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md) is returned instead. If the property corresponds to multiple elements, then an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) is returned containing all of them.

### Deprecated properties

- [Document.alinkColor](https://developer.mozilla.org/en-US/docs/Web/API/Document/alinkColor) *[deprecated]*
  - : Returns or sets the color of active links in the document body.
- [Document.all](https://developer.mozilla.org/en-US/docs/Web/API/Document/all) *[read-only]* *[deprecated]*
  - : Provides access to all elements in the document — it returns an [HTMLAllCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAllCollection) rooted at the document node. This is a legacy, non-standard property and should not be used.
- [Document.anchors](https://developer.mozilla.org/en-US/docs/Web/API/Document/anchors) *[deprecated]* *[read-only]*
  - : Returns a list of all of the anchors in the document.
- [Document.applets](https://developer.mozilla.org/en-US/docs/Web/API/Document/applets) *[deprecated]* *[read-only]*
  - : Returns an empty [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md). Legacy property that used to return the list of applets within a document.
- [Document.bgColor](https://developer.mozilla.org/en-US/docs/Web/API/Document/bgColor) *[deprecated]*
  - : Gets/sets the background color of the current document.
- [Document.charset](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet) *[deprecated]* *[read-only]*
  - : Alias of [Document.characterSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet). Use this property instead.
- [Document.domain](https://developer.mozilla.org/en-US/docs/Web/API/Document/domain) *[deprecated]*
  - : Gets/sets the domain of the current document.
- [Document.fgColor](https://developer.mozilla.org/en-US/docs/Web/API/Document/fgColor) *[deprecated]*
  - : Gets/sets the foreground color, or text color, of the current document.
- [Document.fullscreen](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreen) *[read-only]* *[deprecated]*
  - : Returns `true` when the document is in [fullscreen mode](Web-API-Fullscreen_API--d7f5a06dc0.md).
- [Document.inputEncoding](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet) *[deprecated]* *[read-only]*
  - : Alias of [Document.characterSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet). Use this property instead.
- [Document.lastStyleSheetSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/lastStyleSheetSet) *[deprecated]* *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns the name of the style sheet set that was last enabled. Has the value `null` until the style sheet is changed by setting the value of [selectedStyleSheetSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/selectedStyleSheetSet).
- [Document.linkColor](https://developer.mozilla.org/en-US/docs/Web/API/Document/linkColor) *[deprecated]*
  - : Gets/sets the color of hyperlinks in the document.
- [Document.preferredStyleSheetSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/preferredStyleSheetSet) *[deprecated]* *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns the preferred style sheet set as specified by the page author.
- [Document.rootElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/rootElement) *[read-only]* *[deprecated]*
  - : Like [Document.documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement), but only for [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) root elements. Use this property instead.
- [Document.selectedStyleSheetSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/selectedStyleSheetSet) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns which style sheet set is currently in use.
- [Document.styleSheetSets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheetSets) *[deprecated]* *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns a list of the style sheet sets available on the document.
- [Document.vlinkColor](https://developer.mozilla.org/en-US/docs/Web/API/Document/vlinkColor) *[deprecated]*
  - : Gets/sets the color of visited hyperlinks.
- [Document.xmlEncoding](https://developer.mozilla.org/en-US/docs/Web/API/Document/xmlEncoding) *[read-only]* *[deprecated]*
  - : Returns the encoding as determined by the XML declaration.
- `Document.xmlStandalone` *[deprecated]*
  - : Returns `true` if the XML declaration specifies the document to be standalone (_e.g.,_ An external part of the DTD affects the document's content), else `false`.
- [Document.xmlVersion](https://developer.mozilla.org/en-US/docs/Web/API/Document/xmlVersion) *[deprecated]*
  - : Returns the version number as specified in the XML declaration or `"1.0"` if the declaration is absent.

## Instance methods

_This interface also inherits from the [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md) interfaces._

- [Document.adoptNode()](https://developer.mozilla.org/en-US/docs/Web/API/Document/adoptNode)
  - : Adopt node from an external document.
- [Document.append()](https://developer.mozilla.org/en-US/docs/Web/API/Document/append)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings after the last child of the document.
- [Document.ariaNotify()](Web-API-Document-ariaNotify--762028be3a.md)
  - : Specifies that a given string of text should be announced by a screen reader.
- [Document.browsingTopics()](https://developer.mozilla.org/en-US/docs/Web/API/Document/browsingTopics) [Upstream template: non-standard_inline] *[deprecated]*
  - : Returns a promise that fulfills with an array of objects representing the top topics for the user, one from each of the last three epochs. By default, the method also causes the browser to record the current page visit as observed by the caller, so the page's hostname can later be used in topics calculation. See the [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) for more details.
- `Document.captureEvents()` *[deprecated]*
  - : See [Window.captureEvents](https://developer.mozilla.org/en-US/docs/Web/API/Window/captureEvents).
- [Document.caretPositionFromPoint()](Web-API-Document-caretPositionFromPoint--14e525f16e.md)
  - : Returns a [CaretPosition](https://developer.mozilla.org/en-US/docs/Web/API/CaretPosition) object containing the DOM node containing the caret, and caret's character offset within that node.
- [Document.caretRangeFromPoint()](https://developer.mozilla.org/en-US/docs/Web/API/Document/caretRangeFromPoint) [Upstream template: Non-standard_Inline]
  - : Gets a [Range](Web-API-Range--ab92e795b9.md) object for the document fragment under the specified coordinates.
- [Document.createAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttribute)
  - : Creates a new [Attr](Web-API-Attr--cccf5b5864.md) object and returns it.
- [Document.createAttributeNS()](Web-API-Document-createAttributeNS--500329e515.md)
  - : Creates a new attribute node in a given namespace and returns it.
- [Document.createCDATASection()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createCDATASection)
  - : Creates a new CDATA node and returns it.
- [Document.createComment()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createComment)
  - : Creates a new comment node and returns it.
- [Document.createDocumentFragment()](Web-API-Document-createDocumentFragment--cd99d9f6c5.md)
  - : Creates a new document fragment.
- [Document.createElement()](Web-API-Document-createElement--9564d3a467.md)
  - : Creates a new element with the given tag name.
- [Document.createElementNS()](Web-API-Document-createElementNS--231977e422.md)
  - : Creates a new element with the given tag name and namespace URI.
- [Document.createEvent()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createEvent) *[deprecated]*
  - : Creates an event object.
- [Document.createNodeIterator()](Web-API-Document-createNodeIterator--5b847ec6f7.md)
  - : Creates a [NodeIterator](Web-API-NodeIterator--7dfaf734bb.md) object.
- [Document.createProcessingInstruction()](Web-API-Document-createProcessingInstruction--29e47e4f98.md)
  - : Creates a new [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) object.
- [Document.createRange()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createRange)
  - : Creates a [Range](Web-API-Range--ab92e795b9.md) object.
- [Document.createTextNode()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTextNode)
  - : Creates a text node.
- [Document.createTouch()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTouch) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Creates a [Touch](Web-API-Touch--46f490316e.md) object.
- [Document.createTouchList()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTouchList) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Creates a [TouchList](Web-API-TouchList--2864672eaa.md) object.
- [Document.createTreeWalker()](Web-API-Document-createTreeWalker--df3764319c.md)
  - : Creates a [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md) object.
- [Document.elementFromPoint()](Web-API-Document-elementFromPoint--992867c574.md)
  - : Returns the topmost element at the specified coordinates.
- [Document.elementsFromPoint()](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementsFromPoint)
  - : Returns an array of all elements at the specified coordinates.
- [Document.enableStyleSheetsForSet()](https://developer.mozilla.org/en-US/docs/Web/API/Document/enableStyleSheetsForSet) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Enables the style sheets for the specified style sheet set.
- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
  - : Stops document's fullscreen element from being displayed fullscreen.
- [Document.exitPictureInPicture()](Web-API-Document-exitPictureInPicture--6639a3fa28.md)
  - : Remove the video from the floating picture-in-picture window back to its original container.
- [Document.exitPointerLock()](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPointerLock)
  - : Release the pointer lock.
- [Document.getAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/Document/getAnimations)
  - : Returns an array of all [Animation](Web-API-Animation--17408d4e35.md) objects currently in effect, whose target elements are descendants of the `document`.
- `Document.getBoxQuads()` *[experimental]*
  - : Returns a list of [DOMQuad](Web-API-DOMQuad--348fa29369.md) objects representing the CSS fragments of the node.
- [Document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md)
  - : Returns an object reference to the identified element.
- [Document.getElementsByClassName()](Web-API-Document-getElementsByClassName--cd9408fc37.md)
  - : Returns a list of elements with the given class name.
- [Document.getElementsByTagName()](Web-API-Document-getElementsByTagName--1bbc914679.md)
  - : Returns a list of elements with the given tag name.
- [Document.getElementsByTagNameNS()](Web-API-Document-getElementsByTagNameNS--3c0008212c.md)
  - : Returns a list of elements with the given tag name and namespace.
- [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md)
  - : Returns a [Selection](Web-API-Selection--72c9e5cc5c.md) object representing the range of text selected by the user, or the current position of the caret.
- [Document.hasPrivateToken()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasPrivateToken) *[experimental]*
  - : Returns a promise that fulfills with a boolean indicating whether the browser has a [private state token](Web-API-Private_State_Token_API--728b985d14.md) stored from a particular issuer.
- [Document.hasRedemptionRecord()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasRedemptionRecord) *[experimental]*
  - : Returns a promise that fulfills with a boolean indicating whether the browser has a [redemption record](Web-API-Private_State_Token_API-Using--6df4178117.md) originating from a particular issuer.
- [Document.hasStorageAccess()](Web-API-Document-hasStorageAccess--7c4c88bfd8.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean value indicating whether the document has access to unpartitioned cookies.
- [Document.hasUnpartitionedCookieAccess()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasUnpartitionedCookieAccess)
  - : New name for [Document.hasStorageAccess()](Web-API-Document-hasStorageAccess--7c4c88bfd8.md).
- [Document.importNode()](Web-API-Document-importNode--cf79120407.md)
  - : Returns a clone of a node from an external document.
- [Document.moveBefore()](Web-API-Document-moveBefore--5d33e411c4.md)
  - : Moves a given [Node](Web-API-Node--b814dc1657.md) inside the `Document` DOM node as a direct child, before a given reference node, without removing and then inserting the node.
- [Document.mozSetImageElement()](https://developer.mozilla.org/en-US/docs/Web/API/Document/mozSetImageElement) [Upstream template: Non-standard_Inline]
  - : Allows you to change the element being used as the background image for a specified element ID.
- [Document.prepend()](https://developer.mozilla.org/en-US/docs/Web/API/Document/prepend)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings before the first child of the document.
- [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md)
  - : Returns the first Element node within the document, in document order, that matches the specified selectors.
- [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md)
  - : Returns a list of all the Element nodes within the document that match the specified selectors.
- [Document.releaseCapture()](https://developer.mozilla.org/en-US/docs/Web/API/Document/releaseCapture) [Upstream template: Non-standard_Inline]
  - : Releases the current mouse capture if it's on an element in this document.
- `Document.releaseEvents()` *[deprecated]*
  - : See [Window.releaseEvents()](https://developer.mozilla.org/en-US/docs/Web/API/Window/releaseEvents).
- [Document.replaceChildren()](https://developer.mozilla.org/en-US/docs/Web/API/Document/replaceChildren)
  - : Replaces the existing children of a document with a specified new set of children.
- [Document.requestStorageAccess()](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md)
  - : Allows a document loaded in a third-party context (i.e., embedded in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) to request access to unpartitioned cookies, in cases where user agents by default block access to unpartitioned cookies by sites loaded in a third-party context to improve privacy.
- [Document.requestStorageAccessFor()](https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccessFor) *[deprecated]* [Upstream template: non-standard_inline]
  - : Allows top-level sites to request third-party cookie access on behalf of embedded content originating from another site in the same [related website set](https://privacysandbox.google.com/cookies/related-website-sets-integration).
- [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md)
  - : Starts a new [view transition](https://developer.mozilla.org/en-US/docs/Web/API/View%20Transition%20API) and returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object to represent it.

The `Document` interface is extended with the [XPathEvaluator](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator) interface:

- [Document.createExpression()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createExpression)
  - : Compiles an [`XPathExpression`](https://developer.mozilla.org/en-US/docs/Web/API/XPathExpression) which can then be used for (repeated) evaluations.
- [Document.createNSResolver()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createNSResolver) *[deprecated]*
  - : Returns the input node as-is.
- [Document.evaluate()](Web-API-Document-evaluate--d1d5cdc716.md)
  - : Evaluates an XPath expression.

### Extension for HTML documents

The `Document` interface for HTML documents inherit from the [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument) interface or is extended for such documents:

- [Document.clear()](https://developer.mozilla.org/en-US/docs/Web/API/Document/clear) *[deprecated]*
  - : This method does nothing.
- [Document.close()](https://developer.mozilla.org/en-US/docs/Web/API/Document/close)
  - : Closes a document stream for writing.
- [Document.execCommand()](https://developer.mozilla.org/en-US/docs/Web/API/Document/execCommand) *[deprecated]* [Upstream template: non-standard_inline]
  - : On an editable document, executes a formatting command.
- [Document.getElementsByName()](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByName)
  - : Returns a list of elements with the given name.
- [Document.hasFocus()](Web-API-Document-hasFocus--15352906ed.md)
  - : Returns `true` if the focus is currently located anywhere inside the specified document.
- [Document.open()](Web-API-Document-open--fe51924deb.md)
  - : Opens a document stream for writing.
- [Document.queryCommandEnabled()](https://developer.mozilla.org/en-US/docs/Web/API/Document/queryCommandEnabled) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns true if the formatting command can be executed on the current range.
- `Document.queryCommandIndeterm()` *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns true if the formatting command is in an indeterminate state on the current range.
- [Document.queryCommandState()](https://developer.mozilla.org/en-US/docs/Web/API/Document/queryCommandState) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns true if the formatting command has been executed on the current range.
- [Document.queryCommandSupported()](https://developer.mozilla.org/en-US/docs/Web/API/Document/queryCommandSupported) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns true if the formatting command is supported on the current range.
- `Document.queryCommandValue()` *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns the current value of the current range for a formatting command.
- [Document.write()](https://developer.mozilla.org/en-US/docs/Web/API/Document/write) *[deprecated]*
  - : Writes text in a document.
- [Document.writeln()](https://developer.mozilla.org/en-US/docs/Web/API/Document/writeln) *[deprecated]*
  - : Writes a line of text in a document.

## Static methods

_This interface also inherits from the [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md) interfaces._

- [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md)
  - : Creates a new `Document` object from a string of HTML in an XSS-safe manner with sanitization.
- [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md)
  - : Creates a new `Document` object from a string of HTML without performing sanitization.
    The string may contain declarative shadow roots.

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface. In addition to the events listed below, many events can bubble from [nodes](Web-API-Node--b814dc1657.md) contained in the document tree.

- [afterscriptexecute](https://developer.mozilla.org/en-US/docs/Web/API/Document/afterscriptexecute_event) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Fired when a static [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element finishes executing its script
- [beforescriptexecute](https://developer.mozilla.org/en-US/docs/Web/API/Document/beforescriptexecute_event) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Fired when a static [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) is about to start executing.
- [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) *[experimental]*
  - : Fired on a prerendered document when it is activated (i.e., the user views the page).
- [securitypolicyviolation](Web-API-Document-securitypolicyviolation_event--91f538e2aa.md)
  - : Fired when a content security policy is violated.
- [visibilitychange](Web-API-Document-visibilitychange_event--5146f1b75c.md)
  - : Fired when the content of a tab has become visible or has been hidden.

### Fullscreen events

- [fullscreenchange](Web-API-Document-fullscreenchange_event--2036945d62.md)
  - : Fired when the `Document` transitions into or out of [fullscreen](Web-API-Fullscreen_API-Guide--435a2c4677.md) mode.
- [fullscreenerror](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenerror_event)
  - : Fired if an error occurs while attempting to switch into or out of [fullscreen](Web-API-Fullscreen_API-Guide--435a2c4677.md) mode.

### Load & unload events

- [DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md)
  - : Fired when the document has been completely loaded and parsed, without waiting for stylesheets, images, and subframes to finish loading.
- [readystatechange](https://developer.mozilla.org/en-US/docs/Web/API/Document/readystatechange_event)
  - : Fired when the [readyState](https://developer.mozilla.org/en-US/docs/Web/API/Document/readyState) attribute of a document has changed.

### Pointer lock events

- [pointerlockchange](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockchange_event)
  - : Fired when the pointer is locked/unlocked.
- [pointerlockerror](https://developer.mozilla.org/en-US/docs/Web/API/Document/pointerlockerror_event)
  - : Fired when locking the pointer failed.

### Scroll events

- [scroll](Web-API-Document-scroll_event--70a73e1bf2.md)
  - : Fired when the document view or an element has been scrolled.
- [scrollend](Web-API-Document-scrollend_event--95695a78cc.md)
  - : Fired when the document view or an element has completed scrolling.
- [scrollsnapchange](Web-API-Document-scrollsnapchange_event--311adbe3fb.md) *[experimental]*
  - : Fired on the scroll container at the end of a scrolling operation when a new scroll snap target has been selected.
- [scrollsnapchanging](Web-API-Document-scrollsnapchanging_event--07bda2ac77.md) *[experimental]*
  - : Fired on the scroll container when the browser determines a new scroll snap target is pending, i.e., it will be selected when the current scroll gesture ends.

### Selection events

- [selectionchange](Web-API-Document-selectionchange_event--6971dcaf48.md)
  - : Fired when the current text selection on a document is changed.

### Bubbled events

Not all events that bubble can reach the `Document` object. Only the following do and can be listened for on the `Document` object:

- `abort`
- [auxclick](Web-API-Element-auxclick_event--7020df6a04.md)
- [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md)
- [beforematch](Web-API-Element-beforematch_event--46add40223.md)
- [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)
- [blur](Web-API-Element-blur_event--6ff9d8d26b.md)
- `cancel`
- [canplay](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md)
- [canplaythrough](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md)
- [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event)
- [contextlost](Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md)
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
- [contextrestored](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextrestored_event)
- [copy](Web-API-Element-copy_event--b579bdcbbe.md)
- [cuechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/cuechange_event)
- [cut](Web-API-Element-cut_event--3d7cac706c.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md)
- [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)
- [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)
- [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)
- [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)
- [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event)
- [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)
- [durationchange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/durationchange_event)
- [emptied](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)
- [ended](Web-API-HTMLMediaElement-ended_event--ad97f45207.md)
- [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event)
- [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)
- [formdata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event)
- [input](Web-API-Element-input_event--250b05ab6d.md)
- [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md)
- [keydown](Web-API-Element-keydown_event--7523c4fd47.md)
- [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event)
- [keyup](Web-API-Element-keyup_event--239c5a6572.md)
- [load](Web-API-HTMLElement-load_event--984fb0bc41.md)
- [loadeddata](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md)
- [loadedmetadata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event)
- [loadstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadstart_event)
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
- [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
- [mouseout](Web-API-Element-mouseout_event--32527dfa98.md)
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [paste](Web-API-Element-paste_event--3cf3d98454.md)
- [pause](Web-API-HTMLMediaElement-pause_event--860dcc798f.md)
- [play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event)
- [playing](Web-API-HTMLMediaElement-playing_event--35065d55ac.md)
- [progress](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/progress_event)
- [ratechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ratechange_event)
- [reset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event)
- [resize](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/resize_event)
- [scroll](Web-API-Element-scroll_event--e0fdf572f6.md)
- [scrollend](Web-API-Element-scrollend_event--69da7c7414.md)
- [securitypolicyviolation](Web-API-Element-securitypolicyviolation_event--03997ae713.md)
- [seeked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeked_event)
- [seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event)
- [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select_event)
- [slotchange](Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md)
- [stalled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event)
- [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md)
- [suspend](Web-API-HTMLMediaElement-suspend_event--cb78db597b.md)
- [timeupdate](Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)
- [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md)
- [volumechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volumechange_event)
- [waiting](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event)
- [wheel](Web-API-Element-wheel_event--4e1097ed75.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document)
