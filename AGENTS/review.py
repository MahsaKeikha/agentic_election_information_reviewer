"""Prepare role-specific inputs for human review without inferring approval."""


def prepare_review(role: str, case: dict) -> dict:
    subject = case.get("claim")
    if not isinstance(subject, str) or not subject.strip():
        return {"role": role, "status": "missing_input", "missing": ["claim"]}
    return {"role": role, "claim": subject.strip(), "status": "pending_review"}
