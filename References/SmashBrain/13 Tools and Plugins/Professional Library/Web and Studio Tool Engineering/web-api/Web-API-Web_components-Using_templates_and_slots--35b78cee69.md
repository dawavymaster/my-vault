---
title: MDN — Using templates and slots
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f5008693f9f9d581a0cfcca4c6bc8bd1df1010d9f81c06d5862d6c62a96a0c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1871
---

# MDN — Using templates and slots

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: importNode() method](Web-API-Document-importNode--cf79120407.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [HTMLSlotElement: assign() method](Web-API-HTMLSlotElement-assign--91e61d1a85.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [`<dd>` HTML description details element](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_components/using_templates_and_slots/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_components/using_templates_and_slots/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots)

This article explains how you can use the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) and [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements to create a flexible template that can then be used to populate the shadow DOM of a web component.

## The truth about templates

When you have to reuse the same markup structures repeatedly on a web page, it makes sense to use some kind of a template rather than repeating the same structure over and over again.
This was possible before, but it is made a lot easier by the HTML [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.
This element and its contents are not rendered in the DOM, but it can still be referenced using JavaScript.

Let's look at a trivial quick example:

```html
<template id="custom-paragraph">
  <p>My paragraph</p>
</template>
```

This won't appear in your page until you grab a reference to it with JavaScript and then append it to the DOM, using something like the following:

```js
let template = document.getElementById("custom-paragraph");
let templateContent = template.content;
document.body.appendChild(templateContent);
```

Although trivial, you can already start to see how this could be useful.

## Using templates with web components

Templates are useful on their own, but they work even better with web components.
Let's define a web component that uses our template as the content of its shadow DOM.
We'll call it `<my-paragraph>` as well:

```js
customElements.define(
  "my-paragraph",
  class extends HTMLElement {
    constructor() {
      super();
      let template = document.getElementById("custom-paragraph");
      let templateContent = template.content;

      const shadowRoot = this.attachShadow({ mode: "open" });
      shadowRoot.appendChild(document.importNode(templateContent, true));
    }
  },
);
```

The key point to note here is that we append a clone of the template content to the shadow root, created using the [Document.importNode()](Web-API-Document-importNode--cf79120407.md) method.

And because we are appending its contents to a shadow DOM, we can include some styling information inside the template in a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element, which is then encapsulated inside the custom element.
This wouldn't work if we just appended it to the standard DOM.

So for example:

```html
<template id="custom-paragraph">
  <style>
    p {
      color: white;
      background-color: #666666;
      padding: 5px;
    }
  </style>
  <p>My paragraph</p>
</template>
```

Now we can use it by just adding it to our HTML document:

```html
<my-paragraph></my-paragraph>
```

## Adding flexibility with slots

So far so good, but the element isn't very flexible.
We can only display one bit of text inside it, meaning that at the moment it is even less useful than a regular paragraph! We can make it possible to display different text in each element instance in a nice declarative way using the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element.

Slots are identified by their `name` attribute, and allow you to define placeholders in your template that can be filled with any markup fragment you want when the element is used in the markup.

So, if we want to add a slot into our trivial example, we could update our template's paragraph element like this:

```html
<p><slot name="my-text">My default text</slot></p>
```

If the slot's content isn't defined when the element is included in the markup, or if the browser doesn't support slots, `<my-paragraph>` just contains the fallback content "My default text".

To define the slot's content, we include an HTML structure inside the `<my-paragraph>` element with a [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) attribute whose value is equal to the name of the slot we want it to fill. As before, this can be anything you like, for example:

```html
<my-paragraph>
  <span slot="my-text">Let's have some different text!</span>
</my-paragraph>
```

or

```html
<my-paragraph>
  <ul slot="my-text">
    <li>Let's have some different text!</li>
    <li>In a list!</li>
  </ul>
</my-paragraph>
```

> [!NOTE]
> Nodes that can be inserted into slots are known as _Slottable_ nodes; when a node has been inserted in a slot, it is said to be _slotted_.

And that's it for our trivial example.
If you want to play with it some more, you can [find it on GitHub](https://github.com/mdn/web-components-examples/tree/main/simple-template) (see it [running live](https://mdn.github.io/web-components-examples/simple-template/) also).

The `name` attribute should be unique per shadow root: if you have two slots with the same name, all of the elements with a matching `slot` attribute will be assigned to the first slot with that name. But the `slot` attribute does not need to be unique: a `<slot>` can be filled by multiple elements that all have a matching `slot` attribute.

The `name` and `slot` attributes both default to the empty string, so elements with no `slot` attributes are assigned to the `<slot>` with no `name` attribute (the unnamed slot, or default slot). Here's an example:

```html
<template id="custom-paragraph">
  <style>
    p {
      color: white;
      background-color: #666666;
      padding: 5px;
    }
  </style>
  <p>
    <slot name="my-text">My default text</slot>
    <slot></slot>
  </p>
</template>
```

You can then use it like this:

```html
<my-paragraph>
  <span slot="my-text">Let's have some different text!</span>
  <span>This will go into the unnamed slot</span>
  <span>This will also go into the unnamed slot</span>
</my-paragraph>
```

In this example:

- Content with `slot="my-text"` goes into the named slot.
- All other content automatically goes into the unnamed slot.

## Named and manual slot assignment

The previous example uses _named slot assignment_, which means the named [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements in a template are populated with the content of elements in the custom component (or more generally the host element) that have matching names in their [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) attributes.
This is the original mechanism used for slot assignment and is the most suitable method for most use cases.

_Manual slot assignment_ is an alternative approach in which elements are manually assigned to slots using [HTMLSlotElement.assign()](Web-API-HTMLSlotElement-assign--91e61d1a85.md).

Manual assignment is useful when you want to dynamically select the content to be slotted, or if you want to assign slots based on some other element attribute such as their `id`, without having to add duplicate `slot` attributes.
For example, a `<movie-picker>` custom element might use a `<select>` element to filter on genre, slotting only the elements that have a matching `data-genre` attribute value on change.

```html
<movie-picker>
  <label
    >Genre:
    <select>
      <option>Comedy</option>
      <option>Drama</option>
      <option>Action</option>
      <option>Romance</option>
    </select>
  </label>
  <div data-genre="comedy romance"><h2>Hungover on Valentine's Day</h2></div>
  <div data-genre="drama romance"><h2>Us Two, plus Three</h2></div>
  <div data-genre="action drama"><h2>The Hitman 2: Can't die twice</h2></div>
  <div data-genre="action comedy">
    <h2>Tinkerbell, the last action hero</h2>
  </div>
</movie-picker>
```

Named slot assignment is the default behavior.
On user agents that support setting the shadow root slot assignment method, you can enable this feature when you attach the shadow root.
This is done programmatically using the [`options.slotAssignment`](Web-API-Element-attachShadow--bf9aad782b.md) parameter passed to [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or declaratively by setting the [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute on the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.

The following HTML shows a basic example of how you can set `shadowrootslotassignment` when declaratively creating a shadow root (using `shadowrootmode`).

```html
<article id="host">
  <template shadowrootmode="open" shadowrootslotassignment="manual">
    <h2 class="header">
      <slot id="titleSlot"></slot>
    </h2>
  </template>

  <span>Text for the title slot</span>
</article>
```

The code to manually assign the text in the `<span>` to the `<slot>` might look like this:

```js
const host = document.querySelector("#host");
const shadow = host.shadowRoot;
const slot = shadow.querySelector("slot");
const titleText = host.querySelector("span");

slot.assign(titleText);
```

## A more involved example

To finish off the article, let's look at something a little less trivial.

The following set of code snippets show how to use [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) together with [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) and some JavaScript to:

- create a **`<element-details>`** element with [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) in its [shadow root](Web-API-ShadowRoot--5907a1a93f.md)
- design the **`<element-details>`** element in such a way that, when used in documents, it is rendered from composing the element's content together with content from its [shadow root](Web-API-ShadowRoot--5907a1a93f.md)—that is, pieces of the element's content are used to fill in [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) in its [shadow root](Web-API-ShadowRoot--5907a1a93f.md)

Note that it is technically possible to use [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element without a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element, e.g., within say a regular [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, and still take advantage of the place-holder features of [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) for Shadow DOM content, and doing so may indeed avoid the small trouble of needing to first access the template element's `content` property (and clone it).
However, it is generally more practical to add slots within a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element, since you are unlikely to need to define a pattern based on an already-rendered element.

In addition, even if it is not already rendered, the purpose of the container as a template should be more semantically clear when using the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md). In addition, [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) can have items directly added to it, like [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), which would disappear when added to a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).

> [!NOTE]
> You can find this complete example at [element-details](https://github.com/mdn/web-components-examples/tree/main/element-details) (see it [running live](https://mdn.github.io/web-components-examples/element-details/) also).

### Creating a template with some slots

First of all, we use the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element within a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element to create a new "element-details-template" [document fragment](Web-API-DocumentFragment--bb1a5af191.md) containing some [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md):

```html
<template id="element-details-template">
  <style>
    details {
      font-family: "Open Sans Light", "Helvetica", "Arial";
    }
    .name {
      font-weight: bold;
      color: #217ac0;
      font-size: 120%;
    }
    h4 {
      margin: 10px 0 -8px 0;
    }
    h4 span {
      background: #217ac0;
      padding: 2px 6px;
    }
    h4 span {
      border: 1px solid #cee9f9;
      border-radius: 4px;
    }
    h4 span {
      color: white;
    }
    .attributes {
      margin-left: 22px;
      font-size: 90%;
    }
    .attributes p {
      margin-left: 16px;
      font-style: italic;
    }
  </style>
  <details>
    <summary>
      <span>
        <code class="name"
          >&lt;<slot name="element-name">NEED NAME</slot>&gt;</code
        >
        <span class="desc"
          ><slot name="description">NEED DESCRIPTION</slot></span
        >
      </span>
    </summary>
    <div class="attributes">
      <h4><span>Attributes</span></h4>
      <slot name="attributes"><p>None</p></slot>
    </div>
  </details>
  <hr />
</template>
```

That [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element has several features:

- The [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) has a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element with a set of CSS styles that are scoped just to the document fragment the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) creates, These styles are scoped this way because that fragment will be inserted into a shadow root element.
- The [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) uses [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) and its [`name`](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) attribute to make three [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md):
  - `<slot name="element-name">`
  - `<slot name="description">`
  - `<slot name="attributes">`

- The [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) wraps the [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) in a [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element.

### Creating a new \<element-details> element from the \<template>

Next, let's create a new custom element named **`<element-details>`** and use [Element.attachShadow](Web-API-Element-attachShadow--bf9aad782b.md) to attach to it, as its [shadow root](Web-API-ShadowRoot--5907a1a93f.md), that document fragment we created with our [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element above.
This uses exactly the same pattern as we saw in our earlier trivial example.

```js
customElements.define(
  "element-details",
  class extends HTMLElement {
    constructor() {
      super();
      const template = document.getElementById(
        "element-details-template",
      ).content;
      const shadowRoot = this.attachShadow({ mode: "open" });
      shadowRoot.appendChild(document.importNode(template, true));
    }
  },
);
```

### Using the \<element-details> custom element with named slots

Now let's take that **`<element-details>`** element and actually use it in our document:

```html
<element-details>
  <span slot="element-name">slot</span>
  <span slot="description"
    >A placeholder inside a web component that users can fill with their own
    markup, with the effect of composing different DOM trees together.</span
  >
  <dl slot="attributes">
    <dt>name</dt>
    <dd>The name of the slot.</dd>
  </dl>
</element-details>

<element-details>
  <span slot="element-name">template</span>
  <span slot="description"
    >A mechanism for holding client- side content that is not to be rendered
    when a page is loaded but may subsequently be instantiated during runtime
    using JavaScript.</span
  >
</element-details>
```

About that snippet, notice these points:

- The snippet has two instances of **`<element-details>`** elements which both use the [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) attribute to reference the [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) `"element-name"` and `"description"` we put in the `<element-details>` [shadow root](Web-API-ShadowRoot--5907a1a93f.md).
- Only the first of those two **`<element-details>`** elements references the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md). The second `<element-details>` element lacks any reference to the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md).
- The first `<element-details>` element references the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) using a [dl](../web-html/Web-HTML-Reference-Elements-dl--762f20a7df.md) element with [dt](../web-html/Web-HTML-Reference-Elements-dt--1eb71083f2.md) and [dd](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md) children.

### Adding a final bit of style

As a finishing touch, we'll add a tiny bit more CSS for the [dl](../web-html/Web-HTML-Reference-Elements-dl--762f20a7df.md), [dt](../web-html/Web-HTML-Reference-Elements-dt--1eb71083f2.md), and [dd](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements in our doc:

```css
dl {
  margin-left: 6px;
}
dt {
  color: #217ac0;
  font-family: "Consolas", "Liberation Mono", "Courier New";
  font-size: 110%;
  font-weight: bold;
}
dd {
  margin-left: 16px;
}
```

```css hidden
body {
  margin-top: 47px;
}
```

### Result

Finally let's put all the snippets together and see what the rendered result looks like.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots)

Notice the following points about this rendered result:

- Even though the instances of the **`<element-details>`** element in the document do not directly use the [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element, they get rendered using [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) because the [shadow root](Web-API-ShadowRoot--5907a1a93f.md) causes them to get populated with that.
- Within the rendered [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) output, the content in the **`<element-details>`** elements fills the [named slots](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) from the [shadow root](Web-API-ShadowRoot--5907a1a93f.md). In other words, the DOM tree from the **`<element-details>`** elements get _composed_ together with the content of the [shadow root](Web-API-ShadowRoot--5907a1a93f.md).
- For both **`<element-details>`** elements, an **Attributes** heading gets automatically added from the [shadow root](Web-API-ShadowRoot--5907a1a93f.md) before the position of the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md).
- Because the first **`<element-details>`** has a [dl](../web-html/Web-HTML-Reference-Elements-dl--762f20a7df.md) element which explicitly references the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) from its [shadow root](Web-API-ShadowRoot--5907a1a93f.md), the contents of that [dl](../web-html/Web-HTML-Reference-Elements-dl--762f20a7df.md) replace the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) from the [shadow root](Web-API-ShadowRoot--5907a1a93f.md).
- Because the second **`<element-details>`** doesn't explicitly reference the `"attributes"` [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) from its [shadow root](Web-API-ShadowRoot--5907a1a93f.md), its content for that [named slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) gets filled with the default content for it from the [shadow root](Web-API-ShadowRoot--5907a1a93f.md).
