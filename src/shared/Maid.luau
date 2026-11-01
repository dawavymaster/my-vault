--!strict
--[[
	Maid (ReplicatedStorage)
	Owns cleanup tasks and releases them all at once.
	Standards: System/Memory-Management.
]]

export type Task = RBXScriptConnection | Instance | thread | () -> ()

local Maid = {}
Maid.__index = Maid

export type Maid = typeof(setmetatable({} :: { _tasks: { Task } }, Maid))

function Maid.new(): Maid
	return setmetatable({ _tasks = {} }, Maid)
end

-- Adds a task and returns it unchanged, so it can be used inline: `maid:Give(Instance.new(...))`.
function Maid.Give<T>(self: Maid, item: T): T
	table.insert(self._tasks, item :: any)
	return item
end

-- Releases every task in reverse order of setup. The maid can be reused afterwards.
function Maid.Clean(self: Maid)
	local tasks = self._tasks
	self._tasks = {}
	for i = #tasks, 1, -1 do
		local item = tasks[i]
		if typeof(item) == "RBXScriptConnection" then
			item:Disconnect()
		elseif typeof(item) == "Instance" then
			item:Destroy()
		elseif typeof(item) == "thread" then
			if coroutine.status(item) ~= "dead" then
				task.cancel(item)
			end
		else
			(item :: () -> ())()
		end
	end
end

Maid.Destroy = Maid.Clean

return Maid
