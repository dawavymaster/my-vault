--!strict
--[[
	RetentionConfig (ReplicatedStorage)
	Pure rules for the daily login streak and code input. The code LIST is server-only
	(src/server/CodeList.luau) so unannounced codes never reach clients.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/RetentionConfig.spec.luau
]]

local RetentionConfig = {}

RetentionConfig.DAY_SECONDS = 86400
RetentionConfig.CYCLE = 7
-- Coins per streak day, in "eggs of your current zone" (scales with progress).
RetentionConfig.DAILY_EGGS = table.freeze({ 1, 2, 3, 4, 5, 7, 12 })
-- Streak days that also drop a free vault egg from your current zone.
RetentionConfig.DAILY_FREE_EGG = table.freeze({ [3] = true, [7] = true } :: { [number]: boolean })
RetentionConfig.MAX_CODE_LENGTH = 32
RetentionConfig.MAX_REDEEMED = 100 -- remembered per profile

-- UTC day index for a unix time.
function RetentionConfig.dayNumber(unixTime: number): number
	return math.floor(unixTime / RetentionConfig.DAY_SECONDS)
end

-- Can the player claim today, and which streak day (1..CYCLE) would it be?
-- lastDay 0 = never claimed. Claiming on consecutive days continues the streak (wrapping after
-- CYCLE); a missed day restarts it at 1.
function RetentionConfig.claimState(lastDay: number, streak: number, today: number): (boolean, number)
	if lastDay > 0 and today <= lastDay then
		return false, streak
	end
	if lastDay > 0 and today == lastDay + 1 then
		return true, (math.max(0, streak) % RetentionConfig.CYCLE) + 1
	end
	return true, 1
end

function RetentionConfig.dailyCoins(streakDay: number, eggCost: number): number
	local eggs = RetentionConfig.DAILY_EGGS[math.clamp(streakDay, 1, RetentionConfig.CYCLE)]
	return math.floor(eggs * math.max(0, eggCost))
end

function RetentionConfig.dailyEgg(streakDay: number): boolean
	return RetentionConfig.DAILY_FREE_EGG[streakDay] == true
end

-- Uppercased, trimmed code if it is 1..MAX_CODE_LENGTH letters/digits; nil otherwise.
function RetentionConfig.normalizeCode(raw: unknown): string?
	if typeof(raw) ~= "string" or #raw > RetentionConfig.MAX_CODE_LENGTH * 2 then
		return nil
	end
	local code = string.upper((string.gsub(raw, "^%s*(.-)%s*$", "%1")))
	if #code == 0 or #code > RetentionConfig.MAX_CODE_LENGTH or string.find(code, "[^%w]") then
		return nil
	end
	return code
end

return table.freeze(RetentionConfig)
