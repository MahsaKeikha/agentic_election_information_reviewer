from AGENTS.review import prepare_review

ROLE = "misinformation risk review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
