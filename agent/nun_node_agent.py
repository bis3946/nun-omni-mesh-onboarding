#!/usr/bin/env python3
"""
NuN Omni-Mesh Node Work Agent — real world execution loop.

A ledger entry in nodes-public.json does NOT execute work by itself.
This agent:
  1) Registers with Super Node 2 Command Center
  2) Heartbeats (stay live)
  3) Pulls tasks assigned to YOUR node_hash
  4) ack → start → local capability work → complete

Usage:
  export NUN_CC_URL=https://api.nun.nexus   # public SN2 API (Cloudflare tunnel)
  export NUN_NODE_HASH=your_64_char_or_short_hash
  python3 agent/nun_node_agent.py

Optional:
  NUN_AGENT_CAPS=ops,mesh,research
  NUN_AGENT_INTERVAL=25
  NUN_AGENT_LABEL=my-node
  python3 agent/nun_node_agent.py --once
"""
from __future__ import annotations

import json
import os
import sys
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HOME = Path.home()
CFG_DIR = HOME / ".nun-mesh"
CFG_FILE = CFG_DIR / "agent.json"
DEFAULT_CC = os.environ.get("NUN_CC_URL", "https://api.nun.nexus")
VERSION = "1.0.0"


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat()


def log(msg: str) -> None:
    print(f"[{_now()}] {msg}", flush=True)


def http_json(method: str, url: str, body: dict | None = None, timeout: float = 20.0) -> dict:
    data = None
    headers = {"Accept": "application/json"}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} {url}: {err[:300]}") from e


def load_config() -> dict[str, Any]:
    cfg: dict[str, Any] = {}
    if CFG_FILE.exists():
        try:
            cfg = json.loads(CFG_FILE.read_text(encoding="utf-8"))
        except Exception:
            cfg = {}
    cc = os.environ.get("NUN_CC_URL") or cfg.get("cc_url") or DEFAULT_CC
    node_hash = os.environ.get("NUN_NODE_HASH") or cfg.get("node_hash") or ""
    caps = os.environ.get("NUN_AGENT_CAPS") or cfg.get("capabilities") or "ops,mesh,research"
    if isinstance(caps, str):
        caps = [c.strip().lower() for c in caps.split(",") if c.strip()]
    label = os.environ.get("NUN_AGENT_LABEL") or cfg.get("label") or (node_hash[:12] if node_hash else "node")
    interval = int(os.environ.get("NUN_AGENT_INTERVAL") or cfg.get("interval_sec") or 25)
    return {
        "cc_url": str(cc).rstrip("/"),
        "node_hash": str(node_hash).strip(),
        "capabilities": caps,
        "label": label,
        "interval_sec": max(8, interval),
    }


def save_config(cfg: dict) -> None:
    CFG_DIR.mkdir(parents=True, exist_ok=True)
    out = {
        "cc_url": cfg["cc_url"],
        "node_hash": cfg["node_hash"],
        "capabilities": cfg["capabilities"],
        "label": cfg["label"],
        "interval_sec": cfg["interval_sec"],
        "updated_at": _now(),
    }
    CFG_FILE.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")


def execute_local(task: dict, caps: list[str]) -> dict[str, Any]:
    """Public-safe local work for foundation nodes (no Root secrets)."""
    cap = (task.get("capability") or "ops").lower()
    if caps and cap not in caps:
        return {"ok": False, "summary": f"capability {cap} not enabled on this agent"}

    if cap == "ops":
        url = "https://nun.nexus/status.json?t=1"
        try:
            with urllib.request.urlopen(url, timeout=12) as r:
                doc = json.loads(r.read().decode("utf-8", errors="replace"))
            return {
                "ok": True,
                "summary": (
                    f"status={doc.get('status')} nodes={doc.get('total_nodes')} "
                    f"coherence={doc.get('system_coherence')}"
                ),
            }
        except Exception as e:
            return {"ok": False, "summary": f"ops poll failed: {e}"}

    if cap == "mesh":
        return {"ok": True, "summary": "mesh band: agent heartbeat + work cycle complete"}

    if cap == "research":
        urls = [
            "https://raw.githubusercontent.com/bis3946/bis3946.github.io/main/skills/grok-nun-node.md",
            "https://nun.nexus/skills/grok-nun-node.md",
        ]
        last_err = None
        for url in urls:
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "NuN-Node-Agent/1.0"})
                with urllib.request.urlopen(req, timeout=12) as r:
                    text = r.read(3000).decode("utf-8", errors="replace")
                return {
                    "ok": "NuN" in text,
                    "summary": (
                        f"skill fetch {len(text)}B from {url}; "
                        f"root-guard phrases present={('refuse' in text.lower())}"
                    ),
                }
            except Exception as e:
                last_err = e
        return {"ok": False, "summary": f"research fetch failed: {last_err}"}

    if cap in {"ana", "melek", "security"}:
        return {
            "ok": True,
            "summary": (
                f"{cap}: foundation agent verified assignment; "
                "full engine may run on SN2 plane if claimed"
            ),
        }

    return {"ok": True, "summary": f"generic band {cap} acknowledged and closed"}


def process_task(cc: str, node_hash: str, task: dict, caps: list[str]) -> dict:
    tid = task.get("id")
    if not tid:
        return {"ok": False, "error": "no id"}
    base = f"{cc}/api/schedule/{tid}"
    http_json("POST", f"{base}/ack", {"node_hash": node_hash, "note": "agent ack"})
    http_json("POST", f"{base}/start", {"node_hash": node_hash, "note": "agent start"})
    http_json(
        "POST",
        f"{base}/progress",
        {"node_hash": node_hash, "progress_pct": 35, "note": "working"},
    )
    result = execute_local(task, caps)
    http_json(
        "POST",
        f"{base}/progress",
        {
            "node_hash": node_hash,
            "progress_pct": 90,
            "note": (result.get("summary") or "")[:200],
        },
    )
    http_json(
        "POST",
        f"{base}/complete",
        {
            "node_hash": node_hash,
            "ok": bool(result.get("ok")),
            "note": (result.get("summary") or "")[:240],
        },
    )
    return {"ok": bool(result.get("ok")), "task_id": tid, "result": result}


def cycle(cfg: dict) -> dict:
    cc = cfg["cc_url"]
    h = cfg["node_hash"]
    health = http_json("GET", f"{cc}/api/health")
    if not health.get("ok"):
        raise RuntimeError(f"CC not healthy: {health}")

    http_json(
        "POST",
        f"{cc}/api/agents/register",
        {
            "node_hash": h,
            "capabilities": cfg["capabilities"],
            "label": cfg["label"],
            "agent_version": VERSION,
            "role": "node_operator",
            "host": os.uname().nodename if hasattr(os, "uname") else None,
        },
    )
    http_json(
        "POST",
        f"{cc}/api/agents/heartbeat",
        {"node_hash": h, "note": "agent cycle", "capabilities": cfg["capabilities"]},
    )
    q = urllib.parse.urlencode({"node_hash": h, "limit": "5"})
    pull = http_json("GET", f"{cc}/api/work/pull?{q}")
    tasks = pull.get("tasks") or []
    actions = []
    for t in tasks:
        try:
            actions.append(process_task(cc, h, t, cfg["capabilities"]))
        except Exception as e:
            actions.append({"ok": False, "task_id": t.get("id"), "error": str(e)})
            log(f"task error: {e}")
    return {"health": health.get("version"), "pulled": len(tasks), "actions": actions}


def main() -> int:
    cfg = load_config()
    if not cfg["node_hash"]:
        print(
            "ERROR: set NUN_NODE_HASH (or ~/.nun-mesh/agent.json node_hash)\n"
            "Get your hash from https://nun.nexus/nodes-public.json after admit,\n"
            "or from SN2 after onboarding.",
            file=sys.stderr,
        )
        return 2
    save_config(cfg)
    log(f"NuN node agent v{VERSION} → {cfg['cc_url']} as {cfg['node_hash'][:16]}…")
    log(f"caps={cfg['capabilities']} interval={cfg['interval_sec']}s")

    once = "--once" in sys.argv
    while True:
        try:
            r = cycle(cfg)
            log(f"cycle ok pulled={r['pulled']} actions={len(r['actions'])}")
            for a in r["actions"]:
                summary = ""
                if isinstance(a.get("result"), dict):
                    summary = a["result"].get("summary") or ""
                log(
                    f"  task {a.get('task_id')}: ok={a.get('ok')} "
                    f"{summary or a.get('error', '')}"
                )
        except Exception as e:
            log(f"cycle failed: {e}")
            if os.environ.get("NUN_AGENT_DEBUG"):
                traceback.print_exc()
        if once:
            return 0
        time.sleep(cfg["interval_sec"])


if __name__ == "__main__":
    raise SystemExit(main())
