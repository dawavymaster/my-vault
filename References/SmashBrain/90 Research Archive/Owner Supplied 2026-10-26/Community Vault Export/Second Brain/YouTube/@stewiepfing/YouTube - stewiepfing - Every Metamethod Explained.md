> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Every Metamethod Explained"
tags: [source/youtube, lesson/video, reference]
original_title: "Every Roblox Metamethod Explained | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=Ef2tcqNENSk
date: 2026-09-13
duration: "21:58"
duration_seconds: 1318
video_id: "Ef2tcqNENSk"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "walks through every Luau metamethod with a working player-table example for each, plus rawset, __metatable locking and __mode weak tables"
---

# Every Metamethod Explained

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Ef2tcqNENSk) · 2026-09-13 · 21:58

![[stewiepfing-Ef2tcqNENSk-01.jpg|320]]

## Summary

A metatable is a table attached to another table with `setmetatable` that changes how the first one behaves. He builds a small `player` table (name, coins, inventory) and attaches one metamethod at a time: `__index` and `__newindex` for missing keys, `__call` to call the table like a function, `__tostring` for printing, `__len` for `#`, the arithmetic set (`__add`, `__sub`, `__mul`, `__div`, `__idiv`, `__mod`, `__pow`, `__unm`), `__concat`, the comparisons (`__eq`, `__lt`, `__le`), `__iter` for custom `for` loops, `__metatable` to lock `getmetatable`, and `__mode` for weak references the garbage collector can clear.

## Key steps

1. Make a plain data table, then a second table holding the metamethods, and join them with `setmetatable(data, meta)`.
2. `__index(t, key)` runs only when a key is missing, so use it for defaults, fallbacks and class methods. `__newindex(t, key, value)` runs when assigning a key that doesn't exist yet.
3. Inside `__newindex`, write with `rawset(t, key, value)`. A normal `t[key] = value` would call `__newindex` again forever.
4. Operators: `__add`, `__sub`, `__mul`, `__div`, `__idiv` (`//`), `__mod`, `__pow`, `__unm` (unary minus) and `__concat` (`..`) receive both operands and return the result you want, for example summing two players' coins.
5. Comparisons `__eq`, `__lt` and `__le` must return a boolean. `__iter` returns an iterator so `for k, v in obj do` can walk only the inventory.
6. `__metatable = "locked"` makes `getmetatable` return that value and makes `setmetatable` error. `__mode = "k"`, `"v"` or `"kv"` makes keys or values weak.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `setmetatable`
- `getmetatable`
- `rawset`
- `rawget`
- `rawequal`
- `rawlen`
- `__index / __newindex / __call / __tostring / __len`
- `__add / __sub / __mul / __div / __idiv / __mod / __pow / __unm / __concat`
- `__eq / __lt / __le / __iter / __metatable / __mode`

## Gotchas

- `__index` and `__newindex` only fire for keys that are absent from the table itself. Existing keys never touch the metatable.
- `__eq` is only consulted when both operands are tables. Comparing a table to a number is always false.
- Once `__metatable` is set you can't read or replace the metatable from other code, so set it last.
- Weak tables (`__mode`) only help if nothing else holds a strong reference. Instances parented in the DataModel stay alive regardless.
- Metamethods add a function call per operation. Keep them off hot per-frame paths unless you've measured the cost.

## Example (original Luau, not the creator's code)

```lua
--!strict
-- A Money value type with operators and a readable print
local Money = {}
Money.__index = Money

function Money.new(amount: number)
	return setmetatable({ amount = amount }, Money)
end

Money.__add = function(a, b) return Money.new(a.amount + b.amount) end
Money.__sub = function(a, b) return Money.new(a.amount - b.amount) end
Money.__eq = function(a, b) return a.amount == b.amount end
Money.__lt = function(a, b) return a.amount < b.amount end
Money.__tostring = function(m) return string.format("$%d", m.amount) end

local wallet = Money.new(150) + Money.new(50)
print(tostring(wallet))            --> $200
print(wallet < Money.new(500))     --> true

-- A cache whose values can be garbage collected
local cache = setmetatable({}, { __mode = "v" })
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=0s) Intro
- [2:47](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=167s) __index
- [3:51](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=231s) __newindex
- [5:09](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=309s) __call
- [6:09](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=369s) __tostring
- [7:41](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=461s) __len
- [9:25](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=565s) __add
- [10:04](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=604s) __sub
- [10:19](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=619s) __mul
- [10:34](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=634s) __div
- [10:47](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=647s) __idiv
- [11:17](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=677s) __mod
- [11:50](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=710s) __pow
- [12:10](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=730s) __unm
- [12:55](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=775s) __concat
- [13:56](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=836s) __eq, __lt, __le
- [15:01](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=901s) __iter
- [16:12](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=972s) __metatable
- [17:43](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=1063s) __mode
- [21:43](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=1303s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[3:59](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=239s)**

![[stewiepfing-Ef2tcqNENSk-01.jpg]]

**[7:49](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=469s)**

![[stewiepfing-Ef2tcqNENSk-02.jpg]]

**[10:37](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=637s)**

![[stewiepfing-Ef2tcqNENSk-03.jpg]]

**[13:03](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=783s)**

![[stewiepfing-Ef2tcqNENSk-04.jpg]]

**[16:20](https://www.youtube.com/watch?v=Ef2tcqNENSk&t=980s)**

![[stewiepfing-Ef2tcqNENSk-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Luau Patterns and Tricks - Variadics, Early Returns and Short Circuits]]
- [[YouTube - stewiepfing - More Luau Tricks - Directives, String Requires and Generalized Iteration]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Performance

**In the vault:**

- Luau Metamethods
- Metatables
- Luau __index and __newindex
- Luau rawget and rawset
- Luau Weak Tables and Caches
- Luau OOP Classes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` tables can do some pretty weird things. You can call them like functions, change what happens when you index them, customize operators, and a lot more, all using meta methods. So, in this video, I'm going to go over every meta method, what it does, and when you'd actually use them in your games. And so, before we actually get into every meta method, we first have to cover what are meta tables. So a meta table is basically a table that gives another table extra behavior. So in Roblox or in luau we know that we can have a normal table like this. So for example player and we can store stuff like name. Uh we can set that to Stewie thing. We can set uh coins. We can set that to 100. Here is [music] a basic table. Now what we can do is attach another table onto this. So a meta table is another table that you can attach onto this table right here. And we can do that using set meta table. And we can send in our original player table. And
>
> `[1:02]` we could also define a new table which will then be our meta table. So meta table will be a new table. And [music] then we can attach the meta table to our original player table with set meta table. And so then with this meta table we can then control our original table with some special behavior. So the special behavior we can put in our meta tables comes from meta methods and meta methods are defined [music] as two underscores and then the name. So for example, you've probably seen this one. This the most common index. Uh there's also call uh add and all the other ones which I will cover in this video. So that adds extra functionality to the original table. And then one other thing also is there is a get meta table and get meta tableable and you send in your original table. This just gives you the meta table of the table. So this would give us this meta table right here. So that's pretty simple there. So just a
>
> `[2:04]` quick overview. A meta table is a table attached onto a normal Lua table. And that meta table changes how that other table behaves. And a meta method is a special key inside a meta table that controls a specific behavior. [music] And so now let's get into our first meta method. And the first one we are going to cover is [music] index. So this one you probably have seen the most. And what it does is [music] it will run when you try to get something that isn't in the table. And so we can use it like this where we have the two leading underscores and then index and we can set that to a function which I will make this a little bit better to look at. So index equal to
>
> **[2:47] __index**
>
> `[2:49]` function [music] and in this we get the table and the key and so then we can print the index or it will print index and then attach the key onto that which will tell us what key that doesn't actually exist in the table. And so as an example here, if we were to print playercoins, this wouldn't error because we defined coins in the table up here. But if we were to print player uh gems, then this would run and tell us that gems wouldn't exist because we didn't define it up here. So that is what underscore index does and that is our first meta method. Okay, so our next one is new index. So what new index does is it will run when you try to add a new value to the table. So index will run or handles reading missing values but [music] new index handles creating the missing values. So
>
> `[3:49]` [music] we can say new index here as
>
> **[3:51] __newindex**
>
> `[3:51]` well. And this will be a function. And this takes table key and a value. [music] And then we can have a little print statement that says our new index. And then it prints the key and the value. And then we can say raw set and put in our table and then our key or our index and then our value. Now why we are using raw set is if we were to index like we would normally with a table then new index would run again. So raw set just assigns it but it [music] won't run new index again or a second time. So that fixes that issue and I'm just going to make this a capital T or TBL just to not get confused [music] with the table library. And then we can then come down here and say player. It's equal to 50. And then we can print player. And then it will be assigned just like so. And if you guys were to actually head into your games and play test this, as you can see, it says new index gems
>
> `[4:54]` 50. And then we go down here, print gems again, and it gives us 50. So that all works fine [music] and works like we want it to. So there is new index. Okay. Okay, so the next one we have is call. And just like the other ones, we
>
> **[5:09] __call**
>
> `[5:10]` have a function and our table. And what call does is it allows us to call a table like a function. So for example, when we call this table like a function, let's go ahead and print the table's name and let's also print the table.coins. And so then down here, we can just call player like it's a function. [music] And then this will run and it will give us the name and coins [music] from that table. And this isn't too special at the moment because we have just set in stone values of Stewie Fing and coins 100. But you could probably see the possibilities of this. If we go ahead and run this and check our output, then there it prints our values correctly. But it's really cool because you are literally calling a table like a function [music] and it adds extra behavior to your table. So that is pretty cool right there. Okay guys, so the next one we have is whoops two string. And so what tworing
>
> **[6:09] __tostring**
>
> `[6:11]` allows us to do is when the table is [music] called in a print statement or if we try to turn it into text with tworing then this will run. So if we try printing the table it won't give us a memory address like it always does. We can give it some functionality to actually do [music] something when we print it. And it requires us to return a string here. And so we could do the same thing table.name like we did for call and which I'll just do that just for to be simple and consistent. If we were to print this right now then it would give us the name and the coin in the table just like so. And also if we were to convert it to a string like so then that would do the same thing. But let's just go ahead and print the player table and it will give us our value. So run it. And I believe I messed this up because it's not returning a string. So, oh, it gave us Stewie Fang cuz it's a string, but it gave us coins cuz that's a number. So, let me go ahead and fix that. Okay, so now this should work. I formatted it differently. So, it will
>
> `[7:12]` return like this in the string. So, if we go ahead and run this, check our output. There we go. Stewie ping 100 coins. Just like that. We can print the table and add more behavior just like that. So, very, very nice. That is the two-string meta method. Okay, so the next one we have is len and what this does is it changes what happens when you use the hashtag or length [music] operator on a table. So
>
> **[7:41] __len**
>
> `[7:41]` again function with our table and normally [music] if you were try to print the length of this it would give you a correct [music] answer. But what if you wanted it to be more specific? So, for example, if we wanted to count this [music] new inventory table I have up here that is inside of the player. Well, we can [music] change our functionality to then only count the items inside [music] of the inventory. So, for example, we can return the tables inventory. [music] So then it will give us only the amount of items in that table and not across the entire table like so. And so if we were to run this now, this would give us three cuz there are only three items inside of our inventory. So just like that, we gave us three. So len just changes what happens when [music] we use the length operator on our table. So there we go. Pretty simple. Okay. So now we're going to get into more of the math meta methods. And there
>
> `[8:43]` are a lot of them. And they all pretty much do the same thing, but they're just, you know, more math. So add, subtract, stuff like that. They're all pretty similar to each other. And so I'm just going to speed through all them pretty quickly and I bet you guys will get the gist. So the first one is add. So this just changes what the plus sign does. So we can basically just add tables. And so as you can see here I have a player one Stewie 100 coins, player two Bob with 50 coins. And they're both going to be uh a one meta table is both assigned to both of them. So, what we're going to do here is use the dang I keep pressing that the add meta method and that's going to be a function. And let's just have table A or
>
> **[9:25] __add**
>
> `[9:25]` let's just say A and B. So, table A, table B and already have it here for us. It's going to return the addition of coins from table A and the coins from table B. So now if we were to actually print player one plus player two, normally this wouldn't work because you are just adding tables which doesn't work. Then [music] it calls add here and it just adds the coins inside of both of them which would then be 150. So that is pretty simple and there is the add meta method. And just like add we then have subtraction. So we can have a sub here
>
> **[10:04] __sub**
>
> `[10:05]` and [music] we can subtract just like so and it just flips the behavior to subtracting [music] it. So there are subtraction not much more to go over there either. We have add, we have sub, we also have multiplication.
>
> **[10:19] __mul**
>
> `[10:21]` Again just multiplying the two points from A and B. You guys get the gist there too. And then the last one for some basic math is division. So div here
>
> **[10:34] __div**
>
> `[10:34]` is the meta method name and we can divide it like so and we can go down here divide it just like that as well. And now this one is a little bit different but it is I div which stands
>
> **[10:47] __idiv**
>
> `[10:49]` for integer division and that is defined with two of the symbols and basically it is just rounding and if you've watched my other videos then you've seen something similar to this [music] with the rounding decimals and all that but this just basically divides it but it also then rounds the result down. So that is integer division. The next math one we have is mod which
>
> **[11:17] __mod**
>
> `[11:17]` stands for modulo. So we can use the modulo operator in meta tables as well or meta methods. And so if you don't know what modulo is it just gives you the remainder between the two numbers. So 100ide by 50 there's no remainders there. But if you needed remainders for whatever reason then you can use the modular meta method and use it just like so however you would like. And also if you wanted to have powers in your tables then there is that too. Pow.
>
> **[11:50] __pow**
>
> `[11:51]` You can have powers just like so which this is an ex insane number here taking 100 to the 50th power. No probably shouldn't do this cuz you probably get an insane number. But if you wanted to have powers with your tables and use them like so then you can do that there too. All right. All right. So, the next one
>
> **[12:10] __unm**
>
> `[12:10]` we have here is a little bit different and it is the underscore_unm which stands for unary [music] minus. And so it just basically detects when you put a negative or dash here in front of the table. And so you can use this for making whatever negative. So for example, we can have it here for player one. And so then for that player, it then makes the coins negative. So for example, if the coins was 100 like it is right here, then it would be negative 100. So that will just detect when you have the little dash or negative in front of the table and that will run just like so. All right. And the next one we have is concat. And you could already guess what this does. It just defines what happens
>
> **[12:55] __concat**
>
> `[12:55]` when we have concatenation between our tables. [music] So for example, we could have once again our A and B tables here. And let's say we're gonna return a's name or let's just have it like this. Uh A.name and let's have B's name. So just like that, we're going to combine A and B's name with the and symbol. And so then how we can make this work is by if we wanted to print this, whoa, I did not mean to do that. If we wanted [music] to print this, we could then say player one talking about the table and then we can have player two. [music] So upon doing this, we will have the name from the first table which would be Stewie [music] and then we would have Bob. So we would have Stewie and Bob like so. And there you go. There's Stewie and Bob. That's what happens when you concatenate [music] the two tables. This will run and combine them together just like so. So there is concat.
>
> `[13:55]` Okay. So these next three are all pretty
>
> **[13:56] __eq, __lt, __le**
>
> `[13:57]` similar. So I'm just going to put them all together and explain them quickly just for the sake of getting through them. So all of these are comparison meta methods. So one [music] we have equal less than and then we have less than or equal to which all define will happen when we use them on the [music] table. So as you can imagine equals returns us if a and [music] b are the same table which would be false because coins aren't the same here. Well, more specifically, we're checking if the coins are the same, which would be false cuz the coins aren't [music] the same in the two tables. Here we have less than, which would be false because we're sending in a first, which is Stewie. And the next [music] one is 50. So, if you were to put 50 here and 100 here, 50 is not greater than 100. And again, we have less than or equal to, which would still be false because 50 is not greater than or equal to 100. So those are the three comparison meta methods we have in Roblox and Luau and how you use them on the tables here. So there we go.
>
> **[15:01] __iter**
>
> `[15:01]` Okay. So for this next one we are going back to the one table with the meta method. And so this one is called it which defines what happens when we [music] iterate through the table. So I brought back our inventory here inside of our player. And what I want to do here is when we try iterating through the player table, I want it to just iterate through the inventory. [music] And how we can do that is we can just say table inventory just like so. So it'll just iterate through only the inventory. And I'm actually going to put this in pairs because then it will be in uh correct numerical order. So we're just going to have that in I pairs. And so then if we [music] loop through it. So for I uh we can say item in player and we can print I the index and the item and it will [music] just give us the ones in the inventory. So if we run this should be in the correct order [music] uh one sword which is correct two potion three shield that all works
>
> `[16:03]` fine. So there is it and how it changes up the iteration on your table. So there we go.
>
> **[16:12] __metatable**
>
> `[16:12]` Okay. So the second to last one we have is metatable. And what metatable does is it basically protects or hides the actual metat table when you try to call get meta method. [music] So for example we can set this to locked. And what we can do is when we try let's try printing the meta table attached to the [music] player table. So get metatable and we try printing the meta table attached to this player table which would [music] be this. What happens when we run this is we get locked which means it doesn't give us the meta table assigned to it. [music] So we can use that from So we can use that to protect the meta [music] table and also what this does is we can use it to prevent us from changing or [music] removing the meta table with set meta table. So for example, if we were to try and set the
>
> `[17:16]` meta table of player to a blank table, what will happen is it gives us an error and it says cannot change a protected meta table. So those are some things you can do with the metat table meta method. It allows you to cover up the metat table on a table and it also uh protects it cuz you can't assign it to another table. So there we go.
>
> **[17:43] __mode**
>
> `[17:43]` Okay. So the last meta method for this [music] video is underscore mode. And this one is different because unlike the others I've had or I've shown in this video, it doesn't change how you use an operator or how that operator works. Mode changes how references inside a table are treated by the garbage [music] collector. So normally if one table references another table then that [music] reference keeps the other table in memory. So for example here uh our player table has two references pointing to it. We have player and we also have cash. But if I remove the original reference, so if player were to be nil here, the actual player table can't be [music] garbage collected because we still access it through cache. So as long as an object has a reference [music] pointing to it, then uh
>
> `[18:44]` basically Luo knows we can still use that object and need to keep it in memory. [music] So mode we can for example give our cache a meta table and make it so it makes it garbage collected. So that doesn't make much sense but let me clean it up here in a second. Okay. So here is our cleaned up example and here we are using mode and then we are setting it to [music] V. Now this could be K, this could be V or this could be also KV. So what this means is this is basically known now as a weak table [music] and a weak table is a table and the keys or values [music] don't keep reference objects alive. So we can still access them while they exist but if only weak [music] references uh to an object only exist then then the garbage collector can't clean that up. So V here that means that values are weak [music] in here. So we have the cache table, we have the meta method
>
> `[19:45]` with the mode and we assign this meta table to the cache table and then we have our table here stewie and coins 100 and we are setting the player inside of our cache to our player table and then setting it to nil. So when we do cash players equal to player player is the key and the player table is in [music] or is the value. So because we use the V which is a weak value then the player table is stored [music] as a weak value. So we have two references to the player table which is player and that's a strong reference but we also have cache player which is a weak reference. So a strong reference here means that the object or it would keep the object from being garbage collected. But a weak reference using RV here the weak value [music] then it does not keep the object from being garbage collected. So then when we set player to nil then we remove the strong reference and [music] so then
>
> `[20:46]` cash. Player is the only reference left but it is the weak reference. So because only the weak reference is there not the strong one then it is allowed to garbage collect the player table. And I hope that all makes sense because now cash. after we set this to nil is the only reference left [music] but it's a weak reference. So because there is only a weak reference that is remaining here then it is allowed to garbage collect the player table. So after the player table is garbage collected the weak uh entry is also removed from cache. So cashplayer will then be eventually nil. So I hope that all makes sense. I try to explain it to the best of my abilities, but basically you can use mode to create weak [music] tables and have weak references to values to keys and also to keys and values inside of the table [music] for garbage collection. So there we go.
>
> **[21:43] Outro**
>
> `[21:43]` And yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video and peace.
