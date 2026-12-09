# research_bot

Dual-track FI-2Pop CVT-MOME discovery. Emit `FrontierVentureCandidate` records; keep them out of legacy SaaS tarpits.

- Validate every candidate with Pydantic v2 before archive insert. Reject banned phrases, `destroys_moat`, `oracle_free_production_check=False`, margin outside [55, 95], and tarpit cosine > 0.72.
- Track B (cloud): Verbalized Sampling, Recoding-Decoding, AutoTRIZ, SIT. Never send `temperature`, `top_p`, or `top_k` on locked APIs.
- Track A (local, optional): logit CFG, residual steering, DRY → EES → XTC behind an interface. GPU is not required.
- Tooling: `uv`, `ruff`, `pyright`, Pydantic v2. Optional `pyribs` via `ribs.archives.k_means_centroids` then `CVTArchive(..., centroids=centroids)`.
- No paid API calls, no secrets in git, no Anna's Archive or torrents. Grounding tools return "not configured" without keys.

CLI source of truth is this file. `.cursor/rules/*.mdc` only documents desktop invariants.
