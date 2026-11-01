--!strict
--[[
	Remotes (ReplicatedStorage)
	Single registry of every RemoteEvent/RemoteFunction name, kind and direction.
	Services create remotes in Init() via Remotes.create; Controllers fetch them in Start() via Remotes.waitFor.
	Standards: System/Luau-Architecture §1.6; System/Security-Standards §1–§3 (payloads below are
	the *expected* shapes only — servers still type-check every argument as `unknown`).

	Adding a remote: add a row to DEFINITIONS, then create it in the owning Service's Init().
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local FOLDER_NAME = "Remotes"
local DEFAULT_TIMEOUT = 10

export type RemoteName =
	"RequestIslandTierUnlock"
	| "CrewSendInvite"
	| "CrewInviteResponse"
	| "CrewLeave"
	| "CrewInviteReceived"
	| "CrewStateChanged"

export type Kind = "Event" | "Function"
export type Direction = "ClientToServer" | "ServerToClient"

export type Definition = {
	kind: Kind,
	direction: Direction,
	owner: string, -- Service that creates and handles it
	payload: string, -- documentation of expected args
}

local DEFINITIONS: { [RemoteName]: Definition } = {
	RequestIslandTierUnlock = {
		kind = "Function",
		direction = "ClientToServer",
		owner = "ProgressionService",
		payload = "() -> UnlockResult",
	},
	CrewSendInvite = { kind = "Event", direction = "ClientToServer", owner = "CrewService", payload = "(target: Player)" },
	CrewInviteResponse = {
		kind = "Event",
		direction = "ClientToServer",
		owner = "CrewService",
		payload = "(inviterUserId: number, accepted: boolean)",
	},
	CrewLeave = { kind = "Event", direction = "ClientToServer", owner = "CrewService", payload = "()" },
	CrewInviteReceived = {
		kind = "Event",
		direction = "ServerToClient",
		owner = "CrewService",
		payload = "(inviterUserId: number, inviterName: string)",
	},
	CrewStateChanged = { kind = "Event", direction = "ServerToClient", owner = "CrewService", payload = "(state: CrewState)" },
}

local Remotes = {}

function Remotes.getDefinition(name: RemoteName): Definition
	local def = DEFINITIONS[name]
	assert(def, `Remotes: unknown remote '{name}'`)
	return def
end

function Remotes.isKnown(name: string): boolean
	return DEFINITIONS[name :: RemoteName] ~= nil
end

function Remotes.names(): { RemoteName }
	local list: { RemoteName } = {}
	for name in DEFINITIONS do
		table.insert(list, name)
	end
	table.sort(list)
	return list
end

local function getOrCreateFolder(parent: Instance): Folder
	local existing = parent:FindFirstChild(FOLDER_NAME)
	if existing and existing:IsA("Folder") then
		return existing
	end
	local folder = Instance.new("Folder")
	folder.Name = FOLDER_NAME
	folder.Parent = parent
	return folder
end

-- SERVER ONLY. Idempotent: returns the existing remote if already created. Does not yield (safe in Init).
-- `parent` is injectable for tests (defaults to ReplicatedStorage).
function Remotes.create(name: RemoteName, parent: Instance?): RemoteEvent | RemoteFunction
	local def = Remotes.getDefinition(name)
	local folder = getOrCreateFolder(parent or ReplicatedStorage)
	local className = if def.kind == "Event" then "RemoteEvent" else "RemoteFunction"
	local existing = folder:FindFirstChild(name)
	if existing then
		assert(existing.ClassName == className, `Remotes: '{name}' exists as {existing.ClassName}, expected {className}`)
		return existing :: any
	end
	local remote = Instance.new(className :: any) :: RemoteEvent | RemoteFunction
	remote.Name = name
	remote.Parent = folder
	return remote
end

function Remotes.createEvent(name: RemoteName, parent: Instance?): RemoteEvent
	assert(Remotes.getDefinition(name).kind == "Event", `Remotes: '{name}' is not an Event`)
	return Remotes.create(name, parent) :: RemoteEvent
end

function Remotes.createFunction(name: RemoteName, parent: Instance?): RemoteFunction
	assert(Remotes.getDefinition(name).kind == "Function", `Remotes: '{name}' is not a Function`)
	return Remotes.create(name, parent) :: RemoteFunction
end

-- CLIENT. Yields up to `timeout` seconds; returns nil if the remote never appears (call from Start()).
function Remotes.waitFor(name: RemoteName, timeout: number?, parent: Instance?): (RemoteEvent | RemoteFunction)?
	local def = Remotes.getDefinition(name)
	local limit = timeout or DEFAULT_TIMEOUT
	local folder = (parent or ReplicatedStorage):WaitForChild(FOLDER_NAME, limit)
	if not folder then
		return nil
	end
	local remote = folder:WaitForChild(name, limit)
	if remote == nil then
		return nil
	end
	local className = if def.kind == "Event" then "RemoteEvent" else "RemoteFunction"
	if remote.ClassName ~= className then
		return nil
	end
	return remote :: any
end

function Remotes.waitForEvent(name: RemoteName, timeout: number?, parent: Instance?): RemoteEvent?
	local remote = Remotes.waitFor(name, timeout, parent)
	return if remote and remote:IsA("RemoteEvent") then remote else nil
end

function Remotes.waitForFunction(name: RemoteName, timeout: number?, parent: Instance?): RemoteFunction?
	local remote = Remotes.waitFor(name, timeout, parent)
	return if remote and remote:IsA("RemoteFunction") then remote else nil
end

return table.freeze(Remotes)
