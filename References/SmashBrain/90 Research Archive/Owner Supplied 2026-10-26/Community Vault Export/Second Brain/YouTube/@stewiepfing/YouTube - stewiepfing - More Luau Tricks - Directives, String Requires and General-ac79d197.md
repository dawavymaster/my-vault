> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "More Luau Tricks - Directives, String Requires and Generalized Iteration"
tags: [source/youtube, lesson/video, reference]
original_title: "More Luau Tricks Most Roblox Devs Don’t Know | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=5k4MJW277qY
date: 2026-08-23
duration: "22:14"
duration_seconds: 1334
video_id: "5k4MJW277qY"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "covers script directives, string-based requires, generic type checking, interpolation, continue, numeric separators and generalized iteration with examples"
---

# More Luau Tricks - Directives, String Requires and Generalized Iteration

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=5k4MJW277qY) · 2026-08-23 · 22:14

![[stewiepfing-5k4MJW277qY-01.jpg|320]]

## Summary

A tour of Luau features people see in other scripts without knowing what they do. Comment directives at the top of a script (`--!strict`, `--!nonstrict`, `--!nocheck`, `--!native`, `--!optimize 2`) control type checking and compilation. String-based requires load modules by path (`require("@game/ReplicatedStorage/Module")` or relative `./`). He also covers the new `const` declaration, generics in type annotations, backtick string interpolation, `continue` in loops, numeric separators like `1_000_000`, and generalized iteration (`for k, v in t do`) that replaces `pairs` and `ipairs`.

## Key steps

1. Put directives on the very first lines: `--!strict` for full type checking and `--!native` to compile a hot module to native code.
2. Swap `require(game.ReplicatedStorage.Module)` for a string path to get shorter, autocomplete-friendly requires. Relative paths are resolved from the requiring script.
3. Use `const` (as presented in the video) for values that should never be reassigned, and `local` otherwise.
4. Write generic functions like `function first<T>(list: {T}): T?` so callers keep their concrete type.
5. Build strings with backticks: `` `{player.Name} has {coins} coins` ``.
6. Skip one loop iteration with `continue`, write big constants with `_` separators, and loop tables directly with `for i, v in t do`.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `--!strict / --!nonstrict / --!nocheck`
- `--!native / --!optimize`
- `require`
- `string interpolation (backtick strings)`
- `continue`
- `generalized iteration (for k, v in t do)`
- `generic type parameters <T>`

## Gotchas

- Directives must come before any code. A directive after the first statement is ignored.
- `--!native` helps CPU-heavy math, not code that mostly calls engine APIs. Profile before you sprinkle it everywhere.
- Generalized iteration walks arrays in order but dictionaries in no guaranteed order, the same as `pairs`.
- Check that the `const` keyword and string requires are available in your Studio build before relying on them in shared code, because they are newer Luau features.

## Example (original Luau, not the creator's code)

```lua
--!strict
local Players = game:GetService("Players")

local MAX_COINS = 1_000_000

local function richest<T>(list: { T }, score: (T) -> number): T?
	local best, bestScore = nil, -math.huge
	for _, item in list do              -- no pairs/ipairs needed
		local s = score(item)
		if s ~= s then continue end     -- skip NaN scores
		if s > bestScore then best, bestScore = item, s end
	end
	return best
end

local top = richest(Players:GetPlayers(), function(p)
	return math.min(p:GetAttribute("Coins") or 0, MAX_COINS)
end)
if top then print(`{top.Name} is the richest player`) end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=5k4MJW277qY&t=0s) Intro
- [0:17](https://www.youtube.com/watch?v=5k4MJW277qY&t=17s) Comment Directives (Script Directives)
- [1:51](https://www.youtube.com/watch?v=5k4MJW277qY&t=111s) String-Based Requires (Relative Requires)
- [4:53](https://www.youtube.com/watch?v=5k4MJW277qY&t=293s) const (IN LUAU!)
- [7:33](https://www.youtube.com/watch?v=5k4MJW277qY&t=453s) Generic Type Checking
- [11:38](https://www.youtube.com/watch?v=5k4MJW277qY&t=698s) String Interpolation
- [13:52](https://www.youtube.com/watch?v=5k4MJW277qY&t=832s) continue Keyword
- [16:26](https://www.youtube.com/watch?v=5k4MJW277qY&t=986s) Numeric Separators
- [18:05](https://www.youtube.com/watch?v=5k4MJW277qY&t=1085s) Generalized Iteration (No ipairs or pairs!)
- [21:59](https://www.youtube.com/watch?v=5k4MJW277qY&t=1319s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:25](https://www.youtube.com/watch?v=5k4MJW277qY&t=25s)**

![[stewiepfing-5k4MJW277qY-01.jpg]]

**[5:01](https://www.youtube.com/watch?v=5k4MJW277qY&t=301s)**

![[stewiepfing-5k4MJW277qY-02.jpg]]

**[11:46](https://www.youtube.com/watch?v=5k4MJW277qY&t=706s)**

![[stewiepfing-5k4MJW277qY-03.jpg]]

**[14:00](https://www.youtube.com/watch?v=5k4MJW277qY&t=840s)**

![[stewiepfing-5k4MJW277qY-04.jpg]]

**[18:13](https://www.youtube.com/watch?v=5k4MJW277qY&t=1093s)**

![[stewiepfing-5k4MJW277qY-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Luau Patterns and Tricks - Variadics, Early Returns and Short Circuits]]
- [[YouTube - stewiepfing - Every Metamethod Explained]]
- [[YouTube - stewiepfing - Code Smells to Avoid]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Performance

**In the vault:**

- Luau Strict Mode
- Luau Native Code Generation
- Luau require Patterns
- Luau Generics
- Luau String Interpolation
- Luau continue Keyword
- Luau Generalized Iteration

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` There are a bunch of Lua features that you've probably seen before but had no idea what they actually do. Things like native, requiring modules with strings, underscores inside numbers, and even loops without pairs. So, in this video, I'm going to show you all of these do and why you might actually want to use them.
>
> **[0:17] Comment Directives (Script Directives)**
>
> `[0:17]` And the first thing that you might have seen in scripts before is something like this with two dashes and then an exclamation point and then you have all of these options here. So, what these are script directives or you can also call them comment directives and basically what all these are is they're just special instructions that you can put at the top of your scripts [music] and they basically can control a few different things like the compiler optimization, they can control type checking strictness, and also linter rules. So, as you can see, we have all these options here. And [music] uh for example, strict, this enables the strict type checking for your script and you can just apply it like that and you [music] can apply multiple script directives. So, for example, we can apply the native code generation for our script that for across [music] the entire script. And another one that's uh a little bit different that you might uh be wondering about is the optimize. [music] So, optimize has three levels here. So, zero, one, and two. And at zero, it disables [music] the compiler
>
> `[1:18]` optimizations. One is the standard optimization level for Roblox Studio and two is what the optimization is for regular games outside of Roblox Studio like your play testing in a normal game. So, there's a few different things that come with all the optimized levels and also the linting, uh type checking, and all that, but it's pretty cool. If you guys want to dive into more of that, I will have a link in the description that explains more of these. So, there is script directives and a little bit on what they do.
>
> **[1:51] String-Based Requires (Relative Requires)**
>
> `[1:51]` Okay, so the next thing we're going to cover is string-based requires. So, as you can see here, I have this module script in my replicated storage and as an example, I'm just going to go ahead and get it with the string based require. So, let me get the module and bam, there we go. And as you can see, the way we require it is a little bit different. It is in a string and it looks like this. Now, as you can see here, we are saying at game, which points to the game, just like as you would say game.workspace or you know, game.whatever. We can point to the root of the entire project, the game, and then in that access the replicated storage and then our module script. So, this is similar to just getting the instances and obviously this would get more complex with [music] more folders and instances, but you can make your dependencies easier to read because the path to the module is right inside of the require and you don't have to build it from a bunch of instances. And this would also make it easier to port with the relative requires, which
>
> `[2:53]` I'll get into in a second. But, you can not only point to the game, you can also point to the instance itself with at self. So, >> [music] >> uh I have an animation in the local script and I can easily say self.animation, just like that. And uh part of another reason why I actually use this myself is it just looks cleaner in my opinion and I just like it better than the instance path. And so, that will now take us into the relative requires. And what that basically means is again, it's a string based require, but we can put a dot and then a slash and we can also put two dots and a slash. Now, the difference is the one dot and a slash is the current location. So, it's pointing to the local script, so I can say that and then the local script, like so. But, oh, I can also have the two dots and that will point to the one level up from the local script, which would be
>
> `[3:54]` starter player scripts or starter character scripts. Now, why would you want to do this as well? Well, it will help what say for example, you have a package or a group of modules that all belong to each other and let's say they're the they're uh, dependencies are based on where they're relative to each other and so you won't have to write out the path every time. And so let's just imagine for an example, we have a folder and this was a certain service like an inventory service and we had a whole bunch of different modules in here like one would be the server service. Uh, I'm just not going to type out inventory server service to save time. And imagine we had a shared service, client service, etc. We wouldn't have to write out the entire object path. We could just use the relative requires and that just makes our life a lot easier. And another way to make your scripts a little bit more cleaner. So there is a string-based requires and also the relative requires.
>
> **[4:53] const (IN LUAU!)**
>
> `[4:53]` All right, and so the next thing I will cover will actually be back to this line right here and it is a constant. So if you didn't know, constant is now a LuaU keyword and just like other programming languages, it is used to declare a local variable that cannot be reassigned after its initial creation when you define it. So it's basically identical to local, but it basically [music] it forces the variable to well, it forces the engines [music] immutability onto the variable. So as an example, let's say we have a health that will never [music] change or anything like that. Well, an error that you might have, let's say for example, you have a max health variable and that will be 100. And let's say we have another one called game name. I don't know, [music] this is just some random random ones. Let's just say Obby Tycoon. And it would throw an error if we were to say max health is equal to 150 because
>
> `[5:54]` we set it as a constant variable. And as you can see here, variable max health is constant and it may not be reassigned. So, it throws up a warning there. [music] And same thing if we were to just add on to it. This would still give us a warning because it is a constant variable and it should not be changed at all. And you can also use it with functions. So, we can also say constant function and let's just have a function named calculate. We can have a constant here. So, the calculate function cannot be reassigned anywhere else, either. And also another interesting thing about this is that it has a shallow immutability. So, for example, if I were to have a table, uh for example, player data, and this is a table and we set coins to 100. If we change the coins [music] inside of player data to 200, then there is no warning or error here because it is still allowed because the table itself
>
> `[6:55]` is mutable. [music] But, if we were to actually set player data to a different table, then it would throw up an error because we're assigning the whole table to something different. [music] Uh if you wanted to actually lock down the elements inside the table, well, what you would have to do is put it in table.freeze. So, table.freeze send your table and then you wouldn't be able to change that, either. So, there's constant uh allows you to define immutable variables, functions, and stuff like that. And [music] so, yeah, there we go. All right. So, the next thing I'm going to cover is generic type checking inside
>
> **[7:33] Generic Type Checking**
>
> `[7:35]` [music] of Roblox Studio. So, it's a piece of type checking in Roblox that looks a little more alien-like, and so that's why I'm going to break it down on what it actually is. And I've made a video covering this before, but I'm just going to go over it again cuz I thought it would be a good one to include here. So, what generics are is it allows you to create reusable [music] code that works with multiple data types, and it keeps the auto complete and type safety features. [music] And so, one way we can use it is uh for example, we have strict here. So, we're going to use a directive at the top, and so this enables the strict type checking for our script. And so, now we're going to define a generic function, and to do that, we can just say, well, I'mma use constant here, and we're going to have a function, and we're going to call it get first element. [music] And to actually make a generic function, >> [music] >> we put it in angle brackets, and then we put in a type. And so, the type here
>
> `[8:37]` will be just of type T. And then, we're going to have a list that is an array of elements of type T, and then it'll also it might return [music] something of type T as well. So, that might sound a little confusing, but stick with me here. And so, as the function name says, we are going to get the first element of the list that we send in. And to do that, we can just return the list [music] and get the first element. And so, now let's go ahead and let's just get a table of numbers. So, for example, [music] 10, 20, 30, and let's send that in uh to our function. We're going to get a number from get first element and send in numbers. [music] So, what this will give us is a number. If we were to print this, this would give us 10 because it is the first element inside of our numbers table. And going back up to the function, the type T would then be number because what we sent in is a number, the number
>
> `[9:39]` 10. So, type T is of type number. And so, everything that we send in that is in the list is all of the type number. And what we return [music] from the function here is uh well, if it does return anything, which is what the question mark means, it might not return something. And if it does, that will be of type T as well. [music] So, that means that we can send anything in to get first element, uh a string, a number, a boolean, anything like that. Type T will be whatever that data type is. Part of this is you can actually uh have multiple generic types. So, uh again, let's just have a local function here. Uh let's say print pair, and we're going to have type A and B. >> [music] >> And so, we're going to have a first that is type A and second, which is of type B. And we're going to [music] print first and second, just, you know, just to print the
>
> `[10:40]` uh whatever [music] we send in, and then we can say print pair. And in here, we can actually [music] say string and number, and then we can call [music] it, and we can say score. And then let's say 100. So, what is going on here is we're calling the function, sending in a score and 100, and we are just defining our uh types here. So, A would be type string, and B would be of type number. So, the double angle brackets here is basically just us explicitly locking down the types in advance, and so Luau is not inferring our generic [music] parameters automatically. So, we can do that with the double angled uh brackets, and we can do that like so there. There is a generic [music] type checking, and just a little rundown of what it is and how you can use it in your game. So, there we go.
>
> **[11:38] String Interpolation**
>
> `[11:39]` All right. And so, the next thing we're going to cover is string interpolation. Now, this one is pretty simple. Let's say for example, we had a message and I'm just going to make this up right now and we're going to say for example, [music] our message is going to be let's say we had a player variable. We're going to say player.name and let's concatenate it with has and then let's say a dollar amount and we're going to go here and say let's say we also had a cash variable and then and and then let's say wins and Oh, this shouldn't be a string. Wins and then wins. Now, what this would say if we had all the variables set up. Let's say for example, a story thing has this amount of cash with a dollar sign in front of it and however many wins and then in the string wins with an exclamation mark. So, this is one way to do it, but another way you can make this cleaner is with
>
> `[12:39]` string interpolation. So, what the revised message could look like message two, we can say and we can put this in backticks is we [music] can put our information into the square brackets and say player.name and then has and then we can have the dollar amount and then square brackets once again and we can say cash we can then say and square brackets with our wins and then wins. So, this in my opinion looks a lot better than this. So, all it is is we can put expressions directly in a string like this and we can break it up with other variables by using the curly brackets like so. And so, these are doing the same exact things. It's just this one looks more cleaner, in my opinion, and it's just easier to format, easier to read, and looks a lot better than having
>
> `[13:40]` the concatenation like this everywhere. So, that is string interpolation, [music] and it's very very cool and something you could use to clean up your scripts. So, there we go.
>
> **[13:52] continue Keyword**
>
> `[13:53]` All right. So, the next topic is now continue. So, you might have seen the continue [music] keyword used in scripts before and not know what it was meant to do and what it was for. Well, I'm going to break it down as simply for you guys. And [music] an easy way uh to think about it is it helps you stop your loops from having a whole bunch of indentation. So, as an example here, we're looping through, you know, just use your imagination here. Looping through all the players in the game. We are then checking if the player has a character, and if they do, then we're checking if the player's character has a humanoid root part, and then if they do, then we run some code in here. Well, [music] we can clean this up and make it look better by using continue. So, what continue allows us to do is [music] it allows us to skip the Well, we can immediately skip the rest of the current iteration and move on to the next one. And so, what that would look like is, for this example, I'm going to loop through, [music] again, made up every
>
> `[14:54]` player in a uh players table or in the game or something like that, and then we can get the character of the player through a variable. And then, after we get the uh And then, after we store the character, if it is actually nil, so the player doesn't have a character, what we can [music] then say is continue. And then, down here, we can do the same thing for the humanoid root part. If not character, find first child humanoid root part we can say continue. So, what is happening here is immediately we are getting a variable for the character. And if it doesn't have a character, then character will be nil, the variable will be nil. And so, we're checking if not character, which means if character is nil, and if it is, then we are saying continue, [music] which goes on to the next iteration, which means it moves on to the next player's [music] character. And let's say for example they do have a character, well let's then check if they have a humanoid root part. If they don't
>
> `[15:55]` have a humanoid root part, then we do the same thing and move on to the next iteration. So, there's not as much indentation, it looks more cleaner, but also it just allows us to move on to the next iteration and helps us keep the actual important [music] code from getting nested in a whole bunch of if statements. So, that is continue and what it does, and I hope this uh will [music] help you guys make cleaner scripts and cleaner loops with it. So, there we go.
>
> **[16:26] Numeric Separators**
>
> `[16:26]` Okay, guys. So, this next one is a really, really cool, and it is numeric separator. So, if I were to ask you guys how much money is this, and I were to tell you or ask [music] you to give me the number in a few seconds, would you guys be able to read this and know exactly what the number is in like half a second or so? Well, you probably couldn't because I can't cuz there are a lot of zeros stuck together, and it's hard to actually [music] decipher it. Now, we can't, as you all know, put spaces in between our uh numbers. So, what we actually can do is put underscores. So, for 100 million, we can format this better by putting underscores between our zeros, and [music] now we can actually understand this a lot better. So, we can instantly recognize this as 100 million. Same thing, if we were to say uh let's just go up to a billion. So, billion >> [music] >> and say
>
> `[17:26]` one with the three zeros following it, then we can easily see that is a billion. Go up to a trillion. Well, I guess a trillion I get you guys get the point. And as you can see, billion is really easy to understand. If we were to again get rid of the underscores, [music] then it looks like a hot mess and hard to understand. So, you can use the numeric separators [music] to help your scripts look cleaner and you can easily understand your bigger numbers. So, there [music] is numeric separators. Hope you guys can take that and use it in your scripts to make them better and more cleaner. But, there is the separators.
>
> **[18:05] Generalized Iteration (No ipairs or pairs!)**
>
> `[18:05]` Okay, guys. So, the last thing I'm going to cover in this video is a generalized iteration. So, did you guys know that to loop through a an array or dictionary, you actually don't have to use uh ipairs or pairs to loop through them. So, [music] for example, if you were to loop through something, you could say in players or whatever table just like so, which I had just used in a couple examples ago. And so, [music] you actually don't need to use ipairs and pairs. So, in modern Lua uh a for a table, [music] this is probably what you're going to use because it's the cleaner method because it automatically switches the behavior uh between ipairs and pairs automatically for you. [music] So, for example, if your table is a numbered list, then it's going to act as ipairs. And if it's a dictionary, then it's going to act as [music] pairs. So, if you don't know the difference between these, ipairs, this is well, it stands for index pairs and it only looks at the keys, the numeric [music] keys like 1 2
>
> `[19:07]` 3, etc. And it goes in that numerical order. [music] And so, then it will stop that it it will stop when it hits a missing number. So for example, in this table I have here, >> [music] >> uh I have one which is an apple, two which is a banana, and then as you can see three is missing. [music] So it will stop here as I put here, it'll print apple, banana if we were to loop through this with ipairs, but then it will stop because it doesn't have three. Now, pairs, this is just table pairs, and so that means is that it looks at the key and value in the table including the text keys and numbers. But pairs also doesn't go in a reliable order. So as you can see here, uh for the output, everything would it run and print in the mixed table, but it wouldn't be in the same order as you see here. As you can see, [music] I just put banana, apple, 100, grape, uh and and the order would vary for pairs, but if you just use the modern
>
> `[20:09]` Lua standard without ipairs or pairs, it will print all four of the items and it will handle the arrays and all of that correctly. All right, and so now I have these three four loops with ipairs, pairs, and without either of them set up so it will print the index and the value for the table. So if I were to open this up, we will see that in our local script here, it will print [music] one uh banana or apple, sorry, at one, banana at two, and then it doesn't go on because there isn't a three. And then we look down here, we have apple, banana, then grape, and then score and level looks fine. So pairs actually followed the order correctly here, and then we have the last one which is in the correct order as well. Now, I'm going to have a better example for pairs. [music] And so I think a better example uh would be when [music] your keys are strings or they are mixed type. So uh let's just say uh uh scores, and they're going to have names. So, let's say for example, Bob is
>
> `[21:10]` equal to 95. Uh, Alice is equal to 110. And let's say Charlie, let's say he has 85. Now, let's, uh, say for name, [music] score in pairs, scores. And now run this. Uh, let's just say print name, score. Now, let's go ahead and run this and look at the output. Then now we see, well, Charlie was the third one in here. Now he's at the first one getting ran. Then Alice [music] and then Bob. So, it ran in the reverse order. So, didn't follow the exact order as it was in the table. Makes sense cuz we're using pairs. But, uh, there we go. That is generalized iteration, difference between ipairs and pairs and all of that, uh, in Roblox Studio. So, there we go.
>
> **[21:59] Outro**
>
> `[21:59]` And so, yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
