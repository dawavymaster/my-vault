local audio = script.Parent
local something = ...
something.SomeEvent:Connect(function()
    audio:Play()
end)
