--!strict
--[[
	FakeDataStore (ServerStorage.Tests.mocks)
	In-memory stand-in for GlobalDataStore GetAsync/UpdateAsync (Testing/TDD-Standards §5.1–§5.3).
	`failNext(n)` makes the next n calls error, to exercise retry and failure branches.
]]

export type FakeDataStore = {
	data: { [string]: unknown },
	calls: { get: number, update: number },
	_failures: number,
	failNext: (self: FakeDataStore, count: number) -> (),
	GetAsync: (self: FakeDataStore, key: string) -> unknown,
	UpdateAsync: (self: FakeDataStore, key: string, transform: (unknown) -> unknown) -> unknown,
}

local FakeDataStore = {}

local function maybeFail(self: FakeDataStore)
	if self._failures > 0 then
		self._failures -= 1
		error("FakeDataStore: simulated request failure")
	end
end

function FakeDataStore.new(initial: { [string]: unknown }?): FakeDataStore
	local store: FakeDataStore = {
		data = initial or {},
		calls = { get = 0, update = 0 },
		_failures = 0,
		failNext = function(self: FakeDataStore, count: number)
			self._failures = count
		end,
		GetAsync = function(self: FakeDataStore, key: string): unknown
			self.calls.get += 1
			maybeFail(self)
			return self.data[key]
		end,
		UpdateAsync = function(self: FakeDataStore, key: string, transform: (unknown) -> unknown): unknown
			self.calls.update += 1
			maybeFail(self)
			local nextValue = transform(self.data[key])
			if nextValue ~= nil then
				self.data[key] = nextValue
			end
			return nextValue
		end,
	}
	return store
end

return FakeDataStore
