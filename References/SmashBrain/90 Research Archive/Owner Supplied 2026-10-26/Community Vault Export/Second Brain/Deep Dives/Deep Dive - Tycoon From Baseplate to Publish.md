> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/project, genre/tycoon]
created: 2026-10-23
---
# Deep Dive - Tycoon From Baseplate to Publish

**What this is:** a full worked project. You'll build a small but complete tycoon: claim a plot, droppers make ore, a collector turns ore into Cash, buttons buy more stuff, a 2x Cash game pass, a reset when the owner leaves, and publishing.
**Time:** one weekend for a first version. All code below is original and runs server-side.

## 0. The plan (what makes it a tycoon)
Core loop: **earn → buy → earn faster**. Every purchase should make income go up or unlock the next purchase. The genre deep dive covers retention and monetization: [[Deep Dive - Genre Design Breakdown]].

## 1. Blank baseplate → plot layout
1. Studio → New → **Baseplate**.
2. In Workspace, make a Folder named `Tycoons`. Inside it, make a Model named `Tycoon_A` and give it a **number attribute** `OwnerId = 0`.
3. Inside `Tycoon_A`, add:

| Child | Type | Purpose |
|---|---|---|
| `Floor` | Part, Anchored | the plot (e.g. 60×1×60) |
| `ClaimPad` | Part + a `ProximityPrompt` inside | "Claim tycoon" |
| `Buttons` | Folder | buy buttons (Parts) |
| `Items` | Folder | everything that can be bought, named to match buttons |
| `Collector` | Part, Anchored | ore that touches it turns into Cash |
| `Drops` | Folder | ore lives here while it exists |

4. Each **button** is a flat neon Part with attributes:
   - `Price` (number), e.g. 0 for the first dropper
   - `Unlocks` (string): the name of an Item, e.g. `Dropper1`
   - `Requires` (string, optional): an Item name that must be bought first, e.g. `Dropper1`. Leave empty for starting buttons.
5. Each **dropper** Item is a Model containing a Part named `DropSpawn` with attributes `DropValue` (e.g. 5) and `Interval` (e.g. 2).
6. **Conveyor:** an anchored Part with `AssemblyLinearVelocity` set (e.g. `Vector3.new(0, 0, -8)`) carries anything resting on it. (The docs describe this conveyor behavior on the older `Velocity` property; `AssemblyLinearVelocity` is its replacement.) Point it at the Collector.
7. When the first plot works, duplicate `Tycoon_A` → `Tycoon_B`, `Tycoon_C` and move them apart.

Tip: tag nothing yet. Folders plus attributes keep this beginner-friendly. When you have many tycoons, see Guide - CollectionService Tags.

## 2. Leaderstats and the game pass (Script in ServerScriptService)
```lua
local Players = game:GetService("Players")
local MarketplaceService = game:GetService("MarketplaceService")

local DOUBLE_CASH_PASS = 0 -- put your pass id here

local function setMultiplier(player: Player)
	local ok, owns = pcall(function()
		return MarketplaceService:UserOwnsGamePassAsync(player.UserId, DOUBLE_CASH_PASS)
	end)
	player:SetAttribute("CashMultiplier", if ok and owns then 2 else 1)
end

Players.PlayerAdded:Connect(function(player)
	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	local cash = Instance.new("IntValue")
	cash.Name = "Cash"
	cash.Parent = stats
	stats.Parent = player
	setMultiplier(player)
end)

-- Bought in-game: apply right away instead of waiting for a rejoin
MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player, passId, wasPurchased)
	if wasPurchased and passId == DOUBLE_CASH_PASS then
		player:SetAttribute("CashMultiplier", 2)
	end
end)
```
Showing the purchase prompt from a shop button: Guide - Game Passes and Developer Products Shop.

## 3. The tycoon script (same or second server Script)
```lua
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")
local Debris = game:GetService("Debris")

local tycoons = workspace:WaitForChild("Tycoons")
local templates = {} -- untouched copies used for resets
local cleanups = {}

local function getCash(player)
	local stats = player:FindFirstChild("leaderstats")
	return stats and stats:FindFirstChild("Cash")
end

local function setupTycoon(tycoon: Model)
	-- Park everything that must be bought in ServerStorage (clients can't see it)
	local lockedItems = Instance.new("Folder")
	lockedItems.Name = tycoon.Name .. "_LockedItems"
	lockedItems.Parent = ServerStorage
	local lockedButtons = Instance.new("Folder")
	lockedButtons.Name = tycoon.Name .. "_LockedButtons"
	lockedButtons.Parent = ServerStorage

	for _, item in tycoon.Items:GetChildren() do
		item.Parent = lockedItems
	end
	for _, button in tycoon.Buttons:GetChildren() do
		if (button:GetAttribute("Requires") or "") ~= "" then
			button.Parent = lockedButtons
		end
	end

	-- Droppers start working as soon as they're bought
	local function runDropper(spawnPart: BasePart)
		local value = spawnPart:GetAttribute("DropValue") or 1
		local interval = spawnPart:GetAttribute("Interval") or 2
		while spawnPart:IsDescendantOf(tycoon) do
			local ore = Instance.new("Part")
			ore.Size = Vector3.new(1, 1, 1)
			ore.CFrame = spawnPart.CFrame * CFrame.new(0, -1.5, 0)
			ore:SetAttribute("Value", value)
			ore.Parent = tycoon.Drops
			Debris:AddItem(ore, 15) -- stuck ore cleans itself up
			task.wait(interval)
		end
	end

	tycoon.Items.ChildAdded:Connect(function(item)
		local spawnPart = item:FindFirstChild("DropSpawn", true)
		if spawnPart then
			task.spawn(runDropper, spawnPart)
		end
	end)

	-- Buttons: owner only, server checks the price
	local function hookButton(button: BasePart)
		local used = false
		button.Touched:Connect(function(hit)
			if used then return end
			local player = Players:GetPlayerFromCharacter(hit.Parent)
			if not player or player.UserId ~= tycoon:GetAttribute("OwnerId") then return end
			local cash = getCash(player)
			local price = button:GetAttribute("Price") or 0
			if not cash or cash.Value < price then return end

			used = true
			cash.Value -= price
			local unlocks = button:GetAttribute("Unlocks")
			local item = lockedItems:FindFirstChild(unlocks)
			if item then
				item.Parent = tycoon.Items
			end
			button:Destroy()

			for _, nextButton in lockedButtons:GetChildren() do
				if nextButton:GetAttribute("Requires") == unlocks then
					nextButton.Parent = tycoon.Buttons
					hookButton(nextButton)
				end
			end
		end)
	end
	for _, button in tycoon.Buttons:GetChildren() do
		hookButton(button)
	end

	-- Collector: ore → Cash for the owner
	tycoon.Collector.Touched:Connect(function(hit)
		local value = hit:GetAttribute("Value")
		if not value or hit.Parent ~= tycoon.Drops then return end
		hit:Destroy()
		local owner = Players:GetPlayerByUserId(tycoon:GetAttribute("OwnerId"))
		local cash = owner and getCash(owner)
		if cash then
			cash.Value += value * (owner:GetAttribute("CashMultiplier") or 1)
		end
	end)

	-- Claiming: one tycoon per player
	local prompt = tycoon.ClaimPad.ProximityPrompt
	prompt.ActionText = "Claim"
	prompt.ObjectText = tycoon.Name
	prompt.Triggered:Connect(function(player)
		if tycoon:GetAttribute("OwnerId") ~= 0 then return end
		for _, other in tycoons:GetChildren() do
			if other:GetAttribute("OwnerId") == player.UserId then return end
		end
		tycoon:SetAttribute("OwnerId", player.UserId)
		prompt.Enabled = false
	end)

	cleanups[tycoon.Name] = function()
		lockedItems:Destroy()
		lockedButtons:Destroy()
	end
end

for _, tycoon in tycoons:GetChildren() do
	templates[tycoon.Name] = tycoon:Clone() -- copy BEFORE setup changes it
	setupTycoon(tycoon)
end

-- Owner left: swap in a fresh copy of the plot
Players.PlayerRemoving:Connect(function(player)
	for _, tycoon in tycoons:GetChildren() do
		if tycoon:GetAttribute("OwnerId") == player.UserId then
			local name = tycoon.Name
			cleanups[name]()
			tycoon:Destroy()
			local fresh = templates[name]:Clone()
			fresh.Parent = tycoons
			setupTycoon(fresh)
		end
	end
end)
```

### Why it's built this way
- **Everything is server-side.** Buttons, prices and Cash never trust the client, so there's nothing to exploit with a fake RemoteEvent. If you add a GUI shop later, follow Guide - RemoteEvent Security and Server Validation.
- **Locked items sit in ServerStorage**, not just made invisible, so clients can't see or touch them.
- **`used` flag** stops one touch from buying twice (Touched fires many times).
- **`Debris:AddItem`** stops ore from piling up and lagging the server.
- **Reset by cloning a template** is simpler than undoing every purchase by hand.

## 4. Saving progress
Save two things: `Cash` and a list of bought `Unlocks` names. When the player claims a plot, replay those unlocks with no charge (move each item out of `lockedItems` and reveal the next buttons). For the saving layer, use Guide - ProfileStore Save System, or learn the mechanics in [[Deep Dive - DataStore Session Locking and Retries]].

## 5. A developer product (optional)
A "+5,000 Cash" product goes through `MarketplaceService.ProcessReceipt`. Grant the Cash first, **then** return `Enum.ProductPurchaseDecision.PurchaseGranted`. If you can't grant (player gone, data not loaded), return `NotProcessedYet`. Roblox calls it again the next time they join or buy. The full pattern is in Guide - Game Passes and Developer Products Shop. Newer API: `MarketplaceService:BindReceiptHandler` can route specific product ids to their own handlers. It falls back to `ProcessReceipt` when no handler matches.

## 6. Test
- **Play** (F5) to test alone.
- Test tab → **Server & Clients** with 2 clients, then Play: check that two players get different plots, that a player can't use someone else's buttons, and that leaving resets the plot.
- Check the Output window for errors after every purchase.

## 7. Polish checklist
- Button colors: green = affordable, red = too expensive (update from the server when Cash changes, or on the client by reading leaderstats).
- A floating price label on each button (BillboardGui).
- Sounds on purchase and on collect.
- An upgrade to the Collector (e.g. "Collector x2") so late purchases still feel big.
- Income per second shown somewhere. Players love seeing the number go up.

## 8. Publish (from the official publishing docs)
1. **File → Publish**. Fill in name, genre, description, icon and thumbnail → Save. The game is now in the cloud but **private** (only you and people with edit access).
2. Turn on **Game Settings → Security → Enable Studio Access to API Services** if you save data and want to test it in Studio.
3. To go live, File → Publish again → complete the content-maturity question → Publish. Release requirements (as of the docs checked 2026-10-23): an account in good standing that's at least 2 days old, plus an **age check**. Releasing to **all ages** (including Kids/Select) needs extra steps: verification, 2FA, either a Roblox Plus/Premium subscription for 2 months or a refundable fee, and passing an evaluation.
4. Audience settings live in **Creator Dashboard → your game → Publish settings → Manage Audience**.
5. Thumbnails and icon tips: h_publishing_flow_reach.

## Practice tasks
1. Add a "Rebirth" button that resets the plot for a permanent +25% multiplier.
2. Add a second floor that unlocks after 10 purchases.
3. Add the saving layer from step 4.

## Related
- Skill - Game Design
- Skill - Monetization
- Guide - Leaderstats and Leaderboards
- Guide - ProximityPrompts
- Guide - Game Passes and Developer Products Shop
- a_classic_genre_layouts
- [[Deep Dives Index]]

## Sources
- https://create.roblox.com/docs/reference/engine/classes/MarketplaceService (UserOwnsGamePassAsync, PromptGamePassPurchaseFinished, ProcessReceipt, BindReceiptHandler)
- https://create.roblox.com/docs/reference/engine/enums/ProductPurchaseDecision
- https://create.roblox.com/docs/production/monetization/passes
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt
- https://create.roblox.com/docs/reference/engine/classes/BasePart (Touched, AssemblyLinearVelocity)
- https://create.roblox.com/docs/reference/engine/classes/Players (GetPlayerFromCharacter, GetPlayerByUserId)
- https://create.roblox.com/docs/reference/engine/classes/Instance (attributes, FindFirstChild recursive, IsDescendantOf, ChildAdded)
- https://create.roblox.com/docs/reference/engine/classes/Debris
- https://create.roblox.com/docs/studio/testing-modes (Server & Clients)
- https://create.roblox.com/docs/production/publishing/publish-games-and-places
- https://create.roblox.com/docs/cloud-services/data-stores
