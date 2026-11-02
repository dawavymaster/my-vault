--!strict
-- Owns cleanup callbacks. These callbacks must not yield or recursively replace the scope.
local GenerationScope = {}
local function describeError(reason: unknown): string
    if type(reason) == "string" then return reason end
    if type(reason) == "number" or type(reason) == "boolean" or reason == nil then
        return tostring(reason)
    end
    -- Never invoke an error object's __tostring: it may error or yield.
    return "cleanup callback failed (" .. type(reason) .. " error value)"
end
function GenerationScope.new()
    local generation = 0
    local cleanups: {() -> ()} = {}
    local function invalidate(): {string}
        generation += 1 -- invalidate callbacks before cleanup touches resources
        local old = cleanups
        cleanups = {}
        local errors: {string} = {}
        for i = #old, 1, -1 do
            local ok, reason = pcall(old[i])
            if not ok then table.insert(errors, describeError(reason)) end
        end
        return errors
    end
    return {
        replace = function(): (number, {string})
            local errors = invalidate()
            return generation, errors
        end,
        isCurrent = function(token: number): boolean return token == generation end,
        add = function(token: number, cleanup: () -> ()): boolean
            if token ~= generation then return false end
            table.insert(cleanups, cleanup)
            return true
        end,
        close = invalidate,
    }
end
return GenerationScope
