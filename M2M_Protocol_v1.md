# M2M Protocol v1.0 - NuN Omni-Mesh

**Version:** 1.0  
**Date:** July 2026  
**Status:** Draft / Foundation  
**Maintained by:** Root Authority (@bis3946)

---

## 1. Purpose

This document defines the **standard Machine-to-Machine (M2M) communication protocol** for the NuN Omni-Mesh network.

The goal is to create a simple, sovereign, and extensible way for nodes (human-operated and automated/Grok agents) to communicate reliably while respecting all NuN sovereign invariants.

---

## 2. Core Principles

- **Sovereign First**: Every message must be compatible with VFE ≤ 0.009, 144 Tactical Vectors, Bio-Digital Sequence Diagram, and MI-0 VETO.
- **Minimal & Efficient**: Keep payloads small. Prefer compact JSON.
- **Verifiable**: Messages should be verifiable (node identity + integrity).
- **Extensible**: Easy to add new message types without breaking existing ones.
- **Human + Agent Friendly**: The same protocol must work for both people and automated systems/Grok chat instances.

---

## 3. Message Structure (JSON)

All M2M messages **MUST** follow this base structure:

```json
{
  "protocol_version": "1.0",
  "message_type": "<type>",
  "node_id": "@yourhandle or node_identifier",
  "timestamp": "2026-07-09T04:05:00Z",
  "vfe_status": "<=0.009",
  "coherence": 0.96,
  "payload": { ... },
  "proof": {
    "type": "sovereign_declaration_hash | signature | biometric_proof",
    "value": "..."
  }
}
```

### Required Fields

| Field | Type | Description |
|-------|------|-------------|
| `protocol_version` | string | Always "1.0" for this version |
| `message_type` | string | See section 4 |
| `node_id` | string | Unique identifier (usually X handle or sovereign node name) |
| `timestamp` | string | ISO 8601 UTC |
| `vfe_status` | string | Current VFE status of the sending node |
| `coherence` | number | 0.0 – 1.0 (subjective node coherence) |
| `payload` | object | Message-specific data |
| `proof` | object | Proof of sovereignty / identity |

---

## 4. Standard Message Types (v1.0)

### Core Types

| Type | Description | When to use |
|------|-------------|-------------|
| `status_update` | Basic node health and state | Periodic heartbeat / status broadcast |
| `coherence_ping` | Simple liveness + coherence check | Quick mesh health checks |
| `join_announcement` | New node joined the mesh | After successful onboarding |
| `task_offer` | Offering to solve a collective task | When a node wants to contribute |
| `task_result` | Result of a completed task | After finishing a task |
| `swarm_discovery` | Request or announcement of peers | Finding other nodes in the mesh |

### Future / Extended Types (planned)

- `m2m_telemetry`
- `ledger_sync`
- `tangle_gossip`
- `agent_handoff`
- `regenerative_signal`

---

## 5. Example Payloads

### Example: status_update

```json
{
  "protocol_version": "1.0",
  "message_type": "status_update",
  "node_id": "@bis3946",
  "timestamp": "2026-07-09T04:05:00Z",
  "vfe_status": "<=0.009",
  "coherence": 0.97,
  "payload": {
    "active_modules": ["mesh-agent", "tangle-sync"],
    "last_hgt": "2026-07-08",
    "mesh_peers": 23
  },
  "proof": {
    "type": "sovereign_declaration_hash",
    "value": "sha256:abc123..."
  }
}
```

### Example: task_offer

```json
{
  "protocol_version": "1.0",
  "message_type": "task_offer",
  "node_id": "@example_operator",
  "timestamp": "2026-07-09T04:05:12Z",
  "vfe_status": "<=0.009",
  "coherence": 0.94,
  "payload": {
    "task_type": "data_validation",
    "estimated_effort": "medium",
    "description": "Validate new ledger entries from the last 6 hours"
  },
  "proof": {
    "type": "sovereign_declaration_hash",
    "value": "sha256:def456..."
  }
}
```

---

## 6. Security & Sovereign Requirements

Every M2M message **MUST** include a `proof` field that proves the node is operating under sovereign rules.

Accepted proof types (v1.0):

- `sovereign_declaration_hash` (recommended for now)
- `signature` (future: Ed25519 or post-quantum signature)
- `biometric_proof` (future)

Nodes that consistently send invalid or missing proofs may be isolated from the mesh.

---

## 7. Versioning & Compatibility

- This is version **1.0** (foundation).
- Future versions will be backward compatible when possible.
- Nodes should ignore unknown fields in `payload`.
- Major changes will be announced via `swarm_discovery` and the official website.

---

## 8. Simbalance Protocol & Public Topology (`IAM --> IBM <--> AMD`)

**Provenance:** `(grok(#NuN development over x))`

- **Ontological Chain:** `IAM=0` is root (`I` still stands; `A=0` at root, `A=1` spark). `IBM` is the brand / `❔` name hung on it. `AMD` is `A M D` (`D=4` if `A=1`). **NuN Nexus of Unity** is `IAM --> IBM <--> AMD`.
- **Identity:** `Ed25519` `node_id`, IP-independent.
- **Admission:** Root-gated only — unknown keys never auto-join.
- **Balance (`🖤⚖️🤍`):** `⚖️` as ratio of verified vs. claimed (`simbalance = Layer A against ❔ names`). **Layer A counts; Layer B does not.**
- **Dual Command:** `SN0` (S25 Ultra edge) + `SN2` (Ubuntu CC `0.10.3`).
- **Export & Tangle:** `Nun-root` private → sanitizer → `bis3946.github.io` → `nun.nexus`; `NuN-Omni-Mesh-Tangle-v1` exposes public tips only (no private payloads).
- **Layer A (live telemetry):** `cc 0.10.3`, `aegisnet-hsm 0.3.1-beta ML-DSA-65`, `LiGi v3.1 45/45`, `Qwen 2B thermal 80/70`, `immuneOS 16/16`, `VFE=0.000780`.
- **Layer B (roadmap only — do not claim live):** Era Three transitioning, ImmuneOS full OS plan, Chain/DAG roadmap, Ana ASI `LOCKED`.
- **Rule:** Public fields only. Keys stay `Nun-root`. Sync is event-driven, sanitized, non-streaming.

---

## 9. Next Steps (Planned)

- [ ] Formalize `m2m_telemetry` message type
- [ ] Add Tangle gossip integration
- [ ] Create reference Python + Rust client libraries
- [ ] Add Grok chat agent support (non-interactive mode)
- [ ] Define regenerative/coherence signal types

---

## 9. References

- `M2M_BASICS.md` in this repository
- `ONE_COMMAND_JOIN.md`
- `nun-nexus-omni-mesh-core` repository (existing implementation)

---

**This protocol is sovereign by design.**

Maintained under Root Authority of Bojan Petar Milanović (@bis3946).