    function leaderboardManager.GetTopScores(limit)
      local success, pages = pcall(function()
        return leaderboardStore:GetSortedAsync(false, limit)
      end)

      if not success or not pages then
        return {}
      end

      local results = {}

      for _, entry in ipairs(pages:GetCurrentPage()) do
        local userId = tonumber(entry.key)
        local score = entry.value
        local username = "Unknown"

        local ok, name = pcall(function()
          return Players:GetNameFromUserIdAsync(userId)
        end)

        if ok then
          username = name
        end

        table.insert(results, {
          Username = username,
          Score = score
        })
      end

      return results
    end
   