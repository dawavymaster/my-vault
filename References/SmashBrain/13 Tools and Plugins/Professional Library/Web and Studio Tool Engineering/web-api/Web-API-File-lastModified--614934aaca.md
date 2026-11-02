---
title: 'MDN — File: lastModified property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File/lastModified
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d233c54f36cb843af43c3766a26f6e53b9b662447c7a8ebb93f9d465f5646100
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — File: lastModified property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [File](Web-API-File--8e419181af.md) · [File: File() constructor](Web-API-File-File--386cdca162.md) · [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File/lastModified) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file/lastmodified/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file/lastmodified/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.File.lastModified`

## Reference text

*[worker availability: see upstream page]*

The **`lastModified`** read-only property of the [File](Web-API-File--8e419181af.md) interface provides the
last modified date of the file as the number of milliseconds since the Unix
epoch (January 1, 1970 at midnight). Files without a known last modified date return the
current date.

## Value

An integer that represents the number of milliseconds since the Unix epoch.

## Examples

The example below will loop through the files you choose, and print whether each file was modified within the past year.

### HTML

```html
<input type="file" id="file-picker" name="fileList" multiple />
<output id="output"></output>
```

```css hidden
output {
  display: block;
  white-space: pre-wrap;
}
```

### JavaScript

```js
const output = document.getElementById("output");
const filePicker = document.getElementById("file-picker");

filePicker.addEventListener("change", (event) => {
  const files = event.target.files;
  const now = new Date();
  output.textContent = "";

  for (const file of files) {
    const date = new Date(file.lastModified);
    // true if the file hasn't been modified for more than 1 year
    const stale = now.getTime() - file.lastModified > 31_536_000_000;
    output.textContent += `${file.name} is ${
      stale ? "stale" : "fresh"
    } (${date}).\n`;
  }
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File/lastModified)

### Dynamically created files

If a File is created dynamically, the last modified time can be supplied in the
[File()](Web-API-File-File--386cdca162.md) constructor function. If it is missing,
`lastModified` is normally set to the current time at the moment the `File` object gets created.

In Firefox, if the file parts include a file read from disk, the new file can inherit that file's modification time instead.

```js
const fileWithDate = new File([], "file.bin", {
  lastModified: new Date(2017, 1, 1),
});
console.log(fileWithDate.lastModified); // returns 1485903600000

const fileWithoutDate = new File([], "file.bin");
console.log(fileWithoutDate.lastModified); // returns current time
```

## Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of `lastModified` may be reduced depending on browser settings.

When a `lastModified` value is supplied to the [File()](Web-API-File-File--386cdca162.md) constructor, the browser does not apply timer rounding to the supplied time. The same applies to modification times read from disk, whose precision depends on the file system, including those inherited from file parts in Firefox.

When the constructor uses the current time as the default `lastModified`, it obtains the current time in the same way as [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md). It inherits the precision of that clock reading without introducing additional inaccuracy.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File/lastModified)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File/lastModified)

## See also

- [File](Web-API-File--8e419181af.md)
