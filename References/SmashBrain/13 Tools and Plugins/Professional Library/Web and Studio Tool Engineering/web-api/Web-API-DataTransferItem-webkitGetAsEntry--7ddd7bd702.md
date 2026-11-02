---
title: 'MDN — DataTransferItem: webkitGetAsEntry() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/webkitGetAsEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2c82ddec288c57073215acfd30a1f27cd1e7d0b4dca5439b36364198fc410bf1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 700
---

# MDN — DataTransferItem: webkitGetAsEntry() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemDirectoryReader: readEntries() method](Web-API-FileSystemDirectoryReader-readEntries--1ecb6910ef.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [FileSystemEntry: isDirectory property](Web-API-FileSystemEntry-isDirectory--b248e55504.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/webkitGetAsEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/webkitgetasentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/webkitgetasentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DataTransferItem.webkitGetAsEntry`

## Reference text

The **`webkitGetAsEntry()`** method of the [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) interface returns a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) or [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) representing the item if it is a file. If the item isn't a file, `null` is returned.

During a drag operation, this method can only read data in the handlers for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) and [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) events, because those are the only times the drag data store is readable. Calling it from any other drag event returns `null`. See [Reading the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) for details.

> [!NOTE]
> This function is implemented as `webkitGetAsEntry()` in non-WebKit browsers including Firefox at this time; it may be renamed to `getAsEntry()` in the future, so you should code defensively, looking for both.

## Syntax

```js-nolint
webkitGetAsEntry()
```

### Parameters

None.

### Return value

A [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)-based object describing the dropped item.
This will be either [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) or [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md).
The method aborts and returns `null` if the dropped item isn't a file, or if the [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) object is not in read or read/write mode.

## Examples

In this example, a drop zone is created, which responds to the [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event
by scanning through the dropped files and directories, outputting a hierarchical
directory listing.

### HTML

The HTML establishes the drop zone itself, which is a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with the ID `"dropzone"`, and an unordered list element with the ID `"listing"`.

```html
<p>Drag files and/or directories to the box below!</p>

<div id="dropzone">
  <div id="boxtitle">Drop Files Here</div>
</div>

<h2>Directory tree:</h2>

<ul id="listing"></ul>
```

### CSS

The styles used by the example are shown here.

```css
#dropzone {
  text-align: center;
  width: 300px;
  height: 100px;
  margin: 10px;
  padding: 10px;
  border: 4px dashed red;
  border-radius: 10px;
}

#boxtitle {
  display: table-cell;
  vertical-align: middle;
  text-align: center;
  color: black;
  font:
    bold 2em "Arial",
    sans-serif;
  width: 300px;
  height: 100px;
}

body {
  font:
    14px "Arial",
    sans-serif;
}
```

### JavaScript

First, let's look at the recursive `scanFiles()` function.
This function takes as input a [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) representing an entry in the file system to be scanned and processed (the `item` parameter), and an element into which to insert the list of contents (the `container` parameter).

> [!NOTE]
> To read all files in a directory, `readEntries` needs to be called repeatedly until it returns an empty array.
> In Chromium-based browsers, the following example will only return a max of 100 entries.

```js
let dropzone = document.getElementById("dropzone");
let listing = document.getElementById("listing");

function scanFiles(item, container) {
  let elem = document.createElement("li");
  elem.textContent = item.name;
  container.appendChild(elem);

  if (item.isDirectory) {
    let directoryReader = item.createReader();
    let directoryContainer = document.createElement("ul");
    container.appendChild(directoryContainer);
    directoryReader.readEntries((entries) => {
      entries.forEach((entry) => {
        scanFiles(entry, directoryContainer);
      });
    });
  }
}
```

`scanFiles()` begins by creating a new [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element to represent the item being scanned, inserts the name of the item into it as its text content, and then appends it to the container.
The container is always a list element in this example, as you'll see shortly.

Once the current item is in the list, the item's [isDirectory](Web-API-FileSystemEntry-isDirectory--b248e55504.md) property is checked.
If the item is a directory, we need to recurse into that directory.
The first step is to create a [FileSystemDirectoryReader](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader) to handle fetching the directory's contents.
That's done by calling the item's [createReader()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/createReader) method.
Then a new [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) is created and appended to the parent list; this will contain the directory's contents in the next level down in the list's hierarchy.

After that, [directoryReader.readEntries()](Web-API-FileSystemDirectoryReader-readEntries--1ecb6910ef.md) is called to read in all the entries in the directory.
These are each, in turn, passed into a recursive call to `scanFiles()` to process them.
Any of them which are files are inserted into the list; any which are directories are inserted into the list and a new level of the list's hierarchy is added below, and so forth.

Then come the event handlers. First, we prevent the [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event from being handled by the default handler, so that our drop zone can receive the drop:

```js
dropzone.addEventListener("dragover", (event) => {
  event.preventDefault();
});
```

The event handler that kicks everything off, of course, is the handler for the [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event:

```js
dropzone.addEventListener("drop", (event) => {
  let items = event.dataTransfer.items;

  event.preventDefault();
  listing.textContent = "";

  for (const item of items) {
    const entry = item.webkitGetAsEntry();

    if (entry) {
      scanFiles(entry, listing);
    }
  }
});
```

This fetches the list of [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) objects representing the items dropped from `event.dataTransfer.items`.
Then we call [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) to prevent the event from being handled further after we're done.

Now it's time to start building the list. First, the list is emptied by setting [listing.textContent](Web-API-Node-textContent--bc984df7ef.md) to be empty.
That leaves us with an empty [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) to begin inserting directory entries into.

Then we iterate over the items in the list of dropped items.
For each one, we call its `webkitGetAsEntry()` method to obtain a [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) representing the file.
If that's successful, we call `scanFiles()` to process the item—either by adding it to the list if it's just a file or by adding it and walking down into it if it's a directory.

### Result

You can see how this works by trying it out below. Find some files and directories and drag them in, and take a look at the resulting output.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/webkitGetAsEntry)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/webkitGetAsEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/webkitGetAsEntry)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md)
- [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md), [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry), and [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)
- Events: [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) and [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)
