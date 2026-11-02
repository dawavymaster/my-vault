local RunService = game:GetService("RunService")

-- Gets the attribute values set on the model.
local brightnessCurve = script.Parent:GetAttribute("BrightnessCurve")
local loopDuration = script.Parent:GetAttribute("LoopDuration")

-- Stores references to the model's instances that will change.
local light = script.Parent.lamp_hood.SpotLight
local bulb = script.Parent.lightbulb
local beam = script.Parent.lamp_hood.Beam

-- Stores properties' original values that will change.
local origLightBrightness = light.Brightness
local origBeamBrightness = beam.Brightness
local origBulbColor = bulb.Color

-- Gets the value of the NumberSequence (ns) at a specific time (nsTime)
function evaluateNumberSequence(ns: NumberSequence, nsTime: number)
	-- If we are at 0 or 1, returns the first or last keypoint's value, respectively.
	if nsTime == 0 then
		return ns.Keypoints[1].Value
	end
	if nsTime == 1 then
		return ns.Keypoints[#ns.Keypoints].Value
	end

	-- Otherwise, steps through each sequential pair of keypoints.
	for i = 1, #ns.Keypoints - 1 do
		-- Gets the current and next keypoint.
		local currKp = ns.Keypoints[i]
		local nextKp = ns.Keypoints[i + 1]

		-- If nsTime is between the keypoints' times,
		if nsTime >= currKp.Time and nsTime < nextKp.Time then
			-- Calculates where nsTime lies between the keypoints' times, calls this alpha.
			local alpha = (nsTime - currKp.Time) / (nextKp.Time - currKp.Time)
			-- Returns the value between the points for nsTime using alpha.
			return currKp.Value + (nextKp.Value - currKp.Value) * alpha
		end
	end
end

RunService.Heartbeat:Connect(function()
	-- Solves for the NumberSequence's time (between 0 and 1).
	local t = time() / loopDuration
	local numberSequenceTime = t - (t // 1)

	-- Gets the NumberSequence's value at this time.
	local brightnessValue = evaluateNumberSequence(brightnessCurve, numberSequenceTime)

	-- Adjusts brightness and color properties based on this value.
	light.Brightness = origLightBrightness * brightnessValue
	beam.Brightness = origBeamBrightness * brightnessValue
	bulb.Color = Color3.new(
		origBulbColor.r * brightnessValue,
		origBulbColor.g * brightnessValue,
		origBulbColor.b * brightnessValue
	)
end)
