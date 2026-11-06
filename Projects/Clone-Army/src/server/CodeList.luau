--!strict
--[[
	CodeList (ServerScriptService, NOT replicated) - redeemable codes.
	Server-only so unannounced codes can't be read by exploiters. Keys are UPPERCASE letters and
	digits (RetentionConfig.normalizeCode). Each player can redeem each code once.

	Fields:
	  eggs     coins worth this many eggs of the player's current zone
	  egg      true = also a free vault egg from their current zone
	  expires  unix time after which the code stops working (nil = never)

	To add a code: add a line, rebuild, publish. To retire one: set `expires` to a past time
	(keep the line so the "already redeemed" history still makes sense).
]]

export type Code = { eggs: number, egg: boolean?, expires: number? }

local CodeList: { [string]: Code } = {
	LAUNCH = { eggs = 10, egg = true },
	CLONES = { eggs = 5 },
	-- Example of a time-limited code (expired; kept as a template):
	BETA = { eggs = 3, expires = 1790000000 },
}

return table.freeze(CodeList)
