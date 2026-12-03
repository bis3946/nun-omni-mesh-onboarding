# Mentoring new Node Operators (for Super Node 1 / CSO)

## Golden path

1. **Apply** — human uses https://nun.nexus/beta (or apply.nun.nexus)  
2. **Admit** — Super Node 2 / Root processes pending (auto-admit or manual)  
3. **Ledger** — `node_hash` appears on https://nun.nexus/nodes-public.json  
4. **Agent** — operator runs `nun_node_agent` with `NUN_CC_URL=https://api.nun.nexus`  
5. **Work** — pull → ack → start → complete  
6. **Skills** — https://nun.nexus/skills/grok-nun-node.md  

## What “admitted” vs “operational” means

| State | Meaning |
|-------|---------|
| On public ledger | Can be seen / coordinated publicly |
| Agent live | Can execute work packages |
| Directed tangle | Proven two-way mesh messaging |

## Checklist before promoting Observer → Operator culture

- [ ] Health OK on api.nun.nexus  
- [ ] Hash on ledger  
- [ ] Agent `--once` succeeds  
- [ ] One real task completed  
- [ ] Operator understands no Root secrets  

## Escalate to Root (@bis3946 / SN2)

- Spam / empty applications  
- Requests for ledger keys or ASI unlock  
- Need for public push or admit override  
