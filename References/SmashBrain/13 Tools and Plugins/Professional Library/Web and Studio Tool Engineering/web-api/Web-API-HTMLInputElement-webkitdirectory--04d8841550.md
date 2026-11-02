---
title: 'MDN — HTMLInputElement: webkitdirectory property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitdirectory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69b387a1c9cf15675f32616cee1ba34775518506c65e498ef220228d1c3c58d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — HTMLInputElement: webkitdirectory property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [File](Web-API-File--8e419181af.md) · [FileList](Web-API-FileList--feb71d5c59.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: webkitEntries property](Web-API-HTMLInputElement-webkitEntries--b791cc3495.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitdirectory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/webkitdirectory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/webkitdirectory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.webkitdirectory`

## Reference text

The **`webkitdirectory`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface reflects the [`webkitdirectory`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) HTML attribute, which indicates that [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) elements can only select directories instead of files.

When a directory is selected, the directory and its entire hierarchy of contents are included in the set of selected items.
The selected file system entries can be obtained using the [webkitEntries](Web-API-HTMLInputElement-webkitEntries--b791cc3495.md) property.

> [!NOTE]
> This property is called `webkitdirectory` in the specification due to its origins as a Google Chrome-specific API.

## Value

A Boolean; `true` if the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element should allow picking only directories or `false` if only files should be selectable.

## Description

Setting `webkitdirectory` to `true` causes the input element to offer directories for the user to select instead of files.
After the user chooses a directory, each [File](Web-API-File--8e419181af.md) object in the returned `files` has its [File.webkitRelativePath](https://developer.mozilla.org/en-US/docs/Web/API/File/webkitRelativePath) property set to a path relative to the selected ancestor directory.
For example, consider this file system:

```plain
PhotoAlbums
├── Birthdays
│   ├── Jamie's 1st birthday
│   │   ├── PIC1000.jpg
│   │   └── PIC1044.jpg
│   └── Don's 40th birthday
│       ├── PIC2343.jpg
│       └── PIC2356.jpg
└── Vacations
    └── Mars
        ├── PIC5556.jpg
        ├── PIC5684.jpg
        └── PIC5712.jpg
```

If the user chooses the `PhotoAlbums` directory, the list reported by files will contain [File](Web-API-File--8e419181af.md) objects for every file.
The entry for `PIC2343.jpg` will have a `webkitRelativePath` of `PhotoAlbums/Birthdays/Don's 40th birthday/PIC2343.jpg`.
This makes it possible to determine the selected directory's hierarchy even though the [FileList](Web-API-FileList--feb71d5c59.md) is flat.

> [!NOTE]
> The behavior of `webkitRelativePath` is different in _Chromium < 72_.
> See [this bug](https://crbug.com/124187) for further details.

## Examples

In this example, a directory picker is presented which lets the user choose one or more directories.
When the [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event occurs, a list of all files contained within the selected directory hierarchies is created and displayed.

### HTML

```html
<input type="file" id="file-picker" name="fileList" webkitdirectory multiple />
<ul id="listing"></ul>
```

### JavaScript

```js
document.getElementById("file-picker").addEventListener("change", (event) => {
  let output = document.getElementById("listing");
  for (const file of event.target.files) {
    let item = document.createElement("li");
    item.textContent = file.webkitRelativePath;
    output.appendChild(item);
  }
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitdirectory)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitdirectory)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitdirectory)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [HTMLInputElement.webkitEntries](Web-API-HTMLInputElement-webkitEntries--b791cc3495.md)
- [File.webkitRelativePath](https://developer.mozilla.org/en-US/docs/Web/API/File/webkitRelativePath)
