    local function clearEntries()
      for _, child in ipairs(entriesFrame:GetChildren()) do
        if child:IsA("TextLabel") and child.Name:match("^Row%d+$") then
          child:Destroy()
        end
      end
    end
    