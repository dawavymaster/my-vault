#!/usr/bin/env bash
# PostToolUse hook: lint edited .luau files with Selene.
# Reads the tool payload JSON from stdin (node used for parsing; jq not installed).
FILE_PATH=$(node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const j=JSON.parse(s);process.stdout.write((j.tool_input&&j.tool_input.file_path)||"")}catch{}})')

# Run Selene only if the modified file ends in .luau
if [[ "$FILE_PATH" == *.luau ]]; then
  cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
  if ! OUT=$(selene "$FILE_PATH" 2>&1); then
    # exit 2 + stderr feeds the errors back to Claude
    echo "$OUT" >&2
    echo "Selene detected syntax or linting errors in $FILE_PATH. Correct these errors before proceeding." >&2
    exit 2
  fi
fi

exit 0
