---
title: MDN — Audio and video manipulation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_manipulation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3e7e16984384561c6221f19bb3e92e6adb88f0549b7c969e6fd5715393acf44
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1124
---

# MDN — Audio and video manipulation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](../web-api/Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioBufferSourceNode: playbackRate property](../web-api/Web-API-AudioBufferSourceNode-playbackRate--87dbfcc57c.md) · [AudioContext](../web-api/Web-API-AudioContext--93abcf6983.md) · [AudioDestinationNode](../web-api/Web-API-AudioDestinationNode--63d0352a1f.md) · [BaseAudioContext: createPanner() method](../web-api/Web-API-BaseAudioContext-createPanner--0ff0f832e1.md) · [BiquadFilterNode](../web-api/Web-API-BiquadFilterNode--cd2bd686b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_manipulation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/guides/audio_and_video_manipulation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/guides/audio_and_video_manipulation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The beauty of the web is that you can combine technologies to create new forms. Having native audio and video in the browser means we can use these data streams with technologies such as [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md) or [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md) to modify audio and video directly, for example adding reverb/compression effects to audio, or grayscale/sepia filters to video. This article provides a reference to explain what you need to do.

## Video manipulation

The ability to read the pixel values from each frame of a video can be very useful.

### Video and canvas

The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element provides a surface for drawing graphics onto web pages; it is very powerful and can be coupled tightly with video.

The general technique is to:

1. Write a frame from the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.
2. Read the data from the `<canvas>` element and manipulate it.
3. Write the manipulated data to your "display" `<canvas>` (which effectively can be the same element).
4. Pause and repeat.

For example, let's process a video to display it in greyscale. In this case, we'll show both the source video and the output greyscale frames. Ordinarily, if you were implementing a "play video in greyscale" feature, you'd probably add `display: none` to the style for the `<video>` element, to keep the source video from being drawn to the screen while showing only the canvas showing the altered frames.

#### HTML

We can set up our video player and `<canvas>` element like this:

```html
<video id="my-video" controls width="480" height="270" crossorigin="anonymous">
  <source
    src="https://jplayer.org/video/webm/Big_Buck_Bunny_Trailer.webm"
    type="video/webm" />
  <source
    src="https://jplayer.org/video/m4v/Big_Buck_Bunny_Trailer.m4v"
    type="video/mp4" />
</video>

<canvas id="my-canvas" width="480" height="270"></canvas>
```

#### JavaScript

This code handles altering the frames.

```js
const processor = {
  timerCallback() {
    if (this.video.paused || this.video.ended) {
      return;
    }
    this.computeFrame();
    setTimeout(() => {
      this.timerCallback();
    }, 16); // roughly 60 frames per second
  },

  doLoad() {
    this.video = document.getElementById("my-video");
    this.c1 = document.getElementById("my-canvas");
    this.ctx1 = this.c1.getContext("2d");

    this.video.addEventListener("play", () => {
      this.width = this.video.width;
      this.height = this.video.height;
      this.timerCallback();
    });
  },

  computeFrame() {
    this.ctx1.drawImage(this.video, 0, 0, this.width, this.height);
    const frame = this.ctx1.getImageData(0, 0, this.width, this.height);
    const l = frame.data.length / 4;

    for (let i = 0; i < l; i++) {
      const grey =
        (frame.data[i * 4 + 0] +
          frame.data[i * 4 + 1] +
          frame.data[i * 4 + 2]) /
        3;

      frame.data[i * 4 + 0] = grey;
      frame.data[i * 4 + 1] = grey;
      frame.data[i * 4 + 2] = grey;
    }
    this.ctx1.putImageData(frame, 0, 0);
  },
};
```

Once the page has loaded you can call

```js
processor.doLoad();
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_manipulation)

This is an example showing how to manipulate video frames using a canvas. For efficiency, you should consider using [requestAnimationFrame()](../web-api/Web-API-Window-requestAnimationFrame--4318688d87.md) instead of `setTimeout()` when running on browsers that support it.

You can achieve the same result by applying the [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale) CSS function to the source `<video>` element.

> [!NOTE]
> Due to potential security issues if your video is on a different domain than your code, you'll need to enable [CORS (Cross-Origin Resource Sharing)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) on your video server.

### Video and WebGL

[WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md) is a powerful API that uses canvas to draw hardware-accelerated 3D or 2D scenes. You can combine WebGL and the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to create video textures, which means you can put video inside 3D scenes.

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_manipulation)

> [!NOTE]
> You can find the [source code of this demo on GitHub](https://github.com/mdn/dom-examples/tree/main/webgl-examples/tutorial/sample8) ([see it live](https://mdn.github.io/dom-examples/webgl-examples/tutorial/sample8/) also).

### Playback rate

We can also adjust the rate that audio and video plays at using an attribute of the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element called [playbackRate](../web-api/Web-API-HTMLMediaElement-playbackRate--4cc036f21f.md). `playbackRate` is a number that represents a multiple to be applied to the rate of playback, for example 0.5 represents half speed while 2 represents double speed.

Note that the `playbackRate` property works with both `<audio>` and `<video>`, but in both cases, it changes the playback speed but _not_ the pitch. To manipulate the audio's pitch you need to use the Web Audio API. See the [AudioBufferSourceNode.playbackRate](../web-api/Web-API-AudioBufferSourceNode-playbackRate--87dbfcc57c.md) property.

```html live-sample___playback-rate
<video id="my-video" controls loop>
  <source src="/shared-assets/videos/flower.mp4" type="video/mp4" />
  <source src="/shared-assets/videos/flower.webm" type="video/webm" />
</video>
<label for="rate">Playback rate <span id="rate-value">1.0</span></label>
<input type="range" id="rate" name="rate" min="0" max="4" value="1" step=".2" />
```

```js live-sample___playback-rate
const rateSlider = document.getElementById("rate");
const rateValue = document.getElementById("rate-value");
const myVideo = document.getElementById("my-video");

rateSlider.addEventListener("input", () => {
  myVideo.playbackRate = rateSlider.value;
  rateValue.textContent = parseFloat(rateSlider.value);
});
```

```css hidden live-sample___playback-rate live-sample___audio-filter
body {
  font-family: sans-serif;
}
video,
label,
input {
  display: block;
  padding: 0.5em;
  width: 80%;
  margin: auto;
}
```

Start the video, then adjust the slider to change the playback rate of the media:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_manipulation)

## Audio manipulation

`playbackRate` aside, to manipulate audio you'll typically use the [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md).

### Selecting an audio source

The Web Audio API can receive audio from a variety of sources, then process it and send it back out to an [AudioDestinationNode](../web-api/Web-API-AudioDestinationNode--63d0352a1f.md) representing the output device to which the sound is sent after processing.

| If the audio source is…                                                                                                                                                   | Use this Web Audio node type               |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| An audio track from an HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element                                                                                  | [MediaElementAudioSourceNode](../web-api/Web-API-MediaElementAudioSourceNode--45b238811a.md) |
| A plain raw audio data buffer in memory                                                                                                                                   | [AudioBufferSourceNode](../web-api/Web-API-AudioBufferSourceNode--5890f92aac.md)       |
| An oscillator generating a sine wave or other computed waveform                                                                                                           | [OscillatorNode](../web-api/Web-API-OscillatorNode--ee780fd961.md)              |
| An audio track from [WebRTC](../web-api/Web-API-WebRTC_API--69874c4967.md) (such as the microphone input you can get using [getUserMedia()](../web-api/Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)). | [MediaStreamAudioSourceNode](../web-api/Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)  |

### Audio filters

The Web Audio API has a lot of different filter/effects that can be applied to audio using the [BiquadFilterNode](../web-api/Web-API-BiquadFilterNode--cd2bd686b3.md), for example.

```html live-sample___audio-filter
<video id="my-video" controls loop>
  <source src="/shared-assets/videos/friday.mp4" type="video/mp4" />
</video>
<label for="freq">Filter freq. <span id="freq-value">1.0</span>hz</label>
<input type="range" id="freq" name="freq" max="20000" value="1000" step="100" />
```

```js live-sample___audio-filter
const freqSlider = document.getElementById("freq");
const freqValue = document.getElementById("freq-value");

const context = new AudioContext();
const audioSource = context.createMediaElementSource(
  document.getElementById("my-video"),
);
const filter = context.createBiquadFilter();
audioSource.connect(filter);
filter.connect(context.destination);

// Configure filter
filter.type = "lowshelf";
filter.frequency.value = 1000;
filter.gain.value = 20;

freqSlider.addEventListener("input", () => {
  filter.frequency.value = freqSlider.value;
  freqValue.textContent = parseFloat(freqSlider.value);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_manipulation)

> [!NOTE]
> Unless you have [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) enabled, to avoid security issues your video should be on the same domain as your code.

#### Common audio filters

These are some common types of audio filter you can apply:

- Low Pass: Allows frequencies below the cutoff frequency to pass through and attenuates frequencies above the cutoff.
- High Pass: Allows frequencies above the cutoff frequency to pass through and attenuates frequencies below the cutoff.
- Band Pass: Allows a range of frequencies to pass through and attenuates the frequencies below and above this frequency range.
- Low Shelf: Allows all frequencies through, but adds a boost (or attenuation) to the lower frequencies.
- High Shelf: Allows all frequencies through, but adds a boost (or attenuation) to the higher frequencies.
- Peaking: Allows all frequencies through, but adds a boost (or attenuation) to a range of frequencies.
- Notch: Allows all frequencies through, except for a set of frequencies.
- All Pass: Allows all frequencies through, but changes the phase relationship between the various frequencies.

> [!NOTE]
> See [BiquadFilterNode](../web-api/Web-API-BiquadFilterNode--cd2bd686b3.md) for more information.

### Convolutions and impulses

It's also possible to apply impulse responses to audio using the [ConvolverNode](../web-api/Web-API-ConvolverNode--75c87d3947.md). An **impulse response** is the sound created after a brief impulse of sound (like a hand clap). An impulse response will signify the environment in which the impulse was created (for example, an echo created by clapping your hands in a tunnel).

#### Example

```js
const convolver = context.createConvolver();
convolver.buffer = this.impulseResponseBuffer;
// Connect the graph.
source.connect(convolver);
convolver.connect(context.destination);
```

See our [HolySpaceCow](https://mdn.github.io/webaudio-examples/holy-space-cow/) example for an applied (but very, very silly) example.

### Spatial audio

We can also position audio using a **panner node**. A panner node—[PannerNode](../web-api/Web-API-PannerNode--d900ac92c3.md)—lets us define a source cone as well as positional and directional elements, all in 3D space as defined using 3D cartesian coordinates.

#### Example

```js
const panner = context.createPanner();
panner.coneOuterGain = 0.2;
panner.coneOuterAngle = 120;
panner.coneInnerAngle = 0;

panner.connect(context.destination);
source.connect(panner);
source.start(0);

// Position the listener at the origin.
context.listener.setPosition(0, 0, 0);
```

> [!NOTE]
> You can find an [example on our GitHub repository](https://github.com/mdn/webaudio-examples/tree/main/panner-node) ([see it live](https://mdn.github.io/webaudio-examples/panner-node/) also).

## Examples

- [Various Web Audio API (and other) examples](https://github.com/mdn/webaudio-examples)
- [THREE.js Video Cube example](https://github.com/chrisdavidmills/threejs-video-cube)
- [Convolution Effects in Real-Time](https://github.com/cwilso/web-audio-samples/blob/master/samples/audio/convolution-effects.html)

## See also

### Guides

- [Manipulating Video Using Canvas](../web-api/Web-API-Canvas_API-Manipulating_video_using_canvas--28e0ba356e.md)
- [HTML playbackRate explained](Web-Media-Guides-Audio_and_video_delivery-WebAudio_playbackRate_e--9e2c9ee9b2.md)
- [Using the Web Audio API](../web-api/Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Web audio spatialization basics](../web-api/Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)
- [Using Video frames as a WebGL Texture](../web-api/Web-API-WebGL_API-Tutorial-Animating_textures_in_WebGL--dedbb4cb13.md) (You can also the [THREE.js](https://threejs.org/) WebGL library (and others) to [achieve this effect](https://stemkoski.github.io/Three.js/Video.html))
- [Animating Textures in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Animating_textures_in_WebGL--dedbb4cb13.md)
- [Developing Game Audio with the Web Audio API (Room effects and filters) (2012)](https://web.dev/articles/webaudio-games#room_effects_and_filters)

### Reference

- The [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements
- The [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) API
- The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element
- [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md)
- [AudioContext](../web-api/Web-API-AudioContext--93abcf6983.md)
- More info on [Spatial Audio](../web-api/Web-API-BaseAudioContext-createPanner--0ff0f832e1.md)
- [Web media technologies](Web-Media--0e501cba06.md)
