local function LightningFunc(info)
	…
	-- no FX when indoors
	if inVolumesCheckerFunc:Invoke() then
		return
	end

	-- no FX when not in the "normal" world
	if not gameStateInfoFunc:Invoke("IsInNormal") then
		return
	end
	…
