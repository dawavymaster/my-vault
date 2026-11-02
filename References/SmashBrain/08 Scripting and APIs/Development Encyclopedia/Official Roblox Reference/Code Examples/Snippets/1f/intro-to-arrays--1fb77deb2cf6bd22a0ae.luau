    local function speak()
      local dialogue = dialogueArray[dialogueIndex]
      Chat:Chat(head, dialogue)

      if dialogueIndex == #dialogueArray then
        dialogueIndex = 1
      end

      dialogueIndex += 1
    end
   