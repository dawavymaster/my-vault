> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "The bit32 Library and Bit Flags"
tags: [source/youtube, lesson/video, reference]
original_title: "The Roblox Library Nobody Understands... | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=0PyovYmfxlY
date: 2026-06-21
duration: "18:48"
duration_seconds: 1128
video_id: "0PyovYmfxlY"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains bits and binary, then every bit32 function with truth tables, and finishes with a permissions bit-flag system"
---

# The bit32 Library and Bit Flags

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=0PyovYmfxlY) · 2026-06-21 · 18:48

![[stewiepfing-0PyovYmfxlY-01.jpg|320]]

## Summary

Computers only store on and off bits. He explains binary place values, then the `bit32` library, which converts inputs to unsigned 32-bit integers (decimals rounded, values wrapped) before operating. He covers `band`, `bor`, `bxor` and `bnot`, the shifts (`lshift`, `rshift`, `arshift`), the rotates (`lrotate`, `rrotate`), `btest`, `extract` and `replace`, `countlz` and `countrz`, and `byteswap`. The final example packs several booleans (can jump = 1, can fly = 2, can swim = 4) into one permissions number.

## Key steps

1. Give each flag a power of two: 1, 2, 4, 8 and so on (or `bit32.lshift(1, n)`).
2. Combine flags with `bit32.bor(a, b)`. Test one with `bit32.btest(perms, FLAG)`.
3. Remove a flag with `bit32.band(perms, bit32.bnot(FLAG))`. Toggle one with `bit32.bxor`.
4. Pack small numbers into fields with `bit32.replace(n, value, field, width)` and read them with `bit32.extract(n, field, width)`.
5. Store or send the single number instead of a table of booleans.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `bit32.band`
- `bit32.bor`
- `bit32.bxor`
- `bit32.bnot`
- `bit32.btest`
- `bit32.lshift`
- `bit32.rshift`
- `bit32.arshift`
- `bit32.lrotate`
- `bit32.rrotate`
- `bit32.extract`
- `bit32.replace`
- `bit32.countlz`
- `bit32.countrz`
- `bit32.byteswap`

## Gotchas

- Everything is unsigned 32-bit, so negative numbers come back as large positives and anything over 2^32 wraps.
- `bit32.bnot(0)` is 4294967295, not -1.
- Field widths in `extract` and `replace` must stay within bits 0 to 31.
- For more than 32 flags or bulk binary data, use `buffer.writebits` and `buffer.readbits` instead.

## Example (original Luau, not the creator's code)

```lua
-- Permission flags packed into one number
local Perm = {
	Jump = bit32.lshift(1, 0), -- 1
	Fly  = bit32.lshift(1, 1), -- 2
	Swim = bit32.lshift(1, 2), -- 4
	Admin = bit32.lshift(1, 3), -- 8
}

local function grant(perms: number, flag: number) return bit32.bor(perms, flag) end
local function revoke(perms: number, flag: number) return bit32.band(perms, bit32.bnot(flag)) end
local function has(perms: number, flag: number) return bit32.btest(perms, flag) end

local p = 0
p = grant(p, Perm.Jump)
p = grant(p, Perm.Swim)
print(has(p, Perm.Swim), has(p, Perm.Fly)) --> true false
p = revoke(p, Perm.Swim)

-- Pack a 4-bit level (0-15) into bits 8-11 of the same number
p = bit32.replace(p, 12, 8, 4)
print(bit32.extract(p, 8, 4)) --> 12
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=0PyovYmfxlY&t=0s) Intro
- [0:37](https://www.youtube.com/watch?v=0PyovYmfxlY&t=37s) Bits, Transistors, & Binary
- [3:32](https://www.youtube.com/watch?v=0PyovYmfxlY&t=212s) bit32 Library
- [16:29](https://www.youtube.com/watch?v=0PyovYmfxlY&t=989s) Code Example
- [18:32](https://www.youtube.com/watch?v=0PyovYmfxlY&t=1112s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:45](https://www.youtube.com/watch?v=0PyovYmfxlY&t=45s)**

![[stewiepfing-0PyovYmfxlY-01.jpg]]

**[3:40](https://www.youtube.com/watch?v=0PyovYmfxlY&t=220s)**

![[stewiepfing-0PyovYmfxlY-02.jpg]]

**[16:37](https://www.youtube.com/watch?v=0PyovYmfxlY&t=997s)**

![[stewiepfing-0PyovYmfxlY-03.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Buffers and Serialization for Networking]]
- [[YouTube - stewiepfing - Why string.len Lies - UTF-8 and the utf8 Library]]
- [[YouTube - stewiepfing - Predictable RNG and Better Randomness]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Performance

**In the vault:**

- Luau bit32 Library
- buffer bits
- Luau Numbers and Integer Precision

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In Roblox Studio, we have things like tables, vectors, C frames, strings, and a lot more. But, your computer doesn't actually understand any of those things. Computers only understand on and off using tiny electrical switches flipping between the two states billions of times every second. [music] And somehow from nothing but those switches, we've ended up with doom scrolling, Stewie Thing YouTube videos, and Roblox condo games. So, today we're going to dive into binary and Roblox's bit 32 library that lets us work directly with those switches.
>
> **[0:37] Bits, Transistors, & Binary**
>
> `[0:37]` But, to understand bit 32, we first need to understand what a bit actually is. So, a bit is the smallest piece of information a computer can [music] store. It can only be one of two values, zero or one, or you can also think of it like on or off or true [music] or false. A bit is basically the building block of everything a computer does because at the hardware level, everything inside your computer is made of tiny electrical switches called transistors. [music] And each one of those switches can either be on or off. But, one switch by itself doesn't really do much. But, [music] when you start combining billions of the switches, then you can start representing images, games, and everything your computer does every single day. And the way we organize those on and off switches into actual data is called a binary. Binary is the way of writing information using only zero and one. So, instead of counting like we normally [music] do with the digits zero through nine, binary only uses zero and one, and everything else
>
> `[1:39]` is built from those [music] two values. And just like our normal number system has place values like one, 10, and 100, binary has place values, too. But, instead of powers of 10, it uses powers of two. So, take the number 13 for example. This is what we normally see in decimal, which is our standard [music] number system. But, if we want to see how 13 looks in binary, we can break it down using a chart of powers of two. So, we'll use an 8-bit chart here, and it's called 8-bit because there are eight columns, and each column represents a bit. >> [music] >> And so, 8-bit numbers can only hold a limited range of values compared to 32-bit and 64-bit numbers, but we'll get into that in a little bit later. Now, looking at the chart, we can ignore the values greater than 13. So, we will focus on the right side. So, we will take a look at 8, 4, 2, and 1. Now, we will ask which of these do we need to add together to make 13? Well, we will
>
> `[2:41]` take eight because eight fits into 13, and then four gets us closer to 13 [music] cuz 8 + 4 is 12, and then we're going to skip two because then that will give us 14. [music] And so, then we land on one, which gives us 13 because 8 + 4 + 1 = 13. And so, that means that the columns we did use are on, and the ones we didn't use are off. And so, looking at the columns that were on compared to the ones that were off, we see that 13 in binary then becomes 1101. And now that we can see numbers as patterns of on or off switches, we can then start controlling these patterns [music] ourselves. So, let's go ahead and hop into Roblox Studio and look at the library that actually allows us to do that.
>
> **[3:32] bit32 Library**
>
> `[3:32]` Bit32 lets us work directly with the binary inside numbers, but one important thing to understand is that, like in the name, Bit32 works with 32-bit numbers. And so, before any of the functions happen in Bit32, it converts the number into a 32-bit unsigned integer. So, that means that decimals get rounded to whole numbers and values are forced into the 32-bit unsigned range. And so then all the bit operations that you do on that number will happen on that 32-bit version of that number. So now, let's get into the bit32 library and let's start off with bit32.band or bitwise and. And so, to actually visualize this better, I have a system Claude made for me that has every function and this will just basically help me explain it. But pretty much what is happening when we use bit32, we're going to send in numbers like we see them. So, for example, [music] 15, 5,
>
> `[4:32]` etc. And we can send in however many numbers we want and it will give us the bitwise and of all the numbers. So, that means when we look at every individual bit column for every number, the result bit is one if the other bits also equal one. So, that's what it means in the name. And all of them, for example, 15 and 5, they both have to have a number one in that bit column for the result bit to then be one. So, my Claude system only works with two numbers, but as I mentioned previously, you can send in however many numbers you want and it will give you the result of that. So, let's just go ahead and test out two numbers. Let's go ahead and put in 170 and [music] 220. So, it will convert these into binary, line them up, and just see what the result of this is the operation. So, we're going to go ahead and print this [music] and we are going to run, look at our
>
> `[5:32]` output, and there we have 136. And if I take a look at my Claude number and convert that to decimal, then we get 136 in decimal. So, that works just fine. So, let's go ahead and do one more example. Let's just throw in 34 and 211 and run this. Then we get two, and if I take a look at my Claude example, then I can see it's two because there is only a one in that one bit representing two. So, there we go. There is a bitwise and. Okay, so the next function is a bit32.b or bore, but this actually stands for bitwise or. So, the result bit from this becomes one if either bit in the column is one. So, let's go ahead and send in, for example, 87 and 143. And if we were to print this, whoops, print Oh, what is
>
> `[6:35]` happening? Print, [music] send that in. Look at the output. Then we get a number of 223, and if we look back at Claude and look at that, then we will see that we get the number 223 [music] there as well. So, very, very cool. This next one is pretty similar with bit32.exclusive or. >> [music] >> So, bitwise.exclusive or. This makes it so that a bit becomes one only when the bits are different. And so, once again, if I were just to send in something like 219 or >> [music] >> and 118, then if we were to run this, then we would get the result of 173, >> [music] >> and we can see that everything works fine because the result bits are different, and so that's how we get the result [music] bits in their right places. So, that is bitwise exclusive or. Okay, so this next one is a little more unique, and it is a bit32.bitwise
>
> `[7:37]` not. And so, what this means is it flips [music] every bit. So, if every bit was zero, then it would become one. So, [music] if we were to just send in zero here and print this, that means that every number will become one, which means that every just if you were to visualize every column in a 32-bit number, it would all be one. So, that means that we would get the maximum number in a 32-bit range. So, if [music] you were to print that, then as you can see, we do get that max number of 4.2 or 4.29 billion. So, very, very cool. Whatever numbers you send in here, it will just give the opposite >> [music] >> of that number. And this one, as you can see in here, let me pull it up again, uh bit.not, you can just send in one number because it will just, as it says here, negate the number. And so, next up we have bit32.btest,
>
> `[8:38]` and so this returns a boolean, and that boolean is determined on a bitwise and operation on the numbers we send in, and so [music] it checks if the result is not zero. So, it will return us true if the result [music] is not zero and false if the result is zero. So, basically, it just does a bitwise and operation like I talked about just a little bit ago, and then it returns a boolean determining whether or not the result is zero. And so, if we were to just throw in some random numbers here just to see if it returns zero, so maybe like, uh let's just throw in some random numbers like this and maybe 128. Let's go ahead and run this, look at the output, and as we can see, it is false. So, that means that the bitwise and of all these numbers is then zero. So, just another cool function [music] to test if the result was zero or it wasn't. And so, the next pretty basic function is bit32.lshift
>
> `[9:40]` whoops left shift. And so what this does is it shifts the bits of a number two the left by a certain displacement that we send in. So for example, if we were to send in five and then a displacement of two, well the binary number of five is 0101. I believe I got that right. 0101. And so then when we shift it by two, that means we then put two more zeros behind that, which then gets us a number of I believe 20 if we were to actually print this out. So print that out, run it. Then we get the number 20 here. So that is how you can shift that left. And so also if we wanted to go the other way, there is rshift, which is right shift. So it will move the other direction. So if we were to run this again, this would give us one because then if we actually take a look at the numbers, the binary five is just uh is
>
> `[10:40]` 101 at the end there, which I believe I was wrong before what I said. But then the two right most bits, the 01 at the end, that is pushed off and that is discarded. So then the uh zeros fill in those slots. So then that just leaves us with one at the end. So we have left shift and right shift and we can move the bits around by a certain [music] displacement. So there we go. And so then similar to a bit32.rshift, we have bit32.arithmetic right shift. And so this is similar to right shift, but it moves all the bits to the right just like the previous one. But instead of filling the empty spaces with zeros, it copies the left most bit. And so originally this was for signed integers, so negative numbers could stay negative when shifted, but it really doesn't matter because in bit32 everything's going to be positive. And so, if we had the number 2 billion here, whoops, 2 billion, and we were to then shift it by one,
>
> `[11:40]` well, then the regular right shift moves everything right and would fill the left side with zero, which would give us a different number. Or, sorry, this would be right shift. This would give us a different number than if we were to [music] use bit 32.arithmeticRightShift and send in the same number with one, and it gives us a different number because right shift moves everything right and fills the left side with zero, while arithmetic right shift shifts everything right, but fills the left side with whatever the leftmost bit was before, which was one. So, if we were to print these, we'd get two different numbers, but that is pretty much the difference between those two. Okay, so now let's take a look at bit 32.leftRotate and then bit 32.rightRotate. So, these are similar to the bit shifts, except that they don't throw away any bits. So, any bits that fall off one side are then wrapped around to the other side. So, the shift function
>
> `[12:41]` actually just threw the other bits away, but these are wrapped them around to the other side. So, for example, for right rotate, if we had bit 32.rightRotate and we sent in a number of one and then a displacement of, let's say, two and printed this, this would give us this number because then it would wrap the other number around the other end. But, if we were to print this with bit 32.rightShift, same thing, and look at the first number, then it would give us zero because the other bits were tossed away and not wrapped around. And so, now we have the bit 32.extract. So, what this allows us to do is get specific bits from a number that we send in. So, for example, we could send in the number 10 and then this next number is the starting bit where [music] we want to start at. So, let's say we wanted to start at bit number two in >> [music] >> the number 10 and let's say we wanted to
>
> `[13:41]` get three bits from that. Well, then let's go ahead and print this and see what we get. So, then we get the number two, [clears throat] which makes sense because we start at the second bit in the binary number of 10 and then we get three bits from that, which would then be the number two. So, that is how you can extract or get certain [music] bits out of a number. So, there we go. And so, the opposite of bit 32.extract is then bit 32.replace, which is how we can write some bits to [music] a number. So, this number here is the original number. The next one is the bits we want to insert. The field is where to start inserting and the width is how many bits to replace. And so, let's say we had the number 10 in here and we wanted to insert the bits of the number seven in here, then we're going to put seven. And so, let's say we wanted to replace three bits at bit number two. So, let's say at bit number
>
> `[14:43]` two, we want to replace three bits. Well, if we were to actually look at this, seven in binary is 111. And so, starting at bit two to replace those three bits, then we would get a number of 30. So, if we were to print this, we should get the number 30 after looking at the number. And so, there we go. >> [music] >> This is how we can replace bits in a number just like that using bit 32.replace. Okay, so now we only have two functions left before we get into some code examples and so, one of them is bit 32.count leading zeros. So, this gives us the amount of zeros starting from the left side until we hit a number one. So, for example, if you were to send in the number eight, remind you that uh everything in here is treated as an unsigned 32-bit integer. So, there will be 32 bits, and so it would look something like this with all the zeros at the front. >> [music] >> And so, if you were to print this, then we can see that there are 28
>
> `[15:44]` leading zeros up until the actual 28 [music] uh or until the number eight actually shows up with the one in the correct place there. So, that is how we can count the leading zeros. And then, similar to this, we have count trailing uh zeros. So, this counts the zeros from the right side. So, if [music] you were to test this again, this should give us a number three. Yes, so it gives us a number three because after the one, there are then three zeros after that. So, there we go. There is all the bit 32 functions and what they do. Now, let's go ahead and get into some use cases for some of these.
>
> **[16:29] Code Example**
>
> `[16:29]` Okay, so let's say we wanted to store multiple booleans in one number for a sort of flag system. So, for example, let's say you had some booleans like can jump, and you had can fly, and you had can swim. Well, let's simplify this a little bit, and let's say local can jump is equal to one, can fly is equal to two, and then let's keep going up by the base two system. So, can swim, that will be four. And then, we're going to have a permissions like so, and this will be zero for right now. And so, then what we can do is set permissions equal to bit 32.bitwise Uh let's do bitwise or. Yep, just like that. And then, we're going to send in our permissions and then can jump. And so what this will do is it will enable jump because jump is one and permissions is zero and we can do the same thing here for let's say swim, I guess, can swim.
>
> `[17:32]` Then that will enable swim. >> [music] >> And then we can check if something is enabled by saying bit32.test. So this will check, let's say for example, if a player can fly then we can send in can fly. And then we can say then print can So this is how we can have some different types of flags using a bit32 so we can simpli- simplify everything into some numbers with the permissions so that makes it really easy. And so right now this only makes it so we can enable it. We can actually make it so we can disable it. So if we want to do that we can say permissions equal to bit32 Yeah, it just has it right here. bit32.bitwise.and [music] and then we have bitwise32.bitwise.not and send in can fly. So then that makes it so can fly is no longer enabled and so there we go. There is a very basic flag system that you could potentially use with bit32.
>
> **[18:32] Outro**
>
> `[18:32]` And so yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
