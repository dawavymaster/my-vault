   local activePlayers = {}

   -- Local Functions
   local function onPlayerJoin(player)
   	player.RespawnLocation = lobbySpawn
   end

   local function preparePlayer(player, whichSpawn)

   end

   -- Module Functions
   function PlayerManager.sendPlayersToMatch()
   	print("Sending players to match")
   end
   