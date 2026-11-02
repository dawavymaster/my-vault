   local Teams = game:GetService("Teams")
   local Players = game:GetService("Players")

   local redTeam = Instance.new("Team", Teams)
   redTeam.TeamColor = BrickColor.new("Bright red")
   redTeam.AutoAssignable = true
   redTeam.Name = "Red Team"

   local blueTeam = Instance.new("Team", Teams)
   blueTeam.TeamColor = BrickColor.new("Bright blue")
   blueTeam.AutoAssignable = true
   blueTeam.Name = "Blue Team"

   local function getUserIds(team : Team) : {number}
	   local userIds = {}
	   for _, player : Player in team:GetPlayers() do
		   table.insert(userIds, player.UserId)
	   end
	   return userIds
   end

   local function getDevices(team : Team) : {AudioDeviceInput}
	   local devices = {}
	   for _, player : Player in team:GetPlayers() do
		   local device : AudioDeviceInput = player:FindFirstChild("AudioDeviceInput")
		   if not device then
			   continue
		   end
		   table.insert(devices, device)
	   end
	   return devices
   end

   local function updateTeam(team : Team)
	   local users = getUserIds(team)
	   for _, device in getDevices(team) do
		   device.AccessType = Enum.AccessModifierType.Allow
		   device:SetUserIdAccessList(users)
	   end
   end

   local function onDeviceAdded(device : AudioDeviceInput)
	   local player : Player = device.Parent
	   if player.Team then
		   updateTeam(player.Team)
	   end
   end

   local function onPlayerAdded(player : Player)
	   local device = player:FindFirstChild("AudioDeviceInput")
	   if device then
		   onDeviceAdded(device)
	   end
	   player.ChildAdded:Connect(function(child)
		   if child.Name == "AudioDeviceInput" then
			   onDeviceAdded(child)
		   end
	   end)
   end

   updateTeam(blueTeam)
   updateTeam(redTeam)

   for _, player in Players:GetPlayers() do
	   onPlayerAdded(player)
   end

   Players.PlayerAdded:Connect(onPlayerAdded)
   blueTeam.PlayerAdded:Connect(function() updateTeam(blueTeam) end)
   blueTeam.PlayerRemoved:Connect(function() updateTeam(blueTeam) end)
   redTeam.PlayerAdded:Connect(function() updateTeam(redTeam) end)
   redTeam.PlayerRemoved:Connect(function() updateTeam(redTeam) end)
   