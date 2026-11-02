    local DataStoreService = game:GetService("DataStoreService")

    local gameStore = DataStoreService:GetDataStore("PlayerGame")

    local setOptions = Instance.new("DataStoreSetOptions")
    setOptions:SetMetadata({["GameElement"] = "Fire"})

    local success, errorMessage = pcall(function()
        gameStore:SetAsync("User_1234", 50, {1234}, setOptions)
    end)
    if not success then
        print(errorMessage)
    end
    