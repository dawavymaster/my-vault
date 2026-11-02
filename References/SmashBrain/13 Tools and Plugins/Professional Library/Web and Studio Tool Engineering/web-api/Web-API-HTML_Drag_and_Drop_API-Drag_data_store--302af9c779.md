---
title: MDN — Working with the drag data store
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_data_store
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aa8d55d27fcc765c9369b1845647328d821a3b0f18b34af8f74a2a1bf265cb93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2296
---

# MDN — Working with the drag data store

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob: type property](Web-API-Blob-type--050c82230b.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [DataTransfer: clearData() method](Web-API-DataTransfer-clearData--69e8e1697b.md) · [DataTransfer: files property](Web-API-DataTransfer-files--b7b97068cd.md) · [DataTransfer: getData() method](Web-API-DataTransfer-getData--e36582aa7e.md) · [DataTransfer: items property](Web-API-DataTransfer-items--9988967d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_data_store) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_drag_and_drop_api/drag_data_store/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_drag_and_drop_api/drag_data_store/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — HTML Drag and Drop API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_data_store)

The [DragEvent](Web-API-DragEvent--80a300d580.md) interface has a [dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) property, which is a [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object. [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) objects represent the main context of the drag operation, and it stays consistent across the firing of different events. It includes the [drag data](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), [drag image](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md), [drop effect](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md), etc. This article focuses on the _data store_ part of the `dataTransfer`.

## Structure of the drag data store

Fundamentally, the drag data store is a list of items, represented as a [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) of [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) objects. Each item can be one of two [kinds](Web-API-DataTransferItem-kind--2169206837.md):

- `string`: its payload is a string, retrievable with [getAsString()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/getAsString).
- `file`: its payload is a file object, retrievable with [getAsFile()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/getAsFile) (or [getAsFileSystemHandle()](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md) or [webkitGetAsEntry()](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md), if more complex file system operations are needed).

Furthermore the item is also identified by a [type](Web-API-DataTransferItem-type--10d17ce891.md), which by convention is in the form of a [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md). This type can instruct the consumer about how the payload should be parsed or decoded. For all text items, the list can only have one item of each type, so the list, in effect, contains two disjoint collections: a list of files with potentially duplicate types, and a [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) of text items keyed by their type. Generally, the files list represents multiple files being dragged. The text map _does not_ represent multiple resources being transferred, but the same resource encoded in different ways, so that the receiving end can choose the most appropriate supported interpretation. The text items are intended to be sorted in descending order of preference.

This list is accessible via the [DataTransfer.items](Web-API-DataTransfer-items--9988967d49.md) property.

The HTML Drag and Drop API went through multiple iterations, resulting in two coexisting ways to manage the data store. Before the `DataTransferItemList` and `DataTransferItem` interfaces, the "old way" used the following properties on `DataTransfer`:

- [types](Web-API-DataTransfer-types--286210358e.md): contains the `type` properties of the _text items_ in the list, plus the value `"files"` if there are any _file items_.
- [setData()](Web-API-DataTransfer-setData--e26616ba92.md), [getData()](Web-API-DataTransfer-getData--e36582aa7e.md), [clearData()](Web-API-DataTransfer-clearData--69e8e1697b.md): provide access to the _text items_ in the list using the "type-to-payload mapping" model.
- [files](Web-API-DataTransfer-files--b7b97068cd.md): provides access to the _file items_ in the list as a [FileList](Web-API-FileList--feb71d5c59.md).

You may see that the types of the _file items_ are not directly exposed. They are still accessible, but only via the [type](Web-API-Blob-type--050c82230b.md) property of each [File](Web-API-File--8e419181af.md) object in the `files` list, so if you can't read the files, then you can't know their types either (see [reading the drag data store](#reading_the_drag_data_store) for when the store is readable).

To get the files and their types, we recommend using the `items` property because it provides a more flexible and consistent interface. For text items, you should also prefer using the `items` property for consistency, although the `getData()` method is more convenient for accessing or removing a specific type.

Another key difference between the [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) and [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) interfaces is that the former uses the synchronous [getData()](Web-API-DataTransfer-getData--e36582aa7e.md) method to access the text payload, but the latter instead uses the asynchronous [getAsString()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/getAsString) method.

## Modifying the drag data store

For the default-draggable items such as images, links, and selections, the drag data is already defined by the browser; for custom draggable elements defined using the `draggable` attribute, you must define the drag data yourself. The only time to make any modifications to the data store is within the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) handler—for the `dataTransfer` of any other drag event, the data store is unmodifiable.

To add text data to the drag data store, the "new way" uses the [DataTransferItemList.add()](Web-API-DataTransferItemList-add--bd1afb9068.md) method, while the "old way" uses the [DataTransfer.setData()](Web-API-DataTransfer-setData--e26616ba92.md) method.

```js
function dragstartHandler(ev) {
  // New way: add(data, type)
  ev.dataTransfer.items.add(ev.target.innerText, "text/plain");
  // Old way: setData(type, data)
  ev.dataTransfer.setData("text/html", ev.target.outerHTML);
}

const p1 = document.getElementById("p1");
p1.addEventListener("dragstart", dragstartHandler);
```

For both methods, if they are called when the data store is unmodifiable, nothing happens. If a text item with the same type already exists, `add()` throws an error while `setData()` overwrites the existing item.

To add file data to the drag data store, the "new way" still uses the [DataTransferItemList.add()](Web-API-DataTransferItemList-add--bd1afb9068.md) method. Because the "old way" stores file items in the [DataTransfer.files](Web-API-DataTransfer-files--b7b97068cd.md) property, which is a read-only [FileList](Web-API-FileList--feb71d5c59.md), there's no direct equivalent.

```js
function dragstartHandler(ev) {
  // New way: add(data)
  ev.dataTransfer.items.add(new File([blob], "image.png"));
}

const p1 = document.getElementById("p1");
p1.addEventListener("dragstart", dragstartHandler);
```

Note that when adding file data, `add()` ignores the `type` parameter and uses the [type](Web-API-Blob-type--050c82230b.md) property of the `File` object.

> [!NOTE]
> Read/write protection is done on a [per-job](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) basis, which means only the _synchronous code_ within the `dragstart` handler can modify the data store. If you try to access the data store after an asynchronous operation, you will no longer have write permissions. For example, this does not work:
>
> ```js example-bad
> function dragstartHandler(ev) {
>   canvas.toBlob((blob) => {
>     ev.dataTransfer.items.add(new File([blob], "image.png"));
>   });
> }
> ```

Removing data is similar, using the [DataTransferItemList.remove()](Web-API-DataTransferItemList-remove--d586002362.md), [DataTransferItemList.clear()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/clear), or [DataTransfer.clearData()](Web-API-DataTransfer-clearData--69e8e1697b.md) methods.

## Reading the drag data store

The only time you can _read_ from the data store, apart from the `dragstart` event when you have full access to the data store, is during the [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event, allowing the drop target to retrieve the data.

To read text data from the drag data store, the "new way" uses the [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) object, while the "old way" uses the [DataTransfer.getData()](Web-API-DataTransfer-getData--e36582aa7e.md) method. The new way is more convenient for looping through all items, while the old way is more convenient for accessing a specific type.

```js
function dropHandler(ev) {
  // New way: loop through items
  for (const item of ev.dataTransfer.items) {
    if (item.kind === "string") {
      item.getAsString((data) => {
        // Do something with data
      });
    }
  }
  // Old way: getData(type)
  const data = ev.dataTransfer.getData("text/plain");
}

const p1 = document.getElementById("p1");
p1.addEventListener("drop", dropHandler);
```

To read file data from the drag data store, the "new way" still uses the [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) object, while the "old way" uses the [DataTransfer.files](Web-API-DataTransfer-files--b7b97068cd.md) property.

```js
function dropHandler(ev) {
  // New way: loop through items
  for (const item of ev.dataTransfer.items) {
    if (item.kind === "file") {
      const file = item.getAsFile(); // A File object
    }
  }
  // Old way: loop through files
  for (const file of ev.dataTransfer.files) {
    // Do something with file
  }
}

const p1 = document.getElementById("p1");
p1.addEventListener("drop", dropHandler);
```

### Protected mode

Outside of `dragstart` and `drop` events, the data store is in _protected mode_, disallowing code from accessing any payload. Namely:

- All [modification](#modifying_the_drag_data_store) attempts silently do nothing or throw a `DOMException` (for `items.remove()` only).
- `DataTransfer.getData()` always returns the empty string.
- `DataTransfer.files` always returns an empty list.
- `DataTransferItem.getAsString()` returns without ever calling the callback.
- `DataTransferItem.getAsFile()` always returns `null`.

Again, read/write protection is done on a [per-job](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) basis, which means only the _synchronous code_ within the `drop` handler can read the data store. If you try to access the data store after an asynchronous operation, you will no longer have write permissions. For example, this does not work:

```js example-bad
function getDataPromise(item) {
  return new Promise((resolve) => {
    item.getAsString((data) => {
      resolve(data);
    });
  });
}

async function dropHandler(ev) {
  for (const item of ev.dataTransfer.items) {
    if (item.kind === "string") {
      // Bad: by the second time this runs, we are no longer in the same job
      const data = await getDataPromise(item);
    }
  }
}

const p1 = document.getElementById("p1");
p1.addEventListener("drop", dropHandler);
```

Instead, you must call all the access methods synchronously upfront, and wait for their results later:

```js example-good
async function dropHandler(ev) {
  const promises = [];
  for (const item of ev.dataTransfer.items) {
    if (item.kind === "string") {
      // Bad: by the second time this runs, we are no longer in the same job
      promises.push(getDataPromise(item));
    }
  }
  const results = await Promise.all(promises);
}
```

## Common drag data types

The spec only defines the behavior for a few data types, but browsers sometimes have native support for more types. In general, types are intended as a _protocol_ just like MIME types, and you can use any type as long as the receiving end (another webpage, another part of the same webpage, or even somewhere outside the browser) understands it. This section describes some common conventions and browsers' default behaviors.

Note that the scenarios below refer to the _intention_ and not the _behavior_. For example, when we say "dragging a link", the user may not be dragging an actual `<a>` element; they may be dragging a container that contains one or more links, but the intention is to transfer the link(s) as data, so the data store you prepare can be the same as if the user were dragging an actual link.

### Dragging text

For dragging text, use the `text/plain` type, with the dragged string as the value. For example:

```js
event.dataTransfer.items.add("This is text to drag", "text/plain");
```

You should always add data of the `text/plain` type as a fallback for applications or drop targets that do not support other types, unless there is no logical text alternative. Always add this `text/plain` type last, as it is the least specific and shouldn't be preferred.

In `getData()`, `setData()`, and `clearData()`, the `Text` type (case-insensitive) is treated as `text/plain`.

By default, when a selection is dragged, the following data items are created:

- `text/plain`: containing the selected text. Firefox and Safari sorts this item after `text/html`, although the spec requires it to be first.
- `text/html`: containing the full HTML source of the selected elements (with all styles inlined).

The spec also requires another item of type `application/microdata+json`, containing the [microdata](../web-html/Web-HTML-Guides-Microdata--c94b750191.md) extracted from the element(s) in the dragged selection. No browser implements this item.

When dropping onto an editable text field, such as a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) or [`<input type="text">`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), the `text/plain` item gets copied into the field by default (without any event handling).

### Dragging links

Dragged hyperlinks should include data of two types: `text/uri-list`, and `text/plain`. _Both_ types should use the link's URL for their data. Note: the URL type is `uri-list` with an _I_, not an _L_.

As usual, set the `text/plain` type last, as a fallback for the `text/uri-list` type. For example:

```js
event.dataTransfer.items.add("https://www.mozilla.org", "text/uri-list");
event.dataTransfer.items.add("https://www.mozilla.org", "text/plain");
```

To drag multiple links, separate each link inside the `text/uri-list` data with a CRLF linebreak. Lines that begin with a number sign (`#`) are comments, and should not be considered URLs. You can use comments to indicate the purpose of a URL, the title associated with a URL, or other data.

> [!WARNING]
> The `text/plain` fallback for multiple links should include all URLs, but no comments.

For example, this sample `text/uri-list` data contains two links and a comment:

```plain
https://www.mozilla.org
#A second link
http://www.example.com
```

When retrieving a dropped link, ensure you handle when multiple links are dragged, including any comments.

In `getData()`, `setData()`, and `clearData()`, the `URL` type (case-insensitive) is treated as `text/uri-list`. For `getData()`, the result only contains the first URL in the list.

By default, when an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element is dragged, the following data items are created:

- `text/x-moz-url` (Firefox-only): containing both the `href` attribute and the link text, separated by a line break.
- `text/x-moz-url-data` (Firefox-only): containing just the `href`.
- `text/x-moz-url-desc` (Firefox-only): containing just the link text.
- `text/uri-list`: containing the `href` attribute.
- `text/html` (Chrome and Firefox only): containing the full HTML source of the `<a>` element (with all styles inlined).
- `text/plain`: also containing the `href` attribute. Chrome sorts this item before `text/uri-list`.

### Dragging images

Direct image dragging (that is, the data is the pixel content) is not common, and may be unsupported on certain platforms. Instead, images are usually dragged only by their URLs. To do this, use the `text/uri-list` type as with other URLs. The data should be the URL of the image, or a [`data:` URL](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md) if the image is not stored on a website or disk.

As with links, the data for the `text/plain` type should also contain the URL. However, a `data:` URL is not usually useful in a text context, so you may wish to exclude the `text/plain` data in this situation.

```js
event.dataTransfer.items.add(imageURL, "text/uri-list");
event.dataTransfer.items.add(imageURL, "text/plain");
```

By default, when an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element is dragged, the following data items are created:

- `text/x-moz-url` (Firefox-only): containing both the `src` attribute and the alt text (or the `src` again if the alt is empty), separated by a line break.
- `text/x-moz-url-data` (Firefox-only): containing just the `src` attribute.
- `text/x-moz-url-desc` (Firefox-only): containing just the alt text (or the `src` if the alt is empty).
- `text/uri-list`: containing the `src` attribute.
- `text/html`: containing the full HTML source of the `<img>` element (with all styles inlined).
- `text/plain` (Firefox-only): containing the `src` attribute.

Safari also creates a file item containing the image data, with the appropriate MIME type such as `image/png`.

### Dragging elements

When the dragged item is an arbitrary element with `draggable="true"`, what data to set depends on what you intend to transfer.

A common way to transfer the element is to use the `text/html` type containing serialized HTML source code, which the receiving end can then parse and insert. For example, it would be suitable to set its data to the value of the [outerHTML](Web-API-Element-outerHTML--634aa33351.md) property of an element. `text/xml` can be used too, but ensure that the data is well-formed XML.

You may also include a plain text representation of the HTML or XML data using the `text/plain` type. The data should be just the text without any of the source tags or attributes. For instance:

```js
event.dataTransfer.items.add(element.outerHTML, "text/html");
event.dataTransfer.items.add(element.innerText, "text/plain");
```

You can also use other types that you invent for custom purposes. Strive to always include a `text/plain` alternative, unless the dragged object is specific to a particular site or application. In this case, the custom type ensures that the data cannot be dropped elsewhere.

### Dragging files from an operating system file explorer

When the dragged item is a file, an item of kind `file` is added to the drag data. The MIME type is usually determined based on the extension without inspecting the file's contents. All browsers return an empty string when the MIME type cannot be determined, although the specification requires `application/octet-stream`. Currently, dragged files can only originate outside of the browser, such as from a file explorer.

Firefox also adds a non-standard text item of type `application/x-moz-file` containing the full path of the file on the user's file system. Unless within privileged code (such as an extension), its value is the empty string.

### Dragging files to an operating system file explorer

What can be transferred out of the browser mostly depends on the browser and where it is dragged to. [Dragging images](#dragging_images) to the local file system is commonly supported and results in the image being downloaded.

Chrome supports the non-standard `DownloadURL` type. The payload should be text in the form `<MIME type>:<file name>:<file URL>`. For example:

```js
event.dataTransfer.items.add(
  "image/png:example.png:data:image/png;base64,iVBORw0K...",
  "DownloadURL",
);
```

This allows an arbitrary file to be downloaded when dragged to the file explorer, or, when dropping into another browser window, as if a [file is being dropped](#dragging_files_from_an_operating_system_file_explorer) (although CORS restrictions may apply). See [Drag out files like Gmail](https://ryanseddon.com/html5/gmail-dragout/) for a practical use case.

## See also

- [HTML Drag and Drop API (Overview)](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
