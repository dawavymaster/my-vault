   function PlayerManager.getWinnerName()
     local winningPlayer = activePlayers[1]

     if winningPlayer then
       return winningPlayer.Name
     else
       return "Error: No winning player found"
     end
   end
   