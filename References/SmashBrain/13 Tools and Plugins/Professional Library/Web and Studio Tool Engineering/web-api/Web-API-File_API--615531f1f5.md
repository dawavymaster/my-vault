---
title: MDN — File API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3ecaafc5ef2755778ec81f7a992c1a1211866ed23a63b5b72553457f7a38a356
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 692
---

# MDN — File API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [DataTransfer: files property](Web-API-DataTransfer-files--b7b97068cd.md) · [File](Web-API-File--8e419181af.md) · [FileList](Web-API-FileList--feb71d5c59.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://w3c.github.io/FileAPI/`

## Reference text

[MDN DefaultAPISidebar — File API](https://developer.mozilla.org/en-US/docs/Web/API/File_API)*[worker availability: see upstream page]*

## Concepts and Usage

The File API enables web applications to access files and their contents.

Web applications can access files when the user makes them available, either using a [file `<input>` element](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) or [via drag and drop](Web-API-DataTransfer-files--b7b97068cd.md).

Sets of files made available in this way are represented as [FileList](Web-API-FileList--feb71d5c59.md) objects, which enable a web application to retrieve individual [File](Web-API-File--8e419181af.md) objects. In turn [File](Web-API-File--8e419181af.md) objects provide access to metadata such as the file's name, size, type, and last modified date.

[File](Web-API-File--8e419181af.md) objects can be passed to [FileReader](Web-API-FileReader--1e09fbd27a.md) objects to access the contents of the file. The [FileReader](Web-API-FileReader--1e09fbd27a.md) interface is asynchronous, but a synchronous version, available only in [web workers](Web-API-Web_Workers_API--375311b38e.md), is provided by the [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md) interface.

## Relationship to other file-related APIs

There are two other major APIs that also deal with files: [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) and [File System API](Web-API-File_System_API--ad68eb0532.md).

The File API is the most basic one. It supports reading and processing file data explicitly provided by the user in the form of a form element input or drag-and-drop operation. It also enables binary data handling via blobs.

The File and Directory Entries API, like the File API, also deals with files provided by the user via form inputs or drag-and-drop operations. However, instead of a single file, the input element now allows the selection of a directory or multiple files. The API then provides a way to process the directory or files. It is mostly Chrome's own invention—you will find that its extensions to other interfaces are all prefixed with `webkit`. The [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) has a more complete story about its implementation and standardization. It was originally intended to support a full virtual file system, but now only supports read operations on user-provided data.

The File System API provides a virtual file system for web applications, so that they can persistently store data in a virtual system which is private to the document's origin (known as an [Origin private file system (OPFS)](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md)). The File System Access API further extends the File System API to allow websites to read and write user files, subject to user consent. Unlike the File API and the File and Directory Entries API, the File System API is purely JavaScript and does not deal with form inputs.

## Interfaces

- [Blob](Web-API-Blob--ebae84163e.md)
  - : Represents a "Binary Large Object", meaning a file-like object of immutable, raw data; a [Blob](Web-API-Blob--ebae84163e.md) can be read as text or binary data, or converted into a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) so its methods can be used for processing the data.
- [File](Web-API-File--8e419181af.md)
  - : Provides information about a file and allows JavaScript in a web page to access its content.
- [FileList](Web-API-FileList--feb71d5c59.md)
  - : Returned by the `files` property of the HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element; this lets you access the list of files selected with the `<input type="file">` element. It's also used for a list of files dropped into web content when using the drag and drop API; see the [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object for details on this usage.
- [FileReader](Web-API-FileReader--1e09fbd27a.md)
  - : Enables web applications to asynchronously read the contents of files (or raw data buffers) stored on the user's computer, using [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) objects to specify the file or data to read.
- [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md)
  - : Enables web applications to synchronously read the contents of files (or raw data buffers) stored on the user's computer, using [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) objects to specify the file or data to read.

### Extensions to other interfaces

- [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md)
  - : Creates a URL that can be used to fetch a [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) object.
- [URL.revokeObjectURL()](Web-API-URL-revokeObjectURL_static--6f84ed1d23.md)
  - : Releases an existing object URL which was previously created by calling [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md).

## Examples

### Reading a file

In this example, we provide a [file `<input>` element](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md), and when the user selects a file, we read the contents of the first file selected as text, and display the result in a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).

#### HTML

```html
<input type="file" />
<div class="output"></div>
```

#### CSS

```css
.output {
  overflow: scroll;
  margin: 1rem 0;
  height: 200px;
}
```

#### JavaScript

```js
const fileInput = document.querySelector("input[type=file]");
const output = document.querySelector(".output");

fileInput.addEventListener("change", async () => {
  const [file] = fileInput.files;

  if (file) {
    output.innerText = await file.text();
  }
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_API)

## See also

- [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md): the file input element
- [Blob.text()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/text)
- The [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) interface
