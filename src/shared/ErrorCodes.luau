--!strict
--[[
	ErrorCodes (ReplicatedStorage)
	Single source of error codes, generic messages, severities and retry flags.
	Codes and generic messages only: no secrets, no server internals (replicated to clients).
	Standards: System/Error-Handling-Protocols §1–§2.

	Adding a code: add it here AND to the table in Error-Handling-Protocols §2 in the same task.
	Codes are never reused or renumbered; deprecated codes stay listed with `deprecated = true`.
]]

export type Severity = "DEBUG" | "INFO" | "WARN" | "ERROR" | "CRITICAL"

export type ErrorCode =
	"GEN_000"
	| "GEN_001"
	| "NET_101"
	| "NET_102"
	| "DATA_201"
	| "DATA_202"
	| "ECO_301"
	| "PROG_401"
	| "PROG_402"
	| "HTTP_501"
	| "AUTH_601"

export type Definition = {
	severity: Severity,
	retryable: boolean,
	message: string,
	deprecated: boolean?,
}

export type Result<T> = { ok: true, value: T } | { ok: false, code: ErrorCode, message: string }

local FALLBACK: Definition = { severity = "ERROR", retryable = false, message = "Unknown error" }

local DEFINITIONS: { [ErrorCode]: Definition } = {
	GEN_000 = FALLBACK,
	GEN_001 = { severity = "ERROR", retryable = false, message = "Invalid internal argument" },
	NET_101 = { severity = "WARN", retryable = false, message = "Invalid remote arguments" },
	NET_102 = { severity = "WARN", retryable = false, message = "Rate limit exceeded" },
	DATA_201 = { severity = "ERROR", retryable = true, message = "DataStore request failed" },
	DATA_202 = { severity = "CRITICAL", retryable = false, message = "Session lock conflict" },
	ECO_301 = { severity = "WARN", retryable = false, message = "Insufficient funds" },
	PROG_401 = { severity = "WARN", retryable = false, message = "Tier requirements not met" },
	PROG_402 = { severity = "WARN", retryable = false, message = "Already at maximum tier" },
	HTTP_501 = { severity = "ERROR", retryable = true, message = "External API failure or timeout" },
	AUTH_601 = { severity = "WARN", retryable = false, message = "Permission denied" },
}

local ErrorCodes = {}

-- Returns the definition for a code; unknown strings map to GEN_000 so callers never get nil.
function ErrorCodes.get(code: string): Definition
	return DEFINITIONS[code :: ErrorCode] or FALLBACK
end

function ErrorCodes.isValid(code: string): boolean
	return DEFINITIONS[code :: ErrorCode] ~= nil
end

function ErrorCodes.isRetryable(code: ErrorCode): boolean
	return ErrorCodes.get(code).retryable
end

-- Result constructors (Error-Handling-Protocols §1.4).
function ErrorCodes.ok<T>(value: T): Result<T>
	return { ok = true, value = value }
end

function ErrorCodes.fail<T>(code: ErrorCode, message: string?): Result<T>
	return { ok = false, code = code, message = message or ErrorCodes.get(code).message }
end

-- Generic, client-safe failure for remote replies (§1.6): the code's generic message only.
function ErrorCodes.publicMessage(code: ErrorCode): string
	return ErrorCodes.get(code).message
end

return table.freeze(ErrorCodes)
