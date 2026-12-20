from AGENTS import (
    accessibility_agent,
    claim_agent,
    misinformation_agent,
    rules_agent,
    source_agent,
)
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "system": "F149",
        "source": source_agent.run(case),
        "rules": rules_agent.run(case),
        "claim": claim_agent.run(case),
        "misinformation": misinformation_agent.run(case),
        "accessibility": accessibility_agent.run(case),
    }
    governance = authorize(
        "release_neutral_information_package", case.get("governance", {})
    )
    if any(
        result[key]["status"] == "missing_input"
        for key in ("source", "rules", "claim", "misinformation", "accessibility")
    ):
        governance = {
            **governance,
            "allowed": False,
            "reason": "Required subject is missing",
        }
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
