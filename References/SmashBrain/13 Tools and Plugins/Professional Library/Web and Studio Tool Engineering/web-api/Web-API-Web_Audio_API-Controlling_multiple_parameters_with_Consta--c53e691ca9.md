---
title: MDN — Controlling multiple parameters with ConstantSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Controlling_multiple_parameters_with_ConstantSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bedf0d6684bc5fda479bfbf3a7df0e547c6a4c358520d6209560d642d752c80c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1298
---

# MDN — Controlling multiple parameters with ConstantSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioScheduledSourceNode: start() method](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) · [AudioScheduledSourceNode: stop() method](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) · [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) · [ConstantSourceNode: offset property](Web-API-ConstantSourceNode-offset--2604c98a99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Controlling_multiple_parameters_with_ConstantSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_audio_api/controlling_multiple_parameters_with_constantsourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_audio_api/controlling_multiple_parameters_with_constantsourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Controlling_multiple_parameters_with_ConstantSourceNode)

This article demonstrates how to use a [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) to link multiple parameters together so they share the same value, which can be changed by setting the value of the [ConstantSourceNode.offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) parameter.

You may sometimes want multiple audio parameters to be linked so they share the same value while being changed somehow. For example, perhaps you have a set of oscillators, two of which need to share the same configurable volume, or you have a filter applied to specific inputs but not all of them. You could use a loop and change the value of each affected [AudioParam](Web-API-AudioParam--969f837bc1.md) one at a time. Still, there are two drawbacks to doing it that way: first, that's extra code that, as you're about to see, you don't have to write; and second, that loop uses valuable CPU time on your thread (likely the main thread), and there's a way to offload all that work to the audio rendering thread, which is optimized for this kind of work and may run at a more appropriate priority level than your code.

The solution is simple, and it involves using an audio node type that, at first glance, doesn't look all that useful: [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md).

## The technique

Using a `ConstantSourceNode` is an effortless way to do something that sounds like it might be hard. You need to create a [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) and connect it to all of the [AudioParam](Web-API-AudioParam--969f837bc1.md)s whose values should be linked to always match each other. Since `ConstantSourceNode`'s [offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) value is sent straight through to all of its outputs, it acts as a splitter for that value, sending it to each connected parameter.

The diagram below shows how this works; an input value, `N`, is set as the value of the [ConstantSourceNode.offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) property. The `ConstantSourceNode` can have as many outputs as necessary; in this case, we've connected it to three nodes: two [GainNode](Web-API-GainNode--2168985175.md)s and a [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md). So `N` becomes the value of the specified parameter ([gain](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/gain) for the [GainNode](Web-API-GainNode--2168985175.md)s and pan for the [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md)).

[Source image: Diagram in SVG showing how ConstantSourceNode can be used to split an input parameter to share it with multiple nodes.](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Controlling_multiple_parameters_with_ConstantSourceNode/customsourcenode-as-splitter.svg)

As a result, every time you change `N` (the value of the input [AudioParam](Web-API-AudioParam--969f837bc1.md)), the values of the two `GainNode.gain` properties and the value of the `StereoPannerNode` 's `pan` properties are all set to `N` as well.

## Example

Let's take a look at this technique in action. In this simple example, we create three [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) objects. Two of them have adjustable gain, controlled using a shared input control. The other oscillator has a fixed volume.

### HTML

The HTML content for this example is primarily a checkbox, shaped as an actual button, to toggle the oscillator tones on and off and an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of type `range` to control the volume of two of the three oscillators.

```html
<div class="controls">
  <input type="checkbox" id="playButton" />
  <label for="playButton">Activate: </label>
  <label for="volumeControl">Volume: </label>
  <input
    type="range"
    min="0.0"
    max="1.0"
    step="0.01"
    value="0.8"
    name="volume"
    id="volumeControl" />
</div>

<p>
  Toggle the checkbox above to start and stop the tones, and use the volume
  control to change the volume of the notes E and G in the chord.
</p>
```

```css hidden
.controls {
  width: 400px;
  position: relative;
  vertical-align: middle;
  height: 44px;
}

#playButton:checked + label::after {
  content: "⏸";
}

#playButton:not(:checked) + label::after {
  content: "▶️";
}

#playButton + label::after {
  cursor: pointer;
}

#playButton {
  vertical-align: middle;
  display: none;
}

#volumeControl {
  vertical-align: bottom;
}

label {
  vertical-align: middle;
}
```

### JavaScript

Now let's look at the JavaScript code, a piece at a time.

#### Setting up

Let's start by looking at the global variable initialization.

```js
// Useful UI elements
const playButton = document.querySelector("#playButton");
const volumeControl = document.querySelector("#volumeControl");

// The audio context and the node will be initialized after the first request
let context = null;
let oscNode1 = null;
let oscNode2 = null;
let oscNode3 = null;
let constantNode = null;
let gainNode1 = null;
let gainNode2 = null;
let gainNode3 = null;
```

These variables are:

- `context`
  - : The [AudioContext](Web-API-AudioContext--93abcf6983.md) in which all the audio nodes live; it will be initialized during after a user-action.
- `playButton` and `volumeControl`
  - : References to the play button and volume control elements.
- `oscNode1`, `oscNode2`, and `oscNode3`
  - : The three [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md)s used to generate the chord.
- `gainNode1`, `gainNode2`, and `gainNode3`
  - : The three [GainNode](Web-API-GainNode--2168985175.md) instances which provide the volume levels for each of the three oscillators. `gainNode2` and `gainNode3` will be linked together to have the same, adjustable, value using the [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md).
- `constantNode`
  - : The [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) used to control the values of `gainNode2` and `gainNode3` together.

Now let's look at the `setup()` function, called when the user toggles the play button for the first time; it handles all the initialization tasks to set up the audio graph.

```js
function setup() {
  context = new AudioContext();

  gainNode1 = new GainNode(context, {
    gain: 0.5,
  });
  gainNode2 = new GainNode(context, {
    gain: gainNode1.gain.value,
  });
  gainNode3 = new GainNode(context, {
    gain: gainNode1.gain.value,
  });

  volumeControl.value = gainNode1.gain.value;

  constantNode = new ConstantSourceNode(context, {
    offset: volumeControl.value,
  });
  constantNode.connect(gainNode2.gain);
  constantNode.connect(gainNode3.gain);
  constantNode.start();

  gainNode1.connect(context.destination);
  gainNode2.connect(context.destination);
  gainNode3.connect(context.destination);

  // All is set up. We can hook the volume control.
  volumeControl.addEventListener("input", changeVolume);
}
```

First, we get access to the window's [AudioContext](Web-API-AudioContext--93abcf6983.md), stashing the reference in `context`. Then we get references to the control widgets, setting `playButton` to reference the play button and `volumeControl` to reference the slider control that the user will use to adjust the gain on the linked pair of oscillators.

Next, the [GainNode](Web-API-GainNode--2168985175.md) `gainNode1` is created to handle the volume for the non-linked oscillator (`oscNode1`). We set that gain to 0.5. We also create `gainNode2` and `gainNode3`, set their values to match `gainNode1`, then set the value of the volume slider to the same value, so it stays synchronized with the gain level it controls.

Once all the gain nodes are created, we create the [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md), `constantNode`. We connect its output to the `gain` [AudioParam](Web-API-AudioParam--969f837bc1.md) on both `gainNode2` and `gainNode3`, and we start the constant node running by calling its [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) method; now it's sending the value 0.5 to the two gain nodes' values, and any change to [constantNode.offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) will automatically set the gain of both `gainNode2` and `gainNode3` (affecting their audio inputs as expected).

Finally, we connect all the gain nodes to the [AudioContext](Web-API-AudioContext--93abcf6983.md)'s [destination](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/destination), so that any sound delivered to the gain nodes will reach the output, whether that output be speakers, headphones, a recording stream, or any other destination type.

Then we assign a handler for the volume slider's [input](Web-API-Element-input_event--250b05ab6d.md) event (see [Controlling the linked oscillators](#controlling_the_linked_oscillators) to see the very short `changeVolume()` method).

Right after declaring the `setup()` function, we add a handler to the play checkbox's [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event (see [Toggling the oscillators on and off](#toggling_the_oscillators_on_and_off) for more on the `togglePlay()` method), and the stage is set. Let's see how the action plays out.

```js
playButton.addEventListener("change", togglePlay);
```

#### Toggling the oscillators on and off

Because [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) doesn't support the notion of being in a paused state, we have to simulate it by terminating the oscillators and starting them again when the user clicks on the play checkbox again to toggle them back on. Let's look at the code.

```js
function togglePlay(event) {
  if (!playButton.checked) {
    stopOscillators();
  } else {
    // If it is the first start, initialize the audio graph
    if (!context) {
      setup();
    }
    startOscillators();
  }
}
```

If the `playButton` widget is unchecked, we're already playing the oscillators, and we call `stopOscillators()` to shut down the oscillators. See [Stopping the oscillators](#stopping_the_oscillators) below for that code.

If the `playButton` widget is checked, indicating that we're currently paused, we call `startOscillators()` to start the oscillators playing their tones. Below, we describe that code under [Starting the oscillators](#starting_the_oscillators).

#### Controlling the linked oscillators

The `changeVolume()` function, the event handler for the slider control for the gain on the linked oscillator pair, looks like this:

```js
function changeVolume(event) {
  constantNode.offset.value = volumeControl.value;
}
```

That simple function controls the gain on both nodes. All we have to do is set the value of the [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)'s [offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) parameter. That value becomes the node's constant output value, fed to all its outputs, `gainNode2` and `gainNode3`.

While this is an elementary example, imagine having a 32 oscillator synthesizer with multiple linked parameters in play across many patched nodes. Shortening the number of operations to adjust them all will prove invaluable for both code size and performance.

#### Starting the oscillators

When the user clicks the play/pause toggle button while the oscillators aren't playing, the `startOscillators()` function gets called.

```js
function startOscillators() {
  oscNode1 = new OscillatorNode(context, {
    type: "sine",
    frequency: 261.6255653005986, // middle C
  });
  oscNode1.connect(gainNode1);

  oscNode2 = new OscillatorNode(context, {
    type: "sine",
    frequency: 329.6275569128699, // E
  });
  oscNode2.connect(gainNode2);

  oscNode3 = new OscillatorNode(context, {
    type: "sine",
    frequency: 391.99543598174927, // G
  });
  oscNode3.connect(gainNode3);

  oscNode1.start();
  oscNode2.start();
  oscNode3.start();
}
```

Each of the three oscillators is set up the same way, creating the [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) by calling the [OscillatorNode()](Web-API-OscillatorNode-OscillatorNode--46cb5eacf0.md) constructor with two options:

1. Set the oscillator's `type` to `"sine"` to use a sine wave as the audio waveform.
2. Set the oscillator's `frequency` to the desired value; in this case, `oscNode1` is set to a middle C, while `oscNode2` and `oscNode3` round out the chord by playing the E and G notes.

Then, we connect the new oscillator to the corresponding gain node.

Once all three oscillators have been created, they're started by calling each one's [ConstantSourceNode.start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) method in turn.

#### Stopping the oscillators

Stopping the oscillators when the user toggles the play state to pause the tones is as simple as stopping each node.

```js
function stopOscillators() {
  oscNode1.stop();
  oscNode2.stop();
  oscNode3.stop();
}
```

Each node is stopped by calling its [ConstantSourceNode.stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) method.

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Controlling_multiple_parameters_with_ConstantSourceNode)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Simple synth keyboard](Web-API-Web_Audio_API-Simple_synth--c415e267b2.md) (example)
- [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md)
- [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)
