---
title: 'MDN — BiquadFilterNode: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9810310ff5c744a9e5b6952d8bb9160cf1ffc6772ea2151651f8e39a19487250
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 712
---

# MDN — BiquadFilterNode: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/biquadfilternode/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/biquadfilternode/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.BiquadFilterNode.type`

## Reference text

The `type` property of the [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) interface is a string (enum) value defining the kind of filtering algorithm the node is implementing.

## Value

A string (enum) representing a [BiquadFilterType](https://webaudio.github.io/web-audio-api/#idl-def-BiquadFilterType).

## `type` values and their meaning

<table class="standard-table">
  <tbody>
    <tr>
      <th scope="row"><code>type</code></th>
      <th scope="col">Description</th>
      <th scope="col"><code>frequency</code></th>
      <th scope="col"><code>Q</code></th>
      <th scope="col"><code>gain</code></th>
    </tr>
    <tr>
      <th scope="row"><code>lowpass</code></th>
      <td>
        Standard second-order resonant lowpass filter with 12dB/octave rolloff.
        Frequencies below the cutoff pass through; frequencies above it are
        attenuated.
      </td>
      <td>The cutoff frequency.</td>
      <td>
        Indicates how peaked the frequency is around the cutoff. The greater the
        value is, the greater is the peak.
      </td>
      <td><em>Not used</em></td>
    </tr>
    <tr>
      <th scope="row"><code>highpass</code></th>
      <td>
        Standard second-order resonant highpass filter with 12dB/octave rolloff.
        Frequencies below the cutoff are attenuated; frequencies above it pass
        through.
      </td>
      <td>The cutoff frequency.</td>
      <td>
        Indicates how peaked the frequency is around the cutoff. The greater the
        value, the greater the peak.
      </td>
      <td><em>Not used</em></td>
    </tr>
    <tr>
      <th scope="row"><code>bandpass</code></th>
      <td>
        Standard second-order bandpass filter. Frequencies outside the given
        range of frequencies are attenuated; the frequencies inside it pass
        through.
      </td>
      <td>The center of the range of frequencies.</td>
      <td>
        Controls the width of the frequency band. The greater the
        <code>Q</code> value, the larger the frequency band.
      </td>
      <td><em>Not used</em></td>
    </tr>
    <tr>
      <th scope="row"><code>lowshelf</code></th>
      <td>
        Standard second-order lowshelf filer. Frequencies lower than the
        frequency get a boost, or an attenuation; frequencies over it are
        unchanged.
      </td>
      <td>
        The upper limit of the frequencies getting a boost or an attenuation.
      </td>
      <td><em>Not used</em></td>
      <td>
        The boost, in dB, to be applied; if negative, it will be an attenuation.
      </td>
    </tr>
    <tr>
      <th scope="row"><code>highshelf</code></th>
      <td>
        Standard second-order highshelf filer. Frequencies higher than the
        frequency get a boost or an attenuation; frequencies lower than it are
        unchanged.
      </td>
      <td>
        The lower limit of the frequencies getting a boost or an attenuation.
      </td>
      <td><em>Not used</em></td>
      <td>
        The boost, in dB, to be applied; if negative, it will be an attenuation.
      </td>
    </tr>
    <tr>
      <th scope="row"><code>peaking</code></th>
      <td>
        Frequencies inside the range get a boost or an attenuation; frequencies
        outside it are unchanged.
      </td>
      <td>
        The middle of the frequency range getting a boost or an attenuation.
      </td>
      <td>
        Controls the width of the frequency band. The greater the
        <code>Q</code> value, the larger the frequency band.
      </td>
      <td>
        The boost, in dB, to be applied; if negative, it will be an attenuation.
      </td>
    </tr>
    <tr>
      <th scope="row"><code>notch</code></th>
      <td>
        Standard
        <a href="https://en.wikipedia.org/wiki/Band-stop_filter">notch</a>
        filter, also called a <em>band-stop</em> or
        <em>band-rejection</em> filter. It is the opposite of a bandpass filter:
        frequencies outside the give range of frequencies pass through;
        frequencies inside it are attenuated.
      </td>
      <td>The center of the range of frequencies.</td>
      <td>
        Controls the width of the frequency band. The greater the
        <code>Q</code> value, the larger the frequency band.
      </td>
      <td><em>Not used</em></td>
    </tr>
    <tr>
      <th scope="row"><code>allpass</code></th>
      <td>
        Standard second-order
        <a
          href="https://en.wikipedia.org/wiki/All-pass_filter#Digital_Implementation"
          >allpass</a
        >
        filter. It Lets all frequencies through, but changes the
        phase-relationship between the various frequencies.
      </td>
      <td>
        The frequency with the maximal
        <a href="https://en.wikipedia.org/wiki/Group_delay_and_phase_delay"
          >group delay</a
        >, that is, the frequency where the center of the phase transition
        occurs.
      </td>
      <td>
        Controls how sharp the transition is at the medium frequency. The larger
        this parameter is, the sharper and larger the transition will be.
      </td>
      <td><em>Not used</em></td>
    </tr>
  </tbody>
</table>

## Examples

The following example shows basic usage of an AudioContext to create a Biquad filter node.
For more complete applied examples/information, check out our [Voice-change-O-matic](https://github.com/mdn/webaudio-examples/tree/main/voice-change-o-matic) demo (see [app.js lines 108–193](https://github.com/mdn/webaudio-examples/blob/main/voice-change-o-matic/scripts/app.js#L108-L193) for relevant code).

```js
const audioCtx = new AudioContext();

// Set up the different audio nodes we will use for the app
const analyser = audioCtx.createAnalyser();
const distortion = audioCtx.createWaveShaper();
const gainNode = audioCtx.createGain();
const biquadFilter = audioCtx.createBiquadFilter();
const convolver = audioCtx.createConvolver();

// Connect the nodes together

source = audioCtx.createMediaStreamSource(stream);
source.connect(analyser);
analyser.connect(distortion);
distortion.connect(biquadFilter);
biquadFilter.connect(convolver);
convolver.connect(gainNode);
gainNode.connect(audioCtx.destination);

// Manipulate the Biquad filter

biquadFilter.type = "lowshelf";
biquadFilter.frequency.value = 1000;
biquadFilter.gain.value = 25;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/type)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
