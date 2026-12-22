#!/bin/bash
BRANCH=$(git branch --show-current 2>/dev/null)
COMMIT=$(git log --oneline -1 2>/dev/null)
STATUS=$(git status --short 2>/dev/null | wc -l | tr -d ' ')

if [ -n "$BRANCH" ]; then
  jq -n \
    --arg branch "$BRANCH" \
    --arg commit "$COMMIT" \
    --arg status "$STATUS archivos modificados sin commitear" \
    '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":("[GIT] branch: \($branch) | \($commit) | \($status)")}}'
fi
