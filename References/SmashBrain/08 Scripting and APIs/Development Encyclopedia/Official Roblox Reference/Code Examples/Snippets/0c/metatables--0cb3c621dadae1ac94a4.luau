local t = setmetatable({}, {
    __index = function(self, i)
    	self[i] = i * 10
    	return self[i]
    end,
    __newindex = function(self, i, v)
    	-- Don't set values to the table the normal way
    end
})
print(t[1]) -- Causes a stack overflow
