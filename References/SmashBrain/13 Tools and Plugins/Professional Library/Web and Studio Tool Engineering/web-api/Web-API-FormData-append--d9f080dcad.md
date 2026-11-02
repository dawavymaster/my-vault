---
title: 'MDN — FormData: append() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FormData/append
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1aae82fdc2cea8b180a58e9d065c3f2362a9ab674032bc130e86df73538051d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — FormData: append() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [File](Web-API-File--8e419181af.md) · [FormData](Web-API-FormData--8065b9d797.md) · [FormData: set() method](Web-API-FormData-set--07f47a7be3.md) · [Using FormData Objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FormData/append) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdata/append/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdata/append/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FormData.append`

## Reference text

*[worker availability: see upstream page]*

The **`append()`** method of the [FormData](Web-API-FormData--8065b9d797.md) interface appends a new value onto an existing key inside a `FormData` object, or adds the key if it does not already exist.

The difference between [set()](Web-API-FormData-set--07f47a7be3.md) and `append()` is that if the specified key already exists, `set()` will overwrite all existing values with the new one, whereas `append()` will append the new value onto the end of the existing set of values.

## Syntax

```js-nolint
append(name, value)
append(name, value, filename)
```

### Parameters

- `name`
  - : The name of the field whose data is contained in `value`.
- `value`
  - : The field's value. This can be a string or [Blob](Web-API-Blob--ebae84163e.md) (including subclasses such as [File](Web-API-File--8e419181af.md)). If none of these are specified the value is converted to a string.
- `filename` *[optional]*
  - : The filename reported to the server (a string), when a [Blob](Web-API-Blob--ebae84163e.md) or [File](Web-API-File--8e419181af.md) is passed as the second parameter. The default filename for [Blob](Web-API-Blob--ebae84163e.md) objects is "blob". The default filename for [File](Web-API-File--8e419181af.md) objects is the file's filename.

> [!NOTE]
> If you specify a [Blob](Web-API-Blob--ebae84163e.md) as the data to append to the `FormData` object, the filename that will be reported to the server in the "Content-Disposition" header used to vary from browser to browser.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
formData.append("username", "Chris");
```

When the value is a [Blob](Web-API-Blob--ebae84163e.md) (or a [File](Web-API-File--8e419181af.md)), you can specify its name with the `filename` parameter:

```js
formData.append("user-pic", myFileInput.files[0], "chris.jpg");
```

As with regular form data, you can append multiple values with the same name:

```js
formData.append("user-pic", myFileInput.files[0], "chris1.jpg");
formData.append("user-pic", myFileInput.files[1], "chris2.jpg");
```

If the value is not a string or a `Blob`, `append()` will convert it to a string automatically:

```js
formData.append("name", true);
formData.append("name", 72);
formData.getAll("name"); // ["true", "72"]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData/append)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData/append)

## See also

- [Using FormData objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md)
- [Form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
