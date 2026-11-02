--!strict
-- Bounded strings only; callers must redact before appending.
local RingLog = {}
function RingLog.new(capacity: number, maxBytes: number)
    assert(capacity >= 1 and capacity <= 10000 and capacity % 1 == 0, "invalid capacity")
    assert(maxBytes >= 1 and maxBytes <= 65536 and maxBytes % 1 == 0, "invalid byte bound")
    local rows: {string} = {}
    local head = 1
    local count = 0
    return {
        append = function(row: string)
            rows[head] = string.sub(row, 1, maxBytes) -- byte limit, may split UTF-8
            head = head % capacity + 1
            count = math.min(capacity, count + 1)
        end,
        read = function(): {string}
            local result: {string} = {}
            local start = if count == capacity then head else 1
            for i = 0, count - 1 do result[i + 1] = rows[(start + i - 1) % capacity + 1] end
            return result
        end,
    }
end
return RingLog
