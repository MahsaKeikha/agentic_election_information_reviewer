from AGENTS.review import prepare_review

ROLE = "claim decomposition and evidence review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
