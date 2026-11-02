---
title: 'MDN — TypeError: setting getter-only property "x"'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Getter_only
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d714d2c012a915b4467df5d03640957c1bddd96808f349903258ec2fd9624762
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
---

# MDN — TypeError: setting getter-only property "x"

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [get](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) · [set](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) · [Object.defineProperties()](Web-JavaScript-Reference-Global_Objects-Object-defineProperties--b3ae630d34.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Getter_only) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/getter_only/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/getter_only/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)-only exception "setting getter-only property" occurs when there is an attempt to set a new value to a property for which only a [getter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) is specified, or when setting a [private accessor property](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) that similarly only has a getter defined.

## Message

```plain
TypeError: Cannot set property x of #<Object> which has only a getter (V8-based)
TypeError: '#x' was defined without a setter (V8-based)
TypeError: setting getter-only property "x" (Firefox)
TypeError: Attempted to assign to readonly property. (Safari)
TypeError: Trying to access an undefined private setter (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) only.

## What went wrong?

There is an attempt to set a new value to a property for which only a [getter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) is specified.
While this will be silently ignored in non-strict mode, it will throw a
[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md). Classes are always in strict mode, so assigning to a getter-only private element always throws this error.

## Examples

### Property with no setter

The example below shows how to set a getter for a property.
It doesn't specify a [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md), so a
`TypeError` will be thrown upon trying to set the `temperature`
property to `30`. For more details see also the
[Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) page.

```js example-bad
"use strict";

function Archiver() {
  const temperature = null;
  Object.defineProperty(this, "temperature", {
    get() {
      console.log("get!");
      return temperature;
    },
  });
}

const arc = new Archiver();
arc.temperature; // 'get!'

arc.temperature = 30;
// TypeError: setting getter-only property "temperature"
```

To fix this error, you will either need to remove the `arc.temperature = 30` line, which attempts to
set the temperature property, or you will need to implement a [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) for it, for
example like this:

```js example-good
"use strict";

function Archiver() {
  let temperature = null;
  const archive = [];

  Object.defineProperty(this, "temperature", {
    get() {
      console.log("get!");
      return temperature;
    },
    set(value) {
      temperature = value;
      archive.push({ val: temperature });
    },
  });

  this.getArchive = function () {
    return archive;
  };
}

const arc = new Archiver();
arc.temperature; // 'get!'
arc.temperature = 11;
arc.temperature = 13;
arc.getArchive(); // [{ val: 11 }, { val: 13 }]
```

## See also

- [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)
- [Object.defineProperties()](Web-JavaScript-Reference-Global_Objects-Object-defineProperties--b3ae630d34.md)
