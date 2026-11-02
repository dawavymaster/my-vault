  local Workspace = game:GetService("Workspace")
  local Players = game:GetService("Players")

  local humanoid = script.Parent:WaitForChild("Humanoid")
  local volumeDetector = Workspace.HintVolume
  local trigger = humanoid:WaitForChild("Animator")
  local debounce = false
  local localPlayer = Players.LocalPlayer

  function getRemainingGumdrops(): {Part}
    local gumdropsFolder = Workspace.Gumdrops
    local gumdrops = gumdropsFolder:GetChildren()
    local remainingGumdrops = {};
    for _, gumdrop in gumdrops do
      if gumdrop:GetAttribute("Active") then
        remainingGumdrops[#remainingGumdrops + 1] = gumdrop
      end
    end
    table.sort(remainingGumdrops, function(a, b)
      return a:GetAttribute("HintOrder") < b:GetAttribute("HintOrder")
    end)
    return remainingGumdrops
  end

  function getReindeerHint(remainingGumdrops: {Part}): string
    local remainingGumdrops = getRemainingGumdrops()
    if (#remainingGumdrops == 0) then
      return "There are no gumdrops left. Check inside the house."
    end
    local nextGumdrop = remainingGumdrops[1]
    local colorDescription = nextGumdrop:GetAttribute("ColorDescription")
    local locationDescription = nextGumdrop:GetAttribute("LocationDescription")
    local message = #remainingGumdrops > 1
      and  "There are " .. #remainingGumdrops .. " gumdrops left. Look for the " .. colorDescription  .. " one " .. locationDescription  .. "."
      or "There is one gumdrop left. It's " .. colorDescription .. " and it's " .. locationDescription .. "."
    return message
  end

  volumeDetector.Touched:Connect(function(hit)
    if debounce then 
      return
    end

    local hitCharacter = hit:FindFirstAncestorWhichIsA("Model")
    local hitPlayer = Players:GetPlayerFromCharacter(hitCharacter)
	
    if hitPlayer ~= localPlayer then
      return
    end

	  print("Player touched volume.")
	  debounce = true

	  local remainingGumdrops = getRemainingGumdrops()
	  local message = getReindeerHint(remainingGumdrops)

	  local audioTextToSpeech = Workspace.HintVolume.AudioTextToSpeech
	  audioTextToSpeech.Text = message
	  audioTextToSpeech:Play()
	  audioTextToSpeech.Ended:Wait()

	  debounce = false
  end)
  