---
title: MDN — `<track>` HTML embed text track element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/track
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7393984ca26b5201e9283131c6fe1bf6d48f11a89c4bf5973ad332a607a99e73
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 863
---

# MDN — `<track>` HTML embed text track element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAudioElement](../web-api/Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLMediaElement: textTracks property](../web-api/Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) · [HTMLTrackElement](../web-api/Web-API-HTMLTrackElement--37ddd98d59.md) · [HTMLVideoElement](../web-api/Web-API-HTMLVideoElement--58d89a788e.md) · [TextTrack](../web-api/Web-API-TextTrack--1961cb5b31.md) · [TextTrackList](../web-api/Web-API-TextTrackList--d1e432799f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/track) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/track/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/track/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.track`

## Reference text

The **`<track>`** [HTML](Web-HTML--861c0fcac6.md) element is used as a child of the media elements, [audio](Web-HTML-Reference-Elements-audio--6720109902.md) and [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).
Each track element lets you specify a timed text track (or time-based data) that can be displayed in parallel with the media element, for example to overlay subtitles or closed captions on top of a video or alongside audio tracks.

Multiple tracks can be specified for a media element, containing different kinds of timed text data, or timed text data that has been translated for different locales.
The data that is used will either be the track that has been set to be the default, or a kind and translation based on user preferences.

The tracks are formatted in [WebVTT format](../web-api/Web-API-WebVTT_API--99a8487691.md) (`.vtt` files) — Web Video Text Tracks.

[MDN InteractiveExample — HTML Demo: &lt;track&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/track)

```html interactive-example
<video controls src="/shared-assets/videos/friday.mp4">
  <track
    default
    kind="captions"
    srclang="en"
    label="English"
    src="/shared-assets/misc/friday.vtt" />
  Download the
  <a href="/shared-assets/videos/friday.mp4">MP4</a>
  video, and
  <a href="/shared-assets/misc/friday.vtt">subtitles</a>.
</video>
```

```css interactive-example
video {
  width: 250px;
}

video::cue {
  font-size: 1rem;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `default`
  - : This attribute indicates that the track should be enabled unless the user's preferences indicate that another track is more appropriate. This may only be used on one `track` element per media element.
- `kind`
  - : How the text track is meant to be used. If omitted the default kind is `subtitles`. If the attribute contains an invalid value, it will use `metadata`.
    The following keywords are allowed:
    - `subtitles`
      - : Subtitles provide transcription or translation of the dialog. They are suitable for when the sound is available but not understood, such as speech or text that is not English in an English language film. Subtitles may contain additional content, usually extra background information. For example the text at the beginning of the Star Wars films, or the date, time, and location of a scene. Subtitles' information complements the audio and video. It is often embedded in the video itself, but can also be provided separately, especially for whole-film translations.
    - `captions`
      - : Closed captions provide transcription or translation of the dialog, sound effects, relevant musical cues, and other relevant audio information, such as the cue's source (e.g., character, environment). They are suitable for when sound is unavailable or not clearly audible (e.g., because it is muted, drowned-out by ambient noise, or because the user is deaf).
    - `descriptions`
      - : Descriptions summarize the _video_ component of the media resource. They are intended to be synthesized as audio when the visual component is obscured, unavailable, or not usable (e.g., because the user is interacting with the application without a screen while driving, or because the user is blind).
    - `chapters`
      - : Chapter titles are intended to be used when the user is navigating the media resource.
    - `metadata`
      - : Tracks used by scripts. Not visible to the user.

- `label`
  - : A user-readable title of the text track which is used by the browser when listing available text tracks.
- `src`
  - : Address of the track (`.vtt` file). Must be a valid URL. This attribute must be specified and its URL value must have the same origin as the document — unless the [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) parent element of the `track` element has a [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute.
- `srclang`
  - : Language of the track text data. It must be a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag). If the `kind` attribute is set to `subtitles`, then `srclang` must be defined.

## Usage notes

### Track data types

The type of data that `track` adds to the media is set in the `kind` attribute, which can take values of `subtitles`, `captions`, `chapters` or `metadata`. The element points to a source file containing timed text that the browser exposes when the user requests additional data.

A media element cannot have more than one `track` with the same `kind`, `srclang`, and `label`.

### Detecting cue changes

The underlying [TextTrack](../web-api/Web-API-TextTrack--1961cb5b31.md), indicated by the [track](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/track) property, receives a `cuechange` event every time the currently-presented cue is changed. This happens even if the track isn't associated with a media element.

If the track _is_ associated with a media element, using the `<track>` element as a child of the [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) element, the `cuechange` event is also sent to the [HTMLTrackElement](../web-api/Web-API-HTMLTrackElement--37ddd98d59.md).

```js
let textTrackElem = document.getElementById("text-track");

textTrackElem.addEventListener("cuechange", (event) => {
  let cues = event.target.track.activeCues;
});
```

### Adding text tracks programmatically

The JavaScript interface that represents the `<track>` element is [HTMLTrackElement](../web-api/Web-API-HTMLTrackElement--37ddd98d59.md).
The text track associated with an element can be obtained from the [HTMLTrackElement.track](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/track) property, and is of type [TextTrack](../web-api/Web-API-TextTrack--1961cb5b31.md).

`TextTrack` objects also can be added to a [HTMLVideoElement](../web-api/Web-API-HTMLVideoElement--58d89a788e.md) or [HTMLAudioElement](../web-api/Web-API-HTMLAudioElement--ba4bf9c28f.md) elements using the [HTMLMediaElement.addTextTrack()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack) method.
The `TextTrack` objects associated with a media element stored in a [TextTrackList](../web-api/Web-API-TextTrackList--d1e432799f.md), which can be retrieved using the [HTMLMediaElement.textTracks](../web-api/Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) property.

## Examples

```html
<video controls poster="/images/sample.gif">
  <source src="sample.mp4" type="video/mp4" />
  <source src="sample.ogv" type="video/ogv" />
  <track kind="captions" src="sampleCaptions.vtt" srclang="en" />
  <track kind="chapters" src="sampleChapters.vtt" srclang="en" />
  <track kind="subtitles" src="sampleSubtitles_de.vtt" srclang="de" />
  <track kind="subtitles" src="sampleSubtitles_en.vtt" srclang="en" />
  <track kind="subtitles" src="sampleSubtitles_ja.vtt" srclang="ja" />
  <track kind="subtitles" src="sampleSubtitles_oz.vtt" srclang="oz" />
  <track kind="metadata" src="keyStage1.vtt" srclang="en" label="Key Stage 1" />
  <track kind="metadata" src="keyStage2.vtt" srclang="en" label="Key Stage 2" />
  <track kind="metadata" src="keyStage3.vtt" srclang="en" label="Key Stage 3" />
  <!-- Fallback -->
  …
</video>
```

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>None</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        <p>
          A media element, [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md).
        </p>
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">No corresponding role</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLTrackElement](../web-api/Web-API-HTMLTrackElement--37ddd98d59.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/track)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/track)

## See also

- [WebVTT text track format](../web-api/Web-API-WebVTT_API--99a8487691.md)
- [HTMLMediaElement.textTracks](../web-api/Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md)
