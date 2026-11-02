-- Create a proxy with a metatable to implement custom tostring
local proxy = newproxy(true)
local mt = getmetatable(proxy)

mt.__tostring = function()
	return "MyProxy"
end

print(tostring(proxy)) --> MyProxy
print(type(proxy)) --> userdata
