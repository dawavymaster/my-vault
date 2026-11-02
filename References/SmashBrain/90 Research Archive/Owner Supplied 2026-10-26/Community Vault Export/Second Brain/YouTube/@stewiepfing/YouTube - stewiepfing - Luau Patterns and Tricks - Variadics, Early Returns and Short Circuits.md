> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Luau Patterns and Tricks - Variadics, Early Returns and Short Circuits"
tags: [source/youtube, lesson/video]
original_title: "Luau Patterns & Tricks Most Roblox Devs Don't Know | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=JG1fkhCKAB4
date: 2026-03-15
duration: "18:29"
duration_seconds: 1109
video_id: "JG1fkhCKAB4"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "nine concrete Luau patterns with code: variadics and select, underscore naming, early returns, assert, dot versus colon, short-circuit defaults, IIFEs and floor division"
---

# Luau Patterns and Tricks - Variadics, Early Returns and Short Circuits

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=JG1fkhCKAB4) · 2026-03-15 · 18:29

![[stewiepfing-JG1fkhCKAB4-01.jpg|320]]

## Summary

Language patterns that clean up code. Variadic functions (`...`) take any number of arguments, and `select('#', ...)` and `select(n, ...)` count or index them. A leading underscore marks a variable as private or unused by convention. Early returns flatten nested `if` checks (player, then character, then humanoid). `assert(cond, msg)` errors loudly when an assumption fails. Dot versus colon syntax decides whether `self` is passed. Short-circuit `a and b or c` and `x or default` give compact defaults. An immediately invoked function expression creates a one-off scope, and `//` is floor division.

## Key steps

1. Use `...` with `select('#', ...)` to count arguments, including trailing nils, and `{...}` or `table.pack(...)` to collect them.
2. Guard at the top of a function: `if not character then return end`, then write the happy path unindented.
3. Use `assert(typeof(x) == "number", "x must be a number")` for programmer errors, not for player input.
4. Define methods with `function Class:method()` and call them with `obj:method()`. Mixing a dot definition with a colon call shifts every argument.
5. Use `local speed = config.Speed or 16` for defaults. Be careful when `false` is a valid value.
6. Use `//` for grid cells and pagination: `cell = pos // size`.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `select`
- `table.pack / table.unpack`
- `assert`
- `error`
- `setmetatable (OOP)`
- `// (floor division)`

## Gotchas

- `a and b or c` returns c when b is false or nil. Use an if-expression (`if a then b else c`) when b can be falsy.
- `assert` with an expensive message string builds the string every call. Keep messages constant on hot paths.
- `#{...}` miscounts when there are nils. `select('#', ...)` doesn't.
- `//` on negatives rounds toward minus infinity, so -7 // 2 is -4.

## Example (original Luau, not the creator's code)

```lua
-- Damage helper using early returns, assert, variadics and if-expressions
local Damage = {}

function Damage.apply(player: Player?, amount: number, ...: string)
	assert(typeof(amount) == "number", "amount must be a number")
	if not player then return end
	local character = player.Character
	if not character then return end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.Health <= 0 then return end

	local tagCount = select("#", ...)
	local multiplier = if tagCount > 0 and select(1, ...) == "crit" then 2 else 1
	humanoid:TakeDamage(amount * multiplier)
end

local cellX, cellZ = 37 // 8, -9 // 8 --> 4, -2 (floor division)
return Damage
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=0s) Intro
- [0:21](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=21s) Variadics & Variadic Functions
- [1:23](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=83s) select()
- [2:40](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=160s) Leading Underscore Variables (_variable)
- [5:05](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=305s) Early Returning
- [7:54](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=474s) assert()
- [9:00](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=540s) Dot vs Colon Syntax (OOP)
- [11:17](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=677s) Short Circuit Evaluation
- [14:12](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=852s) Immediately Invoked Function Expression
- [16:10](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=970s) Floor Division
- [18:15](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=1095s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:29](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=29s)**

![[stewiepfing-JG1fkhCKAB4-01.jpg]]

**[2:48](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=168s)**

![[stewiepfing-JG1fkhCKAB4-02.jpg]]

**[8:02](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=482s)**

![[stewiepfing-JG1fkhCKAB4-03.jpg]]

**[11:25](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=685s)**

![[stewiepfing-JG1fkhCKAB4-04.jpg]]

**[16:18](https://www.youtube.com/watch?v=JG1fkhCKAB4&t=978s)**

![[stewiepfing-JG1fkhCKAB4-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - More Luau Tricks - Directives, String Requires and Generalized Iteration]]
- [[YouTube - stewiepfing - Every Metamethod Explained]]
- [[YouTube - stewiepfing - Code Smells to Avoid]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Bug Fixing and Debugging

**In the vault:**

- Luau Varargs
- Luau Functions
- Luau OOP Classes
- Luau Error Handling
- Luau If-Expressions
- Luau nil and Truthiness

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're going over several coding patterns and language features in Lua that many Roblox developers don't even realize exist or may have simply forgotten about. These include things like variadic functions, short-circuit evaluation, self-calling functions, floor division, and several other techniques that can make your code cleaner, more efficient, and sometimes much easier to write. And if you're a
>
> **[0:21] Variadics & Variadic Functions**
>
> `[0:22]` beginner programmer in Roblox Studio, and if you've ever seen these three dots before and wondered what they actually do, then you're in the right place. These three dots are known as a variadics. And so, when you're using variadics in a function, then this is called a variadic function. And so, what that means is that a variadic function can take any number of arguments. So, these three dots represent all arguments passed to the function. So, for example, if we were to call the function, send in 1 2 3 4 and 5, then these three dots would represent everything sent into the function. And we [music] can directly treat the three dots as a table. So, if we were to actually get this and set it as a table, then we would say local args is equal to the three dots inside the table. And then, if we wanted to any more with that, then we can loop through it and print everything in there, which is pretty cool. But now, let's say we wanted to get a certain index inside of our arguments. So, the function that allows us to do
>
> `[1:22]` that is called select. So, how we can
>
> **[1:23] select()**
>
> `[1:25]` use this is I'm going to return select back to wherever we call the function. And in here, we can put in an index number and then everything else it will find. So, let's say we sent in the index of this hashtag right here and then our three dots. If we were to print this and run the game, then we get five. So, by calling the select function and sending in a hashtag with our three dots, then that gives us the amount of arguments that we sent in. Now, let's say we wanted to get a certain value at a certain index. Well, then what we would do is [music] turn this into a variable, and let's say we wanted the second one from this. So, we would set that equal to this, and instead of having a string here, we would have a number of two. So, then this would return us the second index, which is number two. So, were to play
>
> `[2:26]` test this again. Oh, sorry about that, guys. I forgot to return second, so that is a bad mistake there. A mistake I shouldn't have made. So, all we have to do is just return that back to the function. So, then [music] there we get the number two.
>
> **[2:40] Leading Underscore Variables (_variable)**
>
> `[2:41]` Now, the next thing you guys have might have seen and wondered about is underscores in front of variable names. So, as we can see in this module, I have a configuration table that has an underscore in front of it. >> [music] >> And so, what this means is a leading underscore means that the variable is internal to a module or a script, [music] and it shouldn't be accessed from outside. So, in this example here in this module, I have a configuration [music] table with max players and speed. And so, if another programmer were to look at this script or code and see this underscore, then that can help them understand that this is only for this script, and it's not being shared. And this is especially useful for modules because you can share information between multiple scripts. >> [music] >> And as you can see here, when we get the speed, then we get the speed from the configuration table. >> [music] >> And so, the main difference here is that we are calling a function to get the speed, and we're not actually directly accessing [music] speed from the
>
> `[3:41]` configuration table. And also, you might see underscores in unused variable placeholders. So, for example, let's say we were looping through every player in our game. So, game.players get players do and [music] this returns us every player in our game and we were to print the player's name in the loop. So, this would print every player in our game. And so, in this example, as you can see, we are aren't using the index part of this loop. So, the index and then the value. We are using the value because we are printing the player's name, but we aren't using the index. So, if we are not using the index, then you would commonly see this being treated as an underscore, which it is being unused. And something that you might also see, but is a lot less common, is having the underscore in front of variables to avoid conflicts with naming convention. So, for example, if I had a local script
>
> `[4:42]` and I was to get the local player. So, game.players.localplayer Some developers could put an underscore here just to avoid conflicts with other names, but this is a lot less common and if you just clearly name your stuff right, then this wouldn't be a problem. But, those are different use cases of where you would see the underscore.
>
> **[5:05] Early Returning**
>
> `[5:06]` Okay, so another trick developers might use in their code is by using early return. So, here I have a function that damages the player. So, it takes in the player object, it checks if the player exists, if the player's character exists, if the player's character has a humanoid, and if all of that checks out, then we take damage from the humanoid. And as you can see, this is quite a few if statements and there is nesting and can make it harder to read if you have a lot more lines of code and you're actually making a game. So, an alternative that some developers might use is by using early returns, like I said. So, let me just change this. So, this will be the second one, this will be the main one. And [music] so, to change this, we can say if not player, then return end. And if not player.character, then return end. And if not player.character:FindFirstChild("Humanoid"), then return end. And we can basically just say if not whatever, then return
>
> `[6:08]` end. And what this means is if the player object does not exist, then we return. And what that means is that it just stops the script. So, when you return, then the code below it does not run at all because it returns some information back to where you called the function. So, >> [music] >> if we were to say damage player, and we were to send in a player's name, for example, this would be an actual player object, but this is just an example. If I were to have my own player object sent in here, it would check if the player object exists, and if it doesn't, then it returns something back to the function, which is nothing because we aren't returning anything [music] back to the function. So, that means that it just stops the script and doesn't allow it to run anything below it. Same thing for if not player.character, if that doesn't exist, then it returns. >> [music] >> And we actually aren't returning anything back to where we called the function, it just stops it and doesn't allow it to run any code below [music] that. And so, to help understand this better,
>
> `[7:09]` let's say I had a function called print, and it will print whatever I send into it, so X. And if I were to just print X, and if I were to send nothing into this, then what is the point of even sending anything in and calling the function? We need to make sure that there's actually something there to print to [music] the output. So, to fix this, we can say if not X, then we can return. [music] And so, if there is not a value for X to print to the output, then it's going to stop the script and not run anything [music] below it. So, if we were to test this out, open up our output, then as you can see, nothing prints because we did not send anything into the function.
>
> **[7:54] assert()**
>
> `[7:55]` And another way you can check if something exists is by using assert. So, assert just checks if something is true, and if it's [music] false, then it will throw an error and we can send in the error message ourself. So, [music] we could use returns early returns, but we can also use assert. So, with the player we send in here, if there actually isn't a player object and it doesn't exist, then we're going to send in player, and if the player does not exist, then we can say player is nil, player does not exist, stuff like that. So, player does not exist, [music] and it would throw an error into the output. And so, if I were to say have the character and make sure the character exists, make sure the humanoid exists, then we would take damage away from the humanoid. And now, this would error because obviously I don't have a player object sent in. So, this would obviously error at the first line because the player does not exist. And I can check that by running the game,
>
> `[8:56]` check the output. There we go, player does not exist.
>
> **[9:00] Dot vs Colon Syntax (OOP)**
>
> `[9:00]` Now, another thing you guys may have not have known for newer programmers or may have just forgot about is the difference between the colon syntax and dot syntax in object-oriented programming. So, here I have a dot module where we make a new class and we also have a name. >> [music] >> And then we have a method, as you would call it, or another function called greet. And so, the difference between the dot syntax and the colon syntax is that in the dot syntax, you have to pass the object manually. So, that means that when we call greet, we have to supply it with the object which is what self is here. So, if I were to get the dot module and I were to get a new I I I let's say player and call dot module dot new, we're going to send in our name which will be Stewie. >> [music] >> And let's say we want to greet, then we
>
> `[10:01]` would say player dot greet but we would actually have to send in our Oh, wait. This is incorrect. I have to say dot module dot greet and then I would have to send in our player and then the greeting message. So, there we go. We have a new player and then in the dot module dot greet, we have to send in our player object and then our message. >> [music] >> Now, let's compare this with the colon syntax. So, let me duplicate this and call it uh colon module open it up and we are going to change this to [music] a colon with greet. And so, then we do not need self here. And there we go. So, then back in this script, I'm going to call the colon module and then get a player object. So, player is equal to colon module dot new and a name. And then we can say player and then call greet and then send in our message. So, we don't have to send in the actual
>
> `[11:03]` object with the colon. [music] We can just add it on to our actual object and then say our message which what we have here is hello world. So, that is the difference between the dot syntax and the colon syntax.
>
> **[11:17] Short Circuit Evaluation**
>
> `[11:18]` Now, another thing you might have wondered what it's doing or might actually improve [music] the cleanliness of your code if you aren't using it already and that is short circuit evaluation. And what that looks like, for example, let's say we had a player in our local script, so game.players.localplayer, and [music] we were to get the name of this player. So, name and let's set it equal to player and player.name or unknown. Oh, whoops. Unknown. Now, this is short-circuit evaluation and what it's saying >> [music] >> is if the player exists then we're going to use the player's name. Otherwise, we're going to identify it or use unknown. [music] And this is the equivalent of saying if we had another name variable that was nil and [music] we were to say if player then
>
> `[12:19]` name will be equal to player.name else name is equal to >> [music] >> unknown. So, this is a shorter way of typing this and it's much cleaner and easier to read and understand and it just saved you a couple lines of code. And another example of this, let's say we wanted to give a player a label >> [music] >> and that would define them as if they were VIP or not. So, let's say is VIP and let's say in an actual game this would return us if the player owns a game pass or something like that from the server [music] that would check if they have VIP. So, we have is VIP and then let's get a label. So, this label, same thing as we just did, we're going to say is VIP and VIP or regular. So, same thing, if is VIP exists or that means it's true and if it is true, then their label will be set equal to VIP and if it's not
>
> `[13:21]` true, then it would be set to regular. [music] So, if we were to print label open up our output, Then as you can see, it gives us the VIP label and if this was false, it would give us regular. And again, the equivalent of this is if we were to have a label variable, which would be nil, then we would say if is VIP, then label will be equal to VIP. Oh, whoops. Else, label is equal to regular. So again, [music] a way to clean up your code, I can't type for the life of me, but a way a way to clean up your code, save a couple lines, and yeah, very very helpful if you've never used it before.
>
> **[14:12] Immediately Invoked Function Expression**
>
> `[14:13]` Another thing you guys have might have seen in code before and wondered what it does is self-calling functions or also known as immediately invoked functions. >> [music] >> Now, this can be helpful for initialization object or to create a temporary scope. So let's say for example, we had another configuration and this was equal to a function and [music] in here we had a data table and data has speed, which will be set to 16, and it also had jump power, which is equal to 50, and then we returned the data. Now, you would have to call this function with if it wasn't calling itself, you would have to come down here and say configuration and then you would wrap this into a variable to get the result. So data is equal to config. >> [music] >> Now, something we can do is call it just
>
> `[15:13]` like so at the end of the end block right here. So this configuration variable is already set to data as soon as the script starts and we don't need to have a separate line to call it. So, if you have a function and you want it to call immediately again, you could just have a function here and by the way, you would want to have it inside of the parentheses [music] so we could have an end parentheses on the end block and then we could call [music] it just like that. So, that is how you would set it up. And also by the way, after we call this, we should have something to separate it. So, there we go. Now it's fine cuz we just have to have something there to separate it. So, there we go. And this function, if I were to have it prints hello, then it would print hello right off the bat or whatever you wanted to do in a certain [music] function.
>
> **[16:10] Floor Division**
>
> `[16:10]` Okay, guys. So, the last thing I'm going to go over in this video and it's something you probably aren't going to see very much, but if you have, you probably wondered what it is. And that is these two slashes right here. And this is called floor division. So, floor division divides and rounds [music] down. So, let's say for example, we print 5 divided by 2. Now, this is just regular dividing. And [music] so, let me put this in a server script so we can get rid of the local script and play test, open up our output, then that gives us 2.5 which is what you would expect to get from this because two goes into five evenly twice and then you have the extra point five over because we have a remainder. Now, let's say you wanted to divide and not have the extra decimal, then that is where floor division comes into case. So, if we were to have the extra slash here,
>
> `[17:13]` then that would make it floor division. So, this would it give us two because it goes into five twice evenly and then it rounds down. So, run this again then it gives us two. So, that is just an easy way for us [music] to divide evenly and if you don't want any remainders then you can easily just divide it using floor division and adding that extra slash [music] into there. Another example, if we were to print 10 divided by three and compare that to 10 divide by three with floor division then as you can see it for that first one we get 3.3 [music] repeating and then the second one it rounds down and gives us a nice whole number of three. So, again, useful if you want to get rid of the remainders in your division and you don't want the remainders and it automatically to round down then >> [music] >> there you go. Now, you know floor division in Roblox Studio.
>
> **[18:15] Outro**
>
> `[18:15]` And yeah, guys this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
