   function MinimapGui.start(teamDividingAngle)

   	while not _setupFinished do
   		task.wait()
   	end

   	MinimapGui.addMapTag("DeliveryVehicle", "Bus")
   	MinimapGui.addMapTag(Util._clientFocusTag, "LocalPlayerLocation")
   	MinimapGui.addMapTag("Player")
   	MinimapGui.addMapTag("Vehicle", "VehicleLocation")
   	MinimapGui.addMapTag(tag, indicatorLabel)
   