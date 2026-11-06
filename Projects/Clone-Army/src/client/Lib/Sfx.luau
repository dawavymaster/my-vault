--!strict
--[[
	Sfx (StarterPlayerScripts.Lib) - client sound helper, not a Controller.
	Sfx.play("tap") plays a SoundConfig entry: one Sound per entry under SoundService (built
	lazily), cloned per play so overlaps work, random pitch jitter, a per-sound rate cap and an
	optional early stop for long stings. Local only (2D UI sounds; nothing replicates).
	Standards: System/Luau-Architecture §1.4, System/Memory-Management (each played clone is
	destroyed when it ends or is cut; templates live as long as the client).
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local SoundConfig = require(ReplicatedStorage:WaitForChild("SoundConfig"))

local Sfx = {}

local templates: { [string]: Sound } = {}
local recent: { [string]: { number } } = {} -- os.clock() of plays in the last second
local rng = Random.new()
local folder: Folder? = nil

local function template(name: string): Sound?
	local existing = templates[name]
	if existing then
		return existing
	end
	local info = SoundConfig.SOUNDS[name]
	if not info then
		return nil
	end
	if not folder then
		local f = Instance.new("Folder")
		f.Name = "CloneArmySfx"
		f.Parent = SoundService
		folder = f
	end
	local s = Instance.new("Sound")
	s.Name = name
	s.SoundId = `rbxassetid://{info.id}`
	s.Volume = info.volume
	s.Parent = folder
	templates[name] = s
	return s
end

-- True if this sound may play now (drops plays over maxPerSec in a sliding 1 s window).
local function allowed(name: string, maxPerSec: number): boolean
	local now = os.clock()
	local list: { number } = recent[name] or {}
	local kept: { number } = {}
	for _, t in list do
		if now - t < 1 then
			table.insert(kept, t)
		end
	end
	if #kept >= maxPerSec then
		recent[name] = kept
		return false
	end
	table.insert(kept, now)
	recent[name] = kept
	return true
end

function Sfx.play(name: string)
	local info = SoundConfig.SOUNDS[name]
	local base = template(name)
	if not (info and base) or not allowed(name, info.maxPerSec) then
		return
	end
	local s = base:Clone()
	if info.pitchJitter > 0 then
		s.PlaybackSpeed = 1 + rng:NextNumber(-info.pitchJitter, info.pitchJitter)
	end
	s.Parent = base.Parent
	s:Play()
	s.Ended:Once(function()
		s:Destroy()
	end)
	local cut = info.maxDuration
	if cut then
		task.delay(cut, function()
			if s.Parent then
				s:Stop()
				s:Destroy()
			end
		end)
	end
end

-- Warm the sounds so the first play has no load delay.
function Sfx.preload()
	for name in SoundConfig.SOUNDS do
		template(name)
	end
end

return Sfx
