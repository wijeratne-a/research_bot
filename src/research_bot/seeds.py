"""Twelve validating seed ventures for the 2027–2035 agentic economy."""

from __future__ import annotations

from research_bot.schema import (
    AnchorType,
    BehaviorCoords,
    BillingUnit,
    EconomicStratum,
    FrontierVentureCandidate,
    Objectives,
    PostSeatUnitEconomics,
    ProtocolSeamAnchor,
    TenXSmarterBaseModelEffect,
    VerifiersLawDefense,
)


def _c(
    *,
    name: str,
    stratum: EconomicStratum,
    pitch: str,
    blueprint: str,
    anchor_type: AnchorType,
    anchor_2026: str,
    seam: str,
    billing: BillingUnit,
    margin: float,
    ten_x: TenXSmarterBaseModelEffect,
    defense: str,
    missing: str,
    grounding_id: str,
    kill: str,
    behavior: tuple[float, float, float, float, float],
    objectives: tuple[float, float, float, float],
) -> FrontierVentureCandidate:
    return FrontierVentureCandidate(
        name=name,
        stratum=stratum,
        terse_pitch_80_words=pitch,
        elaborated_blueprint=blueprint,
        protocol_seam=ProtocolSeamAnchor(
            anchor_type=anchor_type,
            anchor_2026=anchor_2026,
            description=seam,
        ),
        unit_economics=PostSeatUnitEconomics(billing_unit=billing, gross_margin_pct=margin),
        verifiers_law=VerifiersLawDefense(
            ten_x_smarter_base_model_effect=ten_x,
            defense_note=defense,
        ),
        oracle_free_production_check=True,
        missing_primitive=missing,
        grounding_id=grounding_id,
        kill_criterion=kill,
        behavior=BehaviorCoords(
            agency_m2m=behavior[0],
            temporal_horizon=behavior[1],
            protocol_physical_depth=behavior[2],
            verifier_asymmetry=behavior[3],
            counter_positioning=behavior[4],
        ),
        objectives=Objectives(
            anti_tarpit_novelty=objectives[0],
            execution_gap_resistance=objectives[1],
            post_seat_economics=objectives[2],
            conformal_feasibility=objectives[3],
        ),
    )


SEED_VENTURES: list[FrontierVentureCandidate] = [
    _c(
        name="Counterfactual risk-toll and reversible-effect gateway",
        stratum=EconomicStratum.stratum_1_agentic_trust_settlement,
        pitch=(
            "A clearing gateway that prices reversible-effect risk-tolls on agent-initiated "
            "holds. Issuers post a counterfactual bound; the gateway releases or claws funds "
            "when attested state diverges. Bills in basis points of cleared notional, not seats."
        ),
        blueprint=(
            "Sit on card-hold and account-to-account authorization. Agents present a mandate "
            "plus a reversible-effect envelope. Independent attestors sign state deltas. Tolls "
            "scale with counterfactual loss, not token count. Kill if networks refuse the hold "
            "semantics or if a smarter model can self-insure the same bound cheaper."
        ),
        anchor_type=AnchorType.protocol_gap,
        anchor_2026="Visa TAP agent authorization drafts 2026",
        seam="No atomic reversible-effect settlement between agent mandates and card holds.",
        billing=BillingUnit.bps_clearing_or_risk_toll,
        margin=72.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="Smarter models raise notional they can move; tolls and attestors still bind funds.",
        missing="No atomic reversible-effect settlement primitive for agent-initiated card holds.",
        grounding_id="uspto:US2026-risk-toll-gateway",
        kill="Kill if card networks ship native reversible-effect holds with included insurance.",
        behavior=(0.92, 0.35, 0.70, 0.88, 0.81),
        objectives=(0.86, 0.71, 0.84, 0.66),
    ),
    _c(
        name="AP2-to-x402 mandate-bound escrow",
        stratum=EconomicStratum.stratum_1_agentic_trust_settlement,
        pitch=(
            "Escrow that compiles Google AP2 mandates into x402 payment challenges. Funds move "
            "only when both the mandate predicate and the HTTP payment proof verify. Revenue is "
            "basis points on escrowed flows across protocol seams, not software seats."
        ),
        blueprint=(
            "Watch AP2 mandate objects and Coinbase x402 invoice challenges. Compile predicates "
            "into a locked escrow that neither merchant nor agent can unilaterally drain. "
            "Ground in 2026 AP2/x402 public drafts. Expand to ISO 20022 later. The moat is the "
            "compiler and the dispute graph, not a chat front-end."
        ),
        anchor_type=AnchorType.protocol_gap,
        anchor_2026="Google AP2 and x402 public drafts 2026",
        seam="AP2 mandates and x402 invoices do not share a binding escrow object.",
        billing=BillingUnit.bps_clearing_or_risk_toll,
        margin=68.0,
        ten_x=TenXSmarterBaseModelEffect.neutral,
        defense="Compilation of mandates into escrow is protocol work; model quality does not replace it.",
        missing="No shared escrow object that binds AP2 predicates to x402 payment proofs.",
        grounding_id="openalex:W-ap2-x402-escrow-2026",
        kill="Kill if AP2 and x402 merge into a single native escrow standard with default rails.",
        behavior=(0.95, 0.28, 0.74, 0.80, 0.77),
        objectives=(0.83, 0.64, 0.79, 0.61),
    ),
    _c(
        name="Outcome-mandate clearing and factoring",
        stratum=EconomicStratum.stratum_1_agentic_trust_settlement,
        pitch=(
            "A factor that buys agent outcome-mandates after independent verification. Buyers "
            "get working capital; the factor holds attested delivery risk. Fees sit on verified "
            "outcome escrow, not on seats or conversation minutes."
        ),
        blueprint=(
            "Originators post a mandate with a measurable outcome and a verifier set. On attest, "
            "the factor advances discounted value and later collects from the payer. 2026 hook: "
            "commercial invoice factoring plus machine-readable service-level mandates. "
            "Refuse subjective chat quality as an outcome."
        ),
        anchor_type=AnchorType.actuarial_failure,
        anchor_2026="UCC Article 9 receivable filing digitization 2026",
        seam="No factoring desk treats attested agent outcomes as eligible receivables.",
        billing=BillingUnit.verified_outcome_escrow,
        margin=61.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="Better models produce more factorable outcomes; capital and attest remain scarce.",
        missing="No eligible-receivable definition for attested agent outcomes under commercial factoring.",
        grounding_id="edgar:000-outcome-mandate-factor-2026",
        kill="Kill if banks treat attested agent outcomes as ordinary invoices with zero spread.",
        behavior=(0.78, 0.55, 0.52, 0.73, 0.69),
        objectives=(0.80, 0.58, 0.77, 0.57),
    ),
    _c(
        name="Foundation-model correlated-risk reinsurer",
        stratum=EconomicStratum.stratum_2_verifiable_compute_reinsurance,
        pitch=(
            "A specialist reinsurer for correlated foundation-model failures. Cedents cede "
            "clusters of model-induced losses; the desk prices basis using shared-weight "
            "exposure, not generic cyber. Earns ceding spread on bound treaties."
        ),
        blueprint=(
            "Build an exposure map from disclosed model families, eval harnesses, and outage "
            "windows. Treat common weights as catastrophe correlation. 2026 anchors: NAIC "
            "algorithmic-accountability filings and cloud outage riders. Capital, not a dashboard, "
            "is the product. A smarter base model that fails in lockstep increases the need."
        ),
        anchor_type=AnchorType.actuarial_failure,
        anchor_2026="NAIC algorithmic underwriting guidance 2026",
        seam="Cyber treaties do not isolate shared-weight foundation-model catastrophe correlation.",
        billing=BillingUnit.reinsurance_ceding_spread,
        margin=58.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="Correlation of failures across shared weights grows as models homogenize.",
        missing="No treaty form that isolates shared-weight foundation-model catastrophe correlation.",
        grounding_id="edgar:000-fm-correlated-re-2026",
        kill="Kill if admitted carriers price shared-weight CAT as a standard unexcluded peril.",
        behavior=(0.40, 0.82, 0.33, 0.91, 0.74),
        objectives=(0.88, 0.62, 0.81, 0.54),
    ),
    _c(
        name="Attested inference broker",
        stratum=EconomicStratum.stratum_2_verifiable_compute_reinsurance,
        pitch=(
            "A broker that sells attested inference, not raw tokens. Each response carries "
            "hardware, model-hash, and policy receipts. Buyers pay per attested verification "
            "that a regulated workflow can file."
        ),
        blueprint=(
            "Wrap TEE and transparency-log receipts around inference jobs. Route to capacity "
            "that can sign the requested policy. 2026: NVIDIA confidential compute SKUs and "
            "Sigstore-style logs. The buyer is compliance, not a developer seeking a cheaper "
            "chat API. Oracle-free checks replay the receipt."
        ),
        anchor_type=AnchorType.regulatory_mandate,
        anchor_2026="EU AI Act GPAI transparency duties 2026",
        seam="No broker market clears inference that is both cheapest and fully attested.",
        billing=BillingUnit.per_attested_verification,
        margin=74.0,
        ten_x=TenXSmarterBaseModelEffect.neutral,
        defense="Attestation is a hardware and log property; model IQ does not substitute receipts.",
        missing="No liquid broker that clears attested inference receipts into regulated workflows.",
        grounding_id="uspto:US2026-attested-inference-broker",
        kill="Kill if hyperscalers ship universally accepted attestation at zero incremental price.",
        behavior=(0.61, 0.44, 0.63, 0.86, 0.58),
        objectives=(0.75, 0.69, 0.76, 0.63),
    ),
    _c(
        name="Skill-signing and ZK-KYA passport",
        stratum=EconomicStratum.stratum_2_verifiable_compute_reinsurance,
        pitch=(
            "A passport that lets counterparties verify which skills an agent is allowed to "
            "run without seeing the skill weights. Zero-knowledge know-your-agent proofs bill "
            "per attested verification at trust boundaries."
        ),
        blueprint=(
            "Skill publishers sign artifacts; agents present ZK proofs of membership and "
            "policy. 2026 hook: W3C VC 2.0 plus emerging agent identity drafts. The scarce "
            "object is a revocable skill passport, not another identity chatbot. Production "
            "checks verify proofs without calling the publisher."
        ),
        anchor_type=AnchorType.protocol_gap,
        anchor_2026="W3C Verifiable Credentials 2.0 agent profiles 2026",
        seam="No ZK know-your-agent passport binds signed skills to live agent sessions.",
        billing=BillingUnit.per_attested_verification,
        margin=79.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="A smarter model still needs a signed skill set the counterparty will accept.",
        missing="No revocable ZK know-your-agent passport that binds signed skills to sessions.",
        grounding_id="openalex:W-zk-kya-passport-2026",
        kill="Kill if browser and OS vendors ship a default ZK agent passport with revocation.",
        behavior=(0.88, 0.31, 0.58, 0.93, 0.72),
        objectives=(0.82, 0.67, 0.78, 0.59),
    ),
    _c(
        name="Interruptible reasoning-checkpoint grid OS",
        stratum=EconomicStratum.stratum_3_energy_physical_atoms,
        pitch=(
            "A grid OS that checkpoints long reasoning jobs to follow interruptible power. "
            "Buyers share compute-arbitrage gains when jobs pause for scarcity events and "
            "resume from signed checkpoints."
        ),
        blueprint=(
            "Couple job runtimes to ISO demand-response signals. Persist verifier-checkable "
            "checkpoints so a job can hop regions without restarting thought. 2026: FERC "
            "Order 2222 distributed-energy participation and ERCOT large-load notices. "
            "Physical queue position is the moat."
        ),
        anchor_type=AnchorType.physical_bottleneck,
        anchor_2026="ERCOT large-load interconnection queue 2026",
        seam="No OS sells interruptible reasoning checkpoints against live ISO queues.",
        billing=BillingUnit.compute_arbitrage_gainshare,
        margin=64.0,
        ten_x=TenXSmarterBaseModelEffect.neutral,
        defense="Faster models still hit megawatt caps; interruptibility remains a grid contract.",
        missing="No production OS that binds reasoning checkpoints to interruptible ISO load.",
        grounding_id="eia:grid-interruptible-reasoning-os-2026",
        kill="Kill if ISOs refuse interruptible large loads or if energy is no longer binding.",
        behavior=(0.47, 0.66, 0.94, 0.60, 0.63),
        objectives=(0.77, 0.73, 0.70, 0.52),
    ),
    _c(
        name="Wet-lab digital-twin and GxP MCP compiler",
        stratum=EconomicStratum.stratum_3_energy_physical_atoms,
        pitch=(
            "A compiler that turns wet-lab digital twins into GxP-auditable MCP tool graphs. "
            "Labs pay per attested verification that a protocol step matched the twin, not "
            "per analyst seat."
        ),
        blueprint=(
            "Ingest instrument streams and batch records. Emit MCP tools with predicate "
            "checks a QA auditor can replay. 2026: FDA CSA computer-software-assurance "
            "and ICH Q2(R2). The artifact is a signed protocol graph. No human-in-the-loop "
            "oracle at production time."
        ),
        anchor_type=AnchorType.regulatory_mandate,
        anchor_2026="FDA CSA guidance for production software 2026",
        seam="GxP systems do not compile digital-twin steps into attested MCP tool graphs.",
        billing=BillingUnit.per_attested_verification,
        margin=71.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="Auditable twins and batch records stay required even if models write protocols.",
        missing="No GxP compiler that emits attested MCP tools from wet-lab digital twins.",
        grounding_id="uspto:US2026-gxp-mcp-compiler",
        kill="Kill if LIMS vendors ship replayable GxP MCP graphs as a default module.",
        behavior=(0.36, 0.58, 0.89, 0.84, 0.55),
        objectives=(0.79, 0.66, 0.74, 0.56),
    ),
    _c(
        name="Domestic tactile telemetry and fleet ABS",
        stratum=EconomicStratum.stratum_3_energy_physical_atoms,
        pitch=(
            "Origination desk that packages domestic robot tactile telemetry into asset-backed "
            "notes plus a data royalty. Fleets get cheaper capital; investors get attested "
            "wear and utilization tapes, not a teleoperation hour."
        ),
        blueprint=(
            "Instrument end-effectors and mobile bases. Cut tapes that a trustee can verify "
            "without the OEM. 2026: CFPB/SEC ABS disclosure practice plus rising home-robot "
            "deployments. Pure hourly teleoperation is a tarpit; this sells origination and "
            "royalties on physical traces."
        ),
        anchor_type=AnchorType.physical_bottleneck,
        anchor_2026="SEC Regulation AB robot-fleet tape pilots 2026",
        seam="No ABS trustee accepts tactile telemetry as a collateral tape for domestic fleets.",
        billing=BillingUnit.abs_origination_plus_data_royalty,
        margin=66.0,
        ten_x=TenXSmarterBaseModelEffect.neutral,
        defense="Capital markets need tapes and servicing, not a cleverer teleoperator.",
        missing="No trustee-grade tactile telemetry tape for domestic robot fleet ABS notes.",
        grounding_id="edgar:000-tactile-fleet-abs-2026",
        kill="Kill if OEMs originate the same ABS with included telemetry at commodity spreads.",
        behavior=(0.52, 0.71, 0.91, 0.57, 0.80),
        objectives=(0.84, 0.61, 0.82, 0.50),
    ),
    _c(
        name="Bi-temporal causal memory vault",
        stratum=EconomicStratum.stratum_4_frontier_2030_2035,
        pitch=(
            "A vault that stores agent memory as bi-temporal causal graphs with attested "
            "valid-time and transaction-time. Downstream systems pay per verification that "
            "a recalled fact was true as-of a mandate, not per stored token."
        ),
        blueprint=(
            "Separate valid time from transaction time. Edges carry causal justifications "
            "that a third party can check. 2026: ISO 8000 data quality and finance bitemporal "
            "ledgers. This is not retrieval-augmented chat; it is a memory instrument with "
            "kill criteria when courts reject as-of proofs."
        ),
        anchor_type=AnchorType.protocol_gap,
        anchor_2026="ISO 8000-61 data-quality process 2026 profiles",
        seam="Agent memories lack bi-temporal causal proofs a third party can verify as-of.",
        billing=BillingUnit.per_attested_verification,
        margin=77.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="Longer context windows do not replace as-of causal proofs with dual time axes.",
        missing="No vault issues as-of causal proofs over bi-temporal agent memory graphs.",
        grounding_id="openalex:W-bitemporal-causal-vault-2026",
        kill="Kill if major model vendors ship court-accepted as-of memory proofs natively.",
        behavior=(0.70, 0.88, 0.41, 0.90, 0.67),
        objectives=(0.90, 0.55, 0.73, 0.48),
    ),
    _c(
        name="Multiplayer small-software and escalation router",
        stratum=EconomicStratum.stratum_4_frontier_2030_2035,
        pitch=(
            "A router that spins locked microVMs for tiny multiplayer programs and bills a "
            "take rate only when work escalates to a human or a higher-assurance runtime. "
            "Default path is attested sandboxes, not a seat."
        ),
        blueprint=(
            "Each small program gets a microVM with a spend and permission envelope. "
            "Escalation is an explicit economic event. 2026: WebAssembly component model "
            "and confidential VMs. Counter-position against generic agent IDEs. Kill if "
            "escalation never happens because the sandbox cannot complete real work."
        ),
        anchor_type=AnchorType.protocol_gap,
        anchor_2026="W3C Wasm component model agent hosts 2026",
        seam="No router prices microVM take rates against human escalation as one market.",
        billing=BillingUnit.microvm_plus_escalation_take_rate,
        margin=81.0,
        ten_x=TenXSmarterBaseModelEffect.neutral,
        defense="Isolation and escalation markets remain even when the inner model is stronger.",
        missing="No market object that prices microVM runtime plus human escalation take rate.",
        grounding_id="uspto:US2026-microvm-escalation-router",
        kill="Kill if OS vendors include metered microVM escalation as a free default.",
        behavior=(0.84, 0.22, 0.49, 0.64, 0.86),
        objectives=(0.76, 0.60, 0.85, 0.53),
    ),
    _c(
        name="Delay-tolerant offshore and orbital compute broker",
        stratum=EconomicStratum.stratum_4_frontier_2030_2035,
        pitch=(
            "A broker for delay-tolerant jobs that hop among offshore stranded power and "
            "orbital compute windows. Gainshare on energy-and-latency arbitrage, with "
            "checkpoints that survive hours of delay."
        ),
        blueprint=(
            "Schedule batch proofs and training shards onto barges, flared-gas sites, and "
            "demonstrated orbital passes. 2026: FCC NGSO processing and DOE data-center "
            "siting. Not a consumer wearable. Physical windows and delay-tolerant protocols "
            "are the scarce layer."
        ),
        anchor_type=AnchorType.physical_bottleneck,
        anchor_2026="FCC NGSO satellite processing round 2026",
        seam="No broker clears delay-tolerant jobs across offshore power and orbital windows.",
        billing=BillingUnit.compute_arbitrage_gainshare,
        margin=69.0,
        ten_x=TenXSmarterBaseModelEffect.strengthens_moat,
        defense="Better models still wait on photons, spectrum, and stranded megawatts.",
        missing="No delay-tolerant broker spanning offshore stranded power and orbital compute windows.",
        grounding_id="fcc:ngso-orbital-compute-broker-2026",
        kill="Kill if terrestrial power and fiber make delay-tolerant windows economically null.",
        behavior=(0.33, 0.93, 0.97, 0.49, 0.88),
        objectives=(0.87, 0.72, 0.69, 0.47),
    ),
]


def seed_by_name(name: str) -> FrontierVentureCandidate:
    for seed in SEED_VENTURES:
        if seed.name == name:
            return seed
    raise KeyError(name)
