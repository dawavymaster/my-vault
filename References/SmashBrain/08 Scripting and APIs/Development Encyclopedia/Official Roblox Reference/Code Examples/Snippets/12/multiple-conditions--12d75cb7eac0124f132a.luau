   local function finish()
     raceActive = false
     print("You finished in " .. timePassed)

     if timePassed <= 10 then
       print("You get a gold medal!")
     elseif timePassed > 10 and timePassed <= 20 then
       print("You get a silver medal!")
     elseif  timePassed > 20 and timePassed <= 30 then
       print("You get a bronze medal!")
     else
       print("Try again!")
     end
   end

   