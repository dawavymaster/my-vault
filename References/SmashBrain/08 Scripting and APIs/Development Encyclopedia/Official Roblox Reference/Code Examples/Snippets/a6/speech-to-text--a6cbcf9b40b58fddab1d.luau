        local audioDeviceInput = workspace:WaitForChild('DialogueVolume'):WaitForChild('AudioDeviceInput')

        -- Binds the microphone to the local player
        audioDeviceInput.Player = game.Players.LocalPlayer
      