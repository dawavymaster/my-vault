    while true do
      local success, data = pcall(function()
        return leaderboardRemote:InvokeServer()
      end)

      if success and data then
        renderLeaderboard(data)
      end

      task.wait(3)
    end
    