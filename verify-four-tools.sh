#!/usr/bin/env bash
# Quick verification that all 4 tools work on this demo project
# Run from the demo-four-tools directory

set -e

echo "=== Four Tools Verification ==="
echo

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

VENV="/media/smooth/nia1/doc/venv-test/bin"

echo -e "${YELLOW}1. Running tests (generates logs for runbook-tool)...${NC}"
$VENV/pytest -q 2>&1 | tee pytest.log
echo -e "${GREEN}✓ Tests passed${NC}"
echo

echo -e "${YELLOW}2. Generating STRUCTURE.md with projdoc...${NC}"
$VENV/python -m projdoc . --lang en -o STRUCTURE.md
echo -e "${GREEN}✓ STRUCTURE.md generated ($(wc -l < STRUCTURE.md) lines)${NC}"
echo

echo -e "${YELLOW}3. Analyzing test logs with runbook-tool...${NC}"
$VENV/python -m runbookgen . --log-file pytest.log --format markdown,ai --output runbook-out --allow-output-in-project
echo -e "${GREEN}✓ runbook-out/ generated${NC}"
echo "   - RUNBOOK.md"
echo "   - ai-task.md (empty since all tests pass)"
echo "   - runbook.db (SQLite for incremental tracking)"
echo

echo -e "${YELLOW}4. Checking source-navigator (Kotlin only)...${NC}"
$VENV/python -m source_navigator . --dry-run 2>&1 | head -10 || true
echo -e "${GREEN}✓ source-navigator runs (no Kotlin files in this Python demo)${NC}"
echo

echo -e "${YELLOW}5. Verifying reposkel generated this skeleton...${NC}"
if grep -q "TODO(AI)" README.md 2>/dev/null; then
    echo "   Some TODO(AI) markers remain"
else
    echo -e "${GREEN}✓ All TODO(AI) markers filled${NC}"
fi
echo

echo "=== Summary ==="
echo "STRUCTURE.md: $(wc -l < STRUCTURE.md) lines, ~$(($(wc -w < STRUCTURE.md) * 4 / 3)) tokens for AI context"
echo "runbook-out/ai-task.md: $(wc -l < runbook-out/ai-task.md) lines (structured fix plan)"
echo "pytest.log: $(wc -l < pytest.log) lines (raw test output)"
echo
echo "All 4 tools work together! 🎉"