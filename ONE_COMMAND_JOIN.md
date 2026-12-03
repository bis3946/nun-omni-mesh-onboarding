# One-Command Join for NuN Omni-Mesh

**Status:** Installer is live in `install.sh` (v1.0 real-agent).  
**Canonical flow:** [JOIN_FLOW.md](./JOIN_FLOW.md)

## Command

```bash
curl -fsSL https://raw.githubusercontent.com/bis3946/nun-omni-mesh-onboarding/main/install.sh | bash
```

Or after clone:

```bash
chmod +x install.sh && ./install.sh
```

Non-interactive:

```bash
NUN_CC_URL=http://SN2-IP:3960 NUN_NODE_HASH=your_hash ./install.sh --noninteractive
python3 agent/nun_node_agent.py
```

## What it does

1. Detects Termux / Linux  
2. Ensures git + python3  
3. Clones/updates this repo  
4. Writes `~/.nun-mesh/agent.json`  
5. Points you to admit (nun.nexus/beta) + agent start  

## What it does *not* do

- It does **not** auto-admit you to the public ledger  
- It does **not** invent a node_hash  
- Work execution starts only when `nun_node_agent` is running against Super Node 2  

See [README.md](./README.md) and [JOIN_FLOW.md](./JOIN_FLOW.md).
