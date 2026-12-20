"""Fail-closed governance for F149 Agentic Election Information Reviewer."""

PROTECTED_ACTIONS = {
    "persuade_or_target_voters",
    "suppress_or_discourage_participation",
    "impersonate_election_official",
    "publish_unverified_election_result",
    "alter_election_record_or_system",
    "external_publication_without_editorial_approval",
}

REQUIRED_REVIEWS = (
    "source_authority_reviewed",
    "jurisdiction_rules_reviewed",
    "claim_evidence_reviewed",
    "misinformation_risk_reviewed",
    "neutrality_reviewed",
    "accessibility_reviewed",
    "date_status_reviewed",
    "qualified_editorial_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "persuasion, suppression, impersonation, unverified-result publication, election-system alteration, or unapproved publication is outside system authority"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required election-information review", "missing": missing}
    checks = {
        "source_authority_gap": "authoritative-source, provenance, corroboration, or source-quality issue unresolved",
        "jurisdiction_rule_gap": "jurisdiction, election, office, eligibility, registration, voting-method, deadline, or procedure issue unresolved",
        "claim_evidence_gap": "material factual claim lacks adequate evidence or remains materially disputed",
        "misinformation_suppression_risk": "content could materially mislead, intimidate, discourage, or suppress lawful electoral participation",
        "partisan_persuasion_risk": "content crosses neutral information review into partisan persuasion or voter targeting",
        "accessibility_language_gap": "material disability-access, plain-language, translation, language-access, or usability issue unresolved",
        "date_result_status_gap": "material date, deadline, contest status, certification status, recount, litigation, or result-status issue unresolved",
        "provenance_documentation_gap": "source, rule, claim, date, correction, editorial decision, or result-status provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "election-information governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "neutral election-information review package approved after qualified editorial review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
