--!strict
--[[
	DropperRemotes (ReplicatedStorage)
	Registry of every remote the dropper game uses. Server creates them in Init(); clients wait for them in Start().
	Standards: System/Luau-Architecture §1.6 (one registry), System/Security-Standards (payloads are the
	EXPECTED shapes only: the server still type-checks every argument as `unknown`).

	BuyUpgrade   RemoteFunction  Client -> Server  (id: UpgradeId) -> BuyResult
	BallsSpawned RemoteEvent     Server -> Client  (batch: { BallSpawn })   visuals only, never trusted back
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local FOLDER_NAME = "DropperNet" -- must differ from this ModuleScript's name (both live in ReplicatedStorage)
local TIMEOUT = 10

export type BuyResult = { ok: boolean, message: string }

-- One ball as the client needs it. Times are server time (workspace:GetServerTimeNow()).
export type BallSpawn = {
	plot: string, -- plot Model name
	spawnAt: number, -- leaves the DropPoint
	entryAt: number, -- lands on BeltStart
	arriveAt: number, -- reaches BeltEnd and is collected
	value: number,
}

local Remotes = {}

local function folder(): Folder
	local existing = ReplicatedStorage:FindFirstChild(FOLDER_NAME)
	if existing and existing:IsA("Folder") then
		return existing
	end
	local f = Instance.new("Folder")
	f.Name = FOLDER_NAME
	f.Parent = ReplicatedStorage
	return f
end

-- SERVER. Idempotent, does not yield.
function Remotes.createBuyUpgrade(): RemoteFunction
	local f = folder()
	local existing = f:FindFirstChild("BuyUpgrade")
	if existing and existing:IsA("RemoteFunction") then
		return existing
	end
	local r = Instance.new("RemoteFunction")
	r.Name = "BuyUpgrade"
	r.Parent = f
	return r
end

-- SERVER. Idempotent, does not yield.
function Remotes.createBallsSpawned(): RemoteEvent
	local f = folder()
	local existing = f:FindFirstChild("BallsSpawned")
	if existing and existing:IsA("RemoteEvent") then
		return existing
	end
	local r = Instance.new("RemoteEvent")
	r.Name = "BallsSpawned"
	r.Parent = f
	return r
end

-- CLIENT. Yields up to TIMEOUT seconds; nil if missing.
function Remotes.waitFor(name: "BuyUpgrade" | "BallsSpawned"): Instance?
	local f = ReplicatedStorage:WaitForChild(FOLDER_NAME, TIMEOUT)
	return if f then f:WaitForChild(name, TIMEOUT) else nil
end

return table.freeze(Remotes)
