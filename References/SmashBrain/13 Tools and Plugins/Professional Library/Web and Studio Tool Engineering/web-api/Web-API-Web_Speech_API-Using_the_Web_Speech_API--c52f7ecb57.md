---
title: MDN — Using the Web Speech API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b01daa005b8932675106879f589343d121bae15120ce2af2cf772c921094c9f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2953
---

# MDN — Using the Web Speech API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFormElement: submit event](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) · [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md) · [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) · [SpeechRecognition: available() static method](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) · [SpeechRecognition: install() static method](Web-API-SpeechRecognition-install_static--1492c2dce2.md) · [SpeechRecognition: start() method](Web-API-SpeechRecognition-start--54ad139968.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_speech_api/using_the_web_speech_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_speech_api/using_the_web_speech_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API)

The Web Speech API provides two distinct areas of functionality — speech recognition and speech synthesis (also known as text to speech, or TTS) — which open up interesting possibilities for accessibility and control. This article provides an introduction to both the areas, along with demos.

## Speech recognition

Speech recognition involves receiving audio from a device's microphone (or from an audio track), which is then checked by a speech recognition service. When the service successfully recognizes a word or phrase, it returns a text string (or a list of strings) that you can use to initiate further actions.

The Web Speech API has a main controller interface for this — [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) — and several related interfaces for representing results.

Generally, the speech recognition system available on the user's device is used for the speech recognition. Most modern operating systems have a speech recognition system for issuing voice commands, such as **Dictation** on macOS or **Copilot** on Windows.

By default, using speech recognition on a web page involves a server-based recognition engine. Your audio is sent to a web service for recognition processing, so it won't work offline.

To improve privacy and performance, you can specify that speech recognition be performed on the device. This ensures that neither the audio nor the transcribed speech are sent to a third-party service for processing. We cover the on-device functionality in more detail in the [On-device speech recognition](#on-device_speech_recognition) section.

### Demo

To demonstrate how to use speech recognition, we've created a sample app called [Speech color changer](https://mdn.github.io/dom-examples/web-speech-api/speech-color-changer/). After you press the **Start recognition** button, say an HTML color keyword. The app's background color will change to that color.

[Source image: Screenshot of our demo app called speech color changer. It invites the user to press the button and say a color. It turns the background of the app to that color. In this case, it has turned the background color to pink.](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API/speech-color-changer.png)

To run the demo, navigate to the [live demo URL](https://mdn.github.io/dom-examples/web-speech-api/speech-color-changer/) in a [supporting browser](Web-API-SpeechRecognition--c72346505e.md).

### HTML and CSS

The HTML and CSS for the app are basic. There's a title, an instruction paragraph ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)), a control [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), and an output paragraph where we display diagnostic messages, including the words that our app recognized.

```html
<h1>Speech color changer</h1>

<p class="hints"></p>

<button>Start recognition</button>

<p class="output"><em>...diagnostic messages</em></p>
```

The CSS provides a basic responsive styling so that it looks OK across devices.

### JavaScript

Let's look at the JavaScript in a bit more detail.

#### Prefixed properties

Some browsers currently support speech recognition with prefixed properties.
Therefore, at the start of our code, we include these lines to allow for both prefixed properties and unprefixed versions:

```js
const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;
const SpeechRecognitionEvent =
  window.SpeechRecognitionEvent || window.webkitSpeechRecognitionEvent;
```

#### Color list

The next part of our code defines a few sample colors that we print to the UI to give users an idea of what to say:

```js
const colors = [
  "aqua",
  "azure",
  "beige",
  "bisque",
  "black",
  "blue",
  "brown",
  "chocolate",
  "coral",
  // …
];
```

#### Creating a speech recognition instance

Next, we define a speech recognition instance to control the recognition in our app. We do this by using the [SpeechRecognition()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/SpeechRecognition) constructor.

```js
const recognition = new SpeechRecognition();
```

We then set a few properties of the recognition instance:

- [SpeechRecognition.continuous](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/continuous): Controls whether results are captured continuously (`true`) or only once each time a recognition starts (`false`).
- [SpeechRecognition.lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/lang): Sets the language of the recognition. Setting this explicitly is the recommended best practice.
- [SpeechRecognition.interimResults](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/interimResults): Defines whether the speech recognition system should return interim results or only final results. For this demo, final results are good enough.
- [SpeechRecognition.maxAlternatives](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/maxAlternatives): Sets the number of alternative potential matches that should be returned per result. This can sometimes be useful, say if a result is not completely clear and you want to display a list of alternatives for the user to choose from. But it's not needed for this demo, so we're just specifying one (which is the default anyway).

```js
recognition.continuous = false;
recognition.lang = "en-US";
recognition.interimResults = false;
recognition.maxAlternatives = 1;
```

#### Starting the speech recognition

After grabbing references to the output paragraph, the `<html>` element, the instruction paragraph, and the `<button>`, we implement an `onclick` handler. When a user presses the button, the speech recognition service starts by calling [SpeechRecognition.start()](Web-API-SpeechRecognition-start--54ad139968.md). We've also used a `forEach()` method to output colored indicators showing what colors users can try to say.

```js
const diagnostic = document.querySelector(".output");
const bg = document.querySelector("html");
const hints = document.querySelector(".hints");
const startBtn = document.querySelector("button");

const colorHTML = colors
  .map((v) => `<span style="background-color:${v};">${v}</span>`)
  .join("");
hints.innerHTML = `Press the button then say a color to change the background color of the app. Try ${colorHTML}.`;

startBtn.onclick = () => {
  recognition.start();
  console.log("Ready to receive a color command.");
};
```

#### Receiving and handling results

Once the speech recognition has started, several event handlers become available, which you can use to retrieve results and other related information (see [Events](Web-API-SpeechRecognition--c72346505e.md) for `SpeechRecognition`). The most common one is the [result](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/result_event) event, which fires after a successful result is received:

```js
recognition.onresult = (event) => {
  const color = event.results[0][0].transcript;
  diagnostic.textContent = `Result received: ${color}.`;
  bg.style.backgroundColor = color;
  console.log(`Confidence: ${event.results[0][0].confidence}`);
};
```

The second line is a bit complex, so we'll explain each part here:

- The [SpeechRecognitionEvent.results](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionEvent/results) property returns a [SpeechRecognitionResultList](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResultList) object containing [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult) objects. It has a getter so it can be accessed like an array — the first `[0]` returns the `SpeechRecognitionResult` at position `0`.
- Each `SpeechRecognitionResult` object in turn contains [SpeechRecognitionAlternative](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative) objects, each representing an individual recognized word. These also have getters, so they can be accessed like arrays — the second `[0]` returns the `SpeechRecognitionAlternative` at position `0`.
- The `transcript` property of the `SpeechRecognitionAlternative` returns a string containing the recognized text. This value is then used to set the background color to a recognized color and also report it as a diagnostic message in the UI.

We also use the [speechend](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/speechend_event) event to stop the speech recognition service (using [SpeechRecognition.stop()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/stop)) after a single word has been recognized:

```js
recognition.onspeechend = () => {
  recognition.stop();
};
```

#### Handling errors and unrecognized speech

The last two handlers cover cases where the spoken term isn't recognized or an error occurs with the recognition. The [nomatch](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/nomatch_event) event is supposed to handle the first case, although in most cases the recognition engine will return something, even if it is unintelligible:

```js
recognition.onnomatch = (event) => {
  diagnostic.textContent = "I didn't recognize that color.";
};
```

The [error](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/error_event) event handles cases when there is an actual error with the recognition — the [SpeechRecognitionErrorEvent.error](Web-API-SpeechRecognitionErrorEvent-error--bdf6a06e42.md) property contains the error returned:

```js
recognition.onerror = (event) => {
  diagnostic.textContent = `Error occurred in recognition: ${event.error}`;
};
```

## On-device speech recognition

Speech recognition is usually performed using an online service. This means that an audio recording is sent to a server for processing, and the results are then returned to the browser. This has a couple of problems:

- Privacy: Many users are not comfortable with their speech being sent to a server.
- Performance: Sending data to a server for every bit of recognition can slow down performance in more intensive applications, and your apps won't work offline.

To mitigate these problems, the Web Speech API lets you specify that speech recognition should be handled on-device by the browser. This requires a one-time language pack download for each language you want to recognize; once installed, the functionality will be available offline.

This section explains how to use on-device speech recognition.

### Demo

To demonstrate on-device speech recognition, we've created a sample app called [On-device speech color changer](https://github.com/mdn/dom-examples/tree/main/web-speech-api/on-device-speech-color-changer) ([run the demo live](https://mdn.github.io/dom-examples/web-speech-api/on-device-speech-color-changer/)).

This demo works in a very similar fashion to the online speech color changer demo discussed earlier, with the differences noted below.

> [!NOTE]
> In the original speech color changer demo, we included extra lines to handle browsers that support the Web Speech API only with vendor-prefixed properties (see the [Prefixed properties](#prefixed_properties) section for more details). In the on-device version of the demo, prefix-handling code is not needed because the implementations that support this functionality do so without prefixes.

### Specifying on-device recognition

To specify that you want to use the browser's on-device processing, set the [SpeechRecognition.processLocally](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally) property to `true` before starting any speech recognition (the default value is `false`):

```js
recognition.processLocally = true;
```

### Checking availability and installing language packs

For on-device speech recognition to work, the browser must have a language pack installed for the language you want to recognize. If you run the `start()` method after specifying `processLocally = true` but the correct language pack isn't installed, the function call will fail with a [`language-not-supported`](Web-API-SpeechRecognitionErrorEvent-error--bdf6a06e42.md) error.

To get the correct language pack installed, ensure you follow these two steps:

1. Check whether the language pack is available on the user's device: This is handled using the [SpeechRecognition.available()](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) static method.
2. Install the language pack if it isn't available: This is handled using the [SpeechRecognition.install()](Web-API-SpeechRecognition-install_static--1492c2dce2.md) static method.

These steps are handled in the following `click` event handler on the app's control `<button>`:

```js
startBtn.addEventListener("click", () => {
  // check availability of target language
  SpeechRecognition.available({ langs: ["en-US"], processLocally: true }).then(
    (result) => {
      if (result === "unavailable") {
        diagnostic.textContent = `en-US is not available to download at this time. Sorry!`;
      } else if (result === "available") {
        recognition.start();
        console.log("Ready to receive a color command.");
      } else {
        diagnostic.textContent = `en-US language pack is downloading...`;
        SpeechRecognition.install({
          langs: ["en-US"],
          processLocally: true,
        }).then((result) => {
          if (result) {
            diagnostic.textContent = `en-US language pack downloaded. Start recognition again.`;
          } else {
            diagnostic.textContent = `en-US language pack failed to download. Try again later.`;
          }
        });
      }
    },
  );
});
```

The `available()` method takes an options object containing two properties:

- A `langs` array containing the languages to check availability for.
- A `processLocally` boolean specifying whether to check for the availability of the language only on-device (`true`) _or_ either locally or via a server-based recognition service (`false`, the default).

When run, this method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an enumerated value indicating the availability of the specified languages. In our demo, we test for three conditions:

- If the resulting value is `unavailable`, it means that no suitable language pack is available to download. We also print an appropriate message to the output.
- If the resulting value is `available`, it means that the language pack is available locally, so recognition can begin. In this case, we run `start()` and log a message to the console when the app is ready to receive speech.
- If the value is something else (`downloadable` or `downloading`), we print a diagnostic message to inform the user that a language pack download is starting, then run the `install()` method to handle the download.

The `install()` method works in a similar way to the `available()` method, except that its options object only takes the `langs` array. When run, it starts downloading all the language packs for the languages indicated in `langs` and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean indicating whether the specified language packs were downloaded and installed successfully (`true`) or not (`false`).

For this demo, we print a diagnostic message to indicate the success and failure cases. In a more complete app, you'd probably disable the controls during the download process and enable them again after the promise resolves.

### Permissions-policy integration

The use of the `available()` and `install()` methods is controlled by the [on-device-speech-recognition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/on-device-speech-recognition) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md). Specifically, where a defined policy blocks usage, any attempts to call these methods will fail.

The default allowlist value for `on-device-speech-recognition` is `self`. This means you don't need to worry about adjusting the policy unless you're attempting to use these methods in embedded cross-origin documents or want to explicitly disable their use.

### Specifying quality level requirements

The `available()` and `install()` methods both support the [`quality`](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) option. This allows you to check support for varying speech recognition complexity levels — for example, processing short voice commands is much simpler than handling dictation/transcription, and the former use case is likely to be supported by more hardware and language pack combinations than the latter.

For example, the following code snippet is a modification of code from the [On-device speech color changer](#demo_2) example in which we call the `available()` method with the `quality` option set to `dictation`, to check whether on-device recognition will support this quality level. If the result returned is `unavailable`, we set the `SpeechRecognition` object's [processLocally](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally) property to `false` to force the API to use a cloud recognition service, then `start()` the recognition service.

If the result is `available`, we are good to go, so we just call `start()` to start on-device recognition. If the result is any other value, we run the `install()` method with the `quality` option set to `dictation` to install the required language packs.

```js
startBtn.addEventListener("click", () => {
  // Check availability of on-device target language dictation quality
  SpeechRecognition.available({
    langs: ["en-US"],
    processLocally: true,
    quality: "dictation",
  }).then((result) => {
    if (result === "unavailable") {
      diagnostic.textContent = `On-device recognition for dictation not available, running with cloud recognition`;
      recognition.processLocally = false;
      recognition.start();
    } else if (result === "available") {
      recognition.start();
      console.log("Ready to receive a color command.");
    } else {
      diagnostic.textContent = `en-US language pack downloading`;
      SpeechRecognition.install({
        langs: ["en-US"],
        processLocally: true,
        quality: "dictation",
      }).then((result) => {
        if (result) {
          diagnostic.textContent = `en-US language pack downloaded. Try again.`;
        } else {
          diagnostic.textContent = `en-US language pack failed to download. Try again later.`;
        }
      });
    }
  });
});
```

## Contextual biasing in speech recognition

There will be times when a speech recognition service will fail to correctly recognize a specific word or phrase. This most often happens with domain-specific terms (such as medical or scientific vocabulary), proper nouns, uncommon phrases, or words that sound similar to other words and so may be misidentified.

For example, during testing, we found that our [On-device speech color changer](https://mdn.github.io/dom-examples/web-speech-api/speech-color-changer/) had trouble recognizing the color `azure` — it kept returning results like "as you". Other colors that were frequently misidentified included `khaki` ("car key"), `tan`, and `thistle` ("this all").

To mitigate such problems, the Web Speech API lets you provide hints to the recognition engine to highlight phrases that are more likely to be spoken and which the engine should be biased towards. This makes those words and phrases more likely to be recognized correctly.

You can do this by setting an array of [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) objects as the value of the [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases) property. Each `SpeechRecognitionPhrase` object contains:

- A `phrase` property, which is a string containing the word or phrase you want to boost.
- A `boost` property, which is a floating point number between `0.0` and `10.0` (inclusive) that sets the amount of boost you want to apply to that word or phrase. Higher values make the word or phrase more likely to be recognized.

In our "On-device speech color changer" demo, we handle this by creating an array of phrases to boost and their boost values:

```js
const phraseData = [
  { phrase: "azure", boost: 5.0 },
  { phrase: "khaki", boost: 3.0 },
  { phrase: "tan", boost: 2.0 },
];
```

These need to be represented as an `ObservableArray` of `SpeechRecognitionPhrase` objects. We handle this by mapping the original array to convert each array element into a `SpeechRecognitionPhrase` object using the [SpeechRecognitionPhrase()](Web-API-SpeechRecognitionPhrase-SpeechRecognitionPhrase--e635b8666e.md) constructor:

```js
const phraseObjects = phraseData.map(
  (p) => new SpeechRecognitionPhrase(p.phrase, p.boost),
);
```

After creating the `SpeechRecognition` instance, we add our contextual biasing phrases by setting the `phraseObjects` array as the value of the `SpeechRecognition.phrases` property:

```js
recognition.phrases = phraseObjects;
```

The phrases array can be modified just like a normal JavaScript array, for example by pushing new phrases to it dynamically:

```js
recognition.phrases.push(new SpeechRecognitionPhrase("thistle", 5.0));
```

With this code, we found that the problematic color keywords were recognized more accurately than before.

## Speech synthesis

Speech synthesis (aka text-to-speech, or TTS) involves receiving synthesizing text contained within an app to speech, and playing it out of a device's speaker or audio output connection.

The Web Speech API has a main controller interface for this — [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md) — plus a number of closely-related interfaces for representing text to be synthesized (known as utterances), voices to be used for the utterance, etc. Again, most OSes have some kind of speech synthesis system, which will be used by the API for this task as available.

### Demo

To demonstrate how to use web speech synthesis, we've created a sample app called [Speech synthesizer](https://github.com/mdn/dom-examples/tree/main/web-speech-api/speak-easy-synthesis). It has an input field for entering the text to be synthesized. You can adjust the rate and pitch and also select a voice from the dropdown menu to use for the spoken text. After you've entered your text, press <kbd>Enter</kbd>/<kbd>Return</kbd> or click the **Play** button to hear the text read aloud.

[Source image: UI of an app called speak easy synthesis. It has an input field in which to input text to be synthesized, slider controls to change the rate and pitch of the speech, and a dropdown menu to choose between different voices.](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API/speak-easy-synthesis.png)

To run the demo, navigate to the [live demo URL](https://mdn.github.io/dom-examples/web-speech-api/speak-easy-synthesis/) in a [supporting browser](Web-API-SpeechSynthesis--fc1fad17c0.md).

### HTML and CSS

The HTML and CSS for this app are pretty basic. There's a title, some instructions for use, and a form with some basic controls. The [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element is initially empty; it is populated with [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md)s via JavaScript (covered later).

```html
<h1>Speech synthesizer</h1>

<p>
  Enter some text in the input below and press return to hear it. Change voices
  using the dropdown menu.
</p>

<form>
  <input type="text" class="txt" />
  <div>
    <label for="rate">Rate</label
    ><input type="range" min="0.5" max="2" value="1" step="0.1" id="rate" />
    <div class="rate-value">1</div>
    <div class="clearfix"></div>
  </div>
  <div>
    <label for="pitch">Pitch</label
    ><input type="range" min="0" max="2" value="1" step="0.1" id="pitch" />
    <div class="pitch-value">1</div>
    <div class="clearfix"></div>
  </div>
  <select></select>
</form>
```

### JavaScript

Let's investigate the JavaScript that powers this app.

#### Setting variables

First of all, we capture references to all the DOM elements involved in the UI, but more interestingly, we capture a reference to [Window.speechSynthesis](https://developer.mozilla.org/en-US/docs/Web/API/Window/speechSynthesis). This is API's entry point — it returns an instance of [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md), the controller interface for web speech synthesis.

```js
const synth = window.speechSynthesis;

const inputForm = document.querySelector("form");
const inputTxt = document.querySelector(".txt");
const voiceSelect = document.querySelector("select");

const pitch = document.querySelector("#pitch");
const pitchValue = document.querySelector(".pitch-value");
const rate = document.querySelector("#rate");
const rateValue = document.querySelector(".rate-value");

const voices = [];
```

#### Populating the select element

To populate the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element with the different voice options the device has available, we've written a `populateVoiceList()` function. We first invoke [SpeechSynthesis.getVoices()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices), which returns a list of all the available voices, represented by [SpeechSynthesisVoice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice) objects. We then loop through this list — for each voice we create an [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element, set its text content to display the name of the voice (grabbed from [SpeechSynthesisVoice.name](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/name)), the language of the voice (grabbed from [SpeechSynthesisVoice.lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/lang)), and `-- DEFAULT` if the voice is the default voice for the synthesis engine (checked by seeing if [SpeechSynthesisVoice.default](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/default) returns `true`.)

We also create `data-` attributes for each option, containing the name and language of the associated voice, so we can grab them easily later on, and then append the options as children of the select.

```js
function populateVoiceList() {
  voices = synth.getVoices();

  for (const voice of voices) {
    const option = document.createElement("option");
    option.textContent = `${voice.name} (${voice.lang})`;

    if (voice.default) {
      option.textContent += " — DEFAULT";
    }

    option.setAttribute("data-lang", voice.lang);
    option.setAttribute("data-name", voice.name);
    voiceSelect.appendChild(option);
  }
}
```

Older browser don't support the [voiceschanged](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/voiceschanged_event) event, and just return a list of voices when [SpeechSynthesis.getVoices()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices) is fired.
While on others, such as Chrome, you have to wait for the event to fire before populating the list.
To allow for both cases, we run the function as shown below:

```js
populateVoiceList();
if (speechSynthesis.onvoiceschanged !== undefined) {
  speechSynthesis.onvoiceschanged = populateVoiceList;
}
```

#### Speaking the entered text

Next, we create an event handler to start speaking the text entered into the text field. We are using an [onsubmit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) handler on the form so that the action happens when <kbd>Enter</kbd>/<kbd>Return</kbd> is pressed. We first create a new [SpeechSynthesisUtterance()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/SpeechSynthesisUtterance) instance using its constructor — this is passed the text input's value as a parameter.

Next, we need to figure out which voice to use. We use the [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md) `selectedOptions` property to return the currently selected [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element. We then use this element's `data-name` attribute, finding the [SpeechSynthesisVoice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice) object whose name matches this attribute's value. We set the matching voice object to be the value of the [SpeechSynthesisUtterance.voice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/voice) property.

Finally, we set the [SpeechSynthesisUtterance.pitch](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/pitch) and [SpeechSynthesisUtterance.rate](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md) to the values of the relevant range form elements. Then, with all necessary preparations made, we start the utterance being spoken by invoking [SpeechSynthesis.speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak), passing it the [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) instance as a parameter.

```js
inputForm.onsubmit = (event) => {
  event.preventDefault();

  const utterThis = new SpeechSynthesisUtterance(inputTxt.value);
  const selectedOption =
    voiceSelect.selectedOptions[0].getAttribute("data-name");
  for (const voice of voices) {
    if (voice.name === selectedOption) {
      utterThis.voice = voice;
    }
  }
  utterThis.pitch = pitch.value;
  utterThis.rate = rate.value;
  synth.speak(utterThis);
  utterThis.onpause = (event) => {
    const char = event.utterance.text.charAt(event.charIndex);
    console.log(
      `Speech paused at character ${event.charIndex} of "${event.utterance.text}", which is "${char}".`,
    );
  };
  inputTxt.blur();
};
```

In the final part of the handler, we include a [pause](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/pause_event) event to demonstrate how [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md) can be put to good use. When [SpeechSynthesis.pause()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/pause) is invoked, this returns a message reporting the character number and name that the speech was paused at.

Finally, we call [`blur()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/blur) on the text input. This is mainly to hide the keyboard on Firefox OS.

#### Updating the displayed pitch and rate values

The last part of the code updates the `pitch`/`rate` values displayed in the UI, each time the slider positions are moved.

```js
pitch.onchange = () => {
  pitchValue.textContent = pitch.value;
};

rate.onchange = () => {
  rateValue.textContent = rate.value;
};
```
