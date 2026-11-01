--!strict
--[[
	JestRunner (ServerStorage.Tests)
	Runs every *.spec under ServerStorage.Tests. Call from Studio (Edit or Server DataModel):
	  require(game.ServerStorage.Tests.JestRunner)()
	Needs Studio FFlag EnableLoadModule = true and `wally install` (ServerStorage.DevPackages).
	Standards: Testing/TDD-Standards §1–§3; Workflows/Validation-Loop.
]]

local ServerStorage = game:GetService("ServerStorage")

export type Summary = {
	success: boolean,
	passed: number,
	failed: number,
	total: number,
	error: string?,
}

return function(): Summary
	local devPackages = ServerStorage:FindFirstChild("DevPackages")
	local jestModule = devPackages and devPackages:FindFirstChild("Jest")
	if not jestModule or not jestModule:IsA("ModuleScript") then
		return { success = false, passed = 0, failed = 0, total = 0, error = "ServerStorage.DevPackages.Jest missing (run `wally install`)" }
	end

	local Jest = (require :: any)(jestModule)
	local root = script.Parent :: Instance
	local status, result = Jest.runCLI(root, { verbose = true, ci = false }, { root }):awaitStatus()

	if status ~= "Resolved" then
		return { success = false, passed = 0, failed = 0, total = 0, error = tostring(result) }
	end
	local results = result.results
	return {
		success = results.success == true,
		passed = results.numPassedTests,
		failed = results.numFailedTests,
		total = results.numTotalTests,
		error = nil,
	}
end
