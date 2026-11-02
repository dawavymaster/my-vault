---
title: MDN — Web Components
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_components
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e09c0e8acd51f9dea3e99fcf030e7ce41c9a924bb135dab51954ae28031453fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1375
---

# MDN — Web Components

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: CustomElementRegistry() constructor](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [CustomElementRegistry: initialize() method](Web-API-CustomElementRegistry-initialize--c4c520768c.md) · [CustomStateSet](Web-API-CustomStateSet--c131601623.md) · [Document](Web-API-Document--50ea3a2869.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_components/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_components/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['html.elements.template', 'api.ShadowRoot']`

## Reference text

[MDN DefaultAPISidebar — Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)

Web Components is a suite of different technologies allowing you to create reusable custom elements — with their functionality encapsulated away from the rest of your code — and utilize them in your web apps.

## Concepts and usage

As developers, we all know that reusing code as much as possible is a good idea. This has traditionally not been so easy for custom markup structures — think of the complex HTML (and associated style and script) you've sometimes had to write to render custom UI controls, and how using them multiple times can turn your page into a mess if you are not careful.

Web Components aims to solve such problems — it consists of three main technologies, which can be used together to create versatile custom elements with encapsulated functionality that can be reused with less risk of naming and styling collisions:

- **Custom elements**
  - : A set of JavaScript APIs that allow you to define custom elements and their behavior, which can then be used as desired in your user interface.
- **Shadow DOM**
  - : A mechanism for attaching an encapsulated "shadow" DOM tree to an element, either imperatively via JavaScript APIs or declaratively in HTML.
    This allows you to keep an element's features private, so their styles and IDs don't collide with other parts of the document.
- **HTML templates**
  - : The [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) and [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements enable you to write markup templates that are not displayed in the rendered page. These can then be reused multiple times as the basis of a custom element's structure.

The basic approach for implementing a web component generally looks something like this:

1. Create a class in which you specify your web component functionality, using the [class](../web-javascript/Web-JavaScript-Reference-Classes--c65d330ac0.md) syntax.
2. Register your new custom element using the [CustomElementRegistry.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md) method, passing it the element name to be defined, the class or function in which its functionality is specified, and optionally, what element it inherits from. You can register on the global registry via [Window.customElements](https://developer.mozilla.org/en-US/docs/Web/API/Window/customElements), or create a [scoped registry](Web-API-Web_components-Using_custom_elements--210be53cd4.md) using the [CustomElementRegistry()](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) constructor to avoid name conflicts between components.
3. If required, attach a shadow DOM to the custom element using [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) method. Add child elements, event listeners, etc., to the shadow DOM using regular DOM methods.
4. If required, define an HTML template using [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) and [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md). Again use regular DOM methods to clone the template and attach it to your shadow DOM.
5. Use your custom element wherever you like on your page, just like you would any regular HTML element.

## Guides

- [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
  - : A guide showing how to use the features of custom elements to create simple web components, as well as looking into lifecycle callbacks and some other more advanced features.
- [Using shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
  - : A guide that looks at shadow DOM fundamentals, showing how to attach a shadow DOM to an element, add to the shadow DOM tree, style it, and more.
- [Using templates and slots](Web-API-Web_components-Using_templates_and_slots--35b78cee69.md)
  - : A guide showing how to define a reusable HTML structure using [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) and [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements, and then use that structure inside your web components.

## Reference

### Custom elements

- [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md)
  - : Contains functionality related to custom elements, most notably the [CustomElementRegistry.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md) method used to register new custom elements so they can then be used in your document. The [CustomElementRegistry()](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) constructor can be used to create scoped registries, and the [CustomElementRegistry.initialize()](Web-API-CustomElementRegistry-initialize--c4c520768c.md) method associates a scoped registry with a DOM subtree.
- [Window.customElements](https://developer.mozilla.org/en-US/docs/Web/API/Window/customElements)
  - : Returns a reference to the global `CustomElementRegistry` object.
- [Document.customElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/Document/customElementRegistry)
  - : The [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) associated with the document.
- [Element.customElementRegistry](Web-API-Element-customElementRegistry--0eb5229d6e.md)
  - : The [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) associated with the element.
- [Life cycle callbacks](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
  - : Special callback functions defined inside the custom element's class definition, which affect its behavior:
    - `connectedCallback()`
      - : Invoked when the custom element is first connected to the document's DOM.
    - `disconnectedCallback()`
      - : Invoked when the custom element is disconnected from the document's DOM.
    - `adoptedCallback()`
      - : Invoked when the custom element is moved to a new document.
    - `attributeChangedCallback()`
      - : Invoked when one of the custom element's attributes is added, removed, or changed.

- Extensions for creating customized built-in elements
  - : The following extensions are defined:
    - The [`is`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/is) global HTML attribute
      - : Allows you to specify that a standard HTML element should behave like a registered customized built-in element.
    - The "is" option of the [Document.createElement()](Web-API-Document-createElement--9564d3a467.md) method
      - : Allows you to create an instance of a standard HTML element that behaves like a given registered customized built-in element.

- CSS pseudo-classes
  - : Pseudo-classes relating specifically to custom elements:
    - [:defined](../web-css/Web-CSS-Reference-Selectors--defined--f1e6003e52.md)
      - : Matches any element that is defined, including built-in elements and custom elements defined with `CustomElementRegistry.define()`.
    - [:host](../web-css/Web-CSS-Reference-Selectors--host--38d10f8446.md)
      - : Selects the shadow host of the [shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) containing the CSS it is used inside.
    - [:host()](../web-css/Web-CSS-Reference-Selectors--host--38d10f8446.md)
      - : Selects the shadow host of the [shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) containing the CSS it is used inside (so you can select a custom element from inside its shadow DOM) — but only if the selector given as the function's parameter matches the shadow host.
    - [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
      - : Selects the shadow host of the [shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) containing the CSS it is used inside (so you can select a custom element from inside its shadow DOM) — but only if the selector given as the function's parameter matches the shadow host's ancestor(s) in the place it sits inside the DOM hierarchy.
    - [:state()](../web-css/Web-CSS-Reference-Selectors--state--442a3a76b5.md)
      - : Matches custom elements that are in a specified custom state.
        More precisely, it matches anonymous custom elements where the specified state is present in the element's [CustomStateSet](Web-API-CustomStateSet--c131601623.md).

- CSS pseudo-elements
  - : Pseudo-elements relating specifically to custom elements:
    - [::part](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md)
      - : Represents any element within a [shadow tree](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) that has a matching [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute.

### Shadow DOM

- [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md)
  - : Represents the root node of a shadow DOM subtree.
- [ShadowRoot.customElementRegistry](Web-API-ShadowRoot-customElementRegistry--0af898fe28.md)
  - : The [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) associated with the shadow root. Can be set via the `customElementRegistry` option of [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or later using [CustomElementRegistry.initialize()](Web-API-CustomElementRegistry-initialize--c4c520768c.md).
- [Element](Web-API-Element--269bf6482f.md) extensions
  - : Extensions to the `Element` interface related to shadow DOM:
    - The [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) method attaches a shadow DOM tree to the specified element.
    - The [Element.shadowRoot](Web-API-Element-shadowRoot--b736c65181.md) property returns the shadow root attached to the specified element, or `null` if there is no shadow root attached.

- Relevant [Node](Web-API-Node--b814dc1657.md) additions
  - : Additions to the `Node` interface relevant to shadow DOM:
    - The [Node.getRootNode()](Web-API-Node-getRootNode--5ba841a814.md) method returns the context object's root, which optionally includes the shadow root if it is available.
    - The [Node.isConnected](https://developer.mozilla.org/en-US/docs/Web/API/Node/isConnected) property returns a boolean indicating whether or not the Node is connected (directly or indirectly) to the context object, e.g., the [Document](Web-API-Document--50ea3a2869.md) object in the case of the normal DOM, or the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) in the case of a shadow DOM.

- [Event](Web-API-Event--dafe6b375e.md) extensions
  - : Extensions to the `Event` interface related to shadow DOM:
    - [Event.composed](Web-API-Event-composed--ccdec89d25.md)
      - : Returns `true` if the event will propagate across the shadow DOM boundary into the standard DOM, otherwise `false`.
    - [Event.composedPath](Web-API-Event-composedPath--69607e9b3f.md)
      - : Returns the event's path (objects on which listeners will be invoked). This does not include nodes in shadow trees if the shadow root was created with [ShadowRoot.mode](Web-API-ShadowRoot-mode--2d105d6d07.md) closed.

### HTML templates

- [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)
  - : Contains an HTML fragment that is not rendered when a containing document is initially loaded, but can be displayed at runtime using JavaScript, mainly used as the basis of custom element structures. The associated DOM interface is [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md).
- [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md)
  - : A placeholder inside a web component that you can fill with your own markup, which lets you create separate DOM trees and present them together. The associated DOM interface is [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md).
- The [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) global HTML attribute
  - : Assigns a slot in a shadow DOM shadow tree to an element.
- [Element.assignedSlot](Web-API-Element-assignedSlot--d8dc5e4e7c.md)
  - : A read-only attribute which returns a reference to the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) in which this element is inserted.
- [Text.assignedSlot](https://developer.mozilla.org/en-US/docs/Web/API/Text/assignedSlot)
  - : A read-only attribute which returns a reference to the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) in which this text node is inserted.
- [Element](Web-API-Element--269bf6482f.md) extensions
  - : Extensions to the `Element` interface related to slots:
    - [Element.slot](Web-API-Element-slot--1ead5e3c51.md)
      - : Returns the name of the shadow DOM slot attached to the element.

- CSS pseudo-elements
  - : Pseudo-elements relating specifically to slots:
    - [::slotted](../web-css/Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)
      - : Matches any content that is inserted into a slot.

- The [slotchange](Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md) event
  - : Fired on an [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) instance ([slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element) when the node(s) contained in that slot change.

## Examples

We are building up a number of examples in our [web-components-examples](https://github.com/mdn/web-components-examples) GitHub repo. More will be added as time goes on.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)
