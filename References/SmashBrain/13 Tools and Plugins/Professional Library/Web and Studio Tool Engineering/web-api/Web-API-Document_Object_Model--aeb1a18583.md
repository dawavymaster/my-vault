---
title: MDN — Document Object Model (DOM)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5ece245fcde6151203a3ba0020bed4dcc526bdd5cbca4ea37f7b0be87b4b0f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2381
---

# MDN — Document Object Model (DOM)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [CharacterData](Web-API-CharacterData--b062658bac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_object_model/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_object_model/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://dom.spec.whatwg.org/`

## Reference text

[MDN DefaultAPISidebar — DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

The **Document Object Model** (**DOM**) connects web pages to scripts or programming languages by representing the structure of a document—such as the HTML representing a web page—in memory. Usually it refers to JavaScript, even though modeling HTML, SVG, or XML documents as objects are not part of the core JavaScript language.

The DOM represents a document with a logical tree. Each branch of the tree ends in a node, and each node contains objects. DOM methods allow programmatic access to the tree. With them, you can change the document's structure, style, or content.

Nodes can also have event handlers attached to them. Once an event is triggered, the event handlers get executed.

## Concepts and usage

The Document Object Model (DOM) is a programming interface for web documents.
It represents the page so that programs can change the document structure, style, and content.
The DOM represents the document as nodes and objects;
that way, programming languages can interact with the page.

A web page is a document that can be either displayed in the browser window or as the HTML source. In both cases, it is the same document but the Document Object Model (DOM) representation allows it to be manipulated. As an object-oriented representation of the web page, it can be modified with a scripting language such as JavaScript.

For example, the DOM specifies that the `querySelectorAll` method in this code snippet must return a list of all the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements in the document:

```js
const paragraphs = document.querySelectorAll("p");
// paragraphs[0] is the first <p> element
// paragraphs[1] is the second <p> element, etc.
alert(paragraphs[0].nodeName);
```

All of the properties, methods, and events available for manipulating and creating web pages are organized into objects. For example, the `document` object that represents the document itself, any `table` objects that implement the [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md) DOM interface for accessing HTML tables, and so forth, are all objects.

The DOM is built using multiple APIs that work together.
The core DOM defines the entities
describing any document and the objects within it.
This is expanded upon as needed by other APIs that add new features and capabilities to the DOM.
For example, the [HTML DOM API](Web-API-HTML_DOM_API--7b98315e5a.md) adds support for representing HTML documents to the core DOM,
and the SVG API adds support for representing SVG documents.

### What is a DOM tree?

A **DOM tree** is a [tree structure](https://en.wikipedia.org/wiki/Tree_structure) whose nodes represent an HTML or XML document's contents. Each HTML or XML document has a DOM tree representation. For example, consider the following document:

```html
<html lang="en">
  <head>
    <title>My Document</title>
  </head>
  <body>
    <h1>Header</h1>
    <p>Paragraph</p>
  </body>
</html>
```

It has a DOM tree that looks like this:

[Source image: The DOM as a tree-like representation of a document that has a root and node elements containing content](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/example-dom-tree.svg)

Although the above tree is similar to the above document's DOM tree, they're not identical, as the actual DOM tree preserves [whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md).

When a web browser parses an HTML document, it builds a DOM tree and then uses it to display the document.

### DOM and JavaScript

The previous short example, like nearly all examples, is [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md). That is to say, it is _written_ in JavaScript, but _uses_ the DOM to access the document and its elements. The DOM is not a programming language, but without it, the JavaScript language wouldn't have any model or notion of web pages, HTML documents, SVG documents, and their component parts. The document as a whole, the head, tables within the document, table headers, text within the table cells, and all other elements in a document are parts of the document object model for that document. They can all be accessed and manipulated using the DOM and a scripting language like JavaScript.

The DOM is not part of the JavaScript language,
but is instead a Web API used to build websites.
JavaScript can also be used in other contexts.
For example, Node.js runs JavaScript programs on a computer,
but provides a different set of APIs,
and the DOM API is not a core part of the Node.js runtime.

The DOM was designed to be independent of any particular programming language, making the structural representation of the document available from a single, consistent API.
Even if most web developers will only use the DOM through JavaScript, implementations of the DOM can be built for any language, as this Python example demonstrates:

```python
# Python DOM example
import xml.dom.minidom as m
doc = m.parse(r"C:\Projects\Py\chap1.xml")
doc.nodeName # DOM property of document object
p_list = doc.getElementsByTagName("para")
```

For more information on what technologies are involved in writing JavaScript on the web, see [JavaScript technologies overview](../web-javascript/Web-JavaScript-Reference-JavaScript_technologies_overview--a0dc4efe24.md).

### Accessing the DOM

You don't have to do anything special to begin using the DOM.
You use the API directly in JavaScript from within what is called a _script_, a program run by a browser.

When you create a script, whether inline in a `<script>` element or included in the web page, you can immediately begin using the API for the [document](Web-API-Document--50ea3a2869.md) or [window](Web-API-Window--0813be973f.md) objects to manipulate the document itself, or any of the various elements in the web page (the descendant elements of the document). Your DOM programming may be something as simple as the following example, which displays a message on the console by using the [console.log()](Web-API-console-log_static--e8f16ac90e.md) function:

```html
<body onload="console.log('Welcome to my home page!');">
  …
</body>
```

As it is generally not recommended to mix the structure of the page (written in HTML)
and manipulation of the DOM (written in JavaScript),
the JavaScript parts will be grouped together here,
and separated from the HTML.

For example, the following function creates a new [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element,
adds text to that element,
and then adds it to the tree for the document:

```html
<html lang="en">
  <head> </head>
  <body>
    <script>
      // create a couple of elements in an otherwise empty HTML page
      const heading = document.createElement("h1");
      const headingText = document.createTextNode("Big Head!");
      heading.appendChild(headingText);
      document.body.appendChild(heading);
    </script>
  </body>
</html>
```

## DOM interfaces

The following are all interfaces defined by the DOM specification:

- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
- [AbortSignal](Web-API-AbortSignal--c81bb27051.md)
- [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md)
- [Attr](Web-API-Attr--cccf5b5864.md)
- [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection)
- [CharacterData](Web-API-CharacterData--b062658bac.md)
- [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment)
- [CustomEvent](Web-API-CustomEvent--12f297fc2b.md)
- [Document](Web-API-Document--50ea3a2869.md)
- [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md)
- [DocumentType](Web-API-DocumentType--ba83bc53a0.md)
- [DOMError](https://developer.mozilla.org/en-US/docs/Web/API/DOMError) *[deprecated]*
- [DOMException](Web-API-DOMException--e2b088cb9e.md)
- [DOMImplementation](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation)
- [DOMParser](Web-API-DOMParser--0f73b0f75a.md)
- [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md)
- [Element](Web-API-Element--269bf6482f.md)
- [Event](Web-API-Event--dafe6b375e.md)
- [EventTarget](Web-API-EventTarget--2559768534.md)
- [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md)
- [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md)
- [MutationRecord](Web-API-MutationRecord--3267265c84.md)
- [NamedNodeMap](Web-API-NamedNodeMap--5017339028.md)
- [Node](Web-API-Node--b814dc1657.md)
- [NodeIterator](Web-API-NodeIterator--7dfaf734bb.md)
- [NodeList](Web-API-NodeList--2c2c092e66.md)
- [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md)
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
- [Range](Web-API-Range--ab92e795b9.md)
- [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md)
- [StaticRange](Web-API-StaticRange--bf584c6670.md)
- [Text](Web-API-Text--2792566aeb.md)
- [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md)
- [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument)
- [XPathEvaluator](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator)
- [XPathExpression](https://developer.mozilla.org/en-US/docs/Web/API/XPathExpression)
- [XPathResult](Web-API-XPathResult--01eddaee6e.md)
- [XSLTProcessor](https://developer.mozilla.org/en-US/docs/Web/API/XSLTProcessor)

This guide is about the objects and the actual _things_ you can use to manipulate the DOM hierarchy. There are many points where understanding how these work can be confusing. For example, the object representing the HTML `form` element gets its `name` property from the `HTMLFormElement` interface but its `className` property from the `HTMLElement` interface. In both cases, the property you want is in that form object.

But the relationship between objects and the interfaces that they implement in the DOM can be confusing, and so this section attempts to say a little something about the actual interfaces in the DOM specification and how they are made available.

### Interfaces and objects

Many objects implement several different interfaces. The table object, for example, implements a specialized [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md) interface, which includes such methods as `createCaption` and `insertRow`. But since it's also an HTML element, `table` implements the `Element` interface described in the DOM [Element](Web-API-Element--269bf6482f.md) Reference chapter. And finally, since an HTML element is also, as far as the DOM is concerned, a node in the tree of nodes that make up the object model for an HTML or XML page, the table object also implements the more basic `Node` interface, from which `Element` derives.

When you get a reference to a `table` object, as in the following example, you routinely use all three of these interfaces interchangeably on the object, perhaps without knowing it.

```js
const table = document.getElementById("table");
const tableAttrs = table.attributes; // Node/Element interface
for (const attr of tableAttrs) {
  // HTMLTableElement interface: border attribute
  if (attr.nodeName.toLowerCase() === "border") {
    table.border = "1";
  }
}
// HTMLTableElement interface: summary attribute
table.summary = "note: increased border";
```

### Fundamental data types

This page tries to describe the various objects and types in simple terms. But there are a number of different data types being passed around the API that you should be aware of.

> [!NOTE]
> Because the vast majority of code that uses the DOM revolves around manipulating HTML documents, it's common to refer to the nodes in the DOM as **elements**, although strictly speaking not every node is an element.

The following table briefly describes these data types.

<table class="standard-table">
  <thead>
    <tr>
      <th>Data type (Interface)</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[Document](Web-API-Document--50ea3a2869.md)</td>
      <td>
        When a member returns an object of type <code>document</code> (e.g., the
        <code>ownerDocument</code> property of an element returns the
        <code>document</code> to which it belongs), this object is the root
        <code>document</code> object itself. The
        <a href="Web-API-Document--50ea3a2869.md">DOM <code>document</code> Reference</a>
        chapter describes the <code>document</code> object.
      </td>
    </tr>
    <tr>
      <td>[Node](Web-API-Node--b814dc1657.md)</td>
      <td>
        Every object located within a document is a node of some kind. In an
        HTML document, an object can be an element node but also a text node or
        attribute node.
      </td>
    </tr>
    <tr>
      <td>[Element](Web-API-Element--269bf6482f.md)</td>
      <td>
        The <code>element</code> type is based on <code>node</code>. It refers
        to an element or a node of type <code>element</code> returned by a
        member of the DOM API. Rather than saying, for example, that the
        [document.createElement()](Web-API-Document-createElement--9564d3a467.md) method returns an
        object reference to a <code>node</code>, we just say that this method
        returns the <code>element</code> that has just been created in the DOM.
        <code>element</code> objects implement the DOM
        <code>Element</code> interface and also the more basic
        <code>Node</code> interface, both of which are included together in this
        reference. In an HTML document, elements are further enhanced by the
        HTML DOM API's [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface as well as
        other interfaces describing capabilities of specific kinds of elements
        (for instance, [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md) for
        [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) elements).
      </td>
    </tr>
    <tr>
      <td>[Attr](Web-API-Attr--cccf5b5864.md)</td>
      <td>
        When an <code>attribute</code> is returned by a member (e.g., by the
        <code>createAttribute()</code> method), it is an object reference that
        exposes a special (albeit small) interface for attributes. Attributes
        are nodes in the DOM just like elements are, though you may rarely use
        them as such.
      </td>
    </tr>
  </tbody>
</table>

There are also some common terminology considerations to keep in mind. It's common to refer to any [Attr](Web-API-Attr--cccf5b5864.md) node as an `attribute`, for example, and to refer to an array of DOM nodes as a `nodeList`. You'll find these terms and others to be introduced and used throughout the documentation.

The `document` and `window` objects are the objects whose interfaces you generally use most often in DOM programming. In simple terms, the `window` object represents something like the browser, and the `document` object is the root of the document itself. `Element` inherits from the generic `Node` interface, and together these two interfaces provide many of the methods and properties you use on individual elements. These elements may also have specific interfaces for dealing with the kind of data those elements hold, as in the `table` object example in the previous section.

### Obsolete DOM interfaces

The Document Object Model has been highly simplified. To achieve this, the following interfaces in the different DOM level 3 or earlier specifications have been removed. They are no longer available to web developers.

- `DOMConfiguration`
- `DOMErrorHandler`
- `DOMImplementationList`
- `DOMImplementationRegistry`
- `DOMImplementationSource`
- `DOMLocator`
- `DOMObject`
- `DOMSettableTokenList`
- `DOMUserData`
- `ElementTraversal`
- `Entity`
- `EntityReference`
- `NameList`
- `Notation`
- `TypeInfo`
- `UserDataHandler`

## HTML DOM

A document containing HTML is described using the [Document](Web-API-Document--50ea3a2869.md) interface, which is extended by the HTML specification to include various HTML-specific features. In particular, the [Element](Web-API-Element--269bf6482f.md) interface is enhanced to become [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) and various subclasses, each representing one of (or a family of closely related) elements.

The HTML DOM API provides access to various browser features such as tabs and windows, CSS styles and stylesheets, browser history, etc. These interfaces are discussed further in the [HTML DOM API](Web-API-HTML_DOM_API--7b98315e5a.md) documentation.

## SVG DOM

Similarly, a document containing SVG is also described using the [Document](Web-API-Document--50ea3a2869.md) interface, which is extended by the SVG specification to include various SVG-specific features. In particular, the [Element](Web-API-Element--269bf6482f.md) interface is enhanced to become [SVGElement](Web-API-SVGElement--3f498e5b8b.md) and various subclasses, each representing an element or a family of closely related elements. These interfaces are discussed further in the [SVG API](Web-API-SVG_API--48bd6cf0f6.md) documentation.

## Examples

### Setting text content

This example uses a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element containing a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements. When the user clicks the first button we set some text in the `<textarea>`. When the user clicks the second button we clear the text. We use:

- [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) to access the `<textarea>` and the button
- [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for button clicks
- [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) to set and clear the text.

#### HTML

```html
<div class="container">
  <textarea class="story"></textarea>
  <button id="set-text" type="button">Set text content</button>
  <button id="clear-text" type="button">Clear text content</button>
</div>
```

#### CSS

```css
.container {
  display: flex;
  gap: 0.5rem;
  flex-direction: column;
}

button {
  width: 200px;
}
```

#### JavaScript

```js
const story = document.querySelector(".story");

const setText = document.querySelector("#set-text");
setText.addEventListener("click", () => {
  story.textContent = "It was a dark and stormy night...";
});

const clearText = document.querySelector("#clear-text");
clearText.addEventListener("click", () => {
  story.textContent = "";
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

### Adding a child element

This example uses a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element containing a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements. When the user clicks the first button we create a new element and add it as a child of the `<div>`. When the user clicks the second button we remove the child element. We use:

- [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) to access the `<div>` and the buttons
- [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for button clicks
- [Document.createElement](Web-API-Document-createElement--9564d3a467.md) to create the element
- [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md) to add the child
- [Node.removeChild()](Web-API-Node-removeChild--aabdaded22.md) to remove the child.

#### HTML

```html
<div class="container">
  <div class="parent">parent</div>
  <button id="add-child" type="button">Add a child</button>
  <button id="remove-child" type="button">Remove child</button>
</div>
```

#### CSS

```css
.container {
  display: flex;
  gap: 0.5rem;
  flex-direction: column;
}

button {
  width: 100px;
}

div.parent {
  border: 1px solid black;
  padding: 5px;
  width: 100px;
  height: 100px;
}

div.child {
  border: 1px solid red;
  margin: 10px;
  padding: 5px;
  width: 80px;
  height: 60px;
  box-sizing: border-box;
}
```

#### JavaScript

```js
const parent = document.querySelector(".parent");

const addChild = document.querySelector("#add-child");
addChild.addEventListener("click", () => {
  // Only add a child if we don't already have one
  // in addition to the text node "parent"
  if (parent.childNodes.length > 1) {
    return;
  }
  const child = document.createElement("div");
  child.classList.add("child");
  child.textContent = "child";
  parent.appendChild(child);
});

const removeChild = document.querySelector("#remove-child");
removeChild.addEventListener("click", () => {
  const child = document.querySelector(".child");
  parent.removeChild(child);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

### Reading and modifying the tree

Suppose the author wants to change the header of the document in [What is a DOM tree?](#what_is_a_dom_tree) and write two paragraphs instead of one. The following script would do the job:

#### HTML

```html
<html lang="en">
  <head>
    <title>My Document</title>
  </head>
  <body>
    <input type="button" value="Change this document." />
    <h2>Header</h2>
    <p>Paragraph</p>
  </body>
</html>
```

#### JavaScript

```js
document.querySelector("input").addEventListener("click", () => {
  // document.getElementsByTagName("h2") returns a NodeList of the <h2>
  // elements in the document, and the first is number 0:
  const header = document.getElementsByTagName("h2").item(0);

  // The firstChild of the header is a Text node:
  header.firstChild.data = "A dynamic document";

  // Now header is "A dynamic document".

  // Access the first paragraph
  const para = document.getElementsByTagName("p").item(0);
  para.firstChild.data = "This is the first paragraph.";

  // Create a new Text node for the second paragraph
  const newText = document.createTextNode("This is the second paragraph.");

  // Create a new Element to be the second paragraph
  const newElement = document.createElement("p");

  // Put the text in the paragraph
  newElement.appendChild(newText);

  // Put the paragraph on the end of the document by appending it to
  // the body (which is the parent of para)
  para.parentNode.appendChild(newElement);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

### Creating a tree

You can create the tree in [What is a DOM tree?](#what_is_a_dom_tree) entirely in JavaScript too.

```js
const root = document.createElement("html");
root.lang = "en";

const head = document.createElement("head");
const title = document.createElement("title");
title.appendChild(document.createTextNode("My Document"));
head.appendChild(title);

const body = document.createElement("body");
const header = document.createElement("h1");
header.appendChild(document.createTextNode("Header"));
const paragraph = document.createElement("p");
paragraph.appendChild(document.createTextNode("Paragraph"));
body.appendChild(header);
body.appendChild(paragraph);

root.appendChild(head);
root.appendChild(body);
```

### Event Propagation

This example demonstrates how events fire and are handled in the DOM in a very simple way. When the BODY of this HTML document loads, an event listener is registered with the top row of the TABLE. The event listener handles the event by executing the function stopEvent, which changes the value in the bottom cell of the table.

However, stopEvent also calls an event object method, [event.stopPropagation](https://developer.mozilla.org/en-US/docs/Web/API/event/stopPropagation), which keeps the event from bubbling any further up into the DOM. Note that the table itself has an [onclick](Web-API-Element-click_event--d744aafd10.md) event handler that ought to display a message when the table is clicked. But the stopEvent method has stopped propagation, and so after the data in the table is updated, the event phase is effectively ended, and an alert box is displayed to confirm this.

```html
<table id="t-daddy">
  <tbody>
    <tr id="tbl1">
      <td id="c1">one</td>
    </tr>
    <tr>
      <td id="c2">two</td>
    </tr>
  </tbody>
</table>
```

```css
#t-daddy {
  border: 1px solid red;
}

#c1 {
  background-color: pink;
}
```

```js
function stopEvent(event) {
  const c2 = document.getElementById("c2");
  c2.textContent = "hello";

  // this ought to keep t-daddy from getting the click.
  event.stopPropagation();
  console.log("event propagation halted.");
}

const elem = document.getElementById("tbl1");
elem.addEventListener("click", stopEvent);

document.getElementById("t-daddy").addEventListener("click", () => {
  console.log("t-daddy clicked");
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

### Displaying event object properties

This example uses DOM methods to display all the properties of the [click](Web-API-Element-click_event--d744aafd10.md) event object and their values in a table. It also shows a useful technique of using a [`for...in`](../web-javascript/Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loop to iterate over the properties of an object to get their values.

The properties of event objects differs greatly between browsers, the [WHATWG DOM Standard](https://dom.spec.whatwg.org/) lists the standard properties, however many browsers have extended these greatly.

Put the following code into a blank text file and load it into a variety of browsers, you'll be surprised at the different number and names of properties. You might also like to add some elements in the page and call this function from different event handlers.

```html
<h1>Properties of the DOM <span id="eventType"></span> Event Object</h1>
```

```css
table {
  border-collapse: collapse;
  margin-top: 2em;
}
thead {
  font-weight: bold;
}
td {
  padding: 2px 10px;
}

.odd {
  background-color: #efdfef;
}
.even {
  background-color: white;
}
```

```js
function showEventProperties(event) {
  function addCell(row, text) {
    const cell = row.insertCell(-1);
    cell.appendChild(document.createTextNode(text));
  }

  document.getElementById("eventType").textContent = event.type;

  const table = document.createElement("table");
  const thead = table.createTHead();
  let row = thead.insertRow(-1);
  const labelList = ["#", "Property", "Value"];
  const len = labelList.length;

  for (let i = 0; i < len; i++) {
    addCell(row, labelList[i]);
  }

  const tbody = document.createElement("tbody");
  table.appendChild(tbody);

  for (const p in event) {
    row = tbody.insertRow(-1);
    row.className = row.rowIndex % 2 ? "odd" : "even";
    addCell(row, row.rowIndex);
    addCell(row, p);
    addCell(row, event[p]);
  }

  document.body.appendChild(table);
}

window.addEventListener("click", showEventProperties);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

## See also

- [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md)
- [HTML DOM API](Web-API-HTML_DOM_API--7b98315e5a.md)
- [SVG API](Web-API-SVG_API--48bd6cf0f6.md)
