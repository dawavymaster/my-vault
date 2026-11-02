--!strict
-- Single process revision accounting; NOT a cross-server lock or durable transaction.
local RevisionBuffer = {}
function RevisionBuffer.new()
    local latest = 0
    local durable = 0
    return {
        changed = function(): number latest += 1; return latest end,
        snapshotRevision = function(): number return latest end,
        acknowledge = function(revision: number): boolean
            if revision % 1 ~= 0 or revision < 0 or revision > latest then return false end
            durable = math.max(durable, revision)
            return true
        end,
        isDirty = function(): boolean return durable < latest end,
        revisions = function(): (number, number) return latest, durable end,
    }
end
return RevisionBuffer
