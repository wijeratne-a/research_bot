from __future__ import annotations

from mcp_servers.frontier_grounding import query_uspto_odp, scan_iso_grid_queues


def test_grounding_tools_not_configured_without_keys(monkeypatch) -> None:
    monkeypatch.delenv("USPTO_API_KEY", raising=False)
    monkeypatch.delenv("EIA_API_KEY", raising=False)
    monkeypatch.delenv("GRIDSTATUS_URL", raising=False)
    out = query_uspto_odp("agent escrow")
    assert out["status"] == "not configured"
    assert out["network"] is False
    assert scan_iso_grid_queues("ERCOT")["status"] == "not configured"
