   local DataStoreService = game:GetService("DataStoreService")

   local goldStore = DataStoreService:GetDataStore("PlayerGold")

   -- Data store key and value
   local playerUserID = 505306092
   local playerGold = 250

   -- Set data store key
   local success, error = pcall(function()
       goldStore:SetAsync(playerUserID, playerGold)
   end)
   if not success then
       warn(error)
   end
   