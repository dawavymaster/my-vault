---
title: 'MDN — MouseEvent: relatedTarget property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/relatedTarget
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1fe582173a74fe49419c19f7aa0cd8c5c29c362ef7a6cfe4b000da7499655f7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — MouseEvent: relatedTarget property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md) · [Element: mouseleave event](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) · [Element: mouseout event](Web-API-Element-mouseout_event--32527dfa98.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [FocusEvent: relatedTarget property](Web-API-FocusEvent-relatedTarget--97b9202ed0.md) · [HTMLElement: dragenter event](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/relatedTarget) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/relatedtarget/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/relatedtarget/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MouseEvent.relatedTarget`

## Reference text

The **`MouseEvent.relatedTarget`** read-only property is the secondary target for the mouse event, if there is one.

That is:

<table class="no-markdown">
  <thead>
    <tr>
      <th>Event name</th>
      <th><code>target</code></th>
      <th><code>relatedTarget</code></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)</td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device entered to
      </td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device exited from
      </td>
    </tr>
    <tr>
      <td>[mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)</td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device exited from
      </td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device entered to
      </td>
    </tr>
    <tr>
      <td>[mouseout](Web-API-Element-mouseout_event--32527dfa98.md)</td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device exited from
      </td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device entered to
      </td>
    </tr>
    <tr>
      <td>[mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)</td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device entered to
      </td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device exited from
      </td>
    </tr>
    <tr>
      <td>[dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)</td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device entered to
      </td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device exited from
      </td>
    </tr>
    <tr>
      <td>[dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)</td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device exited from
      </td>
      <td>
        The [EventTarget](Web-API-EventTarget--2559768534.md) the pointing device entered to
      </td>
    </tr>
  </tbody>
</table>

For events with no secondary target, `relatedTarget` returns
`null`.

[FocusEvent.relatedTarget](Web-API-FocusEvent-relatedTarget--97b9202ed0.md) is a similar property for focus events.

## Value

An [EventTarget](Web-API-EventTarget--2559768534.md) object or `null`.

## Examples

Try moving your mouse cursor into and out of the red and blue boxes.

### HTML

```html
<body id="body">
  <div id="outer">
    <div id="red"></div>
    <div id="blue"></div>
  </div>
  <p id="log"></p>
</body>
```

### CSS

```css
#outer {
  width: 250px;
  height: 125px;
  display: flex;
}

#red {
  flex-grow: 1;
  background: red;
}

#blue {
  flex-grow: 1;
  background: blue;
}

#log {
  max-height: 120px;
  overflow-y: scroll;
}
```

### JavaScript

```js
const mouseoutLog = document.getElementById("log"),
  red = document.getElementById("red"),
  blue = document.getElementById("blue");

red.addEventListener("mouseover", overListener);
red.addEventListener("mouseout", outListener);
blue.addEventListener("mouseover", overListener);
blue.addEventListener("mouseout", outListener);

function outListener(event) {
  let related = event.relatedTarget ? event.relatedTarget.id : "unknown";

  mouseoutLog.innerText = `\nfrom ${event.target.id} into ${related} ${mouseoutLog.innerText}`;
}

function overListener(event) {
  let related = event.relatedTarget ? event.relatedTarget.id : "unknown";

  mouseoutLog.innerText = `\ninto ${event.target.id} from ${related} ${mouseoutLog.innerText}`;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/relatedTarget)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/relatedTarget)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/relatedTarget)

## See also

- [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)
