---
title: 'MDN — Test your skills: Audio and video'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee626575bea44a96c859d1bd54ce8f3ec8d96e724c2088957fb9786330d961ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 466
---

# MDN — Test your skills: Audio and video

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Learn web development](Learn_web_development--c53438955b.md) · [HTML video and audio](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/test_your_skills/audio_and_video/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/test_your_skills/audio_and_video/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-assessment`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Structuring_content/HTML_video_and_audio](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video)

The aim of this skill test is to help you assess whether you understand how to [embed video and audio content in HTML](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md).

> [!NOTE]
> To get help, read our [Test your skills](Learn_web_development--c53438955b.md) usage guide. You can also reach out to us using one of our [communication channels](https://developer.mozilla.org/en-US/docs/MDN/Community/Communication_channels).

## Audio and video 1

In this task, we want you to embed an audio file onto the page.

To complete this task:

1. Add the path to the audio file to an appropriate attribute to embed it on the page. The audio is called `audio.mp3`, and it is available at the path `https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/audio.mp3`.
2. Add an attribute to make browsers display some default controls.

The starting point of the task looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video)

Here's the underlying code for this starting point:

```html live-sample___audio-1
<h1>Basic audio embed</h1>

<audio></audio>
```

<!-- Shared styles -->

```css hidden live-sample___video-1 live-sample___audio-1 live-sample___video-1-finished live-sample___audio-1-finished
body {
  background-color: white;
  color: #333333;
  font:
    1em / 1.4 "Helvetica Neue",
    "Helvetica",
    "Arial",
    sans-serif;
  padding: 1em;
  margin: 0;
}

* {
  box-sizing: border-box;
}

audio,
video {
  border: 1px solid black;
}
```

The updated content should look like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video)

<details>
<summary>Click here to show the solution</summary>

Your finished HTML should look like this:

```html live-sample___audio-1-finished
<h1>Basic audio embed</h1>

<audio
  controls
  src="https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/audio.mp3"></audio>
```

</details>

## Audio and video 2

In this task, we want you to mark up a slightly more complex video player, with multiple sources, subtitles, and other features besides.

To complete this task:

1. Add an attribute to make browsers display some default controls.
2. Add multiple sources, containing the paths to the video files. The files are called `video.mp4` and `video.webm`, and are available at the following paths:
   1. `https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/video.mp4`
   2. `https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/video.webm`
3. Let the browser know in advance what video formats the sources point to, so it can make an informed choice of which one to download ahead of time.
4. Give the `<video>` a width and height equal to its intrinsic size (320 by 240 pixels).
5. Make the video muted by default.
6. Display the text tracks contained in the `subtitles_en.vtt` file when the video is playing. You must explicitly set the type as subtitles, and the subtitle language to English. Also set the `default` attribute so that the track is displayed by default.
   > [!NOTE]
   > A copy of the subtitles file is located in the same directory as this page to avoid [crossorigin](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) problems: if you are completing the task live on MDN via the MDN Playground, the path you need is just `subtitles_en.vtt`. If you decide to recreate the example on your local file system, you can find a copy at the path `https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/subtitles_en.vtt`.
7. Make sure the readers can identify the subtitle language when they use the default controls.

The starting point of the task looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video)

Here's the underlying code for this starting point:

```html live-sample___video-1
<h1>Video embed</h1>

<video></video>
```

The updated content should look like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video)

<details>
<summary>Click here to show the solution</summary>

Your finished HTML should look like this:

```html live-sample___video-1-finished
<h1>Video embed</h1>

<video controls width="320" height="240" muted>
  <source
    src="https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/video.mp4"
    type="video/mp4" />
  <source
    src="https://github.com/mdn/learning-area/raw/refs/heads/main/html/multimedia-and-embedding/tasks/audio-video/video.webm"
    type="video/webm" />
  <track
    kind="subtitles"
    src="subtitles_en.vtt"
    srclang="en"
    label="English"
    default />
</video>
```

</details>

[MDN PreviousMenuNext — Learn_web_development/Core/Structuring_content/HTML_video_and_audio](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Audio_and_video)
