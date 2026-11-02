   local PlayerManager = {}

   -- Services
   local Players = game:GetService("Players")
   local ServerStorage = game:GetService("ServerStorage")
   -- Map Variables
   local lobbySpawn = workspace.Lobby.StartSpawn
   local arenaMap = workspace.Arena
   local spawnLocations = arenaMap.SpawnLocations
   -- Player Variables
   local activePlayers = {}

   -- Local Functions

   -- Module Functions

   return PlayerManager
   