> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Modular Inventory System with DataStore and GUI"
tags: [source/youtube, lesson/video]
original_title: "Build a Modular Inventory System in Roblox Studio (Datastore + GUI + Easy Expansion)"
channel: "@ArTheDev"
platform: youtube
source: https://www.youtube.com/watch?v=RDjsR4iIRlg
date: 2026-04-06
duration: "26:56"
duration_seconds: 1616
video_id: "RDjsR4iIRlg"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "inventory built as reusable modules: an item template module with types, per-player folders in ReplicatedStorage, add, change and remove functions, UpdateAsync saving with autosave, and a GUI that updates from the folders"
---

# Modular Inventory System with DataStore and GUI

From [[@ArTheDev Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=RDjsR4iIRlg) · 2026-04-06 · 26:56

![[ArTheDev-RDjsR4iIRlg-01.jpg|320]]

## Summary

A reusable inventory meant to work across genres. An ItemData module is the template: each item has a Type (Value, Tool or Unit, matching template folders), a ShowInInventory flag and a base amount. A DataStore script requires an Inventory module, loads the player's saved table, builds a folder per player under ReplicatedStorage/PlayerInventories by cloning templates, and saves with `UpdateAsync` in a pcall on leave and on an autosave interval. The Inventory module exposes add, change-value and remove functions used by test buttons and by NPC kills that drop random items. A client script rebuilds the GUI from the player's folder and listens for changes. He notes that changing the DataStore key name effectively wipes everyone's data, and that Studio API access must be on to test saving.

## Key steps

1. ItemData module: `ItemName = { Type = "Value" | "Tool" | "Unit", Show = true/false, Amount = 0 }`, with a template instance for each item under a folder matching its Type.
2. DataStore script: on PlayerAdded, GetAsync the saved table (pcall), then let the Inventory module build `PlayerInventories/<UserId>` with cloned values.
3. Inventory module API: `Add(player, item, amount)`, `Change(player, item, delta)`, `Remove(player, item)`, plus `Serialize(player)` returning a plain table.
4. Save with `UpdateAsync(key, function(old) return newData end)` inside pcall on PlayerRemoving, in an autosave loop, and in `game:BindToClose`.
5. Client: build buttons for items with Show = true, and update on the folder's ChildAdded and ChildRemoved and each value's Changed.
6. Extend later with stack limits, rarity, descriptions, equip or a hotbar, all as new fields in ItemData.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `DataStoreService:GetDataStore`
- `GlobalDataStore:GetAsync / UpdateAsync`
- `Players.PlayerAdded / PlayerRemoving`
- `game:BindToClose`
- `Instance:Clone`
- `Instance.ChildAdded / ChildRemoved`
- `ValueBase.Changed`
- `ModuleScript`

## Gotchas

- Enable Studio access to API services (Game Settings, Security) or DataStore calls fail in Studio.
- Changing the DataStore name or key prefix starts everyone fresh. Version it on purpose and write down the live name.
- Clients can see ReplicatedStorage folders but can't change the server's values. Make every change through server functions.
- Without BindToClose, a server shutdown can drop the last session's changes.

## Example (original Luau, not the creator's code)

```lua
-- Server: inventory module with safe UpdateAsync saving
local DataStoreService = game:GetService("DataStoreService")
local store = DataStoreService:GetDataStore("Inventory_v1") -- never rename casually
local Inventory = {}
local data: { [number]: { [string]: number } } = {}

function Inventory.Load(player: Player)
	local ok, saved = pcall(store.GetAsync, store, "u_" .. player.UserId)
	data[player.UserId] = (ok and type(saved) == "table") and saved or {}
	return ok
end

function Inventory.Add(player: Player, item: string, amount: number)
	local inv = data[player.UserId]
	if not inv or amount <= 0 then return end
	inv[item] = (inv[item] or 0) + amount
end

function Inventory.Remove(player: Player, item: string, amount: number): boolean
	local inv = data[player.UserId]
	if not inv or (inv[item] or 0) < amount then return false end
	inv[item] -= amount
	if inv[item] == 0 then inv[item] = nil end
	return true
end

function Inventory.Save(player: Player)
	local inv = data[player.UserId]
	if not inv then return end
	local ok, err = pcall(store.UpdateAsync, store, "u_" .. player.UserId, function()
		return inv
	end)
	if not ok then warn("save failed", player.UserId, err) end
end

return Inventory
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=0s) Intro
- [0:40](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=40s) Showcase
- [2:42](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=162s) Extra Explanations
- [3:19](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=199s) Like,Sub,Membership
- [3:41](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=221s) Explorer Setup
- [5:53](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=353s) Membership Video
- [6:18](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=378s) Server Scripting
- [22:35](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=1355s) Client Scripting

## Keyframes

_Frames from the video (metadata stripped)._

**[0:48](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=48s)**

![[ArTheDev-RDjsR4iIRlg-01.jpg]]

**[3:49](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=229s)**

![[ArTheDev-RDjsR4iIRlg-02.jpg]]

**[8:34](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=514s)**

![[ArTheDev-RDjsR4iIRlg-03.jpg]]

**[15:54](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=954s)**

![[ArTheDev-RDjsR4iIRlg-04.jpg]]

**[22:43](https://www.youtube.com/watch?v=RDjsR4iIRlg&t=1363s)**

![[ArTheDev-RDjsR4iIRlg-05.jpg]]

## Related

- Profile: [[@ArTheDev Profile]]
- [[YouTube - ArTheDev - Reusable Summoning System with Weighted Rates]]
- [[YouTube - ArTheDev - Ability System from the Ground Up]]
- [[YouTube - ArTheDev - Global Chat Announcements with TextChatService and MessagingService]]

**Skill hubs:**

- Skill - Data Saving
- Skill - UI and GUI
- Skill - Scripting (Luau)

**In the vault:**

- DataStoreService
- DataStore UpdateAsync
- Inventory Design
- Guide - DataStore Save System
- Guide - ProfileStore Save System

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` If you want an inventory system in your game that is actually organized, easy to expand, and works across almost any genre, this is probably one of the cleanest ways to build on in Roblox Studio. In this video, I'll show you how to create a fully modular inventory system with full data store support, GUI updating, and a module-based structure so the main logic stays clean instead of becoming difficult to manage later. The biggest advantage of building it this way is that you aren't making the inventory for one game only, you're making it so it can be reused in any game that you want to make. Once you understand the structure, you can reuse it for survival games, simulator games, RPG systems, trading systems, crafting systems, or almost anything else that needs an item storage. And now to
>
> **[0:40] Showcase**
>
> `[0:41]` quickly showcase, I've set up three buttons here. One button adds an item. This button changes an item's value by an amount that you can change. And this button just completely removes an item. And over here, I've got four dummies. And when I kill one of these, it will randomly drop an item so I can also show that. And show how it can be used in different ways. So, what this does inside of replicated storage, inside of player inventories, it will add a folder for you, and then it will add all of the items that you have. So, I've currently got a save which has a thousand stars, 15 gems, and 10 cash. And if I press all, you can see that it shows up inside of the inventory. Now, you can change what things you want to show up in the inventory and what you don't simply by going inside of the template. And if you change this to true, it will make it show in the inventory. And if you put it back to false, then it will not show up in the inventory anymore. You can see gems doesn't show up anymore. Now, if I press this, it will increase the value by one or by
>
> `[1:43]` however much you want to increase it by. This one just changes it by a set amount. And the number's quite small, so I'm just quickly going to get a new save. So, we'll go to save number eight. And like this, it's going to be a completely fresh save. So, if I press this, it will will add an item. This will change the item's value by whatever you want. Or you can just reduce it as well. And this just completely removes it. Now, if I kill one of these just to test it, I did add a very simple combat system. So, it added a five cash. And cash, it doesn't show in the inventory, but I can check it inside of the replicated storage, player inventories, to me, and then here. So, you can see cash is now five. If I kill this one, it added five stars. And stars does show in the inventory. So, you can see that it got added there. And it's also here as well. So, yeah. And as you already saw, it does have data store. So, if I stop it now, and if I start it again, my data is all still here.
>
> **[2:42] Extra Explanations**
>
> `[2:43]` So, what you can basically do is you can add items, remove items, change data of an item that already exists, the GUI updates, and you have data store. And because it's all modular, you can easily in the future add new features like stack limits, rarities, item descriptions, an equip system, or even a hot bar. A lot of people make the inventory system by putting everything into one script. And while that may usually work at first, later on it will become difficult to expand, debug, or even just connect to other systems. So, in this tutorial, I'll show you a cleaner way to structure it from the start. If you enjoyed the
>
> **[3:19] Like,Sub,Membership**
>
> `[3:20]` video, leave a like and subscribe. And leave a comment if there's any system that you want to see me make in the future. And if you want the full studio file for this system, along with studio files from my other tutorials, consider becoming a channel member since that gives you direct access to all the studio files from my tutorials. So, you can just open it, study it, or just use it. And now let me begin. So, I'm going
>
> **[3:41] Explorer Setup**
>
> `[3:42]` to very quickly go through everything inside of the explorer because there is quite a lot. So, I'm just going to quickly go through it. Local script inside of starter character scripts and starter player scripts. Name them as you see here. Then, we'll skip the GUI for now. I'll come back to this after I've gone through everything else. Inside of server script service, you want You don't need the combat, but you do want a server script for data store. And inside of it, you want a module script called inventory. Replicated storage, you want these three folders. And you want this module script. Inside of remotes, you want these remotes. You can ignore the combat one. And inside of this folder, you want four more folders as you can see here. And you want these two match what will be inside of this module script. I'll show you later. And inside of the GUI, I'll come back to this in a minute as well. So, for the GUI, you just want a screen GUI. And then you want a frame. And I'm going to make this visible real quick.
>
> `[4:42]` Obviously, you can change this however you want. But, inside of the frame, you want UI grid layout. And here is where when we go back up to the inventory template, the folder for GUI, here is what we're going to clone inside of the GUI. So, we're going to drag this inside of here. And this is pretty much what's going to be cloned every time you add a new item. So, for the item clone, you just want it to be a text label. And then you want another text label for the amount down here. Make sure everything's named properly. But if you understand what you're doing, you can add other things like you can add description, you can add some other buttons like equip if you want to add that. But this is the base idea. And you can ignore the unit inventory. My next video will actually be about making a summoning system. And I will go through how to incorporate that into this to do a unit inventory as well. A tower defense type summoning system. Or you can use it for a simulator and such. Yeah, put that back inside of the GUI, inside of the inventory template.
>
> `[5:42]` And I'm going to make this invisible again real quick. And now I'm going to get into the scripts. But really quick, a message about channel membership. If you're trying to
>
> **[5:53] Membership Video**
>
> `[5:54]` learn scripting faster and want a bit more guidance, the channel membership might be perfect for you. There are three tiers depending on how much support you want. The first tier is a cheaper option for people who just want some casual support. You can ask scripting questions and get help if you're stuck. The second tier is focused on tutorials on this [music] channel. You get extra code and additional help for the systems that I show in my videos. And the third tier gives you the full scripts from my tutorials along with extra tips and explanations that don't always make it into the videos.
>
> **[6:18] Server Scripting**
>
> `[6:18]` So, what I mentioned before, inside of the module script called item data in replicated storage, open that up. Inside of here is basically the template for everything that we're going to have inside of the game. As you can see, we've got cash, gems, stars, burger, and then some units. I added this as an example for tools. And I'll show you later on if you want to add tools as well. But yeah, what you need to have is the name of the thing. Then the curly brackets for the information of it. And inside of the information, you want to have type. And there are three types, value, tool, and unit, which correspond to these folders, value, tool, and unit. So, you want the type to be equal to value if it's value, tool for a tool. And if you want a unit or anything extra, you can just change this and then add a new folder inside of here. The next thing, inventory. As I mentioned in the showcase, if you change this to true, it will show up inside of
>
> `[7:20]` your actual GUI inventory. If you leave it as false, it will not. And the amount is just the base value that this would have. So, zero for everything. And make sure everything's named according to how it is inside of here because all of these are basically just things that you're going to clone when you set the data. That's what these are for. So, everything needs to be named accordingly, stars, stars, gems, and so on and so on. But yeah, next we're going to go into the actual data store. So, we can close that cuz we're finished with that. Now, you go to server script service, data store. And this is the data store script. At the top, we obviously want data store service. And also, since you're doing a data store, open a file, go to experience settings, go to security, and turn on this. Because if you don't have this, you won't be able to do data stores. So, that's the data store. Then we want the player service. Then we're going to require the
>
> `[8:21]` inventory module, which is inside of the data store. Next, we get the actual player data. So, this is going to be the actual save for the data. And if you change this, it's going to completely change all the player's data. For example, if I press play right now, you can see that my current data is this. If I change this to player data eight, everything's set to blank. And now if I go back to seven, you can see that I have all the information that I had before. So, you want to make sure that you never forget what this is if you decide to start changing it. So, never forget what the main one is for your game. And then the auto save interval is self-explanatory. Then we've got the function to actually save the player data. So, this is going to be fired when the player leaves or every auto save interval. Inside of here, we want the inventories, which is the inventory module. send inventory.
>
> `[9:21]` You'll understand what this means when I get to the module. Then the inventory is equal to inventories, player.user ID. Or a blank if there's no there's no data. Then here we do a pcall to obviously update the data, which is success, error. is equal to pcall function. Then we do player data, which is our data up here. Update async, which is kind of just the better one. And here is what we update. So, we're going to do player.user ID. That's what we're updating. Comma function, all data, and then we're going to return the inventory is equal to the inventory, which pretty much just means we're going to set the data. If it's a success, then we will just print it. You don't need to have this really. It's not important for the actual game. This is just for you to know when you're testing. Now, when the player is added, we will make a blank table called loaded data, and this is important because we're going to send this into the module
>
> `[10:21]` later to actually update your data. Visually update your data. Same thing here. We do pcall, but this time it's for get async, which is to get your data that's inside of the data store at the top here. So, we're going to get the data. If it's a success and the data is there and so on, then look loaded data is going to be equal to the data.inventory. So, the table that we added up here is going to be equal to the data that we got from this pcall. If not, set blank, man, it will just leave it as a blank table. If it's a new player or if it's a new data store, for example. And then we will fire the load data function inside of the module. I will get to that as well. Then, of course, when the player leaves, we're going to fire the save player function. And inventory module send inventory uh player user ID is equal to nil, so we can just clear out the
>
> `[11:22]` inventory inside of the module script. I'll also have to get there and show what that means. Then here we have the auto save. So, task.spawn is basically to make sure that this this loop will not interfere with the thing after it or anything else really. Uh while true, so we're going to just do a while loop, and it's going to wait to the auto save interval, which is set to 300 seconds right now, but you can change it to whatever you want. Then we do a for loop. So, for basically every player in the server, we will do save player. Then this is for studio only because inside of studio data doesn't always really save cuz studio just works a bit differently. So, this is just makes you wait 2 seconds before it actually stops the studio session. You don't really need to actually have this for the game itself. Cuz it won't affect the game by itself. Close this for studio. Now, we're going to go inside of the module script. So, what these functions before mean or meant was module.sendinventory
>
> `[12:23]` basically just return the inventories. Why do you want to do this? Because this variable at the top here is going to store every player's inventories. This is where you actually store the player inventories live in the game, so you can interact with them and change some values and stuff because we have the add item function, remove item, change item, and of course the load data one. So, we're going to fire the send inventories back inside of here uh for up here. So, when we save in the data, we're going to know what the player's current data is. That's what that's for. And this down here, when we set it to nil, is to clear out this table, so when the player leaves, it actually clears out the table and it doesn't just keep stacking up for every player and then you have memory leaks and issues. So, yeah, that's what this send inventory function is for. Now, find item, this is just a quick helper function to find an item inside of the item data,
>
> `[13:25]` which is this. And of course, at the top here you have replicated storage, GUI remotes, uh the the other GUI remote, which is not for setting data. Though, I don't actually remember if I use this one. I'll find out when I get there. And the item data, which is required replicated storage.itemdata, which is this module. Then we've got the folder inventory, which is replicated storage.playerinventories, which is this. This is the folder that we're going to uh throw all physical copies of the data when we load the data. And we want to do this because if we have in a local script, for example, something that we need to find out what what a current value is to change something on a local script, for example, maybe for GUI or something of that sort, and it doesn't interact with this inventory module, then we need to have a physical copy so we can check that from the client. Because these fire to the client for the
>
> `[14:26]` GUI, yes, but only if you add an item, change data, or remove an item. So, I'm going to quickly go through the load data function first because this is the main thing that happens after you join. So, what do we have inside of here? Player, comma data set. Data set is equal to Let's go back here. The loaded data. So, when the player is added, it will get the current data that is inside of the data store, and then it will send that through to the inventory module. So, now we can set the inventories up here. Player user ID, of course, so it's for you specifically. We're going to set that equal to the current data that you have saved or if you had nothing, a blank table. Then we create a new folder inside of the folder inventory, which is over here, and we're going to set it equal to your name. Then we're going to loop inside of the inventories, which is this table up here.
>
> `[15:26]` Player user ID, so for every item that you have inside of your data store, we're going to get the item info, which is going to be equal to the item data, which is this module. Then the item name. So, for every item that you have inside of your player inventory, we're going to find the corresponding item inside of this module. If it's not in there, then warn and so on, continue. Then here we check what type it is. So, if the item inside of your inventory is a tool, we can do something different. If it's a value, we can do something different. And if it's a unit, we can do something different as well, but I didn't add that since I'm going to have a separate video for that. So, if you do have a tool that you want to clone, then you can see that it does that right here. For example, we go inside of inventories uh template tool, we have a burger here. I never actually added a burger, but let's just say you do have a burger. Uh you'd have to add a burger through some other method, and if it's inside of your data store, then
>
> `[16:27]` it will actually load this burger into your backpack. I'm not going to really get too into that because it's self-explanatory. But the main the main chunk is the value part. So, template, as you have down here as well, is replicated storage.inventorytemplate in here. The value because this is the value chunk. FindFirstChild item name. So, whichever one you're currently on, it will find the corresponding one inside of here, and it will clone it. So, if if it's there, it will clone it, and it will put it inside of your folder that you've created inside of player inventories up here. Then if item info.inventory, meaning if it's got this to true, then it will fire to the client [music] for the GUI. I'll get back to this when I'm finished going through the other functions. [music] But this is how we're going to make the GUI actually update uh when you first join. The tool one is very simple except there's no GUI update because it's a
>
> `[17:29]` tool. So, we'll just close this. So, that's how the load data function works. Then we're going to go through the add item. So, this is the other main one. All of these are main ones, to be fair. But what we need to have inside of here is player, comma item, comma amount. So, the player is obviously so we know who we're adding the item to. The item is the item's name. The amount is how much you want to add. If the amount is less than or equal to zero, then it will return end because you need to have an amount. Otherwise, it's not going to work. And then we're going to find the item info through this. So, we're going to just quickly get the corresponding one inside of here. Then if not inventories.player.userId, then it will make a blank one for you. Then local inf is going to be inventories.player.userId. Here we're going to check if the item is already inside of your inventory. If it is, then it will just update the amount to plus equals the amount. If not, then we will add that inside of our
>
> `[18:31]` inventory for the item, and the amount will be equal to the amount that we set inside of here. And the rest down here is for actually the visual side. So, you can kind of just read through this. It's similar to what we had before where we find the folder. If the folder is not there, then we're going to clone it from the temp uh the inventory template. If it is there, then we're just going to change the value. And of course, if it's the inventory, we're going to fire to the client again for the GUI. Just in case you don't remember what I what that means, it means if this is true. Next, we've got the remove item function. This one's the simplest of them. We do some checks at the top. Uh we just need the player and the item cuz this only removes the item. It doesn't like minus one or anything like that. It just removes it completely. So, the same checks as before. Then we get the inventory, same as before inside of the add item. Then we just do inf.item nil.
>
> `[19:32]` So, inside of the table, the item that we are looking for is just going to be equal to nil. Then we're going to find the item inside of the folder. So, we're going to do folder inventory.player.name.FindFirstChild item. Destroy. We're just going to remove it inside of the folder over here, and we're going to check if the item itself uh has the in value. If it does then we're going to fire to the client remove to remove it from the GUI. Next we got the change item data function. Same as the add item one we want the player the item and the data that what this one's a bit different actually but I'll show you how to actually use these after I'm done going through this. Same as before same as before. If the data dot type is equal to equal to add then we will go through the table and find the amount and we're going to do plus equals however much is inside of the data dot amount.
>
> `[20:32]` If it's subtract same thing if it's set then it will just set it. Then same as before we want to go find a folder we're going to change the folder value. But we're only going to set it equal to the amount we're not going to do any minors or plus or anything like that because this would have already happened so it would have already updated it to what we want it to be so we don't need to do any of this for the folder side. We're going to do find item again. And if it's inside of the inv of course we're going to fire back to the client to update the value. And now let me actually show you how you use these functions. So I've got these parts here I'll open this one up. This part here I made it so it yeah this one is for the change item data which would be this one. So what this data means is this table here so when I'm reference type and amount it basically means like a data dot type
>
> `[21:32]` it just means this and data dot amount means this. So that's what it means so change this to add subtract or set and the amount you change it to the amount of course. For the add item function it's just this it's simple the player the item and then the amount so that simple and this one is the remove one. It's also very simple you just do player stars. This is how simple it is if you want to add items in the future you just require the module and then you do the module dot whichever one you want remove item add item change value and everything else updates. It's wonderful. And these are they just use the same thing as well. But yeah now for the actual GUI part this would be inside of the uh well you don't actually need this one this is for the combat system so you can ignore this one. But inside of the starter character scripts
>
> `[22:33]` we've got the GUI side of things. So
>
> **[22:35] Client Scripting**
>
> `[22:35]` this is for making the inventory actually show up. Uh you can just look through this this isn't really the main part but I made it to R for the item inventory. Uh but yeah at the top here we want the services replicate storage and user input service. Keep in mind user input service is for mainly keyboard and stuff so you might want to change this I just did this as a test. Then we want the two remotes we want the player which is the local player the character which is the player dot character or player dot character added weight and then the inventory GUI which is going to be equal to the player wait for child player GUI dot inventory which basically just means this screen GUI over here. That's what that means. So find item same similar function to the one from before but in this case we want to find the location and the item because this one loops through everything inside of the location. So for example we're going to look inside of the inventory screen GUI here
>
> `[23:37]` and we're going to get the sentence so we're going to get everything inside of it excluding these two frames because they would be children not descendants and we do if the name is equal to equal to the item then we're going to return the item. And this is going to be useful to slim down some of the code later. So the function for removing an object is similar because we're actually just going to use the find item function to find the item and if the item is there then we're going to destroy it. Now the two GUI functions are relatively simple. So going back to this let's use the add item one as an example let's go back down. So what we send through is the GUI in the GUI item remote we're going to send through the player which you can kind of just ignore then we're going to send through add which is for the message add is the message so if you wanted to remove you type remove otherwise you can type whatever else you want and it will add. The next we've got this table here which I is equal to the item
>
> `[24:38]` V is equal to the inventory item and this basically just means I is the item's name V is the item's info. And now we're going to do info dot I info dot V similar to inside of the here similar to here. But yeah inside of here we're going to check if the message is remove if it's remove then we're going to just fire remove object it's quite simple. If not then we're going to need to add something to the GUI. So what we do is we loop inside of the inventory GUI get descendants and we do if the V dot name is equal to info dot I and you know you could have just used this but it's too late for that now. This does still do the job. But we're going to find the V dot name we're going to find the V which is basically the item that we're looking for relative to the info that we sent through. So let's say we
>
> `[25:39]` want to add uh stars we're going to loop through unit item inventory and see if stars is in there. If it is then we're just going to update the text of the amount to RP the player inventories. This is where we actually use the folder here that we update. And we're going to find the player's name then the stars in this case then the value and we're going to update the text to that. If the GUI isn't already inside of there then we're just going to clone it from the GUI item clone and we're going to set the parent to the inventory GUI dot item inventory. Then we're going to just set the name and the text and make sure the name is also info dot I for when you want to destroy it because you're finding the corresponding name and then you just set the amount dot text to the same thing as up here. And now this one here is for just setting data
>
> `[26:41]` so it's basically the same thing as this but uh you might want to have some extra other things that happen GUI side when you're setting data so it's good to have a separate remote for that. But yeah that's actually basically everything.
