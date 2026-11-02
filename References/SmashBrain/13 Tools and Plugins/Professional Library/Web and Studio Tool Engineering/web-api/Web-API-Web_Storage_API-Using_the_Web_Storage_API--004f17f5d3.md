---
title: MDN — Using the Web Storage API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58e88ece49575c7458d88d17a003102563575c0a53259d758c72633c25fb15ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1303
---

# MDN — Using the Web Storage API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) · [Storage](Web-API-Storage--c74e9baa70.md) · [Storage: setItem() method](Web-API-Storage-setItem--5cd779fde2.md) · [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md) · [Web Storage API](Web-API-Web_Storage_API--76be8558d5.md) · [Window: localStorage property](Web-API-Window-localStorage--1597ace4bb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_storage_api/using_the_web_storage_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_storage_api/using_the_web_storage_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `['api.Window.localStorage', 'api.Window.sessionStorage']`

## Reference text

[MDN DefaultAPISidebar — Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API)

The Web Storage API provides mechanisms by which browsers can securely store key/value pairs.

This article provides a walkthrough of how to make use of this technology.

## Basic concepts

Storage objects are simple key-value stores, similar to objects, but they stay intact through page loads. The keys and the values are always strings (note that, as with objects, integer keys will be automatically converted to strings). You can access these values like an object, or with the [Storage.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem) and [Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md) methods. These three lines all set the (same) colorSetting entry:

```js
localStorage.colorSetting = "#a4509b";
localStorage["colorSetting"] = "#a4509b";
localStorage.setItem("colorSetting", "#a4509b");
```

> [!NOTE]
> You should always use the Web Storage API (`setItem()`, `getItem()`, `removeItem()`, `key`, `length`) instead of direct object property access such as `localStorage.key = value` or `localStorage["key"] = value`.
> This avoids the pitfalls of passing an object, such as colliding with native built-in methods (like `.clear()` or `.getItem()`), unexpected data leaks from prototype inheritance, and security vulnerabilities like prototype pollution when handling untrusted user input.

The two mechanisms within Web Storage are as follows:

- `sessionStorage` maintains a separate storage area for each given origin that's available for the duration of the page session (as long as the browser is open, including page reloads and restores).
- `localStorage` does the same thing, but persists even when the browser is closed and reopened.

These mechanisms are available via the [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) and [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md) properties (to be more precise, in supporting browsers the `Window` object implements the `WindowLocalStorage` and `WindowSessionStorage` objects, which the `localStorage` and `sessionStorage` properties are members of) — invoking one of these will create an instance of the [Storage](Web-API-Storage--c74e9baa70.md) object, through which data items can be set, retrieved, and removed. A different Storage object is used for the `sessionStorage` and `localStorage` for each origin — they function and are controlled separately.

So, for example, initially calling `localStorage` on a document will return a [Storage](Web-API-Storage--c74e9baa70.md) object; calling `sessionStorage` on a document will return a different [Storage](Web-API-Storage--c74e9baa70.md) object. Both of these can be manipulated in the same way, but separately.

## Feature-detecting localStorage

To be able to use localStorage, we should first verify that it is supported and available in the current browsing session.

### Testing for availability

Browsers that support localStorage have a property on the window object named `localStorage`. However, just testing that the property exists, like in normal feature detection, may be insufficient. Various browsers offer settings that disable the storage API, without hiding the global object. So a browser may _support_ `localStorage`, but not make it _available_ to the scripts on the page.

For example, for a document viewed in a browser's private browsing mode, some browsers might give us an empty `localStorage` object with a quota of zero, effectively making it unusable. Conversely, we might get a legitimate `QuotaExceededError`, which means that we've used up all available storage space, but storage _is_ actually _available_. Our feature detection should take these scenarios into account.

Here is a function that detects whether localStorage is both supported and available:

```js
function storageAvailable(type) {
  let storage;
  try {
    storage = window[type];
    const x = "__storage_test__";
    storage.setItem(x, x);
    storage.removeItem(x);
    return true;
  } catch (e) {
    return (
      e instanceof DOMException &&
      e.name === "QuotaExceededError" &&
      // acknowledge QuotaExceededError only if there's something already stored
      storage &&
      storage.length !== 0
    );
  }
}
```

And here is how you would use it:

```js
if (storageAvailable("localStorage")) {
  // Yippee! We can use localStorage awesomeness
} else {
  // Too bad, no localStorage for us
}
```

You can test for `sessionStorage` instead by calling `storageAvailable("sessionStorage")`.

## Example

To illustrate some typical web storage usage, we have created an example, imaginatively called **Web Storage Demo**. The [landing page](https://mdn.github.io/dom-examples/web-storage/) provides controls that can be used to customize the color, font, and decorative image:

[Source image: Web storage example with text box to choose the color by entering a hex value, and two dropdown menus to choose the font style, and decorative image.](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API/landing.png)

When you choose different options, the page is instantly updated; in addition, your choices are stored in `localStorage`, so that when you leave the page and load it again, later on, your choices are remembered.

We have also provided an [event output page](https://mdn.github.io/dom-examples/web-storage/event.html) — if you load this page in another tab, then make changes to your choices in the landing page, you'll see the updated storage information outputted as a [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md) is fired.

[Source image: Event output page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API/event-output.png)

> [!NOTE]
> As well as viewing the example pages live using the above links, you can also [check out the source code](https://github.com/mdn/dom-examples/tree/main/web-storage).

### Testing whether your storage has been populated

To start with, in [main.js](https://github.com/mdn/dom-examples/blob/main/web-storage/main.js), we test whether the storage object has already been populated (i.e., the page was previously accessed):

```js
if (!localStorage.getItem("bgcolor")) {
  populateStorage();
} else {
  setStyles();
}
```

The [Storage.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem) method is used to get a data item from storage; in this case, we are testing to see whether the `bgcolor` item exists; if not, we run `populateStorage()` to add the existing customization values to the storage. If there are already values there, we run `setStyles()` to update the page styling with the stored values.

> [!NOTE]
> You could also use [Storage.length](https://developer.mozilla.org/en-US/docs/Web/API/Storage/length) to test whether the storage object is empty or not.

### Getting values from storage

As noted above, values can be retrieved from storage using [Storage.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem).
This takes the key of the data item as an argument, and returns the data value.

For example:

```js
function setStyles() {
  const currentColor = localStorage.getItem("bgcolor");
  const currentFont = localStorage.getItem("font");
  const currentImage = localStorage.getItem("image");

  document.getElementById("bgcolor").value = currentColor;
  document.getElementById("font").value = currentFont;
  document.getElementById("image").value = currentImage;

  htmlElem.style.backgroundColor = `#${currentColor}`;
  pElem.style.fontFamily = currentFont;
  imgElem.setAttribute("src", currentImage);
}
```

Here, the first three lines grab the values from local storage.
Next, we set the values displayed in the form elements to those values, so that they keep in sync when you reload the page.
Finally, we update the styles/decorative image on the page, so your customization options come up again on reload.

### Setting values in storage

[Storage.setItem()](Web-API-Storage-setItem--5cd779fde2.md) is used both to create new data items, and (if the data item already exists) update existing values. This takes two arguments — the key of the data item to create/modify, and the value to store in it.

```js
function populateStorage() {
  localStorage.setItem("bgcolor", document.getElementById("bgcolor").value);
  localStorage.setItem("font", document.getElementById("font").value);
  localStorage.setItem("image", document.getElementById("image").value);

  setStyles();
}
```

The `populateStorage()` function sets three items in local storage — the background color, font, and image path. It then runs the `setStyles()` function to update the page styles, etc.

We've also included an `onchange` handler on each form element so that the data and styling are updated whenever a form value is changed:

```js
bgcolorForm.onchange = populateStorage;
fontForm.onchange = populateStorage;
imageForm.onchange = populateStorage;
```

`Storage` only supports storing and retrieving strings. If you want to save other data types, you have to convert them to strings. For plain objects and arrays, you can use [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

```js
const person = { name: "Alex" };
localStorage.setItem("user", person);
console.log(localStorage.getItem("user")); // "[object Object]"; not useful!
localStorage.setItem("user", JSON.stringify(person));
console.log(JSON.parse(localStorage.getItem("user"))); // { name: "Alex" }
```

However, there's no generic way to store arbitrary data types. Furthermore, the retrieved object is a [deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) of the original object and mutations to it do not affect the original object.

### Responding to storage changes with the StorageEvent

The [storage](Web-API-Window-storage_event--fba021f5d4.md) event is fired whenever a change is made to the [Storage](Web-API-Storage--c74e9baa70.md) object of another document that shares the same storage space. This won't work on the same page that is making the changes — it is really a way for other pages on the origin using the storage to sync any changes that are made. Pages on other origins can't access the same storage objects.

For `localStorage`, the storage space is shared between all tabs with the same origin. For `sessionStorage`, the storage space is only shared within the tab, among all iframes from the same origin.

On the events page (see [events.js](https://github.com/mdn/dom-examples/blob/main/web-storage/event.js)) the only JavaScript is as follows:

```js
window.addEventListener("storage", (e) => {
  document.querySelector(".my-key").textContent = e.key;
  document.querySelector(".my-old").textContent = e.oldValue;
  document.querySelector(".my-new").textContent = e.newValue;
  document.querySelector(".my-url").textContent = e.url;
  document.querySelector(".my-storage").textContent = JSON.stringify(
    e.storageArea,
  );
});
```

Here we add an event listener to the `window` object that fires when the [Storage](Web-API-Storage--c74e9baa70.md) object associated with the current origin is changed. As you can see above, the event object associated with this event has a number of properties containing useful information — the key of the data that changed, the old value before the change, the new value after that change, the URL of the document that changed the storage, and the storage object itself (which we've stringified so you can see its content).

### Deleting data records

Web Storage also provides a couple of simple methods to remove data. We don't use these in our demo, but they are very simple to add to your project:

- [Storage.removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/removeItem) takes a single argument — the key of the data item you want to remove — and removes it from the storage object for that origin.
- [Storage.clear()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/clear) takes no arguments, and empties the entire storage object for that origin.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API)

## See also

- [Web Storage API landing page](Web-API-Web_Storage_API--76be8558d5.md)
