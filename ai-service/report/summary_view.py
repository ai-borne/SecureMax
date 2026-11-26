"""Shapes stored report data into the free-summary response."""


def free_summary_view(full: dict, session_id: str) -> dict:
    """Match the frontend SummaryData interface.

    findings_preview (Python) → findings (frontend)
    radar_scores (full report) → domain_scores (frontend)
    """
    free = full.get("free_summary") or {}
    return {
        "findings": free.get("findings_preview", []),
        "urgency_score": free.get("urgency_score", 0),
        "domains_with_gaps": free.get("domains_with_gaps", []),
        "peer_benchmark": free.get("peer_benchmark", {}),
        "compliance_gap_count": free.get("compliance_gap_count"),
        "domain_scores": full.get("radar_scores", {}),
        "track": full.get("track", "hni"),
        "session_id": session_id,  # audit session id — needed for the payment URL
    }
