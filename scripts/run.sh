#!/usr/bin/env bash
# MasterBot External Coder – entry point stub
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "MasterBot External Coder v$(cat VERSION)"
echo "Subsystems present: secrets, memory, core"
echo "Full agent runtime loop not yet implemented."
echo ""
echo "Project root: $ROOT"
echo "Config:       $ROOT/config/agent.yaml"
echo "Secrets:      $ROOT/src/masterbot/secrets/"
echo "Memory:       $ROOT/src/masterbot/memory/"
echo ""
echo "Copy .env.example → .env before running with real credentials."
echo "See AGENTS.md for operating rules."
exit 0
