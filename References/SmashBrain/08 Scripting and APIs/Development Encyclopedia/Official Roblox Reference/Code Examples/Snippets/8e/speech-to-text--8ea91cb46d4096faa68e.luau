        -- Gets the ReplicatedStorage service for shared storage between server and client
        -- Gets the TweenService for the tweening system
        local ReplicatedStorage = game:GetService("ReplicatedStorage")
        local TweenService = game:GetService("TweenService")

        -- Allows the client to ask the server to open the door
        local remoteEvent = ReplicatedStorage:WaitForChild("OpenDoor")

        -- Function that animates the door to move downward and open
        local function openDoor()
          local doorPart = workspace:WaitForChild("Door")
          local tweenInfo = TweenInfo.new(2, Enum.EasingStyle.Linear)
          local tween = TweenService:Create(doorPart, tweenInfo, {Position = doorPart.Position + Vector3.new(0, -15, 0)})
          tween:Play()
        end

        -- Connects the function to the event
        remoteEvent.OnServerEvent:Connect(openDoor)
      