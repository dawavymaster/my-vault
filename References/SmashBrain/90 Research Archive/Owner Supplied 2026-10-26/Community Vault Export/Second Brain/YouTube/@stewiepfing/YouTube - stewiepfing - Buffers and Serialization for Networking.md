> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Buffers and Serialization for Networking"
tags: [source/youtube, lesson/video, reference, deep-dive]
original_title: "The Networking Trick Pros Use (Buffers & Serialization) | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=_2R2kzyw0bE
date: 2026-07-12
duration: "33:22"
duration_seconds: 2002
video_id: "_2R2kzyw0bE"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "long, accurate walkthrough of the buffer library, schema-based serialization, EncodingService Zstd compression and the Sera module, aimed at cutting bandwidth"
---

# Buffers and Serialization for Networking

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=_2R2kzyw0bE) · 2026-07-12 · 33:22

![[stewiepfing-_2R2kzyw0bE-01.jpg|320]]

## Summary

Serialization turns structured data into bytes and deserialization rebuilds it. Tables sent over remotes carry type and key overhead, while a `buffer` sends only raw bytes, so payloads and bandwidth shrink. He covers `buffer.create` (zero-filled, up to about 1 GB), the typed read and write functions (`writeu8`, `writei16`, `writef32`, `writestring` and friends) at explicit byte offsets, `buffer.tostring` and `buffer.fromstring` for DataStores, then `EncodingService:CompressBuffer` and `DecompressBuffer` with `Enum.CompressionAlgorithm.Zstd`. He ends with loleris's Sera, a schema-based serializer that does the offset bookkeeping for you.

## Key steps

1. Decide a fixed layout (a schema), for example u16 id, then f32 x, y, z, then u8 health. That's 15 bytes instead of a keyed table.
2. `buffer.create(size)`, then write each field at a running offset: `buffer.writeu16(b, 0, id)`, `buffer.writef32(b, 2, x)` and so on.
3. Fire the buffer through a RemoteEvent. The receiver reads with the matching `buffer.readXX` calls at the same offsets.
4. For storage, `buffer.tostring` gives a string you can save. `buffer.fromstring` restores it.
5. For large repetitive data, compress with `EncodingService:CompressBuffer(b, Enum.CompressionAlgorithm.Zstd, level)` and decompress on read.
6. For many message types, use a schema library (Sera) instead of hand-written offsets.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `buffer.create`
- `buffer.len`
- `buffer.writeu8 / writeu16 / writei32 / writef32 / writef64`
- `buffer.readu8 / readu16 / readi32 / readf32 / readf64`
- `buffer.writestring / buffer.readstring`
- `buffer.writebits / buffer.readbits`
- `buffer.tostring / buffer.fromstring`
- `buffer.copy / buffer.fill`
- `EncodingService:CompressBuffer`
- `EncodingService:DecompressBuffer`
- `Enum.CompressionAlgorithm.Zstd`
- `RemoteEvent:FireServer`

## Gotchas

- Offsets are in bytes and reads past `buffer.len` error. Keep the writer and reader layouts in one shared module.
- f32 loses precision (about 7 digits). Use f64 for large world coordinates or currency totals.
- Integers clamp or wrap to their width. A u8 holds 0 to 255, so check ranges before writing.
- Buffers from clients are untrusted. Check `buffer.len` and every decoded value on the server before using it.
- Compression costs CPU and only pays off on larger, repetitive payloads. Tiny packets can get bigger.

## Example (original Luau, not the creator's code)

```lua
-- ReplicatedStorage/PositionCodec (ModuleScript): 15-byte packet
local Codec = {}
local SIZE = 2 + 4 * 3 + 1

function Codec.encode(id: number, pos: Vector3, health: number): buffer
	local b = buffer.create(SIZE)
	buffer.writeu16(b, 0, id)
	buffer.writef32(b, 2, pos.X)
	buffer.writef32(b, 6, pos.Y)
	buffer.writef32(b, 10, pos.Z)
	buffer.writeu8(b, 14, math.clamp(math.round(health), 0, 255))
	return b
end

function Codec.decode(b: buffer): (number, Vector3, number)?
	if buffer.len(b) ~= SIZE then return nil end -- reject malformed input
	local pos = Vector3.new(buffer.readf32(b, 2), buffer.readf32(b, 6), buffer.readf32(b, 10))
	return buffer.readu16(b, 0), pos, buffer.readu8(b, 14)
end

return Codec
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=0s) Intro
- [0:24](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=24s) Serialization, Deserialization, & Buffers
- [1:50](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=110s) Buffer Library
- [23:30](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=1410s) EncodingService (Compression with Zstandard)
- [28:40](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=1720s) Sera by loleris (Serialization Module)
- [33:06](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=1986s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:32](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=32s)**

![[stewiepfing-_2R2kzyw0bE-01.jpg]]

**[1:58](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=118s)**

![[stewiepfing-_2R2kzyw0bE-02.jpg]]

**[23:38](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=1418s)**

![[stewiepfing-_2R2kzyw0bE-03.jpg]]

**[28:48](https://www.youtube.com/watch?v=_2R2kzyw0bE&t=1728s)**

![[stewiepfing-_2R2kzyw0bE-04.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Network Bandwidth and Lag]]
- [[YouTube - stewiepfing - The bit32 Library and Bit Flags]]
- [[YouTube - stewiepfing - Predictable RNG and Better Randomness]]

**Skill hubs:**

- Skill - Networking and Client-Server
- Skill - Performance
- Skill - Data Saving

**In the vault:**

- Luau buffer Library
- buffer numbers
- buffer strings
- buffer bits
- Network Bandwidth Budgets
- Remote Payload Rules

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we are going to go over Roblox's buffer library and how serialization allows us to do some crazy things like lowering the data sent across the network and even storing objects and data stores. This is a sequel to a video I did 2 years ago, and in that video, I made some mistakes and didn't explain as well. So, everything in this video is accurate and better explained. So, by the end, you will know what serialization is and how the buffer
>
> **[0:24] Serialization, Deserialization, & Buffers**
>
> `[0:25]` library works. But first off, if you don't know what serialization actually is, serialization is the process of turning complex data or more complex data structures into a format that [music] is storeable or that is transmittable like for example bytes or a JSON string. And so the reverse process of this is called deserialization where it rebuilds the data back into its original structure and format. And so for example, we can't save two complex lulo tables or physical [music] parts to data stores. And so that is one use case of serialization. But the primary method of binary serialization in Roblox is actually buffers. So a buffer is a fixed size raw memory block that holds binary data in luau. And we can read and write data to this memory block and we can then send that across the network to reduce packet sizes and overall pack data more
>
> `[1:26]` efficiently. And so we all know we have tables and we can use those. But tables sent over mode events have more overhead while buffers send raw bytes. So that will result in smaller payloads and then less bandwidth overall. But also buffers are a little bit harder to set up and overall [music] deal with. And so now let's actually get into a script and create our buffer. And buffers can be
>
> **[1:50] Buffer Library**
>
> `[1:52]` made on the server or the client. So it doesn't really matter where you actually make a buffer. But for now, I'm just going to use a regular server script just like so in server script service. [music] And all we have to do to make a new buffer is say buffer.create. And from this we get our buffer object. So this would be our new buffer object that we get from buffer.create. And as you can see in here, it says create a buffer and we send in a size which is a number. This size is a number in bytes. So quick reminder uh 8 bits equals one bite. And so into buffer.create we send in the size of the buffer of the memory block in bytes. And also the size limit of a buffer. So the maximum size you can make a buffer is 1 gigabyte which is also 1.0. 073 billion bytes. And so if you're not familiar with that, gigabytes, as we all know, uses the decimal system, which is exactly a billion bytes. But a jigabyte uses the
>
> `[2:55]` binary base 2 system. And so that is how we get the 1.073 billion bytes. So that is the maximum size we can make a buffer. And it also says when we create a buffer, all of the bytes are initialized to zero. And that basically just means that every value is set to zero because nothing has been written to our buffer yet. And if there was data in the buffer, then those zeros would change to ones. But if you want to understand that more, you can go check out my last video, which was over my bit 32 library video, and that will cover that a little bit more. But that's just what that means as well. So for right now, let's just go ahead and send one in here. So this will make our new buffer have a size of one bite. Now let's get into how we actually write information to this memory block. Well, go down here and say buffer.right. And as you can see, we have all of these writing functions which looks a little bit complicated, but don't worry because I will explain everything here. So to start off, let's cover the writing
>
> `[3:56]` integers. So as you can see here, we have write U8 [music] and write i8. So what does this actually mean? These deal with integers. And if you see the U, that means that you are writing an unsigned integer. And the I is meaning that you are writing a signed integer. And what a signed integer means is that as it says in the name, it has a sign, which means that it allows for negative numbers in that [music] range. And unsigned integers are always going to be positive. And if we actually take a look at the number in the function, this is telling us the amount of bits we are writing to this buffer. Now mind you, it is in bits, not bytes. So we create a buffer and we send in the size in bytes. But this number in the write function is in bits. So that means [music] that if we write an 8bit unsigned integer [music] to this new buffer with
>
> `[4:57]` only a size of one that is all we can store in here because 8 bits equals one bite. So if we were [music] to write an 8 bit unsigned integer to this buffer we could only do that once which will then occupy all the memory we have for this new buffer. And so that also means if we go through the other ones so buffer.right writes uh let's take a look at 16. This would then write two bytes to our buffer because 16 divided by 8 is two and 8 bits is in one bite. So then if we were to [music] write an unsigned 16 bit integer to our new buffer then we would [music] be consuming two bytes of our buffer and so on. Uh here it just auto completes it for me but you get the idea. You can take the number in here divided by 8 and that is the num the amount of bytes you are writing to the buffer. It is also important to note that the different bit numbers have
>
> `[5:57]` different ranges. So for an unsigned 8-bit integer the range is going to be 0 to 255. And if we were to write a number in this function greater than that range then it [music] will just not work because it we don't have enough information for in an 8 bit unsigned integer to do that. But for our signed 8 bit integer for example then that will allow for negative numbers. So then the range would be from 128 to 127. And also notice that [music] 128 + 127 also equals 255. So that would be the range for 8 bit integers. But also all these other ones like 16, 32, and 64 all have their own unsigned and signed ranges that [music] you will need for whatever use case or however many or just however much data you need to store whatever number you need. And I'll have all those up on screen as well. [music] You can take a look at that. But uh it
>
> `[6:59]` gets to pretty large numbers. for example, the 64 unsigned range. But those are all the ranges there. Okay. So now let's get into the ones that have the F in the name. So buffer.right. And if we were to say [music] write F32, what this means and what it does is it writes a float or also known as a single precision floating point to our buffer. And [music] so floating point numbers are used to represent values that have decimal points [music] or fractions. So if you need to use decimals then you would use F-32 or [music] also buffer.right F64. And also I just said this but the 32bit floats are known as single precision floating points and the 64bit floats [music] are known as double precision floating points. And so 64 is
>
> `[8:00]` double the size of 32 which then results in more precision for that decimal because we are using 64 bits and 64 bits uses more information and it just stores more information. So that is how we can get more precision. But if you don't really need precision, then you can just use F-32. But those are our two floating point write functions. All right. And then we have buffer.right string. And what this does is it just writes a string to the buffer. And that's just nothing special. We have integers and decimal points or floating point numbers. And also we can write strings to the buffers. There are more string functions in the buffer library, but don't worry cuz I will cover those in a little bit as well. So, we have all of the write functions, but also we have the read functions, which is how you get information [music] from the buffer. So, as you can see, it's basically the same thing as write,
>
> `[9:00]` but if you are trying to, for [music] example, get an unsigned 8bit integer from our buffer, then you can call that and send in the buffer. So, new buffer and then the offset which I will cover here in just a bit. But this is how you get the different values at the offsets. You just have all of these here and you can just use whichever one you are trying to get the value from. So, there we go. These are all of the read functions. I don't really want to go through all of these because they're pretty self-explanatory. Uh, but there we go. And so like I just mentioned, if you guys seen in the right functions, you can see that we sent in the buffer. We also have an offset and then a value. Now, what does this offset mean? And how does it actually work? Well, the buffer offsets start at zero and the offset is completely based on the amount of bytes that function takes. So for example here
>
> `[10:01]` we [music] have write unsigned 8. And so let's say we are writing this to our new buffer at an offset of zero because the buffer offsets start at zero and we were to send in a number of 42. This as I mentioned takes one bite. And so if I were to raise this up to three bytes and I were to write another number, this takes one bite, which then [music] means our next offset needs to then start at one. And so as you keep going, then this still takes one bite. And so the next offset would need to be three. Now to make this a little bit more complicated, [music] if we were doing a unsigned 16bit [music] integer, well then this now takes two bytes. And so then if I were to write another one, then the offset needs to be two
>
> `[11:03]` because the previous one took two bytes. So then I need to change the offset depending on the amount of bytes the other one took or the current offset we are at in our buffer. Now let me give you another example just to help this make more sense. Let's send in 16 bytes for our buffer and let's go ahead and write a unsigned 16 bit integer. So we're going to write it to new buffer at the offset of zero. And let's just send in a number. And once again, this takes two bytes. And if we come down here and write a signed 32bit integer, mind you, the sign doesn't change the amount of bytes it takes. This is still going to take four bytes. And so again, new buffer. And [music] now since this took two bytes, we then for the offset send in two. And then we'll just send in a number. Now
>
> `[12:03]` the next time we write to our buffer, it then needs to be at offset six because 4 + 2 equals 6. So again, buffer write unsigned 8 new buffer at the offset of six. And there we go. And this again would take one bite. So altogether from writing all this information we have wrote seven bytes and we still made a buffer with 16 bytes but we've [music] wrote seven bytes to it and that is how the offsets work just like that. And so something else I just want to put in perspective is that let's say I had a buffer of three bytes. And I don't know if I mentioned this or not, but Roblox and also Lua represents the numbers using 64 bits. And so if we were to just write some integers into our buffer and let's just do this three times just to occupy
>
> `[13:03]` everything. This seems pretty self-explanatory [music] because it would take three bytes. But as I just mentioned, Roblox represents their numbers using 64 bits, which [music] is also 8 bytes. So if I were to do this three times, then this would be 24 bytes. But now with the buffer, we trunk it down to just using [music] three bytes. So 24 bytes usually went down to just three bytes just because we use buffers. And so that's just something I wanted to put in perspective that Roblox uses the 64 bits. [music] And now we have shrunk it down here from 24 bytes to 3 bytes with our buffers. So that's just something I thought you guys might find cool because I kind of did and just another thing to add on here. So there we go. Okay. So now let's get into [music] the strings. So as I mentioned buffer.wright
>
> `[14:04]` string writes a string to the buffer but we also have buffer.fring which creates an entire buffer from a string that we send in. And [music] so we also have buffer.2ring which converts a an existing buffer into a string. And then we have buffer dot uh read string. That is one I haven't done yet. So these are the four. And how you can organize them is read and write go together just like this. And then from string and two string go together like so. Because we [music] write a string to a buffer and then we can read that string from the buffer. But then down here we can make an entirely new buffer from a string. And then down here we can convert [music] that whole buffer back into a normal string. So I hope that makes sense. But these are the functions we have for strings. And something important [music]
>
> `[15:05]` to mention is let me just give you an example. So let's just uh have some text like hello world and then let's just make a string buffer. [music] And we're going to make a whole new buffer from this string. So buffer. from string and we're going to send in our text. And then another cool thing we can do is print [music] buffer.len and this gives us how many bytes this buffer uses or takes. So then we can send in our string buffer and so this will give us the size of this string buffer in bytes. So if we were to run this and look at the output, this gives us 12. Now why does this give us 12? Well, each character in our string takes one bite. Now there are some edge cases which I will cover in just a second. But for these normal characters,
>
> `[16:07]` it takes one bite including [music] the space. So you could count through all these including the exclamation point and there would be 12 characters including the space. And so that's just how it calculates it is that each character is one byte. And so that is how we get the number 12 from here. And also new function buffer.len to get the size of a buffer in [music] bytes. So that is pretty cool as well. And so back to the characters that take more than one bite. There are characters that do take more than one bite. And it ranges from one bite all the way to four bytes. And so let me just copy this over here. So I have the accent. Let's say for example we have cafe and then we have the e [music] with the accent on the end. So the accents actually take two bytes. So for all accented characters it would take two bytes. So 1 2 3 4 5 this would take five [music] bytes. And also characters like Asian
>
> `[17:09]` characters take [music] three bytes per character. So if you were to run this, then you would get 15 because we have five characters here and they each take three bytes. And then finally, if you were to send in some emojis, each emoji takes four bytes. [music] So for this example, I have two emojis. Then you would get eight bytes in your output. And so why is this actually the case? Well, Roblox strings are stored as UTF8, which is an encoding, [music] but Lua's normal strings only understand like the bytes of the string and not the characters. [music] And so that is also why Roblox gives us the UTF8 library, which I haven't covered yet, but let me know in the comments if I should. But we it Roblox gives us this is because we can use [music] this to then decode UTF8. So it can correctly count and iterate over and basically manipulate all those characters even if they use multiple bytes. So if you were to use UTF8 for the same [music] thing for
>
> `[18:11]` emojis, then this would only take two bytes instead of eight. But let me know down in the comments if you guys want me to do a video over that. But that's just a brief overview of why that is the way it is. Okay. So now I'm just going to briefly cover the functions I haven't yet covered yet. And one of them is buffer.copy. copy. So, this just copies bytes over to another buffer. And let me just look at what Roblox actually says. It yeah, copies bytes between buffers. So, for this example here, I have a source buffer that has four bytes and we write an unsigned 32bit integer to it at an offset of zero. Now, we then do the same thing, but we have a destination buffer. And so then with copy we give it the target buffer which is the destination buffer. The target offset where we want the bytes to basically go the target offset and then we have the source buffer to get the bytes from [music] it and the source offset where to get that where to where to basically
>
> `[19:12]` get those bytes from and the amount of bytes. And so then it copies all of the bytes over to the destination buffer and then we read it from the destination buffer and then we get the output value there. So there we go. Okay. So then we have buffer.fill and Roblox describes it as sets a region of the buffer memory to [music] some 8bit unsigned integer value. And so what I have here is [music] we are using buffer.fill to set every bite in our buffer to zero. [music] And so why would you want to do this? Well, maybe you would want to use this to reset memory or you wanted to zero out some stuff and just general stuff like that. And so then we also can use buffer.fill to [music] fill to write to our buffer at the offset zero and we're going to fill eight bytes with the value
>
> `[20:14]` of 255. Well, what does this give us? Well, from 0 to 7 for our offset 0 to 7, we would get 255. And then the eighth bite [music] would give us zero because we didn't fill that with anything because again starts at zero and we put [music] eight. So it would go till seven and then this eighth one at the eighth offset would then have an output of zero. So there we go. Okay. So then we have buffer.right bits and then buffer. bits. So before we were writing [music] bytes. Now this is how we can actually read and write bits to our buffer and not a whole bite. So let's get my old buffer back. Uh let's just say oh what am I doing? buffer.create and just one bite here. Now we can write our
>
> `[21:16]` individual bits here. And mind you eight bits equals one bite. So we're going to write to our buffer and [music] at the bit offset of zero we are going to [music] have three bits. So bit count add three bits and the value is going to be five. Now same thing here if we were to write another or write something else the offset has to be based on the amount of bits this one used. So the offset now would be at three. And now let's just say we wanted to fill this entire whole bite here. We can use five and just change our number up here. So [music] here we are using the entire bite here because we uh used three bits here and [music] five bits here. Now something else I want to mention here is that in this case I am using all the bits that make up this one bite. Now you don't actually need to do this. All you need is enough memory to
>
> `[22:18]` actually store that data, but you don't actually [music] need to use all of it. So if you have some left over and that is fine. And so now another important thing to mention is the numbers here and the ranges. So as you can see here for my bit count I sent in three. [music] So for this write function it takes or it's using three bits. [music] Now each bit amount has their own ranges and so I'll put it up on screen which each one actually uses but this works here because I am using three bits and five fits in that three bit range. Same thing for down here my bit count is five and so then 17 fits in my five bit range. So, if you were wondering what the ranges were, I'll have a thing on screen for them. And it also covers, you know, the 1 2 3 and all that, the smaller [music] ones. And so, the two things I wanted to cover is you don't need to use
>
> `[23:18]` the entire space of the buffer. And also, yes, the [music] individual or the bit count actually has their own ranges as well. So, there we go.
>
> **[23:30] EncodingService (Compression with Zstandard)**
>
> `[23:30]` Okay. So another important thing I wanted to cover in this video [music] is encoding service. Now this is a service that allows us to encode, hash and compress our buffers. And for this video obviously we're going to focus on the compressing [music] functions in this service and uh those three are encoding service dots or is it all right compress buffer and then encoding service we have decompress buffer and also get decompressed [music] buffer size. Now these functions don't serialize data because our buffers already store that binary data. But what these [music] or the three functions do is they perform operations on those buffers. And [music] well that just goes for all functions in encoding service. But they all perform operations on already serialized data or binary data. Okay. So now let's get into more how
>
> `[24:32]` this actually works. So as I mentioned we have encoding service compress buffer. And so we send in our buffer. So send in my buffer and then we have a [music] compression algorithm. So enum compression algorithm and then we have Zstandard which is the only one Roblox actually has for us here. It is the only one in our compression algorithms that we can use currently. That might change. I'm not too sure. I'm not too up to date with it at the moment. But Zstandard is the only one Roblox has. And then we have a compression level. Now before I actually cover the compression level and the range of that, I first want to cover more about Zstandard. If you've never heard of it, basically this is a high performance compression algorithm and it's [music] also a lossless data compression algorithms. And so that means is that [music] none of the data is twisted or changed or lost or anything like that when you
>
> `[25:32]` use this compression algorithm. And also the compression level here [music] for Zstandard, the level is -7 to 22. [music] And so if you didn't send in a compression level here, then it would just default [music] to one, but you can go down to -7 and then 22. Now, the higher the compression level means it takes longer, but that also means the more compressed your buffer will be. And so if we were to go all the way down, so the lower the compression level, the faster it will be, but the compression won't be as [music] I guess enforced or as much on your buffer. And this algorithm actually works best and the goal of it is to [music] find repeating strings and patterns of characters. And so that is where Zstandard actually comes in the most is if you have repeating things and patterns of stuff like that. So to demonstrate that let's
>
> `[26:35]` make a buffer and we'll have a size of 100 bytes and then I am just going to make a for loop. [music] Okay. So here is our little setup. We have our original buffer of 100 bytes and we [music] write 99 unsigned a bit integers into our buffer. We get the original size of that buffer. We then compress it with a compression level of three. Get the size of that. Decompress it again and just get the original size. So if we were to run this, keep in mind that this is the most optimal use case with repeating values. We see that our original size again 100 bytes. The compressed size is 100 or I mean 17 bytes and then it says decompress size. Oh, that's where I messed up. Uh I
>
> `[27:35]` forgot to put decompress in there. So now then the decompress is back to the 100 bytes. And [music] so the other function I haven't used is encoding service uh is it get decompressed buffer size. And so you would send in your compressed buffer with the compression algorithm. And this would just give [music] you the amount of bytes the decompressed size would take. And so you would just check to see what the size would be without actually just decompressing the buffer and checking it like I did here. So those [music] are all of the compression methods in encoding service. And so also if we were to crank this up to 22 the max level then we shaved off we shaved off one bite to 16. And let's just go down to -7 and then it goes up to 23 bytes. So there we go. That is encoding service with the compression, compress buffer, decompress buffer, and how that all
>
> `[28:37]` works. So there we go.
>
> **[28:40] Sera by loleris (Serialization Module)**
>
> `[28:40]` Okay guys, so the last thing I'm going to cover in this video is a serialization module and that is SRA by Loleris. And so this is a low-level schematized serialization library [music] that we can use to easily compress our data into buffers to reduce our bandwidth. [music] And let's just get into how this actually works. So we have all of these we can use here. And you can take a look [music] at the amount of bytes it takes and everything we can use. So we can serialize C frames, vector, threes, colors, and we have all of the string, [music] integer, and float options there. Now let's just hop into a script get the module and let's just first define our schema. So we need to dis define our scheme or schema I'm [music] sorry and then that looks like a table and we set our actual [music] different things in our table to the correct type. So for
>
> `[29:42]` example, our health would be [music] a 16 bit integer and let's just add a position. This would be our vector 3. And then we can have a name here which will be uh let's just do string 8. So we have our schema and let's then say serialized error and we're going to say oh I did not mean to do that. Sierra serialize and then we send in our schema and then our table of information. So [music] health for example 150 position we can set that to vector 3 new [music] and set that to whatever we would like and we can check if there was an error trying to serialize this. uh if [music] it was not nil then error error message or our [music] error just like that. And so then we have our serialized data here. If all that went through, what you could then do is have your remote event
>
> `[30:44]` and fire to the server or wherever you're firing it to and send in your serialized data into there. And [music] then on the opposite end in a server script, what you would then do is get your deserialized data. So deserialized it's equal to SRA. DES serialized again same schema. And also then we would have our serialized buffer. And then we would then have all of our information back. And it would be all de we would have all of our information back and it would be all deserialized. Just like that. So that is the basic rundown of Sierra. Another cool thing Sierra has is a delta serialize and also delta d serialize. And that just allows us to basically just serialize what was changed. And how we can do that is if we just come down here we can say uh the delta buffer. And if there was [music] an error this can be equal to s.deelt
>
> `[31:45]` serialize send in our schema. And then let's say we only wanted to update our health. Well, let's update that to 175. Well, then if we were to send that over remote event, we could pick it up by saying something like delta decoded or something like that. We can set [music] that to the delta des serialize same schema. And then we [music] would have our delta buffer. And so then this would give us health equals 175 [music] back here to our delta decoded. Now let's say we wanted to merge our new change in with our old one. Well, that is pretty simple. We could just say or just have a loop here for key value in delta decoded and we can set let's see let's uh let's have a new variable for the state and that will be des serialized. So then state and then key is equal to our value. So then our
>
> `[32:49]` delta des serialize what we got from delta serialize the health equals 175 that will now be with everything else [music] that we had previously that was up here. So there we go. Very cool, very [music] powerful module. And there is Sierra.
>
> **[33:06] Outro**
>
> `[33:06]` And so yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and the subscribe button. I'll see you guys in the next video and peace.
