---
title: Memory store hash map — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud-services/memory-stores/hash-map.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud-services/memory-stores/hash-map.md
license: CC-BY-4.0 prose; MIT code samples
---

# Memory store hash map

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud-services/memory-stores/hash-map.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Hash maps**, similar to sorted maps, let you store in-memory data as key-value pairs. Unlike sorted maps, they maintain no ordering guarantees. This data structure is useful for cases that require simple data caching and rapid access, such as shared inventories, physical auction houses, and more. Hash maps automatically handle partitioning your data and are very useful if you have more than 1,000 keys. For smaller key spaces, we recommend [sorted maps](sorted-map.md).

## Limits

Hash maps have a key size limit of 128 characters and a value size limit of 32 KB.

Otherwise, hash maps use the same [API request](index.md#api-requests-limits) and [memory quota](index.md#memory-size-quota) limits as the other memory store data structures.

## Get a hash map

To get a hash map, call [MemoryStoreService:GetHashMap()](../../reference/engine/classes/MemoryStoreService.md) with a name for the hash map. The name is global within the game, so you can access the same hash map on any script using this name.

```lua title="Getting a Hash Map"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("HashMap1")
```

After you get a hash map, call any of the following functions to read or write data in it:

<table>
<thead>
  <tr>
    <th>Function</th>
    <th>Action</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[MemoryStoreHashMap:SetAsync()](../../reference/engine/classes/MemoryStoreHashMap.md)</td>
    <td>[Add](#add-or-overwrite-data) a new key or overwrite the value if the key already exists.</td>
  </tr>
  <tr>
    <td>[MemoryStoreHashMap:GetAsync()](../../reference/engine/classes/MemoryStoreHashMap.md)</td>
    <td>[Read](#get-data) a particular key.</td>
  </tr>
	<tr>
    <td>[MemoryStoreHashMap:ListItemsAsync()](../../reference/engine/classes/MemoryStoreHashMap.md)</td>
    <td>[List](#get-data) items in a hash map.</td>
  </tr>
  <tr>
    <td>[MemoryStoreHashMap:UpdateAsync()](../../reference/engine/classes/MemoryStoreHashMap.md)</td>
    <td>[Update](#update-data) the value of a key after retrieving it from a hash map.</td>
  </tr>
  <tr>
    <td>[MemoryStoreHashMap:RemoveAsync()](../../reference/engine/classes/MemoryStoreHashMap.md)</td>
    <td>[Remove](#remove-data) a key from the hash map.</td>
  </tr>
</tbody>
</table>

For in-depth documentation about each function, see [MemoryStoreHashMap](../../reference/engine/classes/MemoryStoreHashMap.md).



All functions accessing data structures in memory stores are asynchronous network calls that might occasionally fail. You should wrap these calls in `LuaGlobals.pcall()` to catch and handle errors, as shown in the code samples.



## Add or overwrite data

To add a new key or overwrite the value of a key in the hash map, call [MemoryStoreHashMap:SetAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) with the key **name**, its **value**, and an **expiration time** in seconds. The memory automatically cleans up once the key expires. The maximum expiration time is 3,888,000 seconds (45 days).

```lua title="Adding Data to a Hash Map"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("HashMap1")

local setSuccess, _ = pcall(function()
	return hashMap:SetAsync("User_1234", 1000, 30)
end)
if setSuccess then
	print("Set succeeded.")
end
```

## Get data

You can either get a value associated with a specific key or get multiple key-value pairs in the hash map.

### Get data with one key

To get a value associated with one key from the hash map, call [MemoryStoreHashMap:GetAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) with the key **name**.

```lua title="Getting a Particular Key from a Hash Map"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("HashMap1")

local setSuccess, _ = pcall(function()
	return hashMap:SetAsync("User_1234", 1000, 30)
end)
if setSuccess then
	print("Set succeeded.")
end

local item
local getSuccess, getError = pcall(function()
	item = hashMap:GetAsync("User_1234")
end)
if getSuccess then
	print(item)
else
	warn(getError)
end
```

### Get data with multiple key-value pairs

To get all the key-value pairs from the hash map as a single operation, call [MemoryStoreHashMap:ListItemsAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) with the desired page size. This function lists all existing keys in a paginated manner. For example, the following code sample retrieves up to 32 items from the hash map.

```lua title="Listing items in a Hash Map"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("HashMap1")

-- Get list of items, 32 items at a time
local success, pages = pcall(function()
	return hashMap:ListItemsAsync(32)
end)
if success then
	while true do
		-- Get the current page
		local entries = pages:GetCurrentPage()
		-- Iterate through all key-value pairs on page
		for _, entry in ipairs(entries) do
			print(entry.key .. " : " .. tostring(entry.value))
		end
		-- Check if last page has been reached
		if pages.IsFinished then
			break
		else
			print("----------")
			-- Advance to next page
			pages:AdvanceToNextPageAsync()
		end
	end
end
```

## Update data

To retrieve the value of a key from a hash map and update it, call [MemoryStoreHashMap:UpdateAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) with the key **name**, a **callback function** to update the key, and an **expiration time** in seconds.

For most games, multiple servers can update the same key concurrently and change the value. As [UpdateAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) always modifies the latest value before updating, you should use it to read the latest value as the input for your callback function.

For example, the following code sample updates the resource count of a resource in a shared inventory. [UpdateAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) ensures that all player contributions will make their way into this shared inventory, even if these contributions are made simultaneously. In this function, it also enforces a max resource count of 500.

```lua title="Updating Resource Count for a Resource in a Shared Inventory"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("ResourceInventory")

local function contributeResources(itemResource, addedCount)
	local success, newResourceCount = pcall(function()
		return hashMap:UpdateAsync(itemResource, function(resource)
			resource = resource or {count = 0}
			resource.count = resource.count + addedCount

			-- ensure we don't exceed the maximum resource count
			if resource.count > 500 then
				resource.count = 500
			end
			return resource
		end, 1200)
	end)
	if success then
		print(newResourceCount)
	end
end
```

The latency for [UpdateAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) is similar to [GetAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) and [SetAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) unless there is contention.

When contention occurs, the system automatically retries the operation until one of these three happens: the operation succeeds, the callback function returns `nil`, or the maximum number of retries is reached. If the system reaches the maximum number of retries, it returns a conflict.

## Remove data

You can use [MemoryStoreHashMap:RemoveAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) for both removing one key from the hash map and deleting all data in a memory store hash map.

### Remove a key

To remove a key from the hash map, call [MemoryStoreHashMap:RemoveAsync()](../../reference/engine/classes/MemoryStoreHashMap.md) with a key **name**.

```lua title="Remove a Key from a Hash Map"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("HashMap1")

local setSuccess, _ = pcall(function()
	return hashMap:SetAsync("User_1234", 1000, 30)
end)
if setSuccess then
	print("Set succeeded.")
end

local removeSuccess, removeError = pcall(function()
	hashMap:RemoveAsync("User_1234")
end)
if not removeSuccess then
	warn(removeError)
end
```

### Delete all data

To delete all data in a hash map, list all your items with [MemoryStoreHashMap:ListItemsAsync()](../../reference/engine/classes/MemoryStoreHashMap.md), then remove them with [MemoryStoreHashMap:RemoveAsync()](../../reference/engine/classes/MemoryStoreHashMap.md).

```lua title="Delete all data in a Hash Map"
local MemoryStoreService = game:GetService("MemoryStoreService")

local hashMap = MemoryStoreService:GetHashMap("HashMap1")

-- Get list of items, 32 items at a time
local success, pages = pcall(function()
	return hashMap:ListItemsAsync(32)
end)
if success then
	while true do
		-- Get the current page
		local entries = pages:GetCurrentPage()
		local removeSuccess = true
		local removeError = nil
		-- Iterate through all key-value pairs on page
		for _, entry in ipairs(entries) do
			print(entry.key .. " : " .. tostring(entry.value))
			removeSuccess, removeError = pcall(function()
				hashMap:RemoveAsync(entry.key)
			end)

			if not removeSuccess then
				warn(removeError)
			end
		end
		-- Check if last page has been reached
		if pages.IsFinished then
			print("Finished deleting all data.")
			break
		else
			print("----------")
			-- Advance to next page
			pages:AdvanceToNextPageAsync()
		end
	end
end
```

Related: [Subject index](../../../Indexes/cloud-services.md) · [Reference home](../../../INDEX.md)
