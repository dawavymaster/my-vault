---
title: MDN — BiquadFilterNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24610d41b83e885d27cb0efef8d4a7e1d2307b77bf97b74b8cb9df562c5919c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 977
---

# MDN — BiquadFilterNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [BiquadFilterNode: BiquadFilterNode() constructor](Web-API-BiquadFilterNode-BiquadFilterNode--d90f11981c.md) · [BiquadFilterNode: Q property](Web-API-BiquadFilterNode-Q--8137b27019.md) · [BiquadFilterNode: getFrequencyResponse() method](Web-API-BiquadFilterNode-getFrequencyResponse--aa34361be1.md) · [BiquadFilterNode: type property](Web-API-BiquadFilterNode-type--17502fe6d0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/biquadfilternode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/biquadfilternode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BiquadFilterNode`

## Reference text

The `BiquadFilterNode` interface represents a simple low-order filter, and is created using the [BaseAudioContext/createBiquadFilter](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createBiquadFilter) method. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that can represent different kinds of filters, tone control devices, and graphic equalizers. A `BiquadFilterNode` always has exactly one input and one output.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count mode</th>
      <td><code>"max"</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td><code>2</code> (not used in the default count mode)</td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>"speakers"</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [BiquadFilterNode()](Web-API-BiquadFilterNode-BiquadFilterNode--d90f11981c.md)
  - : Creates a new instance of a `BiquadFilterNode` object.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

> [!NOTE]
> Though the `AudioParam` objects returned are read-only, the values they represent are not.

- [BiquadFilterNode.frequency](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/frequency) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md), a double representing a frequency in the current filtering algorithm measured in hertz (Hz).
- [BiquadFilterNode.detune](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/detune) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing detuning of the frequency in [cents](https://en.wikipedia.org/wiki/Cent_%28music%29).
- [BiquadFilterNode.Q](Web-API-BiquadFilterNode-Q--8137b27019.md) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md), a double representing a [Q factor](https://en.wikipedia.org/wiki/Q_factor), or _quality factor_.
- [BiquadFilterNode.gain](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/gain) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md), a double representing the [gain](https://en.wikipedia.org/wiki/Gain) used in the current filtering algorithm.
- [BiquadFilterNode.type](Web-API-BiquadFilterNode-type--17502fe6d0.md)
  - : A string value defining the kind of filtering algorithm the node is implementing.

    <table class="standard-table">
      <caption>
        The meaning of the different parameters depending on the type of the filter
        (detune has the same meaning regardless, so isn't listed below)
      </caption>
      <thead>
        <tr>
          <th scope="row"><code>type</code></th>
          <th scope="col">Description</th>
          <th scope="col"><code>frequency</code></th>
          <th scope="col"><code>Q</code></th>
          <th scope="col"><code>gain</code></th>
        </tr>
      </thead>
      <tbody>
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
            <code>Q</code> value, the smaller the frequency band.
          </td>
          <td><em>Not used</em></td>
        </tr>
        <tr>
          <th scope="row"><code>lowshelf</code></th>
          <td>
            Standard second-order lowshelf filter. Frequencies lower than the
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
            Standard second-order highshelf filter. Frequencies higher than the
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
            <code>Q</code> value, the smaller the frequency band.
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
            <code>Q</code> value, the smaller the frequency band.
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
            filter. It lets all frequencies through, but changes the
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

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [BiquadFilterNode.getFrequencyResponse()](Web-API-BiquadFilterNode-getFrequencyResponse--aa34361be1.md)
  - : From the current filter parameter settings this method calculates the frequency response for frequencies specified in the provided array of frequencies.

## Example

See [`AudioContext.createBiquadFilter`](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createBiquadFilter#examples) for example code that shows how to use an `AudioContext` to create a Biquad filter node.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
