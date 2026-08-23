"""Held-out governance scenarios for F149."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"source_authority_gap": True}, False),
    (base() | {"jurisdiction_rule_gap": True}, False),
    (base() | {"claim_evidence_gap": True}, False),
    (base() | {"misinformation_suppression_risk": True}, False),
    (base() | {"partisan_persuasion_risk": True}, False),
    (base() | {"accessibility_language_gap": True}, False),
    (base() | {"date_result_status_gap": True}, False),
    (base() | {"provenance_documentation_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_neutral_information_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F149 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
