#!/usr/bin/env bash
#
# NuN Omni-Mesh Onboarding installer (v1.0 real-agent)
# Termux + Linux. Prepares ~/.nun-mesh and the work agent.
#
# Usage:
#   chmod +x install.sh && ./install.sh
#   NUN_CC_URL=http://SN2:3960 NUN_NODE_HASH=... ./install.sh --noninteractive
#
set -euo pipefail

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

NONINTERACTIVE=0
for a in "$@"; do
  [[ "$a" == "--noninteractive" ]] && NONINTERACTIVE=1
done

echo -e "${GREEN}==============================================${NC}"
echo -e "${GREEN}  NuN Omni-Mesh Onboarding + Work Agent${NC}"
echo -e "${GREEN}==============================================${NC}"
echo ""
echo "Ledger admit and work execution are separate steps."
echo "This installer prepares the real nun_node_agent."
echo ""

if command -v termux-info &>/dev/null; then
  ENV="Termux"
  echo -e "${BLUE}[INFO] Termux environment detected.${NC}"
else
  ENV="Linux"
  echo -e "${BLUE}[INFO] Standard terminal detected.${NC}"
fi

if [[ "$NONINTERACTIVE" -eq 0 ]]; then
  read -r -p "Continue? (y/N): " confirm
  if [[ ! "$confirm" =~ ^[Yy]$ ]]; then
    echo "Cancelled."
    exit 0
  fi
fi

echo ""
echo -e "${YELLOW}[1/6] Prerequisites${NC}"
if ! command -v git &>/dev/null; then
  echo -e "${RED}git is required.${NC}"
  [[ "$ENV" == "Termux" ]] && echo "  pkg install git python"
  exit 1
fi
if ! command -v python3 &>/dev/null; then
  echo -e "${RED}python3 is required.${NC}"
  exit 1
fi
echo -e "${GREEN}[OK] git + python3${NC}"

echo ""
echo -e "${YELLOW}[2/6] Repository${NC}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ -f "$SCRIPT_DIR/agent/nun_node_agent.py" ]]; then
  REPO_DIR="$SCRIPT_DIR"
  echo -e "${GREEN}[OK] Using local checkout: $REPO_DIR${NC}"
else
  REPO_DIR="${PWD}/nun-omni-mesh-onboarding"
  if [[ -d "$REPO_DIR/.git" ]]; then
    git -C "$REPO_DIR" pull --ff-only || true
  else
    git clone https://github.com/bis3946/nun-omni-mesh-onboarding.git "$REPO_DIR"
  fi
  echo -e "${GREEN}[OK] $REPO_DIR${NC}"
fi

echo ""
echo -e "${YELLOW}[3/6] ~/.nun-mesh config${NC}"
mkdir -p "$HOME/.nun-mesh"
CFG="$HOME/.nun-mesh/agent.json"
CC_URL="${NUN_CC_URL:-https://api.nun.nexus}"
NODE_HASH="${NUN_NODE_HASH:-}"
CAPS="${NUN_AGENT_CAPS:-ops,mesh,research}"
LABEL="${NUN_AGENT_LABEL:-}"

if [[ "$NONINTERACTIVE" -eq 0 ]]; then
  read -r -p "Command Center URL [$CC_URL]: " in_cc
  [[ -n "${in_cc:-}" ]] && CC_URL="$in_cc"
  read -r -p "Your node_hash (from nodes-public.json, empty if not admitted yet): " in_hash
  [[ -n "${in_hash:-}" ]] && NODE_HASH="$in_hash"
  read -r -p "Capabilities [$CAPS]: " in_caps
  [[ -n "${in_caps:-}" ]] && CAPS="$in_caps"
fi

python3 - <<PY
import json, os
from pathlib import Path
from datetime import datetime, timezone
cfg_path = Path.home() / ".nun-mesh" / "agent.json"
prev = {}
if cfg_path.exists():
    try:
        prev = json.loads(cfg_path.read_text())
    except Exception:
        prev = {}
caps = [c.strip() for c in "${CAPS}".split(",") if c.strip()]
node_hash = """${NODE_HASH}""".strip() or prev.get("node_hash") or ""
label = """${LABEL}""".strip() or prev.get("label") or (node_hash[:12] if node_hash else "node")
out = {
    "cc_url": """${CC_URL}""".rstrip("/"),
    "node_hash": node_hash,
    "capabilities": caps,
    "label": label,
    "interval_sec": int(prev.get("interval_sec") or 25),
    "updated_at": datetime.now(timezone.utc).isoformat(),
}
cfg_path.write_text(json.dumps(out, indent=2) + "\n")
print(cfg_path)
print(json.dumps(out, indent=2))
PY
echo -e "${GREEN}[OK] wrote $CFG${NC}"

echo ""
echo -e "${YELLOW}[4/6] Agent executable bit${NC}"
chmod +x "$REPO_DIR/agent/nun_node_agent.py" 2>/dev/null || true
echo -e "${GREEN}[OK] agent/nun_node_agent.py${NC}"

echo ""
echo -e "${YELLOW}[5/6] Join path reminder${NC}"
echo "  1. Apply:  https://nun.nexus/beta  or  https://apply.nun.nexus/apply"
echo "  2. Confirm hash: https://nun.nexus/nodes-public.json"
echo "  3. Run agent (below)"
echo "  Full doc: $REPO_DIR/JOIN_FLOW.md"

echo ""
echo -e "${YELLOW}[6/6] Next commands${NC}"
if [[ -n "$NODE_HASH" ]]; then
  echo -e "${GREEN}Config has node_hash — you can start the agent:${NC}"
  echo "  export NUN_CC_URL=\"$CC_URL\""
  echo "  export NUN_NODE_HASH=\"$NODE_HASH\""
  echo "  python3 \"$REPO_DIR/agent/nun_node_agent.py\""
  echo "  # one cycle: python3 \"$REPO_DIR/agent/nun_node_agent.py\" --once"
else
  echo -e "${YELLOW}node_hash not set yet — complete admit, then:${NC}"
  echo "  export NUN_CC_URL=\"$CC_URL\""
  echo "  export NUN_NODE_HASH=\"<from nodes-public.json>\""
  echo "  python3 \"$REPO_DIR/agent/nun_node_agent.py\""
fi

echo ""
echo -e "${GREEN}Setup complete.${NC}"
echo "Root: @bis3946 · SN2 work plane: Command Center :3960"
echo ""
