---
title: 'MDN — Event: eventPhase property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Event/eventPhase
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9668f5ba8057f3f7e24e52c85cfa99ec853f7b78367973f885dd3d72d1e13787
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — Event: eventPhase property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Window](Web-API-Window--0813be973f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Event/eventPhase) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/eventphase/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/eventphase/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Event.eventPhase`

## Reference text

*[worker availability: see upstream page]*

The **`eventPhase`** read-only property of the
[Event](Web-API-Event--dafe6b375e.md) interface indicates which phase of the event flow is currently
being evaluated.

## Value

Returns an integer value which specifies the current evaluation phase of the event
flow. Possible values are:

- `Event.NONE` (0)
  - : The event is not being processed at this time.
- `Event.CAPTURING_PHASE` (1)
  - : The event is being propagated through the target's ancestor objects.
    This process starts with the [Window](Web-API-Window--0813be973f.md), then [Document](Web-API-Document--50ea3a2869.md),
    then the [HTMLHtmlElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHtmlElement), and so on through the elements
    until the target's parent is reached.
    [Event listeners](Web-API-EventTarget-addEventListener--62919e8c7d.md)
    registered for capture mode when [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) was
    called are triggered during this phase.
- `Event.AT_TARGET` (2)
  - : The event has arrived at
    [the event's target](Web-API-EventTarget--2559768534.md).
    Event listeners registered for this phase are called at this time. If
    [Event.bubbles](https://developer.mozilla.org/en-US/docs/Web/API/Event/bubbles) is `false`, processing
    the event is finished after this phase is complete.
- `Event.BUBBLING_PHASE` (3)
  - : The event is propagating back up through the target's ancestors in reverse order,
    starting with the parent, and eventually reaching the containing [Window](Web-API-Window--0813be973f.md).
    This is known as _bubbling_, and occurs only if [Event.bubbles](https://developer.mozilla.org/en-US/docs/Web/API/Event/bubbles) is
    `true`. [Event listeners](Web-API-EventTarget-addEventListener--62919e8c7d.md) registered for this phase are triggered during this process.

## Example

### HTML

```html
<h4>Event Propagation Chain</h4>
<ul>
  <li>Click 'd1'</li>
  <li>Analyze event propagation chain</li>
  <li>Click next div and repeat the experience</li>
  <li>Change Capturing mode</li>
  <li>Repeat the experience</li>
</ul>
<input type="checkbox" id="chCapture" />
<label for="chCapture">Use Capturing</label>
<div id="d1">
  d1
  <div id="d2">
    d2
    <div id="d3">
      d3
      <div id="d4">d4</div>
    </div>
  </div>
</div>
<div id="divInfo"></div>
```

### CSS

```css
div {
  margin: 20px;
  padding: 4px;
  border: thin black solid;
}

#divInfo {
  margin: 18px;
  padding: 8px;
  background-color: white;
  font-size: 80%;
}
```

### JavaScript

```js
let clear = false;
const divInfo = document.getElementById("divInfo");
const divs = document.getElementsByTagName("div");
const chCapture = document.getElementById("chCapture");

chCapture.addEventListener("click", () => {
  removeListeners();
  addListeners();
  clearDivs();
});
clearDivs();
addListeners();

function removeListeners() {
  for (const div of divs) {
    if (div.id !== "divInfo") {
      div.removeEventListener("click", onDivClick, true);
      div.removeEventListener("click", onDivClick, false);
    }
  }
}

function addListeners() {
  for (const div of divs) {
    if (div.id !== "divInfo") {
      if (chCapture.checked) {
        div.addEventListener("click", onDivClick, true);
      } else {
        div.addEventListener("click", onDivClick, false);
        div.onmousemove = () => {
          clear = true;
        };
      }
    }
  }
}

function onDivClick(e) {
  if (clear) {
    clearDivs();
    clear = false;
  }
  if (e.eventPhase === 2) {
    e.currentTarget.style.backgroundColor = "red";
  }
  const level =
    ["none", "capturing", "target", "bubbling"][e.eventPhase] ?? "error";
  const para = document.createElement("p");
  para.textContent = `${e.currentTarget.id}; eventPhase: ${level}`;
  divInfo.appendChild(para);
}

function clearDivs() {
  for (let i = 0; i < divs.length; i++) {
    if (divs[i].id !== "divInfo") {
      divs[i].style.backgroundColor = i % 2 !== 0 ? "#f6eedb" : "#cceeff";
    }
  }
  divInfo.textContent = "";
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/eventPhase)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/eventPhase)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/eventPhase)
