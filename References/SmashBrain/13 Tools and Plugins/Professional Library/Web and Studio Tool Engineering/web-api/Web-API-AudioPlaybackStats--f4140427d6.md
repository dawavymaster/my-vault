---
title: MDN — AudioPlaybackStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9254a53f7ac2d632f004df0cf9b83a52a74d0ceb86ca49f282bae7f2026d3481
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1049
upstream_status:
- experimental
---

# MDN — AudioPlaybackStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [GainNode](Web-API-GainNode--2168985175.md) · [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<ul>` HTML unordered list element](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioplaybackstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioplaybackstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioPlaybackStats`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats)

The **`AudioPlaybackStats`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) provides access to duration, underrun, and latency statistics for the associated [AudioContext](Web-API-AudioContext--93abcf6983.md). These statistics allow you to measure audio delay and glitches.

An audio context's `AudioPlaybackStats` object can be accessed via its [AudioContext.playbackStats](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/playbackStats) property. The returned `AudioPlaybackStats` object is live — the contained property values are updated once every second.

## Description

In applications that play audio, it is beneficial to measure audio [latency](https://developer.mozilla.org/en-US/docs/Glossary/latency) and underrun because both can contribute to a poor audio experience:

- **Audio latency**
  - : A measure of the delay between the user activating a control (such as a play button) and the audio playing as expected. Significant latency can make an application feel unresponsive.
- **Underrun**
  - : A gap in playback when the audio application runs out of buffered audio data to play before new data arrives to replace it — in other words, it can't provide audio frames to the output device fast enough. This can happen due to audio graph complexity, CPU overload, or malfunctions in other audio programs. The result is an audible "glitch" — a click, a pop, or an audio dropout — because the application has nothing to play and fills the gap with silence or noise.

If you detect underruns, take action to avoid more in the future – for example, by providing a larger buffer or by freeing up system resources. Use a larger buffer carefully because it can increase latency; it is important to achieve a balance. You can reduce latency by simplifying the required processing or by reducing the playback buffer size.

Web audio performance varies greatly across devices, from high-end modern desktop computers to low-end budget mobile phones. The `AudioPlaybackStats` object allows you to collect telemetry data from your users to understand how your app performs in the "real world". Use this data to identify and respond to latency and underrun problems.

For example, you could create an "adaptive" audio system that detects when underrun or latency exceeds a certain threshold (when the audio starts glitching), and takes the following actions:

- Reduce computation load by cutting down the maximum number of voices in play at once or removing complex filters.
- Prompt the user to close other tabs or apps or to switch their audio output device.

### Underrun statistics provided by the interface

Underruns are defined in terms of **underrun frames** and **underrun events**:

- Underrun frame
  - : An audio frame, typically silence in the case of a web application, played by the output device when there is no actual audio data from the audio context.
- Underrun event
  - : The playback of a continuous sequence of underrun frames. The duration of the underrun event is the total duration of the sequence of underrun frames.

The number of underrun events since the audio context initialization is reported by the [AudioPlaybackStats.underrunEvents](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/underrunEvents) property, and the duration of those underrun events is reported by the [AudioPlaybackStats.underrunDuration](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/underrunDuration) property. This allows you to find out how often and for how long the audio cuts out due to underrun.

### Latency statistics provided by the interface

The audio context's latency can be measured using the [AudioPlaybackStats.averageLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/averageLatency), [AudioPlaybackStats.minimumLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/minimumLatency), and [AudioPlaybackStats.maximumLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/maximumLatency) properties.

It is possible to retrieve the immediate playout latency of the audio context via the [AudioContext.outputLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/outputLatency) property; however, this is an instantaneous value that fluctuates rapidly. `AudioPlaybackStats` provides the average, minimum, and maximum latency over time, which is more useful for identifying persistent performance issues.

## Instance properties

- [AudioPlaybackStats.averageLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/averageLatency) *[read-only]* *[experimental]*
  - : A number indicating the average latency since the audio context was initialized or since [AudioPlaybackStats.resetLatency()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/resetLatency) was last called.
- [AudioPlaybackStats.minimumLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/minimumLatency) *[read-only]* *[experimental]*
  - : A number indicating the minimum latency since the audio context was initialized or since [AudioPlaybackStats.resetLatency()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/resetLatency) was last called.
- [AudioPlaybackStats.maximumLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/maximumLatency) *[read-only]* *[experimental]*
  - : A number indicating the maximum latency since the audio context was initialized or since [AudioPlaybackStats.resetLatency()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/resetLatency) was last called.
- [AudioPlaybackStats.totalDuration](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/totalDuration) *[read-only]* *[experimental]*
  - : A number indicating the total duration of all audio frames since the audio context was initialized.
- [AudioPlaybackStats.underrunDuration](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/underrunDuration) *[read-only]* *[experimental]*
  - : A number indicating the total duration of the underrun events that have occurred since the audio context was initialized.
- [AudioPlaybackStats.underrunEvents](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/underrunEvents) *[read-only]* *[experimental]*
  - : A number indicating how many underrun events have occurred since the audio context was initialized.

## Instance methods

- [AudioPlaybackStats.resetLatency()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/resetLatency) *[experimental]*
  - : Resets the start of the interval during which latency statistics are measured to the current time.
- [AudioPlaybackStats.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `AudioPlaybackStats` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

### Reporting audio playback stats

This example demonstrates how to report audio stats accessed via the `AudioPlaybackStats` object.

#### HTML

We include three [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements — one to start the audio playing, one to retrieve and display a set of stats, and one to run the [AudioPlaybackStats.resetLatency()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/resetLatency) method. We also include a [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) element inside which stats will be displayed.

```html live-sample___playback-stats
<p>
  <button class="play">Play audio</button>
  <button class="stats">Display stats</button>
  <button class="reset">Reset latency</button>
</p>
<hr />
<ul class="output"></ul>
```

```css hidden live-sample___playback-stats
ul {
  width: 80%;
  margin: 0 auto;
}
li {
  margin-bottom: 10px;
}
```

#### JavaScript

In our JavaScript, we begin by grabbing references to the buttons and the output list. We also disable our stats and reset buttons, because they won't do anything initially. We'll enable them again once they have event listeners attached.

```js live-sample___playback-stats
const playBtn = document.querySelector(".play");
const statsBtn = document.querySelector(".stats");
const resetBtn = document.querySelector(".reset");
const output = document.querySelector(".output");

statsBtn.disabled = true;
resetBtn.disabled = true;
```

Next, we add a `click` event listener to the play button so that when it is clicked, we:

- Create a new [AudioContext](Web-API-AudioContext--93abcf6983.md) and disable the play button so it can't be pressed again.
- Run some feature detection code that checks if the [AudioContext.playbackStats](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/playbackStats) property exists. If it doesn't, we display a "Your browser doesn't support `AudioPlaybackStats`." message in a list item in the output list, and `return` out of the function.
- Create a basic audio graph consisting of an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) and a [GainNode](Web-API-GainNode--2168985175.md) and start the oscillator playing.
- Enable the stats button and give it a `click` event listener so that when it is clicked, we write the different stats available in the audio context's `AudioPlaybackStats` object into a text string and display it in a list item in the output list.
- Enable the reset button and give it a `click` event listener so that when it is clicked, we run the [AudioPlaybackStats.resetLatency()](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats/resetLatency) method.

```js live-sample___playback-stats
playBtn.addEventListener("click", () => {
  const audioCtx = new AudioContext();
  playBtn.disabled = true;

  if (!audioCtx.playbackStats) {
    const listItem = document.createElement("li");
    listItem.textContent = "Your browser doesn't support AudioPlaybackStats.";
    output.appendChild(listItem);
    return;
  }

  const oscillator = audioCtx.createOscillator();
  oscillator.type = "square";
  oscillator.frequency.setValueAtTime(100, audioCtx.currentTime);
  const gain = audioCtx.createGain();
  gain.gain.value = 0.006;

  oscillator.connect(gain);
  gain.connect(audioCtx.destination);
  oscillator.start();

  const stats = audioCtx.playbackStats;

  statsBtn.disabled = false;
  statsBtn.addEventListener("click", () => {
    const listItem = document.createElement("li");
    const statsText = `Underrun duration: ${stats.underrunDuration}
                       Underrun events: ${stats.underrunEvents}
                       Total duration: ${stats.totalDuration}
                       Average latency: ${stats.averageLatency}
                       Min latency: ${stats.minimumLatency}
                       Max latency: ${stats.maximumLatency}`;
    listItem.textContent = statsText;
    output.appendChild(listItem);
  });

  resetBtn.disabled = false;
  resetBtn.addEventListener("click", () => {
    stats.resetLatency();
  });
});
```

#### Result

The rendered output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats)

Click the "Play audio" button to start the oscillator tone playing. Now, when you click the "Display stats" button, you'll see the different stats available in the `AudioPlaybackStats` object displayed in a list item.

If you click the "Reset latency" button and then click the "Display stats" button, new statistics will appear, but the minimum latency will no longer be zero. This is because the latency is now measured from when you clicked the "Reset latency" button, not from when the audio context was initialized.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioPlaybackStats)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
