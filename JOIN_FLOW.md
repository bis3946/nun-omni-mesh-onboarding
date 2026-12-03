# How a new node joins NuN Mesh (real production)

**Version:** 2.1 · **Date:** 2026-08-12  
**Planes:** Public site GitHub Pages · SN2 dual Root · Cloudflare tunnel · GCP edge backup

---

## Domain map (honest)

| Host | Backend | Purpose |
|------|---------|---------|
| `https://nun.nexus` | GitHub Pages | Public status, ledger, skills, beta UI |
| `https://apply.nun.nexus` | CF tunnel → SN2 `:8790` | Join apply intake |
| `https://api.nun.nexus` | CF tunnel → SN2 `:3960` | **Agent + CC API (primary)** |
| `https://agent.nun.nexus` | same as api | Alias for agents |
| `https://cc.nun.nexus` | same as api | Friendly CC entry |

**Do not replace** apex `nun.nexus` A records (GitHub Pages). Only add subdomains.

---

## Truth model

| Fact | Meaning |
|------|---------|
| `nodes-public.json` entry | Admitted to **public ledger** |
| Live agent heartbeat | Machine can **pull and execute** work |
| Directed tangle tip | Proven from→to communication |
| Broadcast tip | Emitter real; receiver ack **not** proven |

---

## Path A — Recommended

1. Apply: https://nun.nexus/beta or https://apply.nun.nexus/apply  
2. SN2 admit (auto-admit / Root)  
3. Confirm `node_hash` on https://nun.nexus/nodes-public.json  
4. Install agent:

```bash
git clone https://github.com/bis3946/nun-omni-mesh-onboarding.git
cd nun-omni-mesh-onboarding
export NUN_CC_URL="https://api.nun.nexus"
export NUN_NODE_HASH="<your hash>"
export NUN_AGENT_CAPS="ops,mesh,research"
python3 agent/nun_node_agent.py
```

5. SN2 CC → Network: **Live agents** shows your hash  
6. Seed/redistribute work → ack/start/complete  


## Path C — Fallback GitHub Join Issue

Issue template only if apply/intake is down. Still need the agent for work.

---

## Distribution (torrent + systemd)

SN2: **Build agent distro** → tarball + magnet + tangle `agent_release`.  
Remote: extract → `install-remote.sh` → `systemctl --user enable --now nun-node-agent`.

---

## Security

- No Root secrets in agent logs  
- Auto public push OFF until admit quality trusted  
- ASI trajectory locked until explicit Root decision  

---

## Checklist · operational node

- [ ] Admitted on public ledger  
- [ ] `NUN_CC_URL=https://api.nun.nexus`  
- [ ] Agent running / systemd enabled  
- [ ] Live badge on SN2 Network tab  
- [ ] At least one work ack/complete
