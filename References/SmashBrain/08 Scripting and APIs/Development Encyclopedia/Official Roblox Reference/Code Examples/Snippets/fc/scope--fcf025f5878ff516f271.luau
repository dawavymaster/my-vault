local function testFunc()  -- local scope
	local testVar = 64  -- local scope
	print(testVar) -- 64
end

testFunc()

print(testVar) -- nil
