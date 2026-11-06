--!strict
--[[
	SoundConfig (ReplicatedStorage)
	Every sound effect the game plays, in one place. All IDs were checked to load in Studio on
	2026-11-05 (public, free Creator Store audio).

	Licensing: entries marked "licensed" come from Roblox's partner libraries (Pro Sound Effects,
	APM Music), which are cleared for use in any experience. Entries marked "community" are public
	uploads by other creators. Listen to them and swap any you are unsure of before launch
	(Projects/Clone-Army/Launch-Checklist.md).
	Standards: System/Luau-Architecture §1.4 (shared = data + pure rules).
]]

local SoundConfig = {}

export type Sfx = {
	id: number,
	volume: number,
	pitchJitter: number, -- random ± on PlaybackSpeed per play (0 = none)
	maxPerSec: number, -- plays beyond this rate are dropped (tap spam, wall chains)
	maxDuration: number?, -- stop early (long stings) in seconds
	source: string,
}

SoundConfig.SOUNDS = table.freeze({
	tap = { id = 7381723941, volume = 0.35, pitchJitter = 0.12, maxPerSec = 8, source = "community: pick_up2" },
	merge = { id = 135996502799215, volume = 0.6, pitchJitter = 0, maxPerSec = 2, source = "community: Upgrade" },
	coin = { id = 7437419566, volume = 0.45, pitchJitter = 0.08, maxPerSec = 6, source = "community: Collecting-Money" },
	smash = { id = 9125869797, volume = 0.7, pitchJitter = 0.1, maxPerSec = 4, source = "licensed: Pro Sound Effects rock smash" },
	hatch = { id = 1844278029, volume = 0.55, pitchJitter = 0, maxPerSec = 2, maxDuration = 2.2, source = "licensed: APM Cartoon Time 3 (b)" },
	rebirth = { id = 9045751375, volume = 0.6, pitchJitter = 0, maxPerSec = 1, source = "licensed: APM 1812 Overture (sting b)" },
	raid = { id = 6875748361, volume = 0.5, pitchJitter = 0, maxPerSec = 1, source = "community: Viking War Horn" },
} :: { [string]: Sfx })

function SoundConfig.isSound(name: unknown): boolean
	return typeof(name) == "string" and SoundConfig.SOUNDS[name] ~= nil
end

return table.freeze(SoundConfig)
