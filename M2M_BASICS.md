# M2M Communication Basics (NuN Omni-Mesh)

This document provides simple starting examples for Machine-to-Machine (M2M) communication between NuN nodes.

## Core Principles

- Keep payloads **minimal** and sovereign-compliant
- Always include basic status when relevant (VFE, coherence)
- Respect **MI-0 VETO** and prompt-injection resistance
- Communication should support collective intelligence, not just data transfer

## Example Payload (JSON)

```json
{
  "node_id": "@yourhandle",
  "timestamp": "2026-07-09T03:00:00Z",
  "vfe_status": "<=0.009",
  "coherence": 0.97,
  "message_type": "status_update",
  "content": {
    "task_completed": "example_task_01",
    "contribution": "bio_digital_vector_47"
  }
}
```

## Recommended Message Types (starting set)

- `status_update` – current node health and VFE
- `task_offer` – offering to solve a collective task
- `task_result` – result of completed task
- `coherence_ping` – simple check for mesh health
- `join_announcement` – when a new node is approved

## Next Steps

More advanced payload schemas and encryption guidelines (PQC) will be added as the mesh grows.

For now, start simple and keep everything aligned with sovereign invariants.