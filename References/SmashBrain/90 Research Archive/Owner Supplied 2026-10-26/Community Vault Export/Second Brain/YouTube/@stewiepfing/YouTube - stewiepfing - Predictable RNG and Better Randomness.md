> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Predictable RNG and Better Randomness"
tags: [source/youtube, lesson/video]
original_title: "Your Roblox RNG Is Probably Predictable.. | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=SyIpX2L-Hnk
date: 2026-05-24
duration: "14:57"
duration_seconds: 897
video_id: "SyIpX2L-Hnk"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains PRNGs versus CSPRNGs and seeds, why math.random can be predictable, and builds a hashed entropy-pool seed for Random.new"
---

# Predictable RNG and Better Randomness

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=SyIpX2L-Hnk) · 2026-05-24 · 14:57

![[stewiepfing-SyIpX2L-Hnk-01.jpg|320]]

## Summary

Randomness in code is deterministic: a PRNG follows a fixed sequence from its seed, so the same seed gives the same results. He explains cryptography basics, PRNGs, and cryptographically secure PRNGs (entropy collection, mixing, output), and notes that Roblox doesn't ship a CSPRNG in Luau. His practical route is to use separate `Random.new` objects instead of the global `math.random`, and to seed them from an entropy pool (`os.time`, `os.clock`, `tick`-style timings, `HttpService:GenerateGUID`) hashed down to one integer, all on the server for rewards.

## Key steps

1. Roll anything with value (pets, loot, crates) only on the server. The client just shows the result.
2. Create a dedicated generator per system: `local lootRng = Random.new(seed)`.
3. Build the seed from several changing sources (Unix time, `os.clock` fractions, a GUID) and mix them with a simple hash into one integer.
4. Use `rng:NextInteger(min, max)` and `rng:NextNumber()` for rolls and `rng:Shuffle(t)` for decks.
5. For truly security-sensitive work, use a vetted community crypto library rather than writing your own.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Random.new`
- `Random:NextInteger`
- `Random:NextNumber`
- `Random:Shuffle`
- `Random:Clone`
- `math.random / math.randomseed`
- `os.time / os.clock`
- `HttpService:GenerateGUID`
- `EncodingService:ComputeStringHash`

## Gotchas

- Never send the seed or the generator's state to clients, or they can predict future rolls.
- Re-seeding every roll with `os.time()` makes rolls in the same second identical. Seed once, then draw.
- `Random:Clone()` copies the state exactly. That's handy for replays and dangerous if you leak it.
- Paid random items have policy rules. Show odds where required (see the vault's Paid Random Items notes).

## Example (original Luau, not the creator's code)

```lua
-- ServerScriptService/LootRng (ModuleScript): server-only generator with a mixed seed
local HttpService = game:GetService("HttpService")

local function mixSeed(): number
	local s = `{os.time()}|{os.clock()}|{HttpService:GenerateGUID(false)}`
	local h = 5381 -- djb2-style hash kept inside 32 bits (no float overflow)
	for i = 1, #s do
		h = (h * 33 + string.byte(s, i)) % 4294967296
	end
	return h
end

local rng = Random.new(mixSeed())
local Loot = {}

function Loot.roll(table_: { { name: string, weight: number } }): string
	local total = 0
	for _, e in table_ do total += e.weight end
	local pick = rng:NextNumber(0, total)
	for _, e in table_ do
		pick -= e.weight
		if pick <= 0 then return e.name end
	end
	return table_[#table_].name
end

return Loot
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=0s) Intro
- [0:28](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=28s) Cryptography
- [1:20](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=80s) PRNGs (Pseudorandom Number Generator)
- [3:22](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=202s) CSPRNGs (Cryptographically Secure Pseudorandom Number Generator)
- [5:06](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=306s) Downsides of CSPRNGs
- [6:01](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=361s) A Different Route
- [7:12](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=432s) Hashing Entropy RNG Example
- [14:35](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=875s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:36](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=36s)**

![[stewiepfing-SyIpX2L-Hnk-01.jpg]]

**[1:28](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=88s)**

![[stewiepfing-SyIpX2L-Hnk-02.jpg]]

**[3:30](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=210s)**

![[stewiepfing-SyIpX2L-Hnk-03.jpg]]

**[6:09](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=369s)**

![[stewiepfing-SyIpX2L-Hnk-04.jpg]]

**[7:20](https://www.youtube.com/watch?v=SyIpX2L-Hnk&t=440s)**

![[stewiepfing-SyIpX2L-Hnk-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Sigmoids for Probability, Damage Dropoff and Loot]]
- [[YouTube - stewiepfing - The Entire math Library]]
- [[YouTube - stewiepfing - The bit32 Library and Bit Flags]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Security and Anti-Exploit
- Skill - Game Design

**In the vault:**

- Random
- Paid Random Items Rules
- Luau os and Time Functions

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` When most Roblox developers think about randomness, they will probably think about stuff like pet hatching, loot boxes, or just picking a random number between 1 and 100. But, what a lot of developers don't realize is that randomness in programming isn't actually random. If your game depends on it for rewards or progression, it can become a bigger problem than you think. So, in this video, I'm going to explain cryptography, pseudo randomness, cryptographically secure RNG, hashing, encryption, and how all of this connects back to Roblox Studio and game security.
>
> **[0:28] Cryptography**
>
> `[0:28]` So, at its core, cryptography is just the practice of protecting information by converting readable data into an unreadable format using mathematical algorithms. And almost everything online uses cryptography. Websites, passwords, banking, messaging apps, APIs, and authentication systems all depend on it. And the reason why it's so important is because cryptography is trying to solve some of these major problems like keeping information secret, verifying identity, and generating unpredictable values attackers can't reproduce or predict. And that last point is where this applies most to Roblox. So, that leads us into randomness isn't actually random. One of the biggest misconceptions newer developers have is thinking math.random creates true randomness, and well, it doesn't. Most
>
> **[1:20] PRNGs (Pseudorandom Number Generator)**
>
> `[1:20]` programming languages, including Lua, use something called a PRNG, which stands for pseudo random number generator. Pseudo random means the numbers appear random, but they're actually generated mathematically. So, under the hood, the generator starts from something called a seed, and from that seed, it follows a deterministic sequence. And deterministic means if you start with the same seed, then you will get the same outputs. So, for example, if we were to run this code multiple times with the same seed, we will keep getting the same exact numbers in the same exact order because I just send in a seed that doesn't change, and we don't want this because it's not true randomness, and we just get the same values over and over again. But, to be more clear, PRNGs aren't completely useless. Games still use them for a whole bunch of things, but the problem starts happening when developers use predictable randomness for security-sensitive systems. So, why does this actually matter in Roblox? Well, imagine your game has a super rare pet,
>
> `[2:22]` weapon, or item with an insanely low drop chance. A newer developer might end up writing something like this. And at first glance, it doesn't look that bad, but there are some bigger problems here, and the first issue is the seed itself. If you're using something predictable like tick, which is an older function, os.clock, timestamp, server uptime, or anything time-based, attackers can estimate when the seed [music] was created. And if they can estimate the seed, they may be able to brute-force nearby seed values until they reproduce the same random sequence your game is using. And if somebody can reproduce the sequence, then the randomness stops being random. And what can make this even worse is if your game only makes a few random calls between important events, then attackers can sometimes stay synchronized with the RNG state and predict future outcomes like rare drops and roll rewards. So, this is where CSPRNGs come in. CSPRNG
>
> **[3:22] CSPRNGs (Cryptographically Secure Pseudorandom Number Generator)**
>
> `[3:25]` stands for cryptographically secure pseudo-random number generator. These are deterministic algorithms designed to produce unpredictable sequences of numbers. And there are a few core steps of how a CSPRNG works. The first step is entropy collection, and entropy is how much true [clears throat] unpredictability your random seed has. So, since computers are deterministic, they need outside unpredictable events to help create secure randomness. [music] Modern systems collect entropy from stuff like mouse movement, keyboard timing, hardware noise, network delays, and more. And all of this gets mixed together into something called an entropy pool. [music] The more unpredictable the entropy is, the harder it becomes for attackers to predict the generator. The second step is seeding. Once enough entropy is collected, the system then creates a seed and once again, the seed was the starting internal state for the generator. And this is extremely important because as I mentioned, weak
>
> `[4:26]` seeds create weak randomness. And the third step is generation or the algorithm. So, after seeding, the actual algorithm start generating random-looking data. And so, basically, technically, it's still pseudo random internally, but the algorithm is designed to make it computationally infeasible. Different CSPRNGs use different cryptographic algorithms internally. So, for example, there are hash-based CSPRNGs like SHA-256 or SHA-512, block cipher-based CSPRNGs like AES, and stream cipher-based CSPRNGs like ChaCha20.
>
> **[5:06] Downsides of CSPRNGs**
>
> `[5:06]` So, using a CSPRNG sounds really nice. And for security-sensitive systems, it's usually way better than relying on basic pseudo randomness. But there are still a few important things to understand. First of all, Roblox doesn't provide built-in cryptography tools or a true cryptographically secure random generator directly through Lua itself. So, if you want a stronger cryptographic systems, you need to rely on community-made libraries. And for example, one popular one is Roblox cryptography by SoySauce. Another downside is performance. CSPRNGs are usually slower than normal PRNGs like Roblox's math.random because they use more complex algorithms that are designed for security instead of speed. And in Roblox, where games can already be CPU sensitive, you might want to think about using heavy cryptographic operations, and especially if you're using them often in your games.
>
> **[6:01] A Different Route**
>
> `[6:01]` So, we could dive into some community-made libraries for cryptography, but let's look at some other strategies we can use if we didn't want to use a heavy CSPRNG in our games. So, the first thing you should do is be using a random.new objects instead of math.random. >> [music] >> And the reason for this is because instead of everything sharing one global random generator, you can [music] create isolated RNG objects. So, for example, we can say local RNG is equal to random.new, [music] and then we have an isolated random object. And if we wanted to get a random number between the two integers, we can just say next integer and put in our range in there. But, this alone isn't enough. So, we need to do what I talked about earlier, and that is adding more entropy to our randomness. And again, that just means adding more unpredictable information that makes it harder for attackers to guess or reproduce [music] our outputs. So, we are going to add more entropy to
>
> `[7:02]` our system by taking multiple sources of raw entropy and then hashing it down, so then we can use it in random.new.
>
> **[7:12] Hashing Entropy RNG Example**
>
> `[7:12]` Now, there are a couple different ways you can add entropy to your RNG systems, but the way I'm doing it is by making an entropy pool, which is what I talked about earlier in the video. So, here I have four raw entropy sources that I'm then going to hash down into an integer that then can be used in random.new. So, first of all, I have os.time here, which is the current Unix timestamp in seconds. So, this changes every second, and we can use it for some entropy. We then have os.clock, which is just a precise timer for your CPU. And so, unlike os.time, this has tiny decimal changes, so this helps make it less predictable. And then we have a GUID here from HTTP service. And so, this gives us a unique identifier that is 128 bits long, so this does most of the carrying in this. And also,
>
> `[8:12]` I think it is unknown where Roblox gets this from and how it generates it, so that makes it less unpredictable. And then we have math.random here, which is just a random number between 0 and 1 by default and it's just another layer of unpredictability and stuff like that. So, we have these four sources, and then we combine them all into a string like so. So, we have a combined variable and we turn all them to strings and make sure all them are strings and just concatenate them all together like so. And so, how we are hashing this is we are using the FNB1A hash algorithm. And so, what this hash number here is is it's like an initial state of the hash for this certain algorithm. >> [music] >> And so then, we loop through every single character in the combined string one by one. And so, by the way, the little hashtag here by combined means the length of the entire string. And so,
>
> `[9:14]` what happens is we have string.byte here, which converts the current character into its ASCII number value. And so, if you don't really know what that means, it basically is like turning a certain letter into a number and that's the most basic way to explain it, but I'll probably have some more in-depth explanations on screen or you can search it up if you want. It is not that hard, but basically after we do that, we then have bit32.bxor. And so, this performs a bitwise XOR operation. And so, what that means is that it mixes the bits together in a way that helps it scramble the data. And so, that's just basically what this entire line is doing. And then, what we have down here is that we then set this hash number and we multiply it by this special prime number here. And what this number is is another constant, and it's used in FNV
>
> `[10:16]` hashing. And so, this just helps distribute the values more. And so, by sending this into bit32.band, and also having this hexadecimal value, which I'll just go over in just a second, this forces the value to stay inside the 32-bit integer range, which random.new takes. And so, without this, then the number would overflow and would be inaccurate, and we couldn't use it as a seed. And so, going back to this hexadecimal value here, this in decimal is the 32-bit integer limit for an unsigned integer. So, basically, for a 32-bit unsigned integer, the limit or the range is 0 to 4.29 billion. So, we could put 4.29 billion, etc., in here, or also we could
>
> `[11:16]` put in the hexadecimal value, and it is still working just like as you can see here. So, you could put in this number, or you could search up the 32-bit integer limit and put in the 4.29 billion in here. That will work as well. But, that's just a little heads up that we are using the hexadecimal value here. Okay, so now let's go ahead and use this function. So, what we can do is come down here and get our random.new object. So, now RNG is our new random.new object. And so, then what we're going to do is have a loop that's going to loop through 100 times. And what we're going to do is generate a random number between 1 and 1 million. So, that would be six zeros, so And so, then we are going to run this and then see what the values are and see how close they are and stuff like that. Let's just compare the values that this gives us. But guys, before I actually run it, I noticed a little issue here and I had
>
> `[12:17]` next number here, which then could give us decimal values. So, to prevent us from getting non-decimal values, I just changed this to next integer, so they'd be whole numbers. And so, it'd just be easier to look at overall. So, now that we changed that to next integer, we can then play the game, go to the output, and here are [music] our values. And so, it's kind of hard to look at right now. So, I'm going to go ahead and copy all these results and then uh just look up the actual unpredictability and just how far apart everything [music] is spaced and just look at everything like that. So, let me go ahead and look at that. And so, looking at the results from just these 100 numbers alone, according to the Wald-Wolfowitz test, it looks like that the data set scored a Z score of 0.0. And so, that indicates a good balance in
>
> `[13:19]` how numbers fluctuate above and below the median, and there isn't any creeping pattern or local trend. And so, by the way, that test is just determines and evaluates how high or low numbers cluster together over time. So, that is pretty cool. And so, looking at the high and low numbers, the numbers just from this set span from a minimum of 36,000 to a maximum of 983,000. And so, [music] there isn't any tight cluster or any truncation like that. So, that looks good. But, there was something more noticeable that was a little bit concerning is that there was [music] 42 numbers that were logged within a span of 2 milliseconds. And so, >> [music] >> hypothetically, a script could predict consecutive numbers within the same millisecond block. But, that is about the only thing that would be kind of concerning with this data set. And so, obviously, it's not perfect because we're just adding entropy. And it's not a true
>
> `[14:20]` cryptographically safe RNG. But, again, this is still very good results and overall >> [music] >> a lot better of a random object to use. And overall, [music] very cool thing to use in your games.
>
> **[14:35] Outro**
>
> `[14:36]` Yeah, guys, this was today's video. If you guys had learned something from this video, or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video. And peace.
