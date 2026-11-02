   local function updateText()
   	textLabel.Text = status.Value
   end

   status.Changed:Connect(updateText)
   updateText()
   