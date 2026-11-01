--!strict
--[[
	Runtime (StarterPlayerScripts) — the only client Script.
	Requires every ModuleScript in StarterPlayerScripts.Controllers, runs Init() on all (no yields),
	then Start() on each in its own thread.
	Standards: Luau-Architecture §1.3, §1.5, §2.
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local log = Logger.new("Runtime.client")

type Module = { Init: ((self: any) -> ())?, Start: ((self: any) -> ())? }

local modules: { [string]: Module } = {}
for _, child in script.Parent:WaitForChild("Controllers"):GetChildren() do
	if child:IsA("ModuleScript") then
		modules[child.Name] = require(child) :: any
	end
end

for name, module in modules do
	local init = module.Init
	if init then
		local ok, err = xpcall(function()
			init(module)
		end, debug.traceback)
		if not ok then
			log:Critical("Init", `{name}.Init failed: {tostring(err)}`, "GEN_000")
			error(`[Runtime] {name}.Init failed`)
		end
	end
end

for name, module in modules do
	local start = module.Start
	if start then
		task.spawn(function()
			local ok, err = xpcall(function()
				start(module)
			end, debug.traceback)
			if not ok then
				log:Critical("Start", `{name}.Start failed: {tostring(err)}`, "GEN_000")
			end
		end)
	end
end
