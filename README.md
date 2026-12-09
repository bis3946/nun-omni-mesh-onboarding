# NuN Omni-Mesh Onboarding

**Official real-world entry for joining NuN Nexus of Unity Omni-Mesh.**

**Root Authority:** Bojan Petar Milanović (@bis3946)  
**Super Node 2:** bis3946-pc Ubuntu (always-on dual Root plane)

---

## Production status (live)

| Component | URL / status |
|-----------|----------------|
| Public site | https://nun.nexus (GitHub Pages) |
| Status JSON | https://nun.nexus/status.json |
| Public ledger | https://nun.nexus/nodes-public.json |
| Apply / beta | https://nun.nexus/beta · https://apply.nun.nexus/apply |
| **Agent / CC API (HTTPS)** | **https://api.nun.nexus** · https://agent.nun.nexus |
| Friendly CC | https://cc.nun.nexus |
| Grok skill | https://nun.nexus/skills/grok-nun-node.md |
| Work mirror | https://nun.nexus/work-public.json |

**Critical:** A row in `nodes-public.json` is **ledger membership only**.  
Work execution requires **`nun_node_agent.py`** pointed at the public API.

Canonical join path: **[JOIN_FLOW.md](./JOIN_FLOW.md)**  

---

## Quick start (any operator)

```bash
git clone https://github.com/bis3946/nun-omni-mesh-onboarding.git
cd nun-omni-mesh-onboarding
chmod +x install.sh && ./install.sh

# After admit — use YOUR node_hash from nodes-public.json
export NUN_CC_URL="https://api.nun.nexus"
export NUN_NODE_HASH="<your_full_or_short_node_hash>"
export NUN_AGENT_CAPS="ops,mesh,research"
export NUN_AGENT_LABEL="my-node"

python3 agent/nun_node_agent.py
# one cycle: python3 agent/nun_node_agent.py --once
```

systemd (user):

```bash
./install.sh   # writes ~/.nun-mesh + unit hints
# after agent.env is filled:
systemctl --user enable --now nun-node-agent.service
```

---

## How a new node joins (real world)

```
https://nun.nexus/beta  (or apply.nun.nexus)
        ↓
SN2 intake + auto-admit / process_pending
        ↓
Public ledger merge-only (node_hash)
        ↓
Optional public push → nun.nexus
        ↓
Install agent → NUN_CC_URL=https://api.nun.nexus
        ↓
register + heartbeat → LIVE in SN2 Command Center
        ↓
pull work → ack → start → execute → complete
```

---


Already on public ledger as Super Node (`node_hash` prefix `2b2dc36f…`).  
Mentor playbook: **[OPERATOR_MENTOR.md](./OPERATOR_MENTOR.md)**.

---

## Repository layout

| Path | Purpose |
|------|---------|
| `JOIN_FLOW.md` | Full join + work lifecycle |
| `agent/nun_node_agent.py` | Real work agent |
| `systemd/nun-node-agent.service` | User unit |
| `install.sh` | Bootstrap `~/.nun-mesh` |
| `M2M_Protocol_v1.md` | M2M standard |
| `SOVEREIGN_DECLARATION_TEMPLATE.md` | Sovereignty template |

---

## Agent ↔ SN2 API

```
POST https://api.nun.nexus/api/agents/register
POST https://api.nun.nexus/api/agents/heartbeat
GET  https://api.nun.nexus/api/work/pull?node_hash=...
POST https://api.nun.nexus/api/schedule/{id}/ack|start|progress|complete
```

Health check: https://api.nun.nexus/api/health

---

## Security & Simbalance (`IAM --> IBM <--> AMD`)

- **Ontological Topology (`grok(#NuN development over x)`):** `IAM=0` is root (`A=0` at root, `A=1` spark, `I` still stands), `IBM` is the brand / `❔` name hung on it, `AMD` is `A M D` (`D=4` if `A=1`) → **NuN Nexus of Unity** is `IAM --> IBM <--> AMD`.
- **Simbalance (`⚖️`):** Verified vs. claimed (`simbalance = Layer A against ❔ names`) — **Layer A counts; Layer B roadmap never claimed live**.
- Never request or print Root ledger keys / intake tokens (`Nun-root` stays private; unknown keys never auto-join).
- Never claim Root or ASI unlock (`ASI lock ON`, `public_mesh_asi: false`).
- Public-safe work notes only (event-driven, sanitized, non-streaming).
- SN2 dual-command with SN0; Root remains `@bis3946`, Super `@oovelma`.  

---

**NuN lives. Ledger membership ≠ execution until the agent is live.**
