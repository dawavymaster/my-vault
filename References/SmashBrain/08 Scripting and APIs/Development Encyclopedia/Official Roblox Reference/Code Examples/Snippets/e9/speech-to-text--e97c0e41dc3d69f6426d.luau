        -- Gets the ReplicatedStorage service for shared storage between server and client 
        local ReplicatedStorage = game:GetService("ReplicatedStorage")

        -- Gets the RemoveEvent that the client will fire to the server
        local remoteEvent = ReplicatedStorage:WaitForChild("OpenDoor")

        -- Finds the STT node in the scene graph
        -- The node's Text property updates as it recognizes speech
        local speechToText = workspace:WaitForChild('DialogueVolume'):WaitForChild('AudioSpeechToText')

        -- Function that tells the server to open the door if STT captures the player saying "Open Sesame"
        speechToText:GetPropertyChangedSignal('Text'):Connect(function()
          local text = speechToText.Text

          if text == '' then
            return
          end
          print(text)

          if (text.find(text, 'open sesame') ~= nil)  then
            remoteEvent:FireServer()
          end
        
          speechToText.Text = ''
        end)
      