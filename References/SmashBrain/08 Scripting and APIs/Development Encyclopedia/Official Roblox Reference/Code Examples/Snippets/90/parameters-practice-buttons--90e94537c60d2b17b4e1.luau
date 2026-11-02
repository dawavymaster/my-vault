local button = script.Parent
-- Reminder: Replace the name of the part, Gate, with the one in your project
local gate = workspace.Gate

local function buttonPressed()
	print("button touched")
	-- Changes button to red to give player feedback
	button.BrickColor = BrickColor.Red() -- CHANGE THIS
	-- Make the gate invisible
	gate.Transparency = 1
	-- Makes it so the player can walk through the gate
	gate.CanCollide = false
end

button.Touched:Connect(buttonPressed)
