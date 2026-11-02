---
title: MDN — WebVTT API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5cecb291cf0f21361a3b8a4caf6ca73d5c17805d2c05d7af35c7018fab8a742
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1333
---

# MDN — WebVTT API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataCue](Web-API-DataCue--6f0ed76b00.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) · [TextTrackList](Web-API-TextTrackList--d1e432799f.md) · [TrackEvent](Web-API-TrackEvent--51c1f0e289.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webvtt_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webvtt_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.VTTCue', 'api.TextTrack', 'api.VTTRegion']`

## Reference text

[MDN DefaultAPISidebar — WebVTT](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API)

**Web Video Text Tracks** (**WebVTT**) are text tracks providing specific text "cues" that are time-aligned with other media, such as video or audio tracks. The **WebVTT API** provides functionality to define and manipulate these text tracks.
The WebVTT API is primarily used for displaying subtitles or captions that overlay with video content, but it has other uses: providing chapter information for easier navigation and generic metadata that needs to be time-aligned with audio or video content.

## Concepts and usage

A text track is a container for time-aligned text data that can be played in parallel with a video or audio track to provide a translation, transcription, or overview of the content.
A video or audio media element may define tracks of different kinds or in different languages, allowing users to display appropriate tracks based on their preferences or needs.

The different kinds of text data that can be specified are `captions`, `descriptions`, `chapters`, `subtitles` or `metadata`; the [`<track>`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) documentation has more information about what they mean.
Note that browsers do not necessarily support all kinds of text tracks.

The individual time-aligned units of text data within a track are referred to as "cues".
Each cue has a start time, end time, and textual payload.
It may also have "cue settings", which affect its display region, position, alignment, and/or size.
Lastly, a cue may have a label, which can be used to select it for CSS styling.

A text track and cues can be defined in a file using the [WebVTT File Format](Web-API-WebVTT_API-Web_Video_Text_Tracks_Format--e570744809.md), and then associated with a particular [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element using the [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element.

Alternatively you can add a [TextTrack](Web-API-TextTrack--1961cb5b31.md) to a media element in JavaScript using [`HTMLMediaElement.addTextTrack()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack), and then add individual [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) objects to the track with [TextTrack.addCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/addCue).

The [::cue](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md) [CSS](../web-css/Web-CSS--2f6ea8623d.md) [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) can be used both in HTML and in a WebVTT file to style the cues for a particular element, for a particular tag within a cue, for a VTT class, or for a cue with a particular label.
The `::cue-region` pseudo-element is intended for styling cues in a particular region, but is not supported in any browser.

Most important WebVTT features can be accessed using either the file format or Web API.

## Interfaces

- [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)
  - : Represents a cue, the text displayed in a particular timeslice of the text track associated with a media element.
- [VTTRegion](https://developer.mozilla.org/en-US/docs/Web/API/VTTRegion)
  - : Represents a portion of a video element onto which a [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) can be rendered.
- [TextTrack](Web-API-TextTrack--1961cb5b31.md)
  - : Represents a text track, which holds the list of cues to display along with an associated media element at various points while it plays.
- [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)
  - : An abstract base class for various cue types, such as [VTTCue](Web-API-VTTCue--0e2a0fd6af.md).
- [TextTrackCueList](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCueList)
  - : An array-like object that represents a dynamically updating list of [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) objects.
    An instance of this type is obtained from [TextTrack.cues](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/cues) in order to get all the cues in the [TextTrack](Web-API-TextTrack--1961cb5b31.md) object.
- [TextTrackList](Web-API-TextTrackList--d1e432799f.md)
  - : Represents a list of the text tracks defined for a media element, with each track represented by a separate [TextTrack](Web-API-TextTrack--1961cb5b31.md) instance in the list.

### Related interfaces

- [DataCue](Web-API-DataCue--6f0ed76b00.md)
  - : Represents a cue for associating arbitrary timed data (rather than text) with a media resource, such as in-band event messages.
- [TrackEvent](Web-API-TrackEvent--51c1f0e289.md)
  - : Part of the HTML DOM API, this is the interface for the `addtrack` and `removetrack` events that are fired when a track is added or removed from [TextTrackList](Web-API-TextTrackList--d1e432799f.md) (or more generally, when a track is added/removed from an HTML media element).

### Related CSS extensions

These [CSS](../web-css/Web-CSS--2f6ea8623d.md) [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) are used to style cues in media with VTT tracks.

- [::cue](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md)
  - : Matches cues within a selected element in media with VTT tracks.

> [!NOTE]
> The specification defines another pseudo-element, `::cue-region`, but this is not supported by any browsers.

## Examples

### Using the WebVTT API to add captions

#### HTML

The following example adds a new [TextTrack](Web-API-TextTrack--1961cb5b31.md) to the video, then adds cues using [TextTrack.addCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/addCue) method calls, with constructed `VTTCue` objects as arguments.

```html
<video controls src="/shared-assets/videos/friday.mp4"></video>
```

#### CSS

```css
video {
  width: 420px;
  height: 300px;
}
```

#### JavaScript

```js
let video = document.querySelector("video");
let track = video.addTextTrack("captions", "Captions", "en");
track.mode = "showing";
track.addCue(new VTTCue(0, 0.9, "Hildy!"));
track.addCue(new VTTCue(1, 1.4, "How are you?"));
track.addCue(new VTTCue(1.5, 2.9, "Tell me, is the lord of the universe in?"));
track.addCue(new VTTCue(3, 4.2, "Yes, he's in - in a bad humor"));
track.addCue(new VTTCue(4.3, 6, "Somebody must've stolen the crown jewels"));
console.log(track.cues);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API)

### Displaying VTT content defined in a file

This example demonstrates how to add the same set of captions to the video seen in the above [Using the WebVTT API to add captions](#using_the_webvtt_api_to_add_captions) example. This time, however, we will do it declaratively using a [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element.

First, let's define the captions inside a "captions.vtt" file:

```plain
WEBVTT

00:00.000 --> 00:00.900
Hildy!

00:01.000 --> 00:01.400
How are you?

00:01.500 --> 00:02.900
Tell me, is the lord of the universe in?

00:03.000 --> 00:04.200
Yes, he's in - in a bad humor

00:04.300 --> 00:06.000
Somebody must've stolen the crown jewels
```

We can then add this to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element using the [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element.
The following HTML would result in the same text track as the previous example:

```html
<video controls src="video.webm">
  <track default kind="captions" src="captions.vtt" srclang="en" />
</video>
```

We can add multiple [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) elements to specify different kinds of tracks in multiple languages, using the `kind` and `srclang` attributes. Note that, if `kind` is specified, `srclang` _must_ be set too.
The `default` attribute may be added to just one `<track>`: this is the one that will be played if user preferences don't specify a particular language or kind.

```html
<video controls src="video.webm">
  <track default kind="captions" src="captions.vtt" srclang="en" />
  <track kind="subtitles" src="subtitles.vtt" srclang="en" />
  <track kind="descriptions" src="descriptions.vtt" srclang="en" />
  <track kind="chapters" src="chapters_de.vtt" srclang="de" />
  <track kind="subtitles" src="subtitles_en.vtt" srclang="en" />
</video>
```

### Styling WebVTT in HTML or a stylesheet

You can style WebVTT cues by matching elements using the [::cue](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md) pseudo-element.
This allows you to modify the appearance of all cue text, or just specific elements. In this example, we'll add some styling to the [first example above](#using_the_webvtt_api_to_add_captions).

> [!NOTE]
> It is also possible to define styles in the [WebVTT File Format](Web-API-WebVTT_API-Web_Video_Text_Tracks_Format--e570744809.md).

#### HTML

The HTML for the video itself is the same as we saw previously:

```css hidden
video {
  width: 420px;
  height: 300px;
}
```

```html
<video controls src="/shared-assets/videos/friday.mp4"></video>
```

#### CSS

First, we use the [::cue](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md) pseudo-element to select all video text cues, giving them larger red and a gradient background.

```css
video::cue {
  font-size: 1.5rem;
  background-image: linear-gradient(to bottom, yellow, lightyellow);
  color: red;
}
```

We then use [::cue](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md) to select text that has been marked up using the `u` and `b` elements and style them green and yellow, respectively.

```css
video::cue(u) {
  color: green;
}

video::cue(b) {
  color: purple;
}
```

#### JavaScript

The JavaScript is the same as in the first example, except that we have marked up some of the cue text using `<b>` (bold) and `<u>` (underline) tags.
By default the marked text would be displayed as bold or underlined (depending on the tag) but we have used the [::cue](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md) in the previous section to also style the text to be green and purple, respectively.

```js
let video = document.querySelector("video");
let track = video.addTextTrack("captions", "Captions", "en");
track.mode = "showing";
track.addCue(new VTTCue(0, 0.9, "Hildy!"));
track.addCue(new VTTCue(1, 1.4, "How are you?"));
track.addCue(
  new VTTCue(1.5, 2.9, "Tell me, is the <u>lord of the universe</u> in?"),
);
track.addCue(new VTTCue(3, 4.2, "Yes, he's in - in a bad humor"));
track.addCue(
  new VTTCue(4.3, 6, "Somebody must've <b>stolen</b> the crown jewels"),
);
console.log(track.cues);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API)

### More cue styling examples

This example shows more examples of how you can mark up cue text with tags and then style them.
The same markup and styles can be used in the [WebVTT File Format](Web-API-WebVTT_API-Web_Video_Text_Tracks_Format--e570744809.md).

The HTML and CSS for displaying the video itself is the same as for the [first example above](#using_the_webvtt_api_to_add_captions) so here we only show the specific code for marking up and styling the text.

```css hidden
video {
  width: 420px;
  height: 300px;
}
```

```html hidden
<video controls src="/shared-assets/videos/friday.mp4"></video>
```

#### Styling by tag type

The first cue we create will be displayed for all 6 seconds of the video and display text marked up with `b`, `u`, `i` and `c` tags.

```js
let video = document.querySelector("video");

let track = video.addTextTrack("captions", "Captions", "en");
track.mode = "showing";

track.addCue(
  new VTTCue(
    0,
    6,
    "Styles: Normal <b>bold</b> <u>underlined</u> <i>italic</i> <c>class</c>",
  ),
);
```

First, we'll add a rule to make all cues 1.2 times bigger than normal.

```css
video::cue {
  font-size: 1.2rem;
}
```

Then we style each of the tags above with a different color.

```css
video::cue(u) {
  color: green;
}

video::cue(b) {
  color: purple;
}

video::cue(i) {
  color: red;
}

video::cue(c) {
  color: lavender;
}
```

#### Styling by class

The second cue is displayed right after the first one and includes the same tags. However, they all have a class of `myclass` applied to them.

```js
track.addCue(
  new VTTCue(
    1,
    6,
    "Styles: Class markup: <b.myclass>bold</b> <u.myclass>underlined</u> <i.myclass>italic</i> <c.myclass>class</c>",
  ),
);
```

We style all items with the `.myclass` class with a light blue text color, except for the specific case of `c.myclass`, which is given a blue text color.

```css
video::cue(.myclass) {
  color: lightblue;
}

video::cue(c.myclass) {
  color: blue;
}
```

#### Styling using attributes

The next two cues are displayed after two and then three seconds.
The first displays text marked up with the `lang` tag for three locales of English, while the second displays a `<v>` (voice) tag with the "Bob" attribute.

```js
track.addCue(
  new VTTCue(
    2,
    6,
    "<lang en>Lang markup: 'en'</lang>  <lang en-GB>Text: 'en-GB'</lang> <lang en-US>Text: 'en-US'</lang>",
  ),
);

track.addCue(new VTTCue(3, 6, "<v Bob>Bob's voice</v>"));
```

We use the `lang` attribute selector to give each language variant a different text color.

```css
video::cue([lang="en"]) {
  color: lightgreen;
}

video::cue([lang="en-GB"]) {
  color: darkgreen;
}

video::cue(:lang(en-US)) {
  color: #6082b6;
}
```

Then we use the `v` tag and attribute selector for `voice` to color text in "Bob's voice" orange.

```css
video::cue(v[voice="Bob"]) {
  color: orange;
}
```

#### Result

The example should the cues with color coding that matches the styling above (if the text is not colored, then `::cue` is not supported on your browser).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API)

## See also

- The CSS [`::cue` and `::cue()`](../web-css/Web-CSS-Reference-Selectors--cue--e711c48982.md) pseudo-elements
