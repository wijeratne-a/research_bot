"""FastMCP grounding skeleton. No live calls by default. No secrets required."""

from __future__ import annotations

import os
from typing import Any

# Rate limits (comments are the contract; tools do not hit the network unless configured):
# - USPTO ODP: concurrency 1
# - EDGAR: <= 8 req/sec plus User-Agent
# - arXiv: 3s between requests
# - Semantic Scholar: 1 req/sec
# - EIA: API key in query string
# GRIDSTATUS_URL and PATSNAP_URL stay unset placeholders, never guessed.

NOT_CONFIGURED = "not configured"

_KEY_ENV = {
    "query_uspto_odp": "USPTO_API_KEY",
    "fetch_edgar_capex_risks": "EDGAR_USER_AGENT",
    "scan_iso_grid_queues": "EIA_API_KEY",
    "run_coi_openalex_chain": "SEMANTIC_SCHOLAR_API_KEY",
}


def _missing(tool: str) -> dict[str, Any]:
    env_name = _KEY_ENV.get(tool, "")
    return {
        "status": NOT_CONFIGURED,
        "tool": tool,
        "reason": f"{env_name or 'credentials'} missing; refusing live call",
        "network": False,
    }


def query_uspto_odp(query: str) -> dict[str, Any]:
    """USPTO Open Data Portal search. Concurrency 1 when configured."""
    if not os.environ.get("USPTO_API_KEY"):
        return _missing("query_uspto_odp")
    return _missing("query_uspto_odp") | {"query": query, "note": "live USPTO path disabled"}


def fetch_edgar_capex_risks(ticker: str) -> dict[str, Any]:
    """EDGAR capex and risk-factor pull. <= 8 req/sec plus User-Agent when configured."""
    if not os.environ.get("EDGAR_USER_AGENT"):
        return _missing("fetch_edgar_capex_risks")
    return _missing("fetch_edgar_capex_risks") | {"ticker": ticker, "note": "live EDGAR path disabled"}


def scan_iso_grid_queues(iso: str) -> dict[str, Any]:
    """ISO interconnection queues. EIA key would go in the query string; gridstatus URL unset."""
    if not os.environ.get("EIA_API_KEY") or not os.environ.get("GRIDSTATUS_URL"):
        return _missing("scan_iso_grid_queues")
    return _missing("scan_iso_grid_queues") | {"iso": iso, "note": "live grid path disabled"}


def run_coi_openalex_chain(topic: str) -> dict[str, Any]:
    """Chain of innovation via OpenAlex / Semantic Scholar / arXiv. 1 req/sec and 3s arXiv."""
    if not os.environ.get("SEMANTIC_SCHOLAR_API_KEY"):
        return _missing("run_coi_openalex_chain")
    return _missing("run_coi_openalex_chain") | {"topic": topic, "note": "live COI path disabled"}


def check_tarpit_cone_similarity(embedding: list[float]) -> dict[str, Any]:
    """Local tarpit cone check. Never calls an embedding API."""
    from research_bot.tarpit import evaluate_cone
    import numpy as np

    verdict = evaluate_cone(np.asarray(embedding, dtype=float))
    return {
        "status": "ok",
        "max_cosine": verdict.max_cosine,
        "penalty": verdict.penalty,
        "hard_reject": verdict.hard_reject,
        "network": False,
    }


def _bind_fastmcp() -> Any:
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError:
        return None
    mcp = FastMCP("frontier-grounding")
    mcp.tool()(query_uspto_odp)
    mcp.tool()(fetch_edgar_capex_risks)
    mcp.tool()(scan_iso_grid_queues)
    mcp.tool()(run_coi_openalex_chain)
    mcp.tool()(check_tarpit_cone_similarity)
    return mcp


mcp = _bind_fastmcp()


def main() -> None:
    if mcp is None:
        raise SystemExit("FastMCP is not installed; uv add mcp to run the stdio server")
    mcp.run()


if __name__ == "__main__":
    main()
