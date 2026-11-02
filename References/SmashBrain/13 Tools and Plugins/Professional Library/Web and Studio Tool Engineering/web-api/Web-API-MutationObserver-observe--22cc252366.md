---
title: 'MDN — MutationObserver: observe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/observe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c94f0f9f48e8ed89fa417fe8648d8f86d538905e32bb2133b99c04ed7e072355
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 806
---

# MDN — MutationObserver: observe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md) · [Node](Web-API-Node--b814dc1657.md) · [`dir` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/observe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationobserver/observe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationobserver/observe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MutationObserver.observe`

## Reference text

The [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) method **`observe()`** configures the `MutationObserver`
callback to begin receiving notifications of changes to the DOM that match the given options.

Depending on the configuration, the observer may watch a single [Node](Web-API-Node--b814dc1657.md) in the DOM tree, or that node and some or all of its descendant nodes. The same node can be observed by multiple observers, and the same `MutationObserver` can watch for changes to different parts of the DOM tree and/or different types of changes by calling `observe()` multiple times on the same
`MutationObserver`.

To stop the `MutationObserver` (so that none of its callbacks will be triggered any longer), call [MutationObserver.disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/disconnect).

## Syntax

```js-nolint
observe(target, options)
```

### Parameters

- `target`
  - : A DOM [Node](Web-API-Node--b814dc1657.md) (which may be an [Element](Web-API-Element--269bf6482f.md)) within the DOM
    tree to watch for changes, or to be the root of a subtree of nodes to be watched.
- `options`
  - : An object providing options that describe which DOM mutations should be reported to `mutationObserver`'s `callback`.
    At a minimum, one of `childList`, `attributes`, and/or `characterData` must be `true` when you call `observe()`.
    Otherwise, a `TypeError` exception will be thrown.

    Options are as follows:
    - `subtree` *[optional]*
      - : Set to `true` to extend monitoring to the entire subtree of nodes rooted at `target`.
        All of the other properties are then extended to all of the nodes in the subtree instead of applying solely to the `target` node. The default value is `false`. Note that if a descendant of `target` is removed, changes in that descendant subtree will continue to be observed, until the notification about the removal itself has been delivered.
    - `childList` *[optional]*
      - : Set to `true` to monitor the target node (and, if `subtree` is `true`, its descendants) for the addition of new child nodes or removal of existing child nodes.
        The default value is `false`.
    - `attributes` *[optional]*
      - : Set to `true` to watch for changes to the value of attributes on the node or nodes being monitored. The default value is `true` if either of `attributeFilter` or `attributeOldValue` is specified, otherwise the default value is `false`.
    - `attributeFilter` *[optional]*
      - : An array of specific attribute names to be monitored.
        If this property isn't included, changes to all attributes cause mutation notifications.
    - `attributeOldValue` *[optional]*
      - : Set to `true` to record the previous value of any attribute that changes when monitoring the node or nodes for attribute changes;
        See [Monitoring attribute values](#monitoring_attribute_values) for an example of watching for attribute changes and recording values.
        The default value is `false`.
    - `characterData` *[optional]*
      - : Set to `true` to monitor the specified target node (and, if `subtree` is `true`, its descendants) for changes to the character data contained within the node or nodes.
        The default value is `true` if `characterDataOldValue` is specified, otherwise the default value is `false`.
    - `characterDataOldValue` *[optional]*
      - : Set to `true` to record the previous value of a node's text whenever the text changes on nodes being monitored.
        The default value is `false`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in any of the following circumstances:
    - The `options` are configured such that nothing will actually be monitored.
      (For example, if `childList`, `attributes`, and `characterData` are all `false`.)
    - The value of `options.attributes` is `false` (indicating that attribute changes are not to be monitored), but `attributeOldValue` is `true` and/or
      `attributeFilter` is present.
    - The `characterDataOldValue` option is `true` but `characterData` is `false` (indicating that character changes are not to be monitored).

## Examples

### Basic usage

In this example, we demonstrate how to call the method **`observe()`** on an instance of [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md), once it has been set up, passing it a target element
and an `options` object.

```js
// create a new instance of `MutationObserver` named `observer`,
// passing it a callback function
const observer = new MutationObserver(() => {
  console.log("callback that runs when observer is triggered");
});

// call `observe()`, passing it the element to observe, and the options object
observer.observe(document.querySelector("#element-to-observe"), {
  subtree: true,
  childList: true,
});
```

### Removed descendants when using `subtree`

If you watch a node using the `subtree` option, you will continue to receive notifications of changes to the descendants of the node, even after a part of the subtree is removed. However, once the notification about the removal is delivered, further changes to the detached subtree will no longer trigger the observer.

This prevents you from missing changes that occur after the connection is severed and before you have a chance to specifically begin monitoring the moved node or subtree for changes. Theoretically, this means that if you keep track of the [MutationRecord](Web-API-MutationRecord--3267265c84.md) objects describing the changes that occur, you should be able to "undo" the changes,
rewinding the DOM back to its initial state.

```html
<div id="target">
  <div id="child"></div>
</div>
```

```js
const target = document.getElementById("target");
const child = document.getElementById("child");

const observer = new MutationObserver((mutations) => {
  mutations.forEach((mutation) => {
    console.log(mutation.type, mutation.target.id, mutation.attributeName);

    if (mutation.type === "childList" && mutation.target.id === "target") {
      // After receiving the notification that the child was removed,
      // further modifications to the detached subtree no longer trigger the observer.
      child.setAttribute("data-bar", "");
    }
  });
});

observer.observe(target, {
  attributes: true,
  childList: true,
  subtree: true,
});

target.removeChild(child);
// This change happens before the "childList target" notification is delivered,
// so it will also trigger the observer.
child.setAttribute("data-foo", "");

// Output:
// childList target null
// attributes child data-foo
// There is no "attributes child data-bar" notification.
```

### Using `attributeFilter`

In this example, a Mutation Observer is set up to watch for changes to the
`status` and `username` attributes in any elements contained
within a subtree that displays the names of users in a chat room. This lets the code,
for example, reflect changes to users' nicknames, or to mark them as away from keyboard
(AFK) or offline.

```js
function callback(mutationList) {
  mutationList.forEach((mutation) => {
    switch (mutation.type) {
      case "attributes":
        switch (mutation.attributeName) {
          case "status":
            userStatusChanged(mutation.target.username, mutation.target.status);
            break;
          case "username":
            usernameChanged(mutation.oldValue, mutation.target.username);
            break;
        }
        break;
    }
  });
}

const userListElement = document.querySelector("#user-list");

const observer = new MutationObserver(callback);
observer.observe(userListElement, {
  attributeFilter: ["status", "username"],
  attributeOldValue: true,
  subtree: true,
});
```

### Monitoring attribute values

In this example we observe an element for attribute value changes, and add a button which toggles the element's [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute between `"ltr"` and `"rtl"`. Inside the observer's callback, we log the old value of the attribute.

#### HTML

```html
<button id="toggle">Toggle direction</button><br />
<div id="container">
  <input type="text" id="rhubarb" dir="ltr" value="Tofu" />
</div>
<pre id="output"></pre>
```

#### CSS

```css
body {
  background-color: paleturquoise;
}

button,
input,
pre {
  margin: 0.5rem;
}
```

#### JavaScript

```js
const toggle = document.querySelector("#toggle");
const rhubarb = document.querySelector("#rhubarb");
const observerTarget = document.querySelector("#container");
const output = document.querySelector("#output");

toggle.addEventListener("click", () => {
  rhubarb.dir = rhubarb.dir === "ltr" ? "rtl" : "ltr";
});

const config = {
  subtree: true,
  attributeOldValue: true,
};

const callback = (mutationList) => {
  for (const mutation of mutationList) {
    if (mutation.type === "attributes") {
      output.textContent = `The ${mutation.attributeName} attribute was modified from "${mutation.oldValue}".`;
    }
  }
};

const observer = new MutationObserver(callback);
observer.observe(observerTarget, config);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/observe)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/observe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/observe)
