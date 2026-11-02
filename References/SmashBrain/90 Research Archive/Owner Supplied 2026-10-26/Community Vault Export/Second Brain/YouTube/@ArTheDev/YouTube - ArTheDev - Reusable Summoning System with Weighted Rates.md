> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Reusable Summoning System with Weighted Rates"
tags: [source/youtube, lesson/video]
original_title: "You NEED This Roblox Summoning System (Full Setup Guide)"
channel: "@ArTheDev"
platform: youtube
source: https://www.youtube.com/watch?v=Iy9xuT1bpY4
date: 2026-04-18
duration: "30:25"
duration_seconds: 1825
video_id: "Iy9xuT1bpY4"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "full summon or gacha build: rates module with weighted rarities per banner, server validation of amount and price, GUID-keyed units saved to the inventory datastore, ViewportFrame reveal GUI with a blur tween"
---

# Reusable Summoning System with Weighted Rates

From [[@ArTheDev Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Iy9xuT1bpY4) · 2026-04-18 · 30:25

![[ArTheDev-Iy9xuT1bpY4-01.jpg|320]]

## Summary

A modular summoning system for tower defense, simulators or any random-reward feature. Modules hold the item data and the summon rates per roll type (units, items, an example legendary chest), with rarities from common to legendary. The server script validates the summon amount (between 1 and 10) and fires the summon handler with the roll type and a price tier that is set on the server, not taken from the client. The handler checks currency, rolls a weighted rarity and then a unit, gives each unit a unique id from `HttpService:GenerateGUID` and stores it in the inventory and DataStore from his inventory video. The client GUI opens the banner on a key, tweens a Lighting BlurEffect, and reveals each result in a ViewportFrame, with clicks advancing through multi-summons.

## Key steps

1. Create modules: ItemData (every unit or item with its rarity) and SummonRates (weights per rarity for each roll type).
2. Server: on the Summon remote, reject amounts below 1 or above 10 and unknown roll types. Look up the price tier on the server.
3. Summon handler: check and deduct currency once for the whole batch, then for each roll pick a rarity by weight and a random entry of that rarity.
4. Give each owned unit a GUID key so duplicates are separate records. Write to the inventory module and save through the DataStore.
5. Return results to the client, which shows each one in a ViewportFrame (clone the model and point a Camera at it) while the blur tweens in.
6. Expand by adding new roll types or banners to SummonRates. No code changes needed.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `HttpService:GenerateGUID`
- `RemoteEvent:FireServer / OnServerEvent`
- `ViewportFrame / Camera`
- `BlurEffect.Size`
- `TweenService:Create`
- `UserInputService.InputBegan`
- `DataStore:UpdateAsync`
- `Random.new / NextNumber`

## Gotchas

- Price, rates and results must come from the server. The client sends only the roll type and count.
- Deduct currency before granting, in one step. Don't loop single summons that each read and write the balance.
- Weights don't need to add up to 100 if you roll against their total. Show players the real odds (some platforms require it).
- Keep a pity counter on the server if you add one, saved with the player's data.

## Example (original Luau, not the creator's code)

```lua
-- Server: weighted rarity roll for a batch summon
local rng = Random.new()
local RATES = { Common = 60, Uncommon = 25, Rare = 10, Epic = 4, Legendary = 1 }
local ORDER = { "Common", "Uncommon", "Rare", "Epic", "Legendary" }

local function rollRarity(): string
	local total = 0
	for _, name in ORDER do total += RATES[name] end
	local pick = rng:NextNumber(0, total)
	for _, name in ORDER do
		pick -= RATES[name]
		if pick <= 0 then return name end
	end
	return ORDER[1]
end

local function summon(gems: number, count: number, pricePer: number, pool: { [string]: { string } })
	if count < 1 or count > 10 or count % 1 ~= 0 then return nil, gems end
	local cost = pricePer * count
	if gems < cost then return nil, gems end
	local results = {}
	for i = 1, count do
		local list = pool[rollRarity()]
		results[i] = list[rng:NextInteger(1, #list)]
	end
	return results, gems - cost
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=0s) Intro
- [0:52](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=52s) Showcase
- [2:50](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=170s) Like and Sub
- [3:03](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=183s) Explorer + Gui/Viewport Setup
- [7:00](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=420s) Membership
- [7:24](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=444s) Scripting
- [23:00](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=1380s) Client Scripting

## Keyframes

_Frames from the video (metadata stripped)._

**[1:00](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=60s)**

![[ArTheDev-Iy9xuT1bpY4-01.jpg]]

**[6:20](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=380s)**

![[ArTheDev-Iy9xuT1bpY4-02.jpg]]

**[8:52](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=532s)**

![[ArTheDev-Iy9xuT1bpY4-03.jpg]]

**[16:28](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=988s)**

![[ArTheDev-Iy9xuT1bpY4-04.jpg]]

**[23:08](https://www.youtube.com/watch?v=Iy9xuT1bpY4&t=1388s)**

![[ArTheDev-Iy9xuT1bpY4-05.jpg]]

## Related

- Profile: [[@ArTheDev Profile]]
- [[YouTube - ArTheDev - Modular Inventory System with DataStore and GUI]]
- [[YouTube - ArTheDev - Ability System from the Ground Up]]
- [[YouTube - ArTheDev - Global Chat Announcements with TextChatService and MessagingService]]

**Skill hubs:**

- Skill - Game Design
- Skill - Data Saving
- Skill - UI and GUI
- Skill - Networking and Client-Server

**In the vault:**

- Eggs and Gacha
- Gacha Odds Display and Pity
- HttpService GUID
- Camera Viewport
- Guide - DataStore Save System

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` If you've ever played a tower defense or a simulator game, you've probably seen some kind of summoning system. Whether it's for towers, units, pets, or even items. But a lot of these systems are either hardcoded for one specific use, or they become messy and difficult to expand as the game grows. In this video, I'll show you how to create a clean, reusable [music] summoning system that can be used for a tower defense game, a simulator, or really any system that you need to randomly give players units >> [music] >> or items. We're going to build this in a modular way, so instead of locking it to just one game type, you'll be able to reuse it across multiple projects with very little modification. This system will include weighted chances, so you can control rarities like common, rare, epic, and legendary. And they will be structured in a way that makes adjusting those values in the future very simple, instead of rewriting a large part of
>
> **[0:52] Showcase**
>
> `[0:52]` your code. How it works is you press G, which is what I've set it up to, to open up the banner. And here I can summon. So, let's just quickly add some gems to my inventory. And you can change how much it costs per summon very easily. I'll just quickly show you first. So, currently I've got 600 gems. If I summon one, it's up 200. And inside of here, all you've got to do is change this to type one, two, or three. Or if you want more, you can change it inside of here to the price. So, now I put it to one. So, now it will cost 50 per summon. So, I press G. You can see that it costs 50. Another one, 50. Now, what it does is, as you can see, it summons a unit. And the color of their head is the rarity. So, common is white, green is uncommon, and so on. But obviously, this is just so I can show it. But basically, if you press E,
>
> `[1:53]` you can open up your inventory, and it shows all the units that you've got from summoning. Summon a new one, it's in there. Summon another one, it's in there. And now, for multi, let's say I've got 200 gems. And if you don't have enough for the entire multi, it will only do however much you have enough for. So, this should be eight total. And you click you click to go to the next unit as well. So, if you open this up, it can show you all of the units that you summoned in total. As you can see, there's one, two, three, four, five, six, seven, eight. Eight units total. And they all have their own unique ID, so you can save them into the data store into the data store properly. So, if I stop, and if I start again, I've got all my units still, as you can see here. And I can open up my loaded data, go inside of units, and you can see these are all of my units. And if you open this up, you can see their names and their data. That's how it works. If you enjoyed the
>
> **[2:50] Like and Sub**
>
> `[2:50]` video, you can leave a like and subscribe. And if you want the full project file for the system, along with the project files from my other tutorials, you can consider channel membership for access to everything. I will explain more later in the video.
>
> **[3:03] Explorer + Gui/Viewport Setup**
>
> `[3:03]` And now, let me begin. The first thing, as usual, is the explorer. So, what we need is First off, inside of server script servers, you want a server script for summon and a module script for the summon handler. And of course, the data store as well and the inventory. You can ignore the data store if you just purely want the summoning system from this tutorial. But if you also want to include the data store and the inventory, you can check out my previous video, which shows you how to do the inventory and the data store, and then you can just incorporate it into this video. I will only very briefly just show the code for these. I'm not going to fully cover these. Then, inside of replicated storage, you want these remotes. So, you want the unit GUI one, the summon one. This one's for the inventory system. Uh this one is for the summoning system. And this one's also for the summoning system. I incorporated it into the inventory one. Then we want a folder here for player inventories. This is for the data store. Then inventory template and the assets. Now, inside of the assets, here we want
>
> `[4:03]` the sound for the summoning sound. And then we want the units for the actual models. I'm going to just delete these two because I didn't set those up. So, what you want to do for the units is you want to add a world model and pretty much just throw the model into here as you would have any other normal uh character or unit. But just ungroup it and take all of the stuff and put it inside of world model. This is so it can actually animate inside of the viewport frame for the inventory, so you can see that idle animation. And the sound is just the summon sound that you want to have. So, I just took one from the toolbox. And inside of the inventory template, inside of GUI, you want the unit clone, which is what you're going to put into the inventory for every single new unit. You're just going to clone this. And inside of here, you want a camera. You want uh a button and then the unit name. Of course, you can change things up since you're not going to use this exact layout for your game. And for the camera, make sure to put everything at zero. You can just leave
>
> `[5:04]` this at focus minus five for the Z. But everything else needs to be at zero. Then you can ignore this, you can ignore this, and you can ignore this. They're all for the inventory and data store system. Of course, you can just look at them briefly if you want to copy-paste the code from the data store or whatever you decide to do. I recommend checking the previous video out. Now, inside of starter GUI, you can open up the summon and also the inventory. So, these need to be screen GUIs. And for the unit inventory, if I just make it visible, it's very simple. It's just a frame with the UI grid layout inside of it. And for the summon, uh let me just make you invisible. For the summon, you've got this one, which is the only thing that really matters here are these two buttons. The rest is up to you. And inside of them, there is just a UI stroke. But they're just two buttons, summon one, summon 10. And the unit preview, this is for actually showing the unit when you summon it, so the actual animation for that.
>
> `[6:06]` So, this is just a uh viewport frame. Well, you can ignore this one, but the holder is just a viewport frame uh with background transparency set to one. And it does have a camera inside of it. This camera is the one that's actually for the summoning when you summon a unit. It's for the thing that actually shows up. You know, the unit that comes up and then does a little spin animation. This is for that. As usual, everything's at zero. Uh and the camera inside of here, inside of the uh what was it? The GUI. This one is for showing it inside of the inventory. That's what that camera's for. But yeah, that's all you need for this. Oh, and for the units, this is the position that you want to have them at, minus 10 on the Z. The rest can just be at zero. You'll understand when I show you the animation for the GUI. Uh yeah, you also want a local script inside of here. But really quick, a message about channel membership. If you're trying to
>
> **[7:00] Membership**
>
> `[7:00]` learn scripting faster and want a bit more guidance, the channel membership might be perfect for you. There are three tiers depending on how much support you want. The first tier is a cheaper option for people who just want some casual support. You can ask scripting questions and get help if you're stuck. The second tier is focused on tutorials on this channel. [music] You get extra code and additional help for the systems that I show in my videos. And the third tier gives you the full scripts from my tutorials, >> [music] >> along with extra tips and explanations that don't always make it into the
>
> **[7:24] Scripting**
>
> `[7:24]` videos. Now, the first script we're going to go into Oh, and yeah, two module scripts as well, item data and summon rates. First script we're going to go to is summon rates. So, inside of here, we just have a module script, and we're going to return the module, so everything's inside of the module. So, we've got rates, and we've got units, items, and legendary chest. This one was just an an example to show you that you can just add whatever you want in the future. So, this up here, these are all the rates. So, you can change things up. You got the unit rates, which is going to correspond to the units that are in the banner. Then the items, and you can see the items that are here as well. And the legendary chest. You can see how it's legendary chest, legendary chest, items, items, units, units, and so on. These are the units that are going to be. Then their rarities. And this is the rarities and their chance. So, you can change things up if you want
>
> `[8:25]` very easily just by changing the numbers here. Then we're going to go into the server script for summon. And what this basically will do is just initiate it when you press the GUI. And of course, when you first join, we will also need these two things. So, let's start at the top. We want the replicated storage, and then we want to require the module for summon handler, which is just inside of it. So, that means script.summonhandler. Then at the top, we've got RP.remotes. summon.on server event. So, this is the summon remote. When you press the summon one button or summon 10 button, we want the player, the amount, and the roll type. Roll type is going to be for if you want a unit uh or item, or for example, as I showed the chest. We'll check if the amount is more than 10 or if the amount's less than zero, then we're going to return end, so it has to be between 10 and zero in case someone tries to exploit or something and put like a hundred or
>
> `[9:26]` you get what I mean. Then we're just going to fire to the summon handler. We're going to fire summon. And inside of here, we're going to fire the player, the amount, then curly brackets. For free is false in case you want to have a free summon. Uh in case you decide to incorporate like tickets or something in the future, which are just going to be free summons. Then the roll type is the roll type that you sent through from the client. And then one, which I explained earlier, but this is for you to very easily change the price. And of course, you don't want to take this from the client. Then here, we've got our period remote to change value on server event player. This is just going to be changing the summoning value that we're adding down here to true. And this is just going to be for when we click the screen, so we can actually go to the [music] next summon whenever we click the screen. That's what that's for. And here when the player first joins, we want to create two values for summoning and for next summon. You will see where these are used when I get into the module. So we want these [music] two and set them both to false on join. And they're
>
> `[10:27]` they're bull values as well. And they're inside the player as well. Now, for the actual summon handler itself. Okay, so for the summon handler module script at the top we've got the three services, HTTP service script service and replicate storage. Then we've got the modules that we need to require. You can just look at them here and see what they are. We've got the inventory, the summon rates and the item data. Now item data is this which has the actual data for the uh units and the other items as well. That's part of the inventory system. So it's got all the 5 TD units as well as their type, their level and their trait. So you can kind of see what this means. It's not the rates and what's available, it's their actual information. Then we've got the summon currency around the summon remote as well. And then the prices here which I've already shown inside of the showcase part. So this is the function for getting the actual random. Uh random unit that will be chosen. So the pool and the rates, these basically just
>
> `[11:28]` mean this. So the pool is these and the rates is the corresponding one inside of the rates. So if it's units for the pool, then it will go inside of units for the rates. So you also do have to make sure that these names are corresponding to here. Next, we have the total weight which is just zero at the start. Then we're going to loop inside of the pool. And we're going to do the weight is equal to the rates info. rarity if it's there of course. Then total weight plus equals weight. So we're just going to increase this by the weight of all of the units inside of the rates info. rarity. So these which basically just means we're going to loop inside of here, find unit one, its rarity is common, then we're going to loop inside of here. We're not going to loop, but we're going to find the corresponding one inside of it based on the rarity. So if it's common, then common and it will add 100 to the total weight. If total weight is zero, then return nil and of course.
>
> `[12:28]` Then we're going to do a roll for math.random times the total weight. So then we're going to loop for name, {comma} info inside of the pool. We're going to do local weight is equal to rates info. rarity. If the weight is there, then current will plus equals the weight. Then we're going to we're going to check if the roll up here is more than or equal to the current. Then we're going to return [music] the name of what we rolled. This might be a bit confusing, but if you look through it, you should understand it after a bit. Then this is just to generate the random ID that we had in here when we summon a new unit to add it to the data store. And this is the code for that. HTTP service generate GUI ID. It's very nice and simple. Now this is the actual module for summoning. We want the player amount, extra and the price which I've shown inside of the server script. Results is a blank table which just prints out all of the ones that we summoned. It doesn't actually do anything. It's just for you to see.
>
> `[13:31]` Then the stats folder will be the thing that's inside of the replicate storage, the player inventories which we're going to create when the player joins uh inside of the inventory system. I'll show you the code for that. Not really going to go through it though. You can check out the previous video for that if you want. And we're going to try and find the summon currency which is gems in this case. Uh you can change that at the top. If it's not there, then return end. Then we're going to get the two values that we added inside of the server scripts for the next summon and the summoning. If summoning is equal to true, then we're going to return end because it means we are already summoning. Then we check if extra.free is equal to false. If it's false, then we're going to make you pay here. So the cost per summon is summon price.price. Uh max affordable is some math which you can just see here which will be the stats folder the value which is gems divided by the cost per summon.
>
> `[14:32]` And that will get you the max affordable. If it's zero, then return results because you can't summon. This is the math for the max affordable. And then we're going to use the inventory module to actually remove your gems. I will show that very briefly as I said before. So once we've done with the paying, we're going to set the summoning value to true so you can't summon again. And then we're going to fire to the client for the background effects. Uh this is basically just for the blur and I'll show you that when I get to the local script which is the final script that we need to do. Then we've just got another loop. So for I equals one, {comma} amount. So this is going to loop however many times uh it has to depending on how many units you're going to summon. So if I is more than one, then it will repeat wait until next summon the value is equal to true. So this is going to is going to con- it will repeat wait continuously until
>
> `[15:32]` you press the screen. That's what this is for if it's more than one of course. Then roll type is extra.roll type which if it's set to one, then that means >> [music] >> it will do the unit summon. If it's set to two, it will be item summons. So you can just see here how this kind of roughly works. Uh if you want to do an item summon or if you want to just add some extra uh some extra ones, you can just change the number here. Or you can even change it to just be like this and then have units. And for these it will be else if roll type is equal to items and so on. I'm just going to leave it to one. But it's very self-explanatory in that part. The unit will be get random. The function that we had up here. Uh data.units data.rates.units which just means data.rates.units and data.units. So this is how you do the roll. And you can see down here for the items, you would do the items one and then the
>
> `[16:34]` items rates as well. Then we get the ID. And then we're going to use the inventory module to add the item for the unit. I will show that as well. But inside of the results, we're just going to add this to the table. I'm not really going to go through that because it doesn't matter. That's just for you to see. And then we're going to print the unit for you to see as well. And then we're going to fire here to the client for the GUI which I will also get to. And then at the end here, if the amount is equal to one, then we're going to wait two seconds. Uh if it's not, then we're going to wait 0.5 seconds. So you can just change these numbers if you want to wait less or longer and [music] so on. We're going to fire to the client for finished. Print the results, then wait another 0.5 seconds. And we're going to set the summoning value to false so you can summon again. And I kind of do want to lower this a bit so it's a bit less. So now we have the inventory module. And I will just show you the code quickly. So this is the code for the stuff at the top. Uh the one that actually we're going to
>
> `[17:35]` go through is the GUI item remote and the replicate storage we need as well. Then require the item data as well. And uh this is for the player inventories folder. Uh it just has a variable. Then the one that we actually need that I'm going to cover here. Before I cover that, I'll just quickly show you the code for the rest in case you want to just see it and copy it. Or you can check out my previous video as I said before. This is the code for removing. This is the code for change item data. And load data I will actually go through because we do need this one for the units summoning. So add item as I showed you there. We need to use this to add the item. So we're going to have player the item, the amount and then extra. So what what we've got here, if the amount is less than zero or equal to, then return end. We're going to try and find the item as
>
> `[18:36]` well which is a function up here which just looks inside of item data item. Uh you don't actually really need to have this, but it's already here. So it's just going to find the corresponding one inside of here for whatever you're trying to summon. Then we need to have then we're going to go through the inventories, player.user ID. If it's not there, then we're just going to create a blank one. And this is the the empty table at the top here. Then we're going to do the item info.type is equal to unit. So here is what we're going to check for we're actually summoning. So I'm not covering any of these since they're not the unit. But this is what we actually need. So if it's the units for the item info.type, then and what this means [music] item info.type just basically means this if the type is unit. So we're going to find the folder inside of the folder inventory for units.
>
> `[19:37]` If it's not there, return end. Then we're going to get the ID which is going to be equal to extra >> [music] >> and extra.ID which basically means inside of the summon handler, this is what we're sending through to over here. We're sending through the ID. This These curly brackets mean extra, so it'll be extra ID. And we're sending through the ID because in here is where we're going to actually do the data store. Then inv.units is going to be equal to inv.units if it's already there or empty table if it's not. And inv. inv just means the inventory's player.user ID, which is at the top. So, all of your data. Then inv.units ID is going to be equal to the type, the name, and the data. So, we're going to add it to the data store. And you can change the things inside of her to whatever you want to have, of course. And we're also going to just quickly add a new string value inside of our
>
> `[20:37]` player inventories so you can see it from the client in case you decide to do whatever with that information. You know, maybe you need to do it for GUI and local side things. And we're also going to fire to the client now. Through the GUI item remote. And we're going to fire the player, add unit, which is going to be the message, and then curly brackets as well. We're going to fire through the ID, the data, which is inv.units ID, the data, and then the name. You'll see what this means when I get there. And now, this is different to the summon remote, so make sure you don't fire through to the summon one. The GUI item remote is the this one here, GUI item handler. And the summon remote is just summon, I do believe. Let me check. Yeah, it's just the summon one. So, now for the final script, uh but actually before that, I need to go go through the data strings side of things. So, you can kind of just look at this. There's quite a
>
> `[21:37]` quite a lot of stuff in here. And this isn't the data store video, but we need the units folder as well. And we're just going to loop through everything inside of your inventories pretty much. And if we go down to the units, we're going to create a temp templer inside of the unit folder, but you can kind of just ignore this one uh because this one is using the item data side of things, so you don't need to worry about this one. But the only one that actually matters here would be you. So, we're going to loop through the ID, comma units, inside of our data in this module up here. Loop through this. And we're just going to clone everything inside of the player inventories. And we're also going to fire to the client through the GUI item remote. So, this is what actually does when you rejoin. Oops, it shows everything inside of her.
>
> `[22:38]` That's what that does. So, Oh, yeah. You can just look through it. The name is equal to the ID, so it's individual. Uh the value itself is going to be equal to the unit's name. The parent is the unit folder. And we fire through similar stuff, just slightly changed because the names are a bit different.
>
> **[23:00] Client Scripting**
>
> `[23:01]` Final script now would be the GUI script. Let me go through this. So, from the top, uh Okay. User input service, replicated storage, lighting, tween service. And on that note, you do also want to actually add the blur inside of lighting. I forgot to mention that. Just keep it always enabled, but the size to zero. We're going to tween through that. The only remote that we're going to use here is the GUI item remote and the summon remote. Oh, and the change value remote. These three remotes. Then we get the local player. We're going to get the inventory GUI and summon GUI. And can click, which is just a local variable that we're going to use inside of here. So, this is the user input service. You can just look through this for different keys. And we're just going to turn different things to visible and not visible. This is for when you press uh G, it summons
>
> `[24:02]` it shows up the summon GUI. And here when we press mouse button one, we're going to make it to can click false. And this basically just does this down here. It changes the value for summoning to true. So, this was the This This was this. So, it fires through to the server and it will change the next summon value to true as long as summoning is already set to true. So, yeah, some uh clicks onto the next unit that's going to be shown. And this is just some debounds so that you can't just spam it. It'll be 0.5 second debounds. And change it to whatever you want if you wanted to make you wait, like say a second or two seconds or whatever you decide to make it. I'm just going to leave it at 0.5 for now. So, yeah, if player.summon value is equal to true, then you can fire to the server. Quick function to find the thing that you're
>
> `[25:03]` looking for. Uh this video is getting very long, so I have to kind of be brief. Then here is the remove function, which just finds the item using the find item, and then it destroys it. Then this is for tweening. Uh and this tweens the actual model inside of the viewport frame. I'll get to this after uh just these two real quick. Come back to you. These two really quick uh for the actual summoning, so you're going to see summon GUI.background.summon one activated, and then summon 10 activated as well. You send through how many you want to summon, and then [music] the type of summon. So, one is set to uh unit summons. Oh, yeah, but for the actual tweening, we're going to have the model, the position, the rotation, and the time. So, the goal CFrame is all of this. It's going to be a lot to read, but you can see it. We're just going to create a new CFrame for the end position
>
> `[26:04]` that you want the unit to be in. And it's going to be equal to the position that you sent through plus the rotation that [music] you sent through for all the different axes, X, Y, and Z. Then we're going to create a new CFrame value. We're going to do the CFrame.value. And we're going to set it equal to model.GetPivot. Uh when that changes, we're going to do model.PivotTo the CFrame value. So, we're going to pivot the model to the CFrame value for [music] the rotation. And then we're going to create the tween for the actual movement. So, the time is how long you want the tween to take, how long you want it to take between moving there. And the value uh is where you actually want it to move it to. So, the goal CFrame that we're creating up here. When it's completed, we're going to destroy the CFrame, and we're going to play Then we go down to the uh Let me just quickly check. Summon remote, I'll go through this quickly before I go through the item remote. And quick function for removing the
>
> `[27:04]` unit. You can see what it does. So, this is where we fire through inside of the summon handler. And let's see, down here, summon remote fire client. And we're going to send through the player uh and either unit summon finish or whatever the other one was, background effects. What this does is if it's background effects, we're going to create a tween for the lighting, and I'm going to tween the blur to size 24. So, that the background blurs when you actually press summon. And finished is just going to make the blur go back to zero. And of course, you do also want to make the unit preview background visible to false and true. And if you're actually summoning a unit, we're going to fire remove unit. This is going to remove the previous unit that was in. And what remove unit basically does is actually loops through this table here to delete everything that's inside of the table. That's how we're going to do it. So, we're going to store the unit that we just summoned inside of there, so on the next one, you can delete it.
>
> `[28:08]` That's how this works. And yeah, we're just going to clone the unit, and we're going to parent it to the summon GUI unit preview .holder. That's how we're going to show it. And then we're going to do the tween model, which is you can just see over here. These are the values that we want to have for it to show. Uh but you can mess around with these if you wanted to be slightly different, slightly further up, further down. And this is the time, of course. Final function, GUI item remote. We can ignore this because this is for items. But all we need here is the message, the info, and the extra. If the message is remove, then we're going to fire remove object, which is our function up there, to delete the unit. Actually, no, this is to delete the frame. Yeah, this is to delete the frame, which the unit is inside of as well, so it does also delete delete the unit. But if the message is add unit, then same thing as before, we're going to clone the unit. We're going to find inside of the assets, the units, and the
>
> `[29:10]` unit. All right, this clones the the the GUI. This clones the GUI template. Unit clone. Then it puts inside of the unit inventory, which is this. Uh we're going to name it to info.i. Now, info.i is equal to If I find it, over here, info.i is actually equal to the ID. So, each >> [music] >> frame is going to have a unique ID in case you want to find a specific unit. Then we're going to set the text equal to the info's name, which info.name is the actual unit's name. As you can see here name is equal to item and the item is the name. Uh then we're going to clone the unit as well and just put it inside of the new GUI. And of course we're going to tween it as well. But yeah, that is basically it and I did say I was going to show all of the code. So this is the data store code if you want to just look
>
> `[30:11]` at it and copy it. It's up to you. And I think that is everything for things I have to show. If you do want to just copy. Yeah.
