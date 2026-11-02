   local TOWER_SIZE = 4
   local CUBE_SIZE = 2

   -- Creates individual cubes
   local function makeCube()
     local cube = Instance.new("Part")
     cube.Size = Vector3.new(CUBE_SIZE, CUBE_SIZE, CUBE_SIZE)
   end
   