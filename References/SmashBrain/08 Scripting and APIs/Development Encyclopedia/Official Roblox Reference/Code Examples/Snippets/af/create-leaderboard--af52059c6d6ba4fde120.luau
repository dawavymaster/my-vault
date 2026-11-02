    local function renderLeaderboard(data)
      clearEntries()

      for i, entry in ipairs(data) do
        local row = template:Clone()
        row.Name = "Row" .. i
        row.Visible = true
        row.LayoutOrder = i

        row.Text = string.format("%d%s place: %s - %d",
          i, i == 1 and "st" or i == 2 and "nd" or i == 3 and "rd" or "th",
          entry.Username, entry.Score)

        row.Parent = entriesFrame
      end
    end
    