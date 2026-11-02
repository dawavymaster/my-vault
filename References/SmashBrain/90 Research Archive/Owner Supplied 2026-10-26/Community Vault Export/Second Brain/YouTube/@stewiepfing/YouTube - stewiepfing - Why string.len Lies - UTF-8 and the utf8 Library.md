> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Why string.len Lies - UTF-8 and the utf8 Library"
tags: [source/youtube, lesson/video, reference]
original_title: "Why Does string.len Lie? (UTF-8) | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=UeBspOhhl2s
date: 2026-07-26
duration: "21:10"
duration_seconds: 1270
video_id: "UeBspOhhl2s"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains Unicode code points and UTF-8 bytes, then every utf8 library function with a text-box character counter and emoji-safe examples"
---

# Why string.len Lies - UTF-8 and the utf8 Library

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=UeBspOhhl2s) · 2026-07-26 · 21:10

![[stewiepfing-UeBspOhhl2s-01.jpg|320]]

## Summary

`string.len` (and `#`) count bytes, not characters, so one emoji can report 4. He explains Unicode code points and how UTF-8 stores each one in 1 to 4 bytes, then walks through the Roblox `utf8` library: `utf8.len`, `utf8.char`, `utf8.codepoint`, `utf8.codes`, `utf8.offset`, `utf8.charpattern`, `utf8.graphemes`, `utf8.nfcnormalize` and `utf8.nfdnormalize`. The examples are a TextBox character limit that counts real characters and safe truncation that never cuts an emoji in half.

## Key steps

1. Use `utf8.len(text)` for character counts. It returns `nil` plus a byte position if the string isn't valid UTF-8.
2. Iterate characters with `for pos, code in utf8.codes(text) do` instead of `string.sub(text, i, i)`.
3. Use `utf8.offset(text, n)` to find the byte where the nth character starts, then `string.sub` up to that byte to truncate safely.
4. Some visible symbols (flags, skin-tone emoji, accented letters) are several code points. `utf8.graphemes` groups them into what players see as one character.
5. Normalize user text with `utf8.nfcnormalize` before comparing or storing so visually identical strings match.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `utf8.len`
- `utf8.char`
- `utf8.codepoint`
- `utf8.codes`
- `utf8.offset`
- `utf8.charpattern`
- `utf8.graphemes`
- `utf8.nfcnormalize`
- `utf8.nfdnormalize`
- `TextBox:GetPropertyChangedSignal("Text")`
- `string.len`

## Gotchas

- `utf8.len` returns `nil` on invalid input. Always handle the second return value.
- `string.upper`, `string.lower` and patterns like `.` work on bytes, not characters.
- A character limit enforced on the client is only cosmetic. Re-check length on the server and run player text through `TextService` filtering before showing it to others.

## Example (original Luau, not the creator's code)

```lua
-- Live character counter that counts what players actually see
local box = script.Parent :: TextBox
local counter = box.Parent:WaitForChild("Counter") :: TextLabel
local MAX_CHARS = 30

local function visibleLength(text: string): number
	local n = 0
	for _ in utf8.graphemes(text) do n += 1 end
	return n
end

local function truncate(text: string, maxChars: number): string
	local cut = utf8.offset(text, maxChars + 1) -- byte where char maxChars+1 starts
	return if cut then string.sub(text, 1, cut - 1) else text
end

box:GetPropertyChangedSignal("Text"):Connect(function()
	if (utf8.len(box.Text) or 0) > MAX_CHARS then
		box.Text = truncate(box.Text, MAX_CHARS)
	end
	counter.Text = `{visibleLength(box.Text)}/{MAX_CHARS}`
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=UeBspOhhl2s&t=0s) Intro
- [0:16](https://www.youtube.com/watch?v=UeBspOhhl2s&t=16s) Unicode, Codepoints, and UTF-8 Encoding
- [2:00](https://www.youtube.com/watch?v=UeBspOhhl2s&t=120s) UTF8 Library (char, graphemes, nfcnormalize, etc)
- [16:09](https://www.youtube.com/watch?v=UeBspOhhl2s&t=969s) Real UTF8 Examples
- [20:55](https://www.youtube.com/watch?v=UeBspOhhl2s&t=1255s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:24](https://www.youtube.com/watch?v=UeBspOhhl2s&t=24s)**

![[stewiepfing-UeBspOhhl2s-01.jpg]]

**[2:08](https://www.youtube.com/watch?v=UeBspOhhl2s&t=128s)**

![[stewiepfing-UeBspOhhl2s-02.jpg]]

**[16:17](https://www.youtube.com/watch?v=UeBspOhhl2s&t=977s)**

![[stewiepfing-UeBspOhhl2s-03.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - The bit32 Library and Bit Flags]]
- [[YouTube - stewiepfing - Buffers and Serialization for Networking]]
- [[YouTube - stewiepfing - The Entire math Library]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - UI and GUI

**In the vault:**

- Luau utf8 Library
- Luau string Library
- Luau Strings
- TextService FilterStringAsync

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` String.len lies to you, but what does that actually mean? Well, if I run this, you'd probably expect it to print one, but it actually prints four. So, why does it print four? Well, that's what we're going to cover in this video along with the UTF-8 library Roblox gives us.
>
> **[0:16] Unicode, Codepoints, and UTF-8 Encoding**
>
> `[0:16]` So, why did that print four instead [music] of one? Well, before we can actually get into that, we first need to understand how computers actually [music] represent text. So, computers don't actually understand the letters, emojis, and all of the other symbols. The only thing they know, as we all know, is they only understand numbers. [music] So, we need some type of system or agreement that says when you send a certain number, it means this certain [music] character. And this system also needs to be universal so that all systems agree and get the same result for where the numbers point to. Well, luckily, we have a Unicode. Published in 1991, is a giant dictionary that gives us each character [music] its own unique ID called a code point. So, now every computer can agree on what those characters are, but we still have a problem. Computers still don't store or understand [music] those code points. As I just mentioned, they store numbers and more specifically bytes, and [music] billions and trillions of bytes. And just one byte can store 256 possible
>
> `[1:19]` values. So, how do you fit a code point into bytes? [music] Well, that is where UTF-8 comes in. UTF-8 is an encoding and it takes those Unicode code points and converts them into a sequence of one to four bytes so computers can actually store them and use them. And Roblox Studio uses UTF-8 encoding as well, which is why we got four from this print statement. String.len returns the length of a string, but it counts bytes and not actual [music] characters and emojis. And also, emojis take up four bytes [music] in UTF-8 encoding. And I'll have more examples of why this useful at the end of the video.
>
> **[2:00] UTF8 Library (char, graphemes, nfcnormalize, etc)**
>
> `[2:00]` So now let's get into the UTF-8 library and Roblox gives us this library because as I mentioned, strings in Lua are bytes and real-world [music] text is encoded as UTF-8. And so the library helps us basically translate the bytes into the Unicode characters so we can safely work with emojis, international language, and all of the other Unicode text. Now let's go ahead and hop into a script and start looking at the UTF-8 library. So UTF-8 and let's just take a look here. Let's start off with UTF-8.character. So what this does is this turns the numbers into our string. So we give it one or we can give it multiple Unicode code point numbers and then it gives us the UTF-8 string out of that. So [music] the thing about this is we can send in the decimal number, but we can also send in the hexadecimal number for this. And so take for example the
>
> `[3:01]` sparkles emoji. The Unicode code point for the sparkles emoji is 2728. And so if we were to send that in here as hexadecimal, well then we would just format it in hexadecimal. So 2728 and we can print this >> [music] >> and it would give us the sparkles in the output. And also in the same way we can copy this and also just send in the decimal number. So the regular decimal number for this would be 10,024 [music] just like that. So if we were to print this and look at our output, we would get the same exact emoji, the sparkles emoji, just like that. So that is what UTF-8.character does. All right. And so now we have UTF-8.codepoint. And so what this does is it turns the characters back into the number. So it's the opposite of what we just covered, utf8.character. So, we give it a string and then we can send in an optional start and end byte position and then it will give us the
>
> `[4:02]` numeric code points for the characters that we send in. So, for example, if we were to just send in the capital letter A, this would give us 65 and also, let's say for example, utf8.codepoint, we send in hi and then one and two, well, then this would give us two numbers, which would be 72 and 105 because that corresponds with the capital H and I. Okay, and so the next one after codepoint is then a utf8.len. And so, this is the one that was in the title and also in the intro. This counts the actual characters [music] and not bytes, so it returns the number of utf8 codepoints in a given string. And so, as an example for this, let's just go ahead and make a string and we're going to use some emojis. So, for example, the dollar sign emoji, let's put that three times for our string. >> [music] >> And let's go ahead and print it using string.len and send in the string. [music] Also, uh
>
> `[5:04]` this will give the same number of bytes. So, this this is the equivalent of each other. It's just one you're using the string function, but this will still give us 12 because each um well, in this certain case, this emoji takes four bytes. Not all emojis are going to take four bytes, but normally these ones are going to take four bytes. So, this should print 12. But, if we're actually trying to count the characters, we can use a utf8.length or len and then send in our string again and this should give us three. So, let's go ahead and run this and then check our output. And then as you can see, we have 12 [music] and three. So, if we wanted the actual characters, we use a utf8.len and it counted the characters correctly. So, there we go. And moving on, we then have UTF8.offset and basically to simplify the description here, it finds the byte position of the nth character. So, to make that make more sense, we're
>
> `[6:05]` going to have another string here. And let's say this will be uh same emoji we just used along with a capital A and then let's use that same emoji again. So, there's our string and let's go ahead and print UTF8.offset and send in [music] our string and then let's send in two. So, what is this actually doing? Well, we are finding the byte where the second character starts. So, in this example, the second character is A. And [music] so, what this will give us is five because this emoji takes four bytes and then this one, A, just takes one byte, which then is five and that is the result of this. So, that is where the second character starts at byte five. So, little bit more complex, but it's just telling you the byte where whatever character starts at. So, there we go. There is UTF8.offset.
>
> `[7:07]` All right. So, this next one is an iterator function and so that is UTF8.codes. >> [music] >> And so, as I just mentioned, it's an iterator and it's an iterator for looping over every character in a string. So, as an example, we're going to have four position code in UTF8.codes [music] and then we're going to have a string here once again. So, let's say hi with a uh smiley or just some type of emoji, maybe happy. There we go. Happy emoji just like that. And then do and then we're going to print the [music] position and then the code. So, this basically does what the other function I just covered UTF8. >> [music] >> Which one was it? Code point? Yes, code point. And so this just goes through the entire string and prints us the position of that letter or character and then the numeric code point. [music]
>
> `[8:08]` And so if we were to actually run this and look at our output, we then see that we have went through the entire string. Here is the position in the string and then also the decimal version of the Unicode code point. >> [music] >> And so there we go. That is what UTF8.codes do. And also guys, if I haven't mentioned yet, I will give some code examples for all of these functions after I've covered the entire library. So, if you're looking for that, stick around for the code examples and I will cover some mini projects and stuff like that as well. So, there is UTF8.codes. Okay, so this next one is a little bit more difficult and it is UTF8.characterPattern. Now, just looking at what Roblox gives us is a little scary, but I'm just going to try and give you guys a more simple definition of it. And so this is a string and [music] it's a pattern string. So, it's a pattern that matches exactly one
>
> `[9:08]` UTF8 character of any byte length. And [music] normally you're going to use this with string functions like gmatch and find. And so let's just go ahead and continue with the code example. So, for example, let's just had it have another message here and I already typed this one out. It has some different >> [music] >> characters in it. So, like so and it includes an emoji. And what we're going to do is just loop through it and just print it out as usual using G match with character pattern and we are going to print the character. So, what this will do is it will go through the entire string and [music] print out the character like how we actually see and how it's supposed to be. So, if we were to run this and look at the output, as you can see we have all of the characters with the space and it handles all of those characters correctly. And so, this is similar to the [music] codes we went over previously. So, if we were to say for position
>
> `[10:10]` character in utf-8.codes and we were to send in this same message here and just print out the position along with the character and we were to actually run this. Well, first of all, you'll notice that character will actually give us the code point [music] or code point number. So, this gave us the code point numbers while this actually correctly gave us [music] the character. So, that is one use case of character pattern. There are quite a few other ones you can do with it and I will put them up on screen. If not, I'll cover them here in a second, but there is utf-8.character pattern. >> [music] >> Okay, guys. So, the next one is utf-8.graphemes and this says returns an array function that iterates over the grapheme clusters of a given string. Now, let's just simplify that because that is hard to understand. So, basically this loops over as you could say visual characters and not just code points. And
>
> `[11:10]` so, furthermore on this, let's say we had a string >> [music] >> that had a skin tone modifier. So, it's a more complex emoji and let's just go ahead and copy this over so we have a thumbs up just like so. Let's go ahead and loop through this so we can say for start position and position in UTF8.graphemes and send [music] in our string. Do and then we can Well, we actually need to use [music] string.sub here. So, we do need to use string.sub and send in our o string, not text. Thinking of something else. Start position and then end position and then we can then print that grapheme and then >> [music] >> we can check our output and it should just give us the exact same emoji or character we see here. So, output, there we go. We see the [music] exact same thing in our code. Now, let's compare this if we were to use something like character pattern [music]
>
> `[12:11]` or codes. Well, let's just use the example we just did. So, for character in string.gmatch and send in our string. So, UTF8.character_pattern and then do and print the character. If we were to actually run this, then as you can see it doesn't combine it into one character. It splits it into two cuz it is more complex and it doesn't pick up on that. So, that is the use case of UTF8.graphemes. There are a couple more than just that, but that is the main one and so [music] there we go. Okay, so the last two functions in the library are UTF8.NFC_normalize and then we have UTF8.NFD_normalize. Now, this first one, NFC, this is normalization form C, which is also composed, and then this one is normalization form D and this is also [music] decomposed. So, basically, the composed function, it compresses [music]
>
> `[13:12]` the text by merging the characters and base characters and all the accent marks and all that into a single code point [music] and then the decomposed one, it breaks those characters apart into their pieces. So, for example, the e with an accent, it would break those into two code points. Uh one code point for the E and the other code point for the accent. And so, on with our code example, because we always need code examples to help this make more sense, let's have a composed string, and that is with cafe, but we are going to >> [music] >> make a D or no, sorry. We're going to make a composed string with this, and so we're just going to have [music] it so it gives us the E with an accent as one code point, so just like that. And then we have a decomposed one, >> [music] >> which will have cafe with an E, but then we just attach the I keep accidentally pressing shift, but it then will [music] have E with the accent
>
> `[14:14]` on there, so that is 0301. And so, there we go. And before I move on, first of all, this takes 5 bytes, and then this takes 6 bytes. And this takes 5 bytes because we have 1 2 3, and then this takes two right here, so that's 5 bytes. And then 1 2 3 4, and then this at the end takes 2 bytes. And so, this one takes 5 bytes, that takes 6 bytes. Looks good. And on the outside to us, well, this AI already got it for me. If we were to compare these, this would print false because, well, under the hood, these are not the same cuz obviously this takes 5 bytes, this takes 6 bytes. >> [music] >> But on the outside, these both give an E with an accent, but under the hood, they are not the same. So, how can we make these the same even if they have different bytes? Well, that is where we use the normalizing. So, >> [music] >> we can either convert both of these strings to form C composed, or we can convert both of them to form D decomposed. And I'm just going to tell
>
> `[15:14]` you guys right now, you should almost always convert it into the composed NFC form because, [music] as I mentioned, it composes the strings and combines the letters and accents into fewer [music] characters. And so then let's go ahead and do this so we can have a new composed string that is utf-8.nfcNormalize and send in our composed. And then we can have a new decomposed which again, same one. And we just send in decomposed. And so now these should be the same. So we can go ahead and print these. Uh new [music] composed equals new decomposed. And then this should now [music] print us true. So they now should be the same. So let's go ahead and print in the output. There we go. They are now true. And so there we go. They both take the same amount of bytes now. So very, very cool.
>
> **[16:09] Real UTF8 Examples**
>
> `[16:09]` All right. Now on to a couple code examples for some of these functions. So the first one is utilizing utf-8.len to correctly get the character limit here. So let's say for example as you can see I have this text box and under here this will display the amount of characters currently in our text box. And so let's say we wanted a character limit which we can define here of 100 characters. We can then play test this and type [music] in the text box and it will give us a display of how many characters are in the text box and the max limit. Now usually if you were just getting the amount just using the uh hashtag and then the string, if [music] you were to put the emojis this would then give you 12. So it would say 12 out of 100 here. But now it correctly counts it and it says three. So if we were to actually look at this more, every time the text is changed on the text box [music] it sends the text through utf-8.len and it checks if it's greater than or equal to the limit. And so if it is then
>
> `[17:09]` we set the new text like so. And we set the old text equal [music] to the current text right now. And so we do that so if we are at the limit, then every time the text tries to change, then we set the text back to the old text so it doesn't update. So that is pretty simple right there. Okay, guys. So for this next example, I'm going to show you why you should use a UTF-8.offset to safely truncate your strings if you [music] need to truncate them. But first before I get into that, I first want to show you what happens if you unsafely do that. So let's just have a string here. For example, apples and let's just have the emoji >> [music] >> of the apples here. So let's just uh break up the text so we can say broken text. [music] And this will be string.sub. And so we send in our text and then a one [music] and eight. And looking at this, apples takes up seven bytes and then [music] the apple emoji takes up four bytes. So eight, nine, 10, and 11. And so down here, the broken text, we are cutting
>
> `[18:09]` >> [music] >> it the string at byte eight and it takes only the first byte of the emoji. So if you were to print [music] the broken text, this would then result in us not getting the apple emoji. So it gives us a different symbol, a question mark. And so that is how you unsafely truncate a string. All right. And so now let's test it out with this new function that uses UTF-8.offset and string.sub. So if we were to print uh using the new function and we were to send in apples with the emoji again and then let's uh have a max character of eight here and we're to actually run this. Uh whoa. What happened here? Add uh Oh, I did not put this in the actual function. So that would be an issue. Okay, let's send in eight and then there's an extra one here. All right, that was my bad. But now it gives us apples with the emoji and it doesn't cut it off. So if I were to go down to seven [music]
>
> `[19:10]` and look at this, then the apple emoji is completely gone. So, if you were to look at this, 1 2 3 4 5 [music] 6, this would be the seventh. It is the space and it would start at eight. But, if we were to go to nine, still it gives us the full emoji and everything works fine now. So, that is very very cool. All right. So, for the last code example for this video, I'm just going to make a simple typewriter dialogue using UTF-8. So, let's say we had some dialogue here and it was like I might come up with something corny like it's a RPG game. Welcome back. Let's make sure we have a happy emoji in there and then your kingdom needs you. And let's go ahead and just have a visible text uh one as well. And let's go ahead and loop through this. So, code points in here, I'm going to use UTF-8.codes in the dialogue. And we're going to say
>
> `[20:11]` visible [music] text uh be equal to visible text along with the code point and let's wait uh couple or let's say not couple seconds, but 0.03 >> [music] >> and let's just go ahead and run this, check the output. And oh, I Yeah, so I forgot to print it. So, print visible text. Go ahead and run it again and we will see that then we have the typewriter effect that cleanly goes in our output and you could set this uh >> [music] >> to a text label's text, but there you go. Very cool typewriter dialogue effect there. [music]
>
> **[20:55] Outro**
>
> `[20:55]` And so, yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
